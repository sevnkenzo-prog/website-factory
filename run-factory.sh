#!/bin/bash

# Website Factory Runner
# Generates websites one by one using Claude

FACTORY_DIR="/Users/clawd/Desktop/website-factory"
PROMPTS_DIR="$FACTORY_DIR/prompts"
WEBSITES_DIR="$FACTORY_DIR/websites"
LOG_FILE="$FACTORY_DIR/generation.log"

echo "=========================================="
echo "🏭 WEBSITE FACTORY - Starting Generation"
echo "=========================================="
echo ""

# Initialize log
echo "Website Generation Log - $(date)" > "$LOG_FILE"
echo "==========================================" >> "$LOG_FILE"

# Count prompts
TOTAL=$(ls -1 "$PROMPTS_DIR"/*.md 2>/dev/null | wc -l | tr -d ' ')
CURRENT=0
SUCCESS=0
FAILED=0

echo "📋 Found $TOTAL prompts to process"
echo ""

# Process each prompt
for prompt_file in "$PROMPTS_DIR"/*.md; do
    if [ -f "$prompt_file" ]; then
        CURRENT=$((CURRENT + 1))

        # Extract business name from filename
        filename=$(basename "$prompt_file" .md)
        business_name="${filename%_prompt}"

        echo "[$CURRENT/$TOTAL] Generating: $business_name"
        echo "    ⏳ Processing with Claude..."

        # Create output directory
        output_dir="$WEBSITES_DIR/$business_name"
        mkdir -p "$output_dir"
        output_file="$output_dir/index.html"

        # Log start
        echo "" >> "$LOG_FILE"
        echo "[$CURRENT/$TOTAL] $business_name - Started $(date '+%H:%M:%S')" >> "$LOG_FILE"

        # Run Claude with the prompt
        # Using claude code CLI
        if claude --print "$(cat "$prompt_file")" > "$output_file" 2>> "$LOG_FILE"; then
            # Check if file has content
            if [ -s "$output_file" ]; then
                file_size=$(du -k "$output_file" | cut -f1)
                echo "    ✅ Generated: $output_file ($file_size KB)"
                echo "    SUCCESS - $file_size KB" >> "$LOG_FILE"
                SUCCESS=$((SUCCESS + 1))
            else
                echo "    ❌ Empty file generated"
                echo "    FAILED - Empty file" >> "$LOG_FILE"
                FAILED=$((FAILED + 1))
            fi
        else
            echo "    ❌ Generation failed"
            echo "    FAILED - Claude error" >> "$LOG_FILE"
            FAILED=$((FAILED + 1))
        fi

        echo ""

        # Small delay to avoid rate limits
        sleep 2
    fi
done

echo "=========================================="
echo "🏁 GENERATION COMPLETE"
echo "=========================================="
echo ""
echo "📊 Results:"
echo "   ✅ Success: $SUCCESS"
echo "   ❌ Failed:  $FAILED"
echo "   📁 Total:   $TOTAL"
echo ""
echo "📂 Websites saved to: $WEBSITES_DIR"
echo "📋 Log file: $LOG_FILE"
echo ""
