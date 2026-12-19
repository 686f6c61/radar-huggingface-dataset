# saddam213/ACE-Step-1.5-XL-SFT-NPU2

## Resumen

ACE-Step 1.5 XL SFT NPU2 es una conversion del modelo de generacion de musica ACE-Step 1.5 XL SFT (de ACE-Music) para ejecutarse sobre las NPU AMD XDNA2 integradas en los procesadores Ryzen AI 300 y posteriores. Lo publica el usuario saddam213 y no es un modelo nuevo ni reentrenado: los pesos originales se han reempaquetado en los formatos de bloque que leen los kernels de la NPU, junto con los pesos del codificador de texto y del decodificador que operan a su lado.

El modelo resuelve la generacion de musica a partir de texto (text-to-music) en hardware de PC con aceleracion NPU, mediante el paquete .NET `TensorStack.FastFlowLM`. Su relevancia radica en que permite inferencia local de un modelo de audio generativo sin GPU dedicada, aprovechando la NPU de las APU Ryzen AI. El repositorio ocupa 8,5 GB y contiene 7 archivos (7,9 GB), con licencia MIT heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de musica basado en el original ACE-Step 1.5 XL SFT; pesos reempaquetados para kernels NPU) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (conversion a formatos de bloque para NPU XDNA2) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | formatos de bloque propietarios de TensorStack.FastFlowLM para NPU (no safetensors/GGUF estandar) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original ACE-Step 1.5 XL SFT (tipo de red, numero de parametros, datos de entrenamiento o tecnicas de ajuste como RLHF/DPO). Lo que si se indica es que esta publicacion es una conversion: los pesos del modelo base `ACE-Music/acestep-v15-xl-sft` se han reempaquetado en los formatos de bloque que consumen los kernels de la NPU AMD XDNA2, e incluye tambien los pesos del codificador de texto y del decodificador que se ejecutan junto al modelo principal.

No se trata de un modelo reentrenado ni ajustado, sino de una adaptacion de despliegue. El repositorio incluye `model.config` con los ajustes del modelo y tablas pequenas, los archivos de pesos y el tokenizer, y es autocontenido: se descarga en una carpeta y se configura como `FastFlowLMOptions.ModelPath` en el paquete .NET `TensorStack.FastFlowLM`.

## Capacidades

- Generacion de musica a partir de texto (text-to-music), heredada del modelo base ACE-Step 1.5 XL SFT.
- Ejecucion en NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) mediante el runtime `TensorStack.FastFlowLM` (.NET).
- Inferencia local en PC sin GPU dedicada.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio de entrada u otras funciones especiales.

## Casos de uso

- Generacion local de musica de fondo para proyectos personales: el modelo permite crear pistas a partir de descripciones de texto directamente en un PC con Ryzen AI, sin depender de servicios en la nube ni de GPU dedicada.
- Prototipado de bandas sonoras en desarrollo de videojuegos indie: un desarrollador puede generar variaciones musicales rapidas en su propia maquina aprovechando la NPU mientras itera sobre el diseno.
- Creacion de contenido para podcasts y videos: generacion de intros, cortinillas y musica de ambiente a partir de prompts de texto en un flujo local con el paquete .NET.
- Integracion en aplicaciones .NET de escritorio: al distribuirse como paquete `TensorStack.FastFlowLM`, puede incrustarse en herramientas Windows que ya usan el ecosistema .NET y quieran anadir generacion musical.
- Experimentacion academica con modelos generativos de audio: investigadores sin acceso a GPU pueden reproducir inferencias del modelo base en hardware de consumo con NPU.
- Pruebas de concepto de despliegue en NPU: el repositorio sirve como referencia para evaluar el rendimiento de modelos de audio en XDNA2 y comparar con ejecuciones en CPU o GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU AMD XDNA2 obligatoria: Ryzen AI 300 series y posteriores. El modelo no funciona en otros runtimes ni, segun la model card, en hardware sin esta NPU.
- VRAM: no aplica; el modelo se ejecuta en la NPU, no en GPU. El repositorio ocupa 8,5 GB en disco (7,9 GB de archivos), por lo que se necesita al menos ese espacio de almacenamiento.
- GPU recomendadas: no aplica (no es un modelo para GPU).
- Cabe en consumer hardware: si, en equipos con APU Ryzen AI 300 o posterior.
- Opciones de despliegue: exclusivamente el paquete .NET `TensorStack.FastFlowLM`, configurando la carpeta del repositorio como `FastFlowLMOptions.ModelPath`. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 XL SFT NPU2 (este) | no disponible | no disponible | NPU AMD XDNA2 (Ryzen AI 300+) | MIT | Hugging Face (saddam213) |
| ACE-Music/acestep-v15-xl-sft (original) | no disponible | no disponible | no disponible | MIT | Hugging Face (ACE-Music) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La unica alternativa documentada es el modelo base original, del que esta publicacion es una conversion cuantizada para NPU; no se conocen diferencias de rendimiento entre ambos con los datos disponibles.

## Limitaciones y advertencias

- Solo se ejecuta en NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) con el paquete .NET `TensorStack.FastFlowLM`; no es compatible con otros runtimes ni con GPU o CPU convencionales.
- Es una conversion de pesos, no un modelo nuevo: cualquier limitacion, sesgo o comportamiento del modelo original ACE-Step 1.5 XL SFT se hereda sin cambios.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo original.
- Licencia MIT: permite uso comercial, pero los derechos y la autoria permanecen en los autores originales; la licencia del modelo original se incluye en el repositorio y en `model.config`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion.
- El tamano de 8,5 GB en disco requiere espacio de almacenamiento considerable y un tiempo de carga inicial en la NPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saddam213/ACE-Step-1.5-XL-SFT-NPU2
- Modelo base original: https://huggingface.co/ACE-Music/acestep-v15-xl-sft
