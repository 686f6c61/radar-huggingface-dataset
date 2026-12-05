# TencentARC/WorldCrafter-Fast

## Resumen

WorldCrafter-Fast es un modelo de generación de vídeo desarrollado por TencentARC (Tencent ARC Lab) que implementa una variante acelerada del modelo WorldCrafter, un modelo del mundo ("world model") de vídeo con memoria implícita 3D. El modelo resuelve el problema de generar secuencias de vídeo temporalmente coherentes y con control de cámara, partiendo tanto de una imagen como de una descripción textual, manteniendo consistencia entre fragmentos (chunks) sucesivos gracias a su mecanismo de memoria.

La relevancia de esta versión "Fast" radica en que es un paquete autocontenido: incluye los pesos de las dos ramas transformer con sus adaptadores LoRA DMD (destilación de un paso) y adaptadores de cámara independientes, además del RepEncoder, el codificador de texto, el tokenizador, el VAE y el scheduler. No requiere los ficheros de WorldCrafter-Base para inferencia. El repositorio ocupa 147,2 GB, lo que da una idea del tamaño del conjunto de pesos.

El modelo se distribuye con la librería diffusers como etiqueta, aunque la model card aclara explícitamente que no es un checkpoint autónomo de `diffusers.DiffusionPipeline.from_pretrained`, sino que debe cargarse mediante el código propio de WorldCrafter (`worldcrafter.WorldCrafter.from_pretrained(..., model_type="fast")`) y su entorno uv fijado. Está asociado al paper arXiv:2609.24984, "WorldCrafter: Consistent Video World Model with Implicit 3D-aware Memory".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video con dos ramas transformer (alta y baja relacion senal/ruido), adaptadores LoRA DMD y adaptadores de camara independientes; memoria implicita 3D |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generacion por chunks de video) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria diffusers) |
| Tamano del repositorio | 147,2 GB |
| Pipeline | image-to-video (tambien text-to-video) |
| Pasos de inferencia (I2V) | 5 pasos de alto ruido + 1 de bajo ruido por chunk |
| Pasos de inferencia (T2V) | 4 alto ruido + 8 bajo ruido en el primer chunk; 2 alto ruido + 4 bajo ruido en los siguientes |

## Arquitectura y entrenamiento

WorldCrafter es un modelo de difusion para video organizado en dos ramas transformer con niveles de ruido diferenciados (alta y baja relacion senal/ruido), cada una con su propio adaptador LoRA DMD y su adaptador de control de camara. La variante Fast emplea destilacion DMD (Distribution Matching Distillation) para reducir drásticamente el numero de pasos de muestreo: en image-to-video basta con cinco pasos de alto ruido y uno de bajo ruido por chunk, y en text-to-video cuatro y ocho pasos en el primer chunk y dos y cuatro en los posteriores.

El paquete incluye componentes compartidos entre ambas ramas: RepEncoder, codificador de texto, tokenizador, VAE y scheduler, ademas de un `model_index.json` que describe las dos ramas y sus adaptadores, un `inference_config.json` que resuelve los componentes compartidos desde el propio directorio (`shared_components: "."`) y un `manifest.json` con la procedencia del checkpoint y hashes de validacion, junto con `SHA256SUMS`. La innovacion central del paper es la memoria implicita 3D que aporta consistencia temporal y coherencia de escena entre chunks sucesivos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; estos datos no aparecen en la model card proporcionada.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) con control de camara.
- Generacion de video a partir de texto (text-to-video) con control de camara.
- Demo interactiva de image-to-video.
- Control explicito de movimiento de camara mediante adaptadores dedicados.
- Coherencia temporal y de escena entre chunks gracias a la memoria implicita 3D.
- Inferencia acelerada por destilacion DMD (pocos pasos por chunk).
- Compilacion opcional del grafo mediante `--enable-compile` para acelerar la ejecucion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el modelo genera video, no texto).

## Casos de uso

- Previsualizacion de escenas para cine y animacion: a partir de un fotograma o un prompt, el modelo genera clips de video coherentes con control de camara, utiles para storyboards animados antes del rodaje.
- Generacion de video para videojuegos y entornos simulados: la memoria implicita 3D y la coherencia entre chunks permiten producir secuencias de camara consistentes que sirven como material de referencia o texturas animadas.
- Creacion de contenido para redes sociales: text-to-video con pocos pasos de inferencia permite generar clips cortos a partir de descripciones textuales en pipelines automatizados.
- Prototipado de efectos visuales (VFX): el control de camara independiente por rama facilita generar movimientos de camara especificos (travelling, orbita) sobre una imagen base para integrarlos en composiciones.
- Investigacion en world models: el modelo sirve como banco de pruebas para estudiar memoria implicita 3D, destilacion DMD y coherencia temporal en modelos generativos de video.
- Demos interactivas y aplicaciones de edicion: la demo interactiva de image-to-video incluida permite explorar variaciones de camara y contenido en tiempo de ejecucion con latencia reducida gracias a la variante Fast.
- Generacion de datos sinteticos para entrenamiento: clips de video etiquetados con control de camara pueden emplearse para aumentar datasets de visión por computador (deteccion, seguimiento, estimacion de pose).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio de pesos ocupa 147,2 GB, por lo que la carga completa en precision original excede con holgura cualquier GPU de consumo y requiere multiples aceleradores o estrategias de offload.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del paquete se orienta a GPUs de centro de datos (A100, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible; el tamano del checkpoint hace poco probable su ejecucion completa en una sola GPU de consumo sin cuantizacion u offload, y no se documentan variantes cuantizadas.
- Opciones de despliegue: codigo propio de WorldCrafter con su entorno uv fijado (`inference.py --model-type fast`); no es compatible como checkpoint autonomo de `diffusers.DiffusionPipeline.from_pretrained`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM).
- Latencia y throughput estimados: no disponibles; la model card solo indica el numero de pasos por chunk y la opcion de compilacion (`--enable-compile`) para reducir tiempos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria (generacion de video con control de camara y memoria temporal).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia antes de cualquier despliegue en produccion.
- Idiomas soportados no disponibles: se desconoce el comportamiento del codificador de texto ante prompts en castellano u otras lenguas distintas del ingles.
- No es un checkpoint autonomo de diffusers: requiere el codigo de WorldCrafter y su entorno uv fijado; el intento de cargarlo con `diffusers.DiffusionPipeline.from_pretrained` fallara.
- Dependencia de la estructura del directorio: `inference_config.json` resuelve los componentes compartidos desde el propio directorio (`shared_components: "."`), por lo que hay que mantener todas las carpetas de componentes juntas.
- Tamano elevado: 147,2 GB de pesos implican requisitos de almacenamiento y memoria considerables y dificultan el despliegue en entornos modestos.
- Riesgo de artefactos y deriva temporal: como modelo generativo de video, puede producir inconsistencias visuales, flickering o perdida de coherencia en secuencias largas, especialmente fuera de la ventana de memoria del modelo.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al ser un modelo entrenado con datos no especificados, pueden heredarse sesgos de representacion visual.
- Alucinacion visual: el modelo puede generar contenido plausible pero no fiel a la imagen o prompt de entrada; no debe usarse como fuente de verdad en aplicaciones de verificacion.
- Verificacion de integridad: conviene validar los ficheros descargados con `SHA256SUMS` y revisar `manifest.json` para confirmar la procedencia del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TencentARC/WorldCrafter-Fast
- Paper (arXiv): https://arxiv.org/abs/2609.24984
- Pagina del proyecto: https://drexubery.github.io/WorldCrafter
- Codigo en GitHub: https://github.com/TencentARC/WorldCrafter
