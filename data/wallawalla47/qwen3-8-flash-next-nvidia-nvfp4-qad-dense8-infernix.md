# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix es un artefacto de cuantización publicado por el usuario wallawalla47 que empaqueta el checkpoint NVIDIA Qwen3.8-Flash-Next-NVFP4-QAD (revisión `a874339c`) para el motor de inferencia Infernix, un engine en C++/CUDA mantenido por el mismo autor. El modelo base es una destilación con conciencia de cuantización (QAD) de Qwen3.8-Flash-Next, el modelo multimodal MoE de Qwen, sobre el que NVIDIA aplica un recetario de cuantización más agresivo que en su release NVFP4 original.

La relevancia técnica del artefacto radica en que consigue ejecutar un modelo MoE de 48 capas con 512 expertos enrutados por capa (top 10) y 24.576 expertos enrutados en total (63,3 GiB) sobre una única RTX 5090 de 32 GB, combinando una caché en VRAM de los expertos calientes, RAM del host fijada para el resto, cómputo parcial en CPU de los fallos de caché y una tabla n-gram PLE de 52 GB leída desde NVMe. El repositorio ocupa 76,8 GB y el pipeline declarado es image-text-to-text, con soporte de visión y un drafter MTP.

Este repositorio no está marcado como la conversión recomendada por su propio autor desde el 28 de diciembre de 2026: la ficha indica que, aunque obtiene la perplejidad más baja (3,4385 frente a 3,4422 de la variante bit-exact), su checkpoint se aleja más del modelo de Qwen que el release NVFP4 de NVIDIA (divergencia KL media de 0,083 frente a 0,062 en las pruebas de Basalt). Los ficheros siguen siendo funcionales y no han cambiado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con GDN, capas de atención e indexer, expertos compartidos NVFP4, drafter MTP y torre de visión |
| Parametros totales | no disponible (pesos empaquetados: 76,8 GB; expertos enrutados 63,3 GiB) |
| Parametros activos | no disponible (512 expertos enrutados por capa, top 10) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y compartidos), MXFP8 (proyecciones GDN, atención e indexer), FP8 (tabla n-gram PLE), 8 bits para las clases en BF16 (mixers de hiperconexión, proyecciones PLE, mixer final y `lm_head`) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiquetada como `other`) |
| Formato de pesos | `infernix` (fragmentos `.infernix`, no safetensors ni GGUF); requiere tabla n-gram PLE aparte en `.ngram` |

## Arquitectura y entrenamiento

El modelo consta de 48 capas con 512 expertos enrutados por capa y top 10, más un experto compartido NVFP4 por capa, un drafter MTP y una torre de visión. Según la card de NVIDIA, el checkpoint proviene de 100 actualizaciones de optimizador de destilación con conciencia de cuantización a partir de un profesor BF16 congelado. Frente al release NVFP4 de NVIDIA, la variante QAD cuantiza también los expertos compartidos a NVFP4 (entrenados por QAD) y las proyecciones GDN, atención e indexer a MXFP8 (con el indexer congelado); la tabla n-gram PLE, el drafter MTP, la visión, los routers y `lm_head` se conservan del release NVFP4 congelados.

Esta conversión concreta de wallawalla47 mantiene bit-exactos los expertos NVFP4, las proyecciones MXFP8 y la tabla n-gram FP8 de NVIDIA, y almacena en 8 bits las clases que el checkpoint guarda en BF16 (mixers de hiperconexión, proyecciones PLE, mixer final y `lm_head`). El motor Infernix ejecuta el experto compartido NVFP4 como un registro de experto adicional por capa, mantenido en VRAM, al final de la llamada a los expertos enrutados, compartiendo la aritmética de 4 bits y las escalas de activación de estos. NVIDIA validó el checkpoint en GB300 con vLLM con MTP desactivado, sin ganancias estadísticamente establecidas de precisión frente a la misma receta sin QAD, y no evaluó MTP sobre estos pesos. En Infernix el drafting solo afecta a la velocidad: el modelo completo verifica cada borrador. No se dispone de datos sobre volumen de tokens de entrenamiento ni composición del dataset.

