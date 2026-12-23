# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix es una conversión cuantizada del modelo multimodal Qwen3.8-Flash-Next en formato NVFP4 de NVIDIA, empaquetada específicamente para el motor de inferencia Infernix (C++/CUDA). El modelo original es una arquitectura Mixture-of-Experts (MoE) con 48 capas, 512 expertos enrutados por capa (top-10), un drafter MTP integrado y torre de visión, orientada a tareas conversacionales image-text-to-text.

La conversión, realizada por el usuario wallawalla47, está diseñada para ejecutarse en una única GPU RTX 5090 (32 GB VRAM) mediante una estrategia de offloading agresiva: los 24.576 expertos enrutados (63 GiB) residen en RAM del host, una caché en VRAM mantiene los expertos calientes, la CPU calcula parte de los fallos de cada capa y la tabla PLE n-gram de 52 GB se lee desde un NVMe. La variante "Dense8" almacena las proyecciones densas BF16 y el `lm_head` en 8 bits, lo que reduce el ancho de banda de lectura por token de ~8,6 GB a ~5,1 GB y acelera la decodificación entre un 18 % y un 26 % respecto a la conversión bit-exact.

Es relevante porque demuestra una vía práctica para ejecutar modelos MoE de escala muy grande en hardware de consumo, combinando cuantización NVFP4, offloading selectivo a CPU/RAM y almacenamiento NVMe para tablas de n-gramas, con decodificación especulativa mediante DFlash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 512 expertos enrutados por capa, top-10) con MTP drafter y torre de visión |
| Parametros totales | No disponible (24.576 expertos enrutados, 63 GiB en RAM del host) |
| Parametros activos | Top-10 de 512 expertos por capa (no se indica el total de parámetros activos) |
| Longitud de contexto | No disponible (se mencionan pruebas hasta 250K tokens) |
| Tipos de cuantizacion | NVFP4 (expertos), FP8 (tabla n-gram), 8 bits (proyecciones densas y lm_head, variante Dense8) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (con Qwen Community License 1.0 en el repo) |
| Formato de pesos | `.infernix` (3 partes, 76,9 GB) + volumen `.ngram` (52,4 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, una arquitectura MoE con 48 capas y 512 expertos enrutados por capa con enrutamiento top-10, lo que da un total de 24.576 expertos. Incorpora un drafter MTP (Multi-Token Prediction) para decodificación especulativa y una torre de visión para entrada image-text-to-text. La tabla PLE (Positional Language Embedding) n-gram contiene 320.001.536 filas y se distribuye como volumen separado, leído en bloques aleatorios de 4 KiB desde NVMe.

La conversión de wallawalla47 mantiene los expertos NVFP4 y la tabla n-gram FP8 de NVIDIA bit-exactos, mientras que las proyecciones densas BF16 y el `lm_head` se almacenan en 8 bits ("Dense8"). No se proporcionan datos sobre el entrenamiento del modelo original (tokens, composición del dataset, RLHF/DPO) en la información disponible. La conversión incluye un adaptador de bucle ("Looped Qwen3.8-Flash-Next loop adapter", MIT, de Jason Titus tras alesha-pro) y un sidecar opcional de ablación de rechazos (`refusal-cut-v2-q38-flash-next-qad`) con gate para `--dynamic-ablation on`.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento multimodal image-text-to-text (torre de visión).
- Razonamiento y matemáticas (capacidad inferida de la familia Qwen; no se detalla en la información).
- Decodificación especulativa mediante MTP propio y mediante el drafter externo DFlash2 (Inco AI), con `--draft-tokens auto`.
- Soporte de contexto largo: se reportan pruebas de decodificación entre 8K y 250K tokens.
- Capacidades multilingües: no disponibles en la información.
- Tool calling / function calling: no disponible en la información.
- Soporte de agentes: no disponible en la información.
- Modo thinking: no disponible en la información.

## Casos de uso

- **Inferencia local de un MoE de gran escala en una RTX 5090**: el modelo está empaquetado para ejecutarse en 32 GB de VRAM con offloading a RAM del host y NVMe, lo que permite desplegar un modelo de 48 capas y 512 expertos por capa en hardware de consumo.
- **Aplicaciones multimodales de imagen y texto**: la torre de visión permite tareas de descripción de imágenes, VQA y conversación sobre imágenes en local, sin depender de APIs externas.
- **Generación de código con decodificación especulativa**: el drafter DFlash2 acelera la decodificación un 26 % en código muestreado, adecuado para asistentes de código locales con latencia reducida.
- **Procesamiento de documentos largos**: con contexto verificado hasta 250K tokens, el modelo puede resumir o analizar documentos extensos en una sola pasada.
- **Investigación en cuantización y offloading**: el repositorio incluye el informe de conversión (`conversion.json`) con fuentes, métodos y formatos por objeto, útil para estudiar técnicas de cuantización NVFP4 y gestión de expertos.
- **Ablación de rechazos en evaluación**: el sidecar opcional `refusal-cut-v2` permite activar `--dynamic-ablation on` para estudiar el comportamiento de rechazo del modelo en pipelines de evaluación.
- **Prototipado de agentes conversacionales**: la combinación de multimodalidad y contexto largo permite construir asistentes que mantienen estado a lo largo de conversaciones extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento reportados son de la conversión:

| Metrica | Dense8 (este artefacto) | Bit-exact (alternativa) |
|---|---|---|
| Tokens/s (8K a 250K contexto) | 136-160 | 108-131 |
| Perplejidad | 4,654 | 4,666 |
| Lectura de pesos densos por token | ~5,1 GB | ~8,6 GB |
| Tiempo hasta primer token (8K) | Base | 6-8 % más tarde |

Con el drafter DFlash2 y `--draft-tokens auto`, la decodificación es un 8-11 % más rápida que con el MTP propio (26 % en código muestreado).

## Requisitos de hardware

- **VRAM**: 32 GB (RTX 5090) para el modelo con caché de expertos calientes en VRAM; los 24.576 expertos (63 GiB) residen en RAM del host.
- **RAM del host**: no disponible (debe alojar los 63 GiB de expertos más la caché).
- **Almacenamiento**: NVMe para el volumen n-gram de 52,4 GB (lectura en bloques aleatorios de 4 KiB); los pesos del modelo ocupan 76,9 GB en 3 partes.
- **GPU recomendadas**: RTX 5090 (32 GB, arquitectura Blackwell, requisito para NVFP4). No se indica compatibilidad con A100, H100 u otras GPU.
- **Consumer GPU**: sí, específicamente RTX 5090.
- **Despliegue**: motor Infernix (`infernix-serve`), con opciones `--ngram-volume`, `--spec dflash2`, `--draft-model`, `--draft-tokens auto`, `--dynamic-ablation on`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 136-160 tok/s entre 8K y 250K tokens de contexto; primer token 6-8 % más tarde en la conversión bit-exact a 8K (nivelado a partir de 128K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix | MoE 48 capas, 512 expertos/capa (top-10) | No disponible (probado hasta 250K) | 136-160 tok/s, perplejidad 4,654 | NVIDIA Open Model License | Hugging Face (215 descargas) |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix (bit-exact) | Igual | Igual | 108-131 tok/s, perplejidad 4,666 | NVIDIA Open Model License | Hugging Face |
| nvidia/Qwen3.8-Flash-Next-NVFP4 (base) | Igual | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| Qwen3.8-Flash-Next-FP8-Infernix | Igual | Igual | No disponible | NVIDIA Open Model License | Hugging Face |

No se dispone de datos de modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias

- **Artefacto generado con IA**: el autor advierte explícitamente que el artefacto, la receta de conversión, el motor y la mayor parte de la model card se hicieron con IA (Claude Opus 5.5) y que es trabajo amateur, probablemente incompleto o inexacto.
- **Licencia**: NVIDIA Open Model License con Qwen Community License 1.0 en el repositorio; es necesario revisar las restricciones de uso comercial de ambas.
- **Hardware muy específico**: requiere RTX 5090 (Blackwell) para NVFP4, RAM del host suficiente para 63 GiB de expertos y un NVMe para la tabla n-gram; no es portable a otras configuraciones sin adaptación.
- **Dependencia de Infernix**: el formato `.infernix` solo lo ejecuta el motor Infernix; no hay soporte documentado para vLLM, llama.cpp u otros.
- **Riesgo de alucinación y sesgos**: no se documentan en la información disponible; deben evaluarse antes de uso en producción.
- **Idiomas**: no se especifican los idiomas soportados.
- **Precisión reducida**: las proyecciones densas y el `lm_head` están en 8 bits, con una diferencia de perplejidad de 4,654 frente a 4,666 de la versión bit-exact; para casos que exijan pesos exactos de NVIDIA debe usarse la alternativa bit-exact.
- **Tabla n-gram externa**: el modelo no funciona sin el volumen `.ngram` en NVMe; la versión FP8 es la recomendada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Alternativa bit-exact: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Drafter DFlash2 para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 original: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Volumen n-gram BF16: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix/blob/main/Qwen3.8-Flash-Next-BF16.ngram
- Volumen n-gram NVFP4: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
