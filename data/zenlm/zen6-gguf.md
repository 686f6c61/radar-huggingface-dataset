# zenlm/zen6-gguf

## Resumen

Zen 6 Mini 27B es una distribucion GGUF cuantizada en formato ternario (`PTQ1_0`, 1,75 bits por peso) del modelo Zen 6 27B, desarrollada por Zen LM y Hanzo AI. El objetivo es ejecutar un modelo de 27.000 millones de parametros en GPU de consumo con menos de 8 GB de VRAM mediante el motor `hanzo-engine`, algo inviable con cuantizaciones convencionales de 4 o 8 bits.

El paquete incluye cuatro ficheros GGUF: el modelo de lenguaje principal en `PTQ1_0` (5,95 GB), un drafter especulativo DFlash2 en `Q8_0` (2,06 GB) para decodificacion especulativa y dos proyectores de vision (uno en `BF16` y otro en `Q8_0`), lo que habilita la modalidad imagen-texto-a-texto. Esta construido a partir de `Qwen/Qwen3.8-27B` y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en la combinacion de tres elementos poco frecuentes en modelos de ese tamano: cuantizacion ternaria agresiva con soporte nativo en CUDA, ROCm, Metal y CPU SIMD; decodificacion especulativa integrada; y capacidades de vision y tool calling orientadas a flujos agenticos con MCP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de `Qwen/Qwen3.8-27B`; detalles de atencion no disponibles) |
| Parametros totales | 1.924.404.480 segun metadatos del Hub; la model card indica "27B" (discrepancia no resuelta en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `PTQ1_0` ternario (1,75 bpw) para el modelo principal; `Q8_0` para el drafter especulativo; `BF16` y `Q8_0` para los proyectores de vision; tensores residuales en `FP32` (353) y `BF16` (96) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`zen6-27b-PTQ1_0.gguf`, `zen6-27b-DFlash2-Q8_0.gguf`, `zen6-27b-mmproj-BF16.gguf`, `zen6-27b-mmproj-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La distribucion principal contiene 851 tensores, de los cuales 402 estan en formato ternario `PTQ1_0`, 353 en `FP32` y 96 en `BF16`. La cuantizacion ternaria se basa en el trabajo de Prism ML Bonsai, y el modelo se construye a partir de `Qwen/Qwen3.8-27B`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El paquete incorpora dos innovaciones tecnicas destacables: un drafter especulativo DFlash2 cuantizado en `Q8_0` que permite decodificacion especulativa, y proyectores multimodales separados (en `BF16` y `Q8_0`) que anaden capacidad de vision sin recargar el modelo de lenguaje. Los runtimes deben soportar `PTQ1_0` de forma nativa; segun la model card, `hanzo-engine` lo hace en CUDA, ROCm, Metal y CPU SIMD.

## Capacidades

- Generacion de texto conversacional y multimodal imagen-texto-a-texto.
- Soporte de tool calling y function calling, con etiquetado explicito en los tags del repositorio.
- Capacidades agenticas orientadas a flujos multi-paso, con integracion MCP (Model Context Protocol).
- Razonamiento y generacion de codigo: no se documentan resultados especificos en la informacion disponible.
- Decodificacion especulativa mediante el drafter DFlash2 incluido en el repositorio.
- Idiomas soportados: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes agenticos en local con MCP: el modelo puede actuar como cliente de herramientas MCP en un equipo de escritorio, conectando servidores de ficheros, bases de datos o APIs sin depender de la nube, gracias al soporte de tool calling y al bajo consumo de VRAM.
- Analisis de imagenes en portatil con GPU de consumo: los proyectores de vision incluidos permiten describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en equipos con menos de 8 GB de VRAM.
- Automatizacion de soporte tecnico con vision: un asistente que recibe capturas de pantalla de errores y responde con pasos de resolucion, combinando el pipeline imagen-texto-a-texto con generacion de texto multi-turno.
- Generacion de codigo asistida en IDE local: el modelo puede integrarse en extensiones de editor que invocan herramientas (lectura de ficheros, ejecucion de tests) mediante function calling, aprovechando la decodificacion especulativa para reducir latencia.
- Prototipado de agentes multi-paso en investigacion: util para experimentar con planificacion y uso de herramientas en entornos sin GPU de datacenter, donde el coste de un A100 o H100 no es asumible.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en local y bajo Apache 2.0, es adecuado para procesar documentos e imagenes sensibles sin salida de datos a terceros.
- Evaluacion de cuantizacion ternaria: como referencia practica para investigadores que quieran medir la degradacion de calidad de `PTQ1_0` frente a cuantizaciones de 4 u 8 bits en tareas de vision y agenticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 8 GB segun la model card, usando el modelo principal `PTQ1_0` (5,95 GB). El drafter DFlash2 anade 2,06 GB y cada proyector de vision entre 0,63 GB (`Q8_0`) y 0,93 GB (`BF16`); el total del paquete es de 9,56 GB en disco.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona soporte en CUDA, ROCm, Metal y CPU SIMD a traves de `hanzo-engine`.
- Cabe en GPU de consumo: si, con menos de 8 GB de VRAM para el modelo de lenguaje; con vision y drafter activos el requisito crece por encima de 8 GB.
- Opciones de despliegue: `hanzo-engine` (soporte nativo de `PTQ1_0`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, y la model card advierte de que los runtimes deben soportar `PTQ1_0`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 6 Mini 27B (esta ficha) | 27B segun model card (1,92B en metadatos del Hub) | no disponible | `PTQ1_0` ternario (1,75 bpw) | Apache 2.0 | GGUF en Hugging Face |
| `zenlm/zen6` | 27B | no disponible | NVFP4 / FP8 | Apache 2.0 | Edicion para NVIDIA en Hugging Face |
| `zenlm/zen6-mlx` | 27B | no disponible | MLX (Apple Silicon) | Apache 2.0 | Edicion MLX en Hugging Face |
| `Qwen/Qwen3.8-27B` (modelo base) | 27B | no disponible | pesos originales | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion ternaria a 1,75 bits por peso implica una perdida de precision considerable frente al modelo base; no hay benchmarks publicados que cuantifiquen esa degradacion.
- Existe una discrepancia entre el tamano declarado en la model card ("27B") y el recuento de parametros de los metadatos del Hub (1.924.404.480); conviene verificarlo antes de planificar recursos.
- Los runtimes genericos (llama.cpp, vLLM, Ollama) no estan confirmados como compatibles con `PTQ1_0`; el despliegue depende de `hanzo-engine`.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de `Qwen/Qwen3.8-27B` y de tecnicas de Prism ML Bonsai y DFlash2; deberian revisarse las condiciones de atribucion en el fichero NOTICE.
- El repositorio tiene solo 1 like y 2.493 descargas en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen6-gguf
- Edicion NVIDIA (NVFP4/FP8): https://huggingface.co/zenlm/zen6
- Edicion Apple Silicon (MLX): https://huggingface.co/zenlm/zen6-mlx
- Sumas de verificacion SHA256: https://huggingface.co/zenlm/zen6-gguf/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen6-gguf/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen6-gguf/raw/main/NOTICE
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zoo.network: https://zoo.network
- LinkedIn de Antje Worring (CEO): https://www.linkedin.com/in/antje-worring/
- LinkedIn de Zach Kelling (Founding CTO): https://www.linkedin.com/in/zeekay/