## Capacidades

- Generación de texto y conversación multiturno (pipeline `image-text-to-text`, tag `conversational`).
- Procesamiento de imagen y texto combinados mediante torre de visión.
- Razonamiento y generación de código heredados del modelo base Qwen3.8-Flash-Next (no se detallan métricas ni detalles en la información disponible).
- Decodificación con borrador MTP: el modelo incluye un drafter MTP, y en Infernix los borradores siempre se verifican contra el modelo completo.
- Cuantización agresiva orientada a hardware Blackwell: tags `nvfp4`, `mxfp8`, `blackwell` y objetivo declarado de ejecución en una RTX 5090.
- Soporte multilingüe: no disponible (el campo de idiomas del repo está vacío).
- Tool calling, function calling y uso como agente: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE multimodal en GPU de consumo: el artefacto está diseñado para ejecutar un modelo de 48 capas y 24.576 expertos enrutados sobre una sola RTX 5090 (32 GB), distribuyendo expertos entre caché VRAM y RAM del host fijada, para entornos de investigación con presupuesto de una GPU.
- Investigación en cuantización y destilación con conciencia de cuantización: permite comparar directamente el checkpoint QAD de NVIDIA con la variante bit-exact y con el release NVFP4, midiendo perplejidad y divergencia KL frente al modelo original de Qwen.
- Evaluación de motores de inferencia: sirve como banco de pruebas para medir el rendimiento de Infernix (decodificación a 254,0 y 269,4 tok/s en dos ejecuciones) frente a vLLM u otros engines sobre hardware Blackwell.
- Bancos de pruebas de memoria y almacenamiento jerárquico: obliga a configurar una tabla n-gram PLE de 52 GB en un NVMe y a gestionar RAM fijada del host, por lo que reproduce escenarios reales de offloading de expertos en investigación de sistemas.
- Prototipos de aplicaciones imagen-texto en local: el soporte de visión y el pipeline image-text-to-text permiten probar flujos multimodales sin servidores externos, siempre que el hardware cumpla los requisitos.
- Experimentos de decodificación especulativa: la inclusión de un drafter MTP permite estudiar el equilibrio entre velocidad y verificación completa de borradores en un MoE cuantizado.
- Docencia y divulgación técnica: como ejemplo documentado de cuantización NVFP4/MXFP8 con QAD y reparto de expertos entre VRAM, RAM y NVMe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos aportados son de calidad y velocidad de la conversión:

| Metrica | Valor | Contexto |
|---|---|---|
| Perplejidad | 3,4385 | Este artefacto (Dense8) |
| Perplejidad | 3,4422 | Variante bit-exact NVFP4-QAD-Infernix |
| Divergencia KL media | 0,083 | Este checkpoint frente al modelo de Qwen (prueba de Basalt) |
| Divergencia KL media | 0,062 | Release NVFP4 de NVIDIA frente al modelo de Qwen |
| Velocidad de decodificación | 254,0 y 269,4 tok/s | Dos ejecuciones de este artefacto en Infernix |
| Velocidad de decodificación | 249,4 y 250,8 tok/s | Dos ejecuciones de la variante bit-exact (1,8 % y 7,4 % más lenta) |

## Requisitos de hardware

- VRAM: objetivo declarado de 32 GB (una RTX 5090). Los 24.576 expertos enrutados (63,3 GiB) se reparten entre caché VRAM y RAM del host fijada; la CPU calcula parte de los fallos de caché de cada capa.
- GPU recomendadas: RTX 5090 (Blackwell) como objetivo explícito. No se proporcionan recomendaciones para A100, H100 u otras GPU; el formato NVFP4/MXFP8 está orientado a Blackwell.
- Almacenamiento: la tabla n-gram PLE requiere un volumen FP8 de 52 GB (`Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix.ngram`, no incluido en este repo) alojado en un NVMe y pasado con `--ngram-volume`.
- Motor de despliegue: exclusivamente Infernix (C++/CUDA), compilado desde GitHub `main` en el commit `eac2b3d8` o posterior, o una release de Windows posterior a `windows-2026.11.07`. Las builds anteriores fallan al cargar por el parámetro `text/layers/0/moe/shared/gate`. No hay soporte declarado para vLLM, llama.cpp, Ollama o TGI con este formato.
- Latencia y throughput: 254,0 y 269,4 tok/s en las dos ejecuciones citadas por el autor. La latencia no se reporta.

