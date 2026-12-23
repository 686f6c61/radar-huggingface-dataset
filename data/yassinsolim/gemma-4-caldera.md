# yassinsolim/Gemma-4-Caldera

## Resumen

Gemma-4-Caldera es un repositorio de packs de modelos cuantizados de la familia Gemma 4 de Google, empaquetados en el formato `.basalt` y adaptados para su ejecución en GPU AMD mediante Caldera, un port a ROCm/HIP del motor Basalt. El repositorio lo mantiene el usuario yassinsolim y agrupa tres variantes: un modelo denso de 12B en FP8, un MoE de 26B con 4B activos y 128 expertos (top 8) en NVFP4/FP8, y un denso de 31B en NVFP4/FP8.

La relevancia de este proyecto es de infraestructura más que de investigación: permite ejecutar modelos Gemma 4 de forma local en GPUs AMD RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 con ROCm 7.x o superior, algo históricamente limitado frente al ecosistema NVIDIA. Cada archivo `.basalt` es autocontenido e incluye pesos, tokenizador, plantilla de chat y, en los packs de 26B-A4B y 31B, la torre de visión, además de un servidor local con API compatible con OpenAI y Anthropic.

El tamaño total del repositorio es de 58,9 GB y la licencia declarada es Apache-2.0, heredada de los modelos base de Google. Los modelos base son `google/gemma-4-12B-it`, `google/gemma-4-26B-A4B-it` y `google/gemma-4-31B-it`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variantes densa y MoE, segun el pack) |
| Parametros totales | 12B (pack 12B), 26B (pack 26B-A4B MoE), 31B (pack 31B denso) |
| Parametros activos | 4B en el pack 26B-A4B (MoE con 128 expertos, top 8) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de configuracion usa `max-context: 8192`) |
| Tipos de cuantizacion | FP8 (pack 12B); NVFP4 en expertos/MLP + FP8 en atencion (packs 26B-A4B y 31B); KV cache en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (contenedor propio de Basalt/Caldera; no es safetensors ni GGUF) |

Detalle por archivo del repositorio:

| Archivo | Tamano | Formato | VRAM minima | GPUs soportadas |
|---|---:|---|---|---|
| `Gemma-4-12B-it-F8.basalt` | 14,4 GB | FP8 denso (12B) | 16 GB+ | RDNA 2 / 3 / 3.5 / 4 |
| `Gemma-4-26B-A4B-it-NVFP4-F8.basalt` | 18,4 GB | NVFP4 expertos, FP8 atencion/MLP (MoE 128 expertos, top 8) | 20-24 GB (16 GB con offload de expertos a RAM) | RDNA 2 / 3 / 3.5 / 4 |
| `Gemma-4-31B-it-NVFP4-F8.basalt` | 26,1 GB | NVFP4 MLP, FP8 atencion (31B denso) | 28-32 GB (24 GB con offload a RAM) | RDNA 2 / 3 / 3.5 / 4 |

## Arquitectura y entrenamiento

Los modelos subyacentes son los Gemma 4 de Google, en versiones instruction-tuned (`-it`). El repositorio no entrena modelos nuevos: cuantiza y reempaqueta los pesos originales. La variante 26B-A4B emplea una arquitectura de mezcla de expertos con 128 expertos y activación top-8, lo que reduce los parámetros activos a 4B por token; las variantes 12B y 31B son densas.

La innovación técnica del proyecto está en el formato y el runtime, no en el entrenamiento. El formato `.basalt` empaqueta pesos, tokenizador, plantilla de chat y torre de visión en un único archivo, y Caldera lo ejecuta sobre ROCm/HIP en GPUs AMD. La cuantización combina NVFP4 (formato de 4 bits de NVIDIA) en expertos o MLP con FP8 en las capas de atención, y soporta KV cache en FP8. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en los modelos base.

## Capacidades

- Generación de texto y razonamiento en las tres variantes (modelos instruction-tuned).
- Capacidad multimodal (visión) en los packs 26B-A4B y 31B, que incluyen la torre de visión en el archivo `.basalt`.
- Servidor local con API compatible con OpenAI (`/v1/chat/completions`) y con Anthropic.
- Soporte de plantilla de chat integrada en el pack.
- Ejecución en GPUs AMD RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 con ROCm 7.x+.
- Offload de expertos o de capas a RAM para reducir el requisito de VRAM en los packs 26B-A4B y 31B.
- No se documenta en la información disponible soporte de tool calling, function calling, modo thinking, audio ni agentes multi-paso.

## Casos de uso

