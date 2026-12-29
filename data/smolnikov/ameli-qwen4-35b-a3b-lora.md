# smolnikov/Ameli-Qwen4-35B-A3B-LoRA

## Resumen

Ameli-Qwen4-35B-A3B-LoRA es un adaptador LoRA (variante rsLoRA) publicado por el usuario smolnikov que reproduce el ajuste fino Ameli-Qwen4-35B-A3B v1.1 sobre el modelo base Qwen/Qwen4-35B-A3B. Se distribuye como adaptador PEFT sin cuantizar en FP32 (3,77 GB de `adapter_model.safetensors`), pensado para reconstruir el checkpoint completo en BF16 o para generar cuantizaciones GGUF personalizadas.

El adaptador se orienta a casos de uso de agentes, tool use y razonamiento en ruso e inglés, con soporte multimodal (visión) heredado del modelo base. Aplica rank 16 con rsLoRA sobre 330 módulos, incluidos los 256 expertos MoE enrutados, lo que permite reproducir el checkpoint completo en un único paso sobre el modelo base sin modificar la tabla PLE de n-gramas, el proyector de visión ni los tensores MTP.

Es relevante porque separa el ajuste del checkpoint de 35B en un adaptador pequeño y trazable, facilita el merge en FP32 por shards (sin cargar el modelo completo en RAM) y va acompañado de una publicación GGUF cuantizada con resultados de benchmarks verificados en agentes, function calling, código y matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/rsLoRA sobre transformer MoE (Qwen4-35B-A3B) con PLE, proyector de vision y MTP |
| Parametros totales | Base de 35B (adaptador de 330 modulos, r=16, lora_alpha=16) |
| Parametros activos | A3B (aproximadamente 3B activos segun denominacion del modelo base; dato no detallado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en FP32; el GGUF asociado incluye Q4_K_M, Q5_K_M, Q6_K y cuantizaciones mixtas APEX |
| Idiomas soportados | ru, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT); GGUF en el repositorio cuantizado asociado |

## Arquitectura y entrenamiento

El adaptador emplea rsLoRA con `r=16`, `lora_alpha=16`, `use_rslora=True` y escala 4,0, aplicado sobre 330 módulos del modelo base Qwen/Qwen4-35B-A3B, incluidos los 256 expertos MoE enrutados. Utiliza el layout de LoRA con expertos fusionados de Unsloth (`lora_A_layout="grouped_by_expert"`, `lora_B_layout="rank_major"`, `num_experts=256`) para `mlp.experts.gate_up_proj` y `mlp.experts.down_proj`. La tabla PLE de n-gramas, el proyector de visión y los tensores MTP se conservan sin cambios respecto al modelo base.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El repositorio incluye un script `merge_to_bf16.py` que realiza el merge por shards en acumulación FP32, sin cargar el modelo de 35B completo en memoria, para obtener pesos BF16 listos para vLLM, SGLang, MLX, FP8 o NVFP4.

## Capacidades

- Generación de texto y razonamiento en ruso e inglés.
- Soporte de agentes y tool use / function calling, con evaluaciones específicas (BFCL v3 y Agent80).
- Capacidades de visión heredadas del modelo base (evaluación Vision 5/5 en el GGUF asociado).
- Generación de código y matemáticas (HumanEval, MATH-500, GSM8K, MGSM-ru).
- Compatibilidad con `DFlash2` según la model card del GGUF asociado.
- Identidad configurada en ruso, inglés y modo "bare" (Identity 20/20).

## Casos de uso

- Agentes con tool calling: el adaptador está ajustado para selección de herramientas, recuperación de errores y seguridad en entornos con y sin herramientas, como demuestra el benchmark Agent80 (79/80).
- Atención al cliente en ruso e inglés: conversaciones multi-turno con function calling para consultas a sistemas internos y gestión de tickets.
- Generación de código asistida: HumanEval 87,8% y HumanEval+ 84,8% lo hacen adecuado para autocompletado y generación de funciones en pipelines de desarrollo.
- Razonamiento matemático: MATH-500 95,80% y GSM8K 96,66% permiten usarlo en tutores o validadores de problemas matemáticos.
- Procesamiento de documentos con visión: el proyector de visión heredado permite extraer información de imágenes o capturas en flujos de trabajo documentales.
- Reconstrucción y cuantización personalizada: el adaptador sirve para generar GGUF con imatrix RU+EN o cuantizaciones mixtas APEX adaptadas a hardware concreto.
- Investigación y fine-tuning continuado: al ser un adaptador pequeño en FP32 permite iterar sobre el ajuste sin redistribuir el checkpoint completo.

## Benchmarks y rendimiento

Resultados publicados para el GGUF asociado `smolnikov/Ameli-Qwen4-35B-A3B-GGUF` (v1.1):

| Benchmark | Resultado v1.1 |
|---|---|
| Agent80 (Q4_K_M) | 79/80 (98,75%) — 24/25, 20/20, 15/15, 20/20 |
| BFCL v3 Non-Live (Macro / Micro AST) | 87,58% / 88,39% |
| HumanEval / HumanEval+ | 87,80% / 84,80% |
| MATH-500 | 95,80% |
| GSM8K | 96,66% |
| MGSM (ru) | 91,60% |
| Identity (RU/EN/bare) | 20/20 |
| Vision | 5/5 |

No se han publicado comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base es de 35B con aproximadamente 3B activos, por lo que la inferencia en BF16 requiere aproximadamente 70 GB y en Q4_K_M aproximadamente 18-20 GB.
- GPU recomendadas: para BF16, GPUs con 80 GB (A100/H100) o configuraciones multi-GPU; para cuantizaciones Q4/Q5, GPUs de 24 GB (RTX 4090, L40S) o 48 GB.
- Cabe en GPU de consumo en cuantización Q4_K_M o menores (depende de la ventana de contexto, no disponible).
- Opciones de despliegue: vLLM, SGLang, MLX, llama.cpp (GGUF), FP8 y NVFP4; el repositorio incluye `merge_to_bf16.py` para preparar pesos BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables con datos de rendimiento.

## Limitaciones y advertencias

- Solo se declaran idiomas ruso e inglés; el rendimiento en otros idiomas no está documentado.
- Es un adaptador LoRA, no un checkpoint autónomo: requiere el modelo base Qwen/Qwen4-35B-A3B y un paso de merge antes de usar en marcos que no cargan PEFT.
- El layout de LoRA con expertos fusionados (`grouped_by_expert`, `rank_major`) es específico de Unsloth; cargarlo con herramientas distintas puede requerir conversión.
- Riesgo de alucinación no cuantificado en la información disponible.
- El rendimiento reportado corresponde al GGUF cuantizado, no al adaptador en FP32 directamente.
- Las licencias del adaptador y del modelo base son Apache-2.0; conviene revisar el archivo `NOTICE` por obligaciones de atribución.
- La ventana de contexto no está documentada en la model card.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/smolnikov/Ameli-Qwen4-35B-A3B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GGUF asociado: https://huggingface.co/smolnikov/Ameli-Qwen4-35B-A3B-GGUF
