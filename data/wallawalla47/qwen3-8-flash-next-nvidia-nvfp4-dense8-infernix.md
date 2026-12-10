# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix es una conversión del modelo multimodal Qwen3.8-Flash-Next de NVIDIA, empaquetada por el desarrollador independiente wallawalla47 para el motor de inferencia Infernix, un runtime en C++/CUDA. El modelo original es un transformer disperso (MoE) de 48 capas con 512 expertos enrutados por capa (top-10), un drafter MTP integrado y una torre de visión, lo que lo convierte en un modelo de imagen-a-texto con capacidades conversacionales.

El empaquetado está diseñado para ejecutarse en una única GPU RTX 5090 de 32 GB. Para lograrlo, el autor mantiene los 24.576 expertos enrutados (63 GiB) en RAM del host fijada (pinned), mantiene una caché en VRAM con los expertos más calientes, calcula parte de los fallos de cada capa en CPU y lee la tabla n-gram PLE de 52 GB desde una unidad NVMe. Los expertos NVFP4 y la tabla n-gram FP8 se conservan bit-exactos respecto a NVIDIA, mientras que las proyecciones densas y el `lm_head` en BF16 se almacenan en 8 bits (de ahí el sufijo "Dense8").

La relevancia de esta ficha es doble: documenta una técnica de despliegue de modelos MoE masivos en hardware de consumo mediante offloading selectivo y caché de expertos, y sirve como ejemplo de cuantización agresiva (NVFP4) combinada con decodificación especulativa (DFlash2) para maximizar el throughput en contextos largos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 48 capas, 512 expertos enrutados por capa (top-10), drafter MTP y torre de visión |
| Parámetros totales | No disponible (24.576 expertos enrutados; 63 GiB de expertos) |
| Parámetros activos | Top-10 expertos por capa (no se especifica el número total de parámetros activos) |
| Longitud de contexto | Hasta 250K tokens (mencionado en la model card) |
| Tipos de cuantización | NVFP4 (expertos), FP8 (tabla n-gram PLE), Dense8 (proyecciones densas y `lm_head` en 8 bits), BF16 (alternativa bit-exacta) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (con aviso de atribución de Qwen Community License 1.0) |
| Formato de pesos | `.infernix` (3 partes), `.ngram` (volumen PLE), `.conversion.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 48 capas con 512 expertos enrutados por capa y enrutamiento top-10, lo que da un total de 24.576 expertos. Incorpora un drafter MTP (Multi-Token Prediction) para decodificación especulativa y una torre de visión que lo convierte en un modelo image-text-to-text. La conversión Dense8 mantiene los expertos NVFP4 y la tabla n-gram FP8 bit-exactos respecto a NVIDIA, mientras que las proyecciones densas y el `lm_head` en BF16 se cuantizan a 8 bits; esto reduce los pesos densos leídos por token de ~8,6 GB a ~5,1 GB, lo que explica la mejora de velocidad frente a la conversión bit-exacta.

La innovación técnica principal no está en el entrenamiento sino en el empaquetado para inferencia: los 24.576 expertos (63 GiB) residen en RAM del host fijada, una caché en VRAM retiene los expertos más calientes, la CPU calcula parte de los fallos de cada capa y la tabla n-gram PLE de 52 GB se lee desde NVMe en bloques aleatorios de 4 KiB. Además, el modelo puede usar el drafter DFlash2 de Inco AI (776 MB) para decodificación especulativa, que decodifica entre un 8 % y un 11 % más rápido que el drafter MTP propio, y hasta un 26 % en código muestreado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen a texto (pipeline image-text-to-text) gracias a la torre de visión.
- Decodificación especulativa mediante drafter MTP integrado o DFlash2 externo.
- Soporte de contextos largos de hasta 250K tokens.
- Capacidades multimodales (visión) integradas en el modelo base.
- No se especifica soporte de tool calling, function calling ni agentes multi-step en la información disponible.
- No se especifica soporte multilingüe explícito (idiomas no disponibles).
- No se menciona modo thinking ni capacidades de audio.

## Casos de uso

- Despliegue de un MoE masivo en una sola RTX 5090: el empaquetado permite ejecutar un modelo de 48 capas con 24.576 expertos en 32 GB de VRAM mediante offloading a RAM y NVMe, ideal para investigadores que quieren experimentar con modelos de gran escala sin clústeres multi-GPU.
- Análisis de documentos e imágenes en local: la torre de visión y el contexto de hasta 250K tokens permiten procesar capturas, diagramas o páginas escaneadas junto con texto largo en un único prompt.
- Asistentes conversacionales de contexto largo: la ventana de 250K tokens y la decodificación especulativa (136-160 tok/s) permiten mantener conversaciones multi-turno con historial extenso sin degradar la latencia.
- Generación de código asistida: el drafter DFlash2 mejora un 26 % la decodificación en código muestreado, lo que lo hace adecuado para autocompletado y generación de fragmentos en entornos de desarrollo locales.
- Investigación en cuantización e inferencia: el artefacto incluye un `conversion.json` con el informe de conversión (fuentes, métodos y formatos por objeto), útil para estudiar técnicas de cuantización NVFP4 y offloading de expertos.
- Prototipado de pipelines multimodales: al ser un modelo image-text-to-text con licencia NVIDIA Open Model License, se puede usar para validar flujos de visión-lenguaje antes de migrar a despliegues mayores.
- Benchmarking de motores de inferencia: las dos conversiones (Dense8 y bit-exacta) permiten comparar throughput y perplejidad (4,654 frente a 4,666) en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí proporciona métricas de rendimiento de inferencia comparando las dos conversiones:

| Métrica | Dense8 (esta conversión) | Bit-exacta |
|---|---|---|
| Throughput (8K-250K contexto) | 136-160 tok/s | 108-131 tok/s |
| Time-to-first-token a 8K | Base | 6-8 % más tarde |
| Perplejidad | 4,654 | 4,666 |
| Pesos densos leídos por token | ~5,1 GB | ~8,6 GB |

## Requisitos de hardware

- VRAM estimada: 32 GB (RTX 5090) para el modelo con caché de expertos en VRAM; los expertos enrutados (63 GiB) residen en RAM del host y la tabla n-gram PLE (52 GB) en NVMe.
- GPU recomendadas: RTX 5090 (32 GB) es el objetivo declarado; no se especifican otras GPU.
- Cabe en GPU de consumo: sí, en RTX 5090 según el autor.
- Almacenamiento: se requiere una unidad NVMe para el volumen `.ngram` (52,4 GB) y espacio para las tres partes del modelo (76,9 GB en total).
- Opciones de despliegue: motor Infernix (C++/CUDA) exclusivamente; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 136-160 tok/s de decodificación entre 8K y 250K tokens de contexto; el drafter DFlash2 mejora un 8-11 % (26 % en código muestreado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix | MoE 48 capas, 512 expertos/capa (top-10) | 250K | 136-160 tok/s (RTX 5090) | NVIDIA Open Model License | Hugging Face (206 descargas) |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix (bit-exacto) | Igual | 250K | 108-131 tok/s | NVIDIA Open Model License | Hugging Face |
| Qwen3.8-Flash-Next-FP8-Infernix | Igual | 250K | No disponible | NVIDIA Open Model License | Hugging Face |
| Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix | Igual | 250K | No disponible | NVIDIA Open Model License | Hugging Face |

## Limitaciones y advertencias

- El autor declara explícitamente que el artefacto, la receta de conversión, el motor y la mayor parte de la model card fueron creados con IA (principalmente Claude Opus 5.5) y que es trabajo de hobby, probablemente incompleto o no del todo preciso.
- La licencia NVIDIA Open Model License impone condiciones de uso comercial que deben revisarse; además se incluye el aviso de atribución de Qwen Community License 1.0.
- No se especifican los idiomas soportados, lo que limita la evaluación multilingüe.
- No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que el rendimiento en tareas de razonamiento, código o matemáticas no está cuantificado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de sesgo.
- El despliegue depende exclusivamente del motor Infernix, con requisitos específicos de NVMe para la tabla n-gram y de RAM del host para los expertos; no es portable a otros runtimes sin conversión adicional.
- El contexto máximo de 250K tokens se menciona en la model card, pero no se detalla el comportamiento de la calidad en ese límite.
- La conversión Dense8 modifica los pesos densos respecto a NVIDIA (8 bits en lugar de BF16), lo que puede afectar a la fidelidad en tareas sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Conversión bit-exacta: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Drafter DFlash2 para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 original: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Conversión FP8: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix
- Conversión FP4-Local: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