- Inferencia local en estaciones de trabajo AMD: el pack 12B en FP8 (14,4 GB) cabe en GPUs RDNA con 16 GB o más y permite desplegar un asistente conversacional sin depender de CUDA ni de servicios en la nube.
- Servidor compatible con OpenAI en red interna: Caldera expone `/v1/chat/completions` en el puerto configurado (8080 en el ejemplo), de modo que aplicaciones existentes que hablan con la API de OpenAI pueden apuntar al endpoint local cambiando la URL base.
- Despliegue del MoE 26B-A4B en GPUs de 20-24 GB: al activar solo 4B parámetros por token, ofrece mayor capacidad que el 12B con un coste de cómputo por token menor que un denso equivalente, adecuado para cargas de razonamiento y generación de texto en una sola GPU AMD.
- Procesamiento de documentos con visión: los packs 26B-A4B y 31B incluyen la torre de visión, lo que permite tareas de descripción de imágenes o extracción de información de capturas y documentos escaneados en local.
- Evaluación y benchmarking de hardware AMD: el binario `basalt-bench` permite medir rendimiento del modelo sobre una GPU RDNA concreta antes de decidir el despliegue en producción.
- Reducción de VRAM mediante offload: en GPUs de 16 GB el pack 26B-A4B y en GPUs de 24 GB el pack 31B pueden ejecutarse descargando expertos o capas a RAM, útil para prototipado en equipos con VRAM limitada.
- Integración en pipelines de desarrollo con API Anthropic: el servidor es compatible también con el formato de Anthropic, lo que facilita conectar herramientas que ya usan esa interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM mínima: 16 GB para el pack 12B FP8; 20-24 GB para el 26B-A4B (16 GB con offload de expertos a RAM); 28-32 GB para el 31B (24 GB con offload a RAM).
- GPUs objetivo: AMD RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 con ROCm 7.x o superior. No se mencionan GPUs NVIDIA (A100, H100, RTX 4090) porque el runtime Caldera es exclusivo de ROCm/HIP.
- Caben en GPU de consumo AMD de gama alta con 16 GB o más para el pack 12B; los packs mayores requieren 20 GB o más o bien offload a RAM.
- Despliegue: compilación de Caldera con CMake y Ninja (`-DBASALT_MODELS=all`), descarga con `hf download` y arranque con `./build/bin/basalt serve --config basalt_config.json`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el repositorio incluye `basalt-bench` para medirlos, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-Caldera (12B) | 12B denso | No disponible | `.basalt` / Caldera (ROCm) | Apache-2.0 | Hugging Face, 99 descargas |
| Gemma-4-Caldera (26B-A4B) | 26B totales, 4B activos (MoE) | No disponible | `.basalt` / Caldera (ROCm) | Apache-2.0 | Hugging Face, 99 descargas |
| Gemma-4-Caldera (31B) | 31B denso | No disponible | `.basalt` / Caldera (ROCm) | Apache-2.0 | Hugging Face, 99 descargas |
| `google/gemma-4-12B-it` (base) | 12B denso | No disponible | Pesos originales de Google | Apache-2.0 | Hugging Face |
| `jesdga/Gemma-4-Basalt` | No disponible | No disponible | `.basalt` / Basalt | No disponible | Hugging Face |

La diferencia principal frente a los modelos base de Google es el formato y el runtime: Caldera y Basalt empaquetan y cuantizan para GPUs AMD, mientras que los pesos originales no están adaptados a ROCm. Frente a `jesdga/Gemma-4-Basalt`, la aportación de este repositorio es el port a ROCm/HIP y el soporte de RDNA 2 a RDNA 4.

## Limitaciones y advertencias

- El formato `.basalt` no es estándar: no se puede cargar con transformers, vLLM, llama.cpp ni Ollama; requiere compilar Caldera.
- El runtime está restringido a GPUs AMD con ROCm 7.x o superior; no hay soporte documentado para CUDA.
- No se dispone de información sobre idiomas soportados, benchmarks ni datos de entrenamiento de los modelos base.
- La cuantización NVFP4/FP8 puede degradar la calidad respecto a los pesos originales en precisión completa; no se publican evaluaciones de la pérdida de calidad.
- El offload a RAM reduce el requisito de VRAM pero aumenta la latencia; no se documentan cifras de rendimiento.
- El repositorio tiene 99 descargas y 0 likes, por lo que la validación comunitaria es escasa.
- Aunque la licencia declarada es Apache-2.0, conviene verificar las condiciones de uso de los modelos base Gemma 4 de Google antes de un despliegue comercial.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos para estas variantes cuantizadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yassinsolim/Gemma-4-Caldera
- Caldera (port ROCm/HIP): https://github.com/yassinsolim/caldera
- Basalt (formato y cuantizaciones): https://github.com/jesdga95/basalt
- Gemma-4-Basalt en Hugging Face: https://huggingface.co/jesdga/Gemma-4-Basalt
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