## Comparativa con modelos similares

| Modelo | Formato y cuantizacion | Estado | Calidad medida | Velocidad (tok/s) | Licencia |
|---|---|---|---|---|---|
| Este artefacto (Dense8) | Infernix; NVFP4 + MXFP8; clases BF16 en 8 bits | Funcional, pero no recomendado por el autor desde 28-12-2026 | Perplejidad 3,4385; KL 0,083 | 254,0 / 269,4 | nvidia-open-model-license |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix | Infernix bit-exact (pesos como los almacena NVIDIA) | Alternativa bit-exact | Perplejidad 3,4422; KL no disponible | 249,4 / 250,8 | nvidia-open-model-license |
| NVIDIA NVFP4 Dense8 (Infernix) | Infernix | Recomendado por el autor el 28-12-2026 | no disponible | no disponible | nvidia-open-model-license |
| NVIDIA FP4-Local (Infernix) | Infernix | Recomendado por el autor por calidad | no disponible | no disponible | nvidia-open-model-license |
| nvidia/Qwen3.8-Flash-Next-NVFP4-QAD | vLLM en GB300 (validación de NVIDIA), MTP desactivado | Modelo base | KL 0,062 | no disponible | nvidia-open-model-license |

No se dispone de datos de parámetros, longitud de contexto ni benchmarks de tareas para estos comparables, ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Estado deprecado: el propio autor indica que este artefacto ya no es la conversión recomendada de Flash-Next; sugiere las variantes NVIDIA NVFP4 Dense8 o NVIDIA FP4-Local para calidad, porque el checkpoint se aleja más del modelo de Qwen (KL 0,083 frente a 0,062).
- Naturaleza experimental: la card advierte de que el artefacto, la receta de conversión, el motor y buena parte de la documentación se hicieron con IA (principalmente Claude Opus 5.5) y de que es trabajo amateur, probablemente incompleto o no del todo exacto.
- Dependencia de un recurso externo: la tabla n-gram PLE de 52 GB no está en el repositorio; sin ella el modelo no se puede ejecutar. Su almacenamiento en NVMe condiciona la latencia.
- Dependencia de versión del motor: solo funciona con Infernix en el commit `eac2b3d8` o posterior; builds anteriores fallan al arrancar.
- Disponibilidad del código fuente: la card señala que el repositorio fuente de NVIDIA ya no era público el 28 de diciembre de 2026, sin que el autor encontrase reportes de fallo.
- Riesgo de alucinación y sesgos conocidos: no se documenta análisis específico; al tratarse de un modelo base de conversación, conviene asumir los riesgos habituales de alucinación.
- Idiomas: no consta la lista de idiomas soportados; no se debe asumir cobertura multilingüe sin verificación.
- Licencia: nvidia-open-model-license (etiquetada `other`); es necesario revisar sus términos para uso comercial. No se han detallado restricciones concretas en la información disponible.
- Rendimiento: los 254–269 tok/s corresponden a ejecuciones concretas del autor; pueden variar según CPU, cantidad de RAM fijada y unidad NVMe.
- MTP no validado por NVIDIA sobre estos pesos; en Infernix solo afecta a velocidad, no a calidad.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4-QAD
- Release NVFP4 de NVIDIA (referencia): https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Variante bit-exact: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix
- Conversión recomendada NVIDIA NVFP4 Dense8: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix
- Conversión recomendada NVIDIA FP4-Local: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix
- Repositorio de la tabla n-gram PLE: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix/blob/main/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix.ngram
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Prueba de Basalt (PR 406): https://github.com/jesdga95/basalt/pull/406
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
