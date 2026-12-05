# vince62s/Qwen3.81-27B-NVFP4

## Resumen

Qwen3.81-27B-NVFP4 es una compilación cuantizada en NVFP4 (W4A4) del modelo Qwen3.81-27B, un merge lineal 50/50 de dos fine-tunes hermanos de la familia Qwen3.5: DaisyRose-27B y sabi-noema. El autor del artefacto es vince62s, mientras que los pesos base provienen de RadixArk y sabicap. El modelo resultante es multimodal (image-text-to-text) con arquitectura Qwen3_5ForConditionalGeneration, atención híbrida con atención lineal, y 27.356 millones de parámetros totales.

El problema que resuelve es doble: por un lado, combina dos fine-tunes que, según el análisis de deltas del autor, se movieron en direcciones casi ortogonales (coseno ≈ 0 en las 64 capas de texto), lo que permite sumar conocimiento sin cancelación; por otro lado, la cuantización NVFP4 reduce el peso de 54,7 GB en bf16 a 19 GB, habilitando matmul nativo de 4 bits en GPUs Blackwell como la RTX 5090.

Es relevante ahora porque demuestra un flujo completo de merge y cuantización reproducible sobre la familia Qwen3.5, con evaluación informal en Terminal-Bench 2.1 (59/89 tareas, 66,3%) y GPQA Diamond (43,9% en loglikelihood). La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer híbrido con atención lineal, multimodal) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens configurados por defecto en vLLM; soporta hasta 49k en RTX 5090 de 32 GB a util 0.88; evaluado a 172.032 tokens |
| Tipos de cuantizacion | NVFP4 (W4A4), grupo de tamaño 16, escalas fp8 e4m3; lm_head y torre de visión en bf16 |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (nvfp4-pack-quantized, compressed-tensors, 8-bit) |

## Arquitectura y entrenamiento

El modelo base Qwen3.81-27B es un merge lineal de parámetros al 50/50 entre DaisyRose-27B y sabi-noema, ambos fine-tunes del mismo tronco Qwen3.8-27B (familia Qwen3.5). El merge se realizó en streaming, tensor a tensor, con aritmética fp32 y salida en bf16: `out = (D(t) + S(t)) / 2`. Antes del merge se hizo un análisis de deltas contra el modelo base compartido en fp32, verificando que los 1184 tensores tienen dtype y forma idénticos. La similitud coseno entre los deltas de ambos fine-tunes es ≈ 0 (|cos| < 0,003 en las 64 capas de texto), lo que garantiza que la media preserva la señal combinada. La torre de visión es bit-idéntica entre ambos deltas y pasa sin cambios.

La cuantización NVFP4 se ejecutó con llmcompressor 0.15.0 en modo `oneshot`, con observador de pesos minmax sin memoria, escalas fp8 e4m3, calibración con 512 muestras de 2048 tokens de una mezcla local de chat y código, y pipeline secuencial capa a capa con offload a CPU. Se mantienen en bf16 el `lm_head` y toda la torre visual (`model.visual.*`). El resultado son 19 GB con formato `nvfp4-pack-quantized`, aproximadamente 2,9 veces más pequeño que el merge en bf16, verificado con una prueba de humo de generación en vLLM (loglikelihood y compuertas de CoT) antes de la subida. No se detalla el volumen de tokens de entrenamiento de los fine-tunes originales ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto y esfuerzo de razonamiento "xhigh".
- Razonamiento multi-paso y cadenas de pensamiento (etiquetas think) compatibles con el parser `qwen3` de vLLM.
- Procesamiento multimodal image-text-to-text: entrada de imágenes mediante `image_token_id 248056`.
- Capacidades de código y tareas de terminal, evaluadas en Terminal-Bench 2.1 con el agente terminus-2.
- Razonamiento científico y de posgrado, evaluado en GPQA Diamond.
- Soporte multilingüe limitado a inglés y francés según la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con la librería transformers.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Agente autónomo de terminal: el modelo resuelve tareas de línea de comandos en entornos tipo harbor con contexto de hasta 172k tokens, adecuado para automatizar tareas de administración de sistemas y depuración de scripts.
- Asistente de razonamiento científico: con GPQA Diamond al 43,9% en loglikelihood y 9/10 en compuertas CoT, sirve para responder preguntas de nivel posgrado en física, química y biología con cadena de pensamiento verificable.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o figuras junto con texto, útil en revisión técnica de documentación.
- Generación y revisión de código en pipelines locales: con 27B parámetros cuantizados a 19 GB, cabe en una RTX 5090 y permite integrar el modelo en flujos de CI/CD para revisión de parches y generación de tests.
- Despliegue en estación de trabajo con una sola GPU consumer: la cuantización NVFP4 con matmul nativo en Blackwell permite servir el modelo con vLLM en una RTX 5090 de 32 GB, sin necesidad de clúster.
- Investigación sobre merging de modelos: el artefacto sirve como caso de estudio reproducible de merge lineal ortogonal y cuantización NVFP4, con análisis de deltas por capa documentado.
- Atención al cliente bilingüe inglés-francés: el soporte de ambos idiomas y el contexto de 32k tokens permiten conversaciones multi-turno con historial largo, aunque sin datos publicados de calidad conversacional.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| GPQA Diamond (mirror, 198 preguntas) | lm-eval 0.4.13, loglikelihood | 43,9% |
| GPQA Diamond (CoT gate, 10 preguntas) | generativo, temperatura 0,6 | 9/10 |
| GPQA Diamond (CoT gate, 10 preguntas) | generativo, temperatura 1,0 (muestreo del servidor) | 8/10 |
| Terminal-Bench 2.1 (89 tareas, pass@1 best-of) | harbor + terminus-2, contexto 172k | 59/89 (66,3%) |

