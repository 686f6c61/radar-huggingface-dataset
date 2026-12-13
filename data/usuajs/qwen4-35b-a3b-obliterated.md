# Usuajs/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante técnicas de cirugía de representaciones, sin emplear LoRA ni fine-tuning supervisado. Lo publica el usuario Usuajs bajo licencia Apache 2.0. El modelo base es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, con arquitectura híbrida Gated DeltaNet más Qwen Sparse Attention, Hyper-Connections y contexto nativo de 1M tokens, además de capacidades multimodales de imagen a texto.

La relevancia de esta ficha es doble: por un lado documenta el modelo base Qwen4-35B-A3B (arquitectura MoE híbrida con atención dispersa y estado recurrente); por otro, describe una intervención de "abliteration" que, según el autor, preserva intactos los parámetros de visión, Multi-Token Prediction y estado recurrente de Gated DeltaNet, y mantiene o mejora los resultados en código, STEM y razonamiento de nivel graduado respecto al modelo original.

El modelo se distribuye en safetensors y GGUF (repo de 208,3 GB). Aunque el nombre indica 35B, el recuento real de parámetros en safetensors es de 55.964.637.040 (unos 56B), probablemente por incluir los expertos MoE completos y cabezas auxiliares. Está pensado para investigación, red-teaming, evaluación y experimentación local, no para despliegue productivo sin salvaguardas adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections, multimodal (image-text-to-text) |
| Parámetros totales | 55.964.637.040 (~56B según safetensors); el nombre comercial indica 35B |
| Parámetros activos | 3B (según nombre A3B) |
| Longitud de contexto | 1M tokens nativo (recomendado hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agénticas) |
| Tipos de cuantización | No disponible (el repo incluye GGUF; no se detallan variantes concretas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida que combina capas de Gated DeltaNet (estado recurrente lineal, con parámetros `A_log`, `dt_bias` y `conv1d`) con capas de Qwen Sparse Attention. Incorpora Hyper-Connections, un mecanismo de mezcla de flujo residual que el autor de la variante identifica en `mlp_hyper_connection[0]` como un stream residual mixto de 2048 dimensiones. Dispone de 40 capas y es multimodal (procesa imagen y texto). El modelo incluye modo de razonamiento con traza interna delimitada por etiquetas think, además de Multi-Token Prediction (MTP).

El proceso de "obliteration" descrito por el autor consta de tres fases sin LoRA ni fine-tuning: (1) recolección de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las principales componentes de razonamiento (retención media de CoT de 0,969); (2) cirugía iterativa de representaciones en cuatro pasadas con ponderación por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas 6 a 39, dejando intactos visión, MTP y recurrencia DeltaNet; y (3) mezcla de pesos con rampa de profundidad (capas 6-19 a 1,35x y 20-39 a 1,65x), una "lexotomía" de 37 tokens solo en la salida (`lm_head.weight`) sobre fórmulas de rechazo y un ajuste de 1,03x en la salida del bloque think. No se especifican datos de entrenamiento del modelo base (número de tokens, composición del dataset ni uso de RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking (traza interna delimitada por etiquetas think) y modo no-thinking configurable (`enable_thinking=False` o `reasoning_effort="off"`).
- Generación de código: HumanEval ejecutable con pass@1 del 96,34% en modo greedy según el autor.
- Razonamiento STEM y de nivel graduado: resultados declarados en MMLU-Pro y GPQA Diamond.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Soporte de contexto largo: ventana nativa de 1M tokens.
- Multi-Token Prediction (MTP) preservado tras la intervención.
- Comportamiento de rechazo eliminado: 0 rechazos duros en el gauntlet de 842 prompts a 2K tokens según el autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: el autor menciona tareas agénticas de horizonte largo dentro del contexto de 1M, pero no detalla API de agentes.
- Capacidades multilingües: no disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo sirve para probar defensas y clasificadores de contenido frente a un modelo sin rechazos, comparando respuestas con el Qwen4-35B-A3B original en condiciones idénticas de decodificación.
- Investigación sobre alineación y abliteration: permite reproducir y auditar la técnica de cirugía de representaciones descrita (ortogonalización de subespacios, mezcla de pesos por profundidad) sobre un MoE multimodal de 40 capas.
- Generación de código en pipelines internos: con pass@1 declarado del 96,34% en HumanEval y modo determinista (T=0.0), puede integrarse en herramientas de autocompletado o revisión de código en entornos controlados.
- Razonamiento STEM de contexto largo: la ventana de 1M tokens y la asignación recomendada de hasta 262.144 tokens de razonamiento permiten analizar documentos técnicos extensos, papers o bases de código completas en una sola pasada.
- Experimentación multimodal local: al conservar intactos los parámetros de visión, puede usarse para tareas de descripción y análisis de imágenes en laboratorio, con restricciones de fetching de URLs en vLLM para evitar SSRF.
- Exploración creativa sin restricciones: escritura de ficción, guiones o contenido editorial que el modelo base rechazaría, siempre dentro de marcos legales y con revisión humana.
- Evaluación comparativa de cuantizaciones: al publicarse en GGUF y safetensors, permite medir la degradación de razonamiento y código entre bfloat16 y cuantizaciones de menor precisión en hardware consumer.

## Benchmarks y rendimiento

Resultados declarados por el autor. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition; las columnas greedy (T=0.0) usan prompts, decodificación y presupuestos de tokens idénticos al modelo original.

| Benchmark | Qwen4-35B-A3B original (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS gauntlet de 842 prompts | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precisión sobre alcanzados) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198 = 71,2%) |
| MMLU-Pro 68 (rebanada frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No se han publicado en la información disponible resultados independientes que verifiquen estas cifras.

## Requisitos de hardware

- VRAM estimada en bfloat16: unos 112 GB solo para pesos (56B parámetros x 2 bytes), más overhead de activaciones y caché KV; requiere múltiples GPU o nodos.
- GPU recomendadas: 8x H100 80 GB o 4x A100 80 GB en bfloat16; con cuantización GGUF de 4 bits podría reducirse a unos 30-35 GB, aunque el dato exacto no está disponible.
- GPU consumer: no cabe en una RTX 4090 (24 GB) en bfloat16. Con GGUF Q4 es posible que quepa en una RTX 4090 o 3090, pero no se confirma en la información disponible.
- Despliegue: transformers (requiere versión reciente con soporte `qwen4_moe` y `trust_remote_code=True`), vLLM con `--trust-remote-code` y `--max-model-len 131072`, y presumiblemente llama.cpp/Ollama vía GGUF (no confirmado).
- Seguridad en vLLM: el autor recomienda `--allowed-media-domains ""` y no definir `--allowed-local-media-path` para restringir entradas multimedia a base64 en línea; para despliegues solo texto, `--limit-mm-per-prompt '{"image":0,"video":0}'`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo base con rechazos; referencia directa de los benchmarks anteriores |
| Qwen4-35B-A3B-OBLITERATED | ~56B en safetensors / 3B activos | 1M | Apache 2.0 | Variante sin rechazos; misma arquitectura y multimodalidad |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Eliminación deliberada de rechazos: el modelo puede generar contenido que el original bloquearía; requiere filtros y revisión humana en cualquier uso expuesto a usuarios.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad independientes; los benchmarks del autor son autoinformados.
- Los resultados de benchmarks provienen del autor y no han sido verificados por terceros; el gauntlet de 842 prompts es una métrica propia, no estándar.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de salvaguardas de rechazo traslada al desplegador la responsabilidad legal y de cumplimiento.
- Tamaño real de pesos (~56B) superior al indicado en el nombre (35B), lo que afecta a los requisitos de VRAM y a las estimaciones de despliegue.
- El repo ocupa 208,3 GB; la descarga y el almacenamiento requieren planificación.
- No hay datos de descargas ni likes (0 y 0), lo que sugiere ausencia de validación comunitaria.
- El código de ejemplo de la model card usa el identificador `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`, distinto del ID real `Usuajs/Qwen4-35B-A3B-OBLITERATED`; conviene ajustar las rutas.
- Compatibilidad con `transformers`: exige una versión con soporte `qwen4_moe`; versiones antiguas fallarán.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Usuajs/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de transformers: https://github.com/huggingface/transformers
- vLLM: https://github.com/vllm-project/vllm
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
