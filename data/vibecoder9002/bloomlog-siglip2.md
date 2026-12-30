# vibecoder9002/bloomlog-siglip2

## Resumen

`vibecoder9002/bloomlog-siglip2` es una conversion a Core ML del modelo de vision-lenguaje `google/siglip2-base-patch16-256` de Google, empaquetada para busqueda de fotos en dispositivo dentro de la aplicacion iOS Bloomlog. No es un lanzamiento oficial de Google: el autor original del repositorio es `vibecoder9002`, que ha transformado los pesos PyTorch en dos modelos Core ML separados (codificador de imagen y codificador de texto) para ejecucion local en Apple Silicon.

El modelo resuelve tareas de recuperacion imagen-texto y clasificacion de imagenes zero-shot: genera embeddings de 768 dimensiones tanto para imagenes de 256x256 pixeles como para textos de hasta 64 tokens, de modo que la similitud coseno entre ambos permite buscar o etiquetar imagenes sin reentrenamiento. Su interes practico radica en que el repositorio ocupa 0.3 GB, usa pesos de 8 bits y un vocabulario reducido a 192.416 tokens centrado en coreano, latin, numeros y simbolos, lo que facilita el despliegue en movil.

La informacion disponible es escasa: el repositorio tiene 0 descargas y 0 likes, se creo el 30 de diciembre de 2026 y no publica benchmarks propios ni detalles de entrenamiento adicional. La ficha se completa, por tanto, con lo declarado en la model card y en los metadatos de Hugging Face, marcando como "no disponible" todo dato no documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision transformer + text encoder), convertida a Core ML y dividida en dos modelos |
| Parametros totales | No disponible (modelo base SigLIP 2 base patch16-256) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto |
| Tipos de cuantizacion | Pesos reducidos a 8 bits |
| Idiomas soportados | Coreano (ko) e ingles (en); otros alfabetos caen a tokens de byte |
| Licencia | Apache 2.0 |
| Formato de pesos | Apple Archives (`.aar`, compresion LZFSE) para Core ML |

## Arquitectura y entrenamiento

El modelo esta basado en `google/siglip2-base-patch16-256`, un clasificador y recuperador imagen-texto de tipo SigLIP 2 con patch de 16 pixeles y resolucion de entrada de 256x256. En esta version concreta se ha realizado una conversion de PyTorch a Core ML, separando la arquitectura en dos modelos independientes: `BloomlogSigLIPImage.aar`, que transforma una imagen RGB de 256x256 en un vector de 768 valores, y `BloomlogSigLIPText.aar`, que transforma hasta 64 tokens en otro vector de 768 valores e incluye vocabulario, merges y parametros del tokenizador.

El autor declara explicitamente que **no se realizo entrenamiento adicional**. Los cambios respecto al original son de empaquetado y reduccion de tamano: pesos cuantizados a 8 bits y vocabulario de texto recortado de aproximadamente 256.000 a 192.416 tokens (coreano, escritura latina, numeros, simbolos y tokens de byte), con renumeracion de tokens. No se documentan datos de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas propias mas alla de la conversion y el recorte lexico.

## Capacidades

- Generacion de embeddings de imagen: imagenes RGB de 256x256 a vectores de 768 dimensiones.
- Generacion de embeddings de texto: hasta 64 tokens a vectores de 768 dimensiones.
- Clasificacion de imagenes zero-shot mediante similitud coseno entre embeddings.
- Recuperacion imagen-texto (image-text retrieval) en dispositivo.
- Inferencia local en Apple Silicon via Core ML, sin conexion a red.
- Soporte limitado de idioma: coreano e ingles bien representados; japones, chino u otros alfabetos caen a tokens de byte y pierden precision.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision generativa ni audio.

## Casos de uso

- Busqueda de fotos en el dispositivo en la app Bloomlog: el codificador de texto convierte la consulta del usuario en un vector de 768 dimensiones que se compara con los embeddings ya precalculados de la biblioteca fotografica, sin salir del telefono ni enviar datos a la nube.
- Etiquetado automatico de imagenes: clasificacion zero-shot de fotos personales frente a una lista de etiquetas definida por el desarrollador, util para organizar albumes o colecciones sin reentrenar el modelo.
- Filtrado de contenido en el cliente: comparar la imagen contra descripciones textuales para descartar o marcar contenido no deseado antes de guardarlo o sincronizarlo.
- Organizacion de bibliotecas multimedia: indexar fotos por descripciones en coreano o ingles y ofrecer consultas en lenguaje natural sobre el archivo local, aprovechando la ventana de 64 tokens del codificador de texto.
- Recuperacion visual para accesibilidad: describir imagenes en pantalla mediante etiquetas predefinidas y busqueda por texto en aplicaciones de lectura asistida.
- Prototipado de modelos de recuperacion multimodal en iOS/macOS: sirve como referencia para integrar SigLIP 2 en apps nativas via Core ML, con pesos cuantizados a 8 bits y un repo de 0.3 GB apropiado para distribucion en bundle.
- Busqueda por similitud en catalogos pequenos: tiendas o galerias con pocas decenas de miles de imagenes donde el tamaño del repo y la ejecucion local prima sobre la maxima precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.3 GB con pesos de 8 bits, lo que sugiere un modelo base de aproximadamente 100-200 millones de parametros, pero el autor no publica cifras de memoria.
- GPU recomendadas: no aplicable como GPU dedicada; el formato Core ML esta orientado a ejecucion en Apple Silicon (ANE, GPU Metal o CPU) en iPhone, iPad y Mac.
- Compatibilidad con GPU de consumo: si, orientado a chips Apple M-series y SoC A-series; no se documenta soporte en GPU NVIDIA.
- Opciones de despliegue: Core ML nativo en iOS/macOS; los `.aar` se extraen con la herramienta `aa` de Apple (`aa extract -i BloomlogSigLIPImage.aar -d out`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vibecoder9002/bloomlog-siglip2 | No disponible (base SigLIP 2 base todo) | 64 tokens | ko, en | Apache 2.0 | Core ML (.aar, 8 bits) | 0 descargas, 0 likes |
| google/siglip2-base-patch16-256 | No disponible en la informacion | No disponible en la informacion | Multilingue (segun original) | Apache 2.0 | PyTorch / safetensors (no confirmado aqui) | Modelo base oficial de Google |
| Otros modelos SigLIP 2 | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo original declarado como `base_model`, del cual esta version deriva por conversion y recorte de vocabulario. No se dispone de datos de parametros ni de rendimiento para ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion no oficial de Google; el autor lo declara explicitamente y no cuenta con validacion de Google.
- No se realizo entrenamiento adicional: las capacidades son las del modelo base, minus las perdidas por cuantizacion a 8 bits y por el recorte de vocabulario.
- El recorte del vocabulario deja japones, chino y otros alfabetos degradados por el respaldo a tokens de byte.
- La longitud de contexto de texto es de solo 64 tokens, lo que limita consultas largas o descripciones detalladas.
- Los archivos `.aar` son Apple Archives (LZFSE), no librerias Android; el sufijo puede confundir en pipelines de distribucion.
- Riesgo de alucinacion y sesgos: no documentado en la model card; al derivar de un modelo de Google deben heredarse los sesgos del modelo base no evaluados aqui.
- Sin cifras de latencia, memoria ni benchmarks, no es recomendable su uso en produccion sin validacion propia en el dispositivo objetivo.
- Licencia Apache 2.0 permite uso comercial manteniendo avisos de licencia; cada archivo incluye `LICENSE` y la atribucion a Google.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vibecoder9002/bloomlog-siglip2
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-256