Las notas de Terminal-Bench indican que terminus-2 debe recibir la ventana de contexto real mediante `--ak model_info={"max_input_tokens":40000,"max_output_tokens":8192}`; de lo contrario asume ~1M tokens, desborda un servidor de 49k y entra en un bucle de reintentos de resumen. La evaluación se hizo en una sola RTX 5090 con vLLM 0.31.0, `--max-model-len 172032`, caché KV fp8, backend TRITON_ATTN y `--max-num-seqs 1`. La línea base "lottolabs" es `btbtyler09/Qwen3.8-27B-GPTQ-4bit` con esfuerzo xhigh, que publicó 62/89. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 19 GB de pesos en NVFP4; con caché KV fp8 y contexto de 49k cabe en una GPU de 32 GB a utilización 0.88.
- GPU recomendadas: RTX 5090 (Blackwell) para matmul nativo de 4 bits; otras GPUs Blackwell también son compatibles. Para el merge en bf16 se requieren ~55 GB, lo que exige A100 80 GB o H100.
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB; no se documenta compatibilidad con GPUs sin soporte NVFP4 nativo.
- Opciones de despliegue: vLLM ≥ 0.31 con `--reasoning-parser qwen3`; la model card no menciona llama.cpp, Ollama ni TGI, y el formato nvfp4-pack-quantized probablemente no sea compatible con ellos.
- Latencia y throughput: no disponibles; la evaluación usó `--max-num-seqs 1`, sin datos de rendimiento agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Qwen3.81-27B-NVFP4 (este) | 27,36B | 32k por defecto, hasta 172k | NVFP4 W4A4 | Apache 2.0 | Terminal-Bench 2.1: 59/89 |
| btbtyler09/Qwen3.8-27B-GPTQ-4bit | no disponible | no disponible | GPTQ 4-bit | no disponible | Terminal-Bench 2.1: 62/89 |
| vince62s/Qwen3.81-27B (merge bf16) | 27,36B | no disponible | bf16 | Apache 2.0 | no disponible |
| RadixArk/DaisyRose-27B (fine-tune A) | no disponible | no disponible | bf16 | no disponible | no disponible |

La comparación directa con el baseline GPTQ 4-bit muestra una diferencia de 3 tareas en Terminal-Bench 2.1 (59 frente a 62), aunque las condiciones de evaluación pueden no ser idénticas. El merge en bf16 es el mismo modelo sin cuantizar, con 54,7 GB y 1184 tensores en 3 shards.

## Limitaciones y advertencias

- Idiomas limitados a inglés y francés; no se documenta soporte de castellano.
- Riesgo de alucinación inherente a modelos de 27B en tareas de razonamiento abierto; los benchmarks son informales y de una sola GPU.
- La evaluación de Terminal-Bench depende de configuración específica del agente (model_info con la ventana real); sin ella el agente falla por desbordamiento de contexto.
- La cuantización NVFP4 requiere hardware Blackwell para matmul nativo; en GPUs sin soporte, el rendimiento puede degradarse o no ser compatible.
- El análisis de merge asume deltas ortogonales; no se aplicó reponderación por capa, lo que podría no ser óptimo para todos los dominios.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base (DaisyRose-27B y sabi-noema) tienen licencias no detalladas en la información disponible; conviene verificarlas antes de producción.
- Solo 190 descargas y 2 likes en el momento de la consulta, lo que indica validación comunitaria escasa.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes con herramientas externas.

## Enlaces

- Hugging Face: https://huggingface.co/vince62s/Qwen3.81-27B-NVFP4
- Merge en bf16: https://huggingface.co/vince62s/Qwen3.81-27B
- Modelo base A: https://huggingface.co/RadixArk/DaisyRose-27B
- Modelo base B: https://huggingface.co/sabicap/sabi-noema
- Baseline GPTQ 4-bit: https://huggingface.co/btbtyler09/Qwen3.8-27B-GPTQ-4bit
- llmcompressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm
