# netprojects/Cosmos3-Edge-MLX-6bit

## Resumen

Cosmos3-Edge-MLX-6bit es una conversion a formato MLX del razonador del modelo Cosmos3-Edge de NVIDIA, publicada por NetProjects (Internet Projects Ltd). El modelo original es un sistema vision-language de tipo image-text-to-text que procesa texto, imagenes y video, y devuelve respuestas en texto con modo de razonamiento (thinking) opcional. Esta build concreta cuantiza el modelo de lenguaje a 6 bits (afin, grupo 64) y mantiene el torre de vision SigLIP2 y el proyector en bf16, dando un peso total de 2,6 GB.

El objetivo de la publicacion es hacer accesible el razonador de Cosmos3-Edge en Apple Silicon mediante MLX, sin depender de CUDA ni de GPUs dedicadas. Con 2.435.616.496 parametros totales, el modelo cabe en memoria unificada de equipos Mac modernos y permite inferencia local de tareas de vision y video con una fidelidad respecto al original muy alta: el 97,7% de los siguientes tokens coinciden con la implementacion de referencia de NVIDIA en transformers, y la divergencia media (KL sobre el top 64) es de 0,007.

La relevancia actual radica en que ofrece una alternativa practica para desarrolladores que trabajan en portatiles Mac y necesitan un modelo multimodal con capacidad de razonamiento y contexto largo (hasta 32K tokens en las pruebas), con un servidor compatible con la API de OpenAI incluido en el repositorio de codigo. No esta afiliado a NVIDIA y conserva la licencia OpenMDW-1.1 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (28 capas, hidden 2048, 16 query / 8 key-value heads, MLP ReLU²) + vision tower SigLIP2 (27 capas, patch 16) + proyector 2x2 |
| Parametros totales | 2.435.616.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K tokens en pruebas de contexto largo (needle test); contexto maximo oficial no disponible |
| Tipos de cuantizacion | 6 bits afin, grupo 64 en el modelo de lenguaje; vision tower y proyector en bf16. Existe tambien build de 8 bits y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 28 capas con dimension oculta 2048, 16 cabezas de consulta y 8 de clave-valor, activacion MLP ReLU² y vocabulario de 131.072 tokens. Usa RoPE 3D intercalado (M-RoPE) con secciones 24/20/20 y theta 1e8, siguiendo la implementacion de NVIDIA. La parte de vision es una torre SigLIP2 de 27 capas con patch de 16 pixeles a resolucion nativa; la rejilla de posiciones aprendida de 16x16 se redimensiona por imagen o fotograma con el mismo filtro bilineal antialias del original, y la atencion se mantiene dentro de cada imagen o fotograma. Un merger de parches 2x2 proyecta las caracteristicas visuales al espacio del modelo de lenguaje.

Para video, los fotogramas se codifican uno a uno con las marcas de tiempo de NVIDIA entre ellos y las posiciones siguen la funcion `get_rope_index` del original. Esta build contiene unicamente el razonador: los tensores del generador de video que tambien incluye el checkpoint original no forman parte de esta conversion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable es la fidelidad de la cuantizacion: la build de 6 bits mantiene el 97,7% de coincidencia de siguiente token con la referencia en bf16 sobre 19 prompts de texto, imagen unica, multiples imagenes y video.

## Capacidades

- Generacion de texto a partir de entradas multimodales: texto, imagen y video.
- Razonamiento con modo thinking opcional, activado por defecto como en la plantilla de chat de NVIDIA; se desactiva con `--no-think` o `chat_template_kwargs.enable_thinking=false`.
- Comprension de imagenes a resolucion nativa, incluyendo multiples imagenes en un mismo prompt.
- Comprension de video con muestreo de fotogramas configurable (por ejemplo `--fps 4`) y marcas de tiempo entre fotogramas.
- Respuesta a preguntas visuales (VQA) y tareas de sentido comun visual.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) con partes `text`, `image_url` y `video_url`, y streaming.
- Separacion del texto de razonamiento en el campo `reasoning_content` de la respuesta del servidor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo thinking sugiere capacidad de razonamiento interno, pero no se documenta orquestacion de agentes.

## Casos de uso

- Descripcion y analisis de imagenes en local: un desarrollador puede pasar una fotografia con `--image photo.jpg` y obtener una descripcion detallada o responder preguntas sobre ella, sin enviar datos a la nube, gracias a que el modelo corre en memoria unificada de un Mac.
- Analisis de video para resumen de contenido: con `--video clip.mp4 --fps 4` el modelo procesa fotogramas con marcas de tiempo y responde que ocurre en la secuencia; util para revision de material audiovisual o moderacion de contenido.
- Asistente visual integrado en aplicaciones Mac: el servidor compatible con OpenAI permite conectar clientes existentes que ya hablan el formato `chat/completions`, sustituyendo el endpoint remoto por uno local en el puerto 8796.
- Procesamiento por lotes de documentacion grafica: al soportar multiples imagenes en un mismo prompt y contexto de hasta 32K tokens, se pueden analizar paginas escaneadas o capturas en una sola llamada.
- Evaluacion e investigacion de modelos multimodales: el repositorio incluye scripts de paridad (`parity.py`) y benchmarks (`bench.py`) que permiten reproducir la comparacion con la implementacion de referencia de NVIDIA en transformers.
- Prototipado de pipelines de vision-lenguaje sin GPU: equipos con Apple Silicon pueden desarrollar y probar flujos image-text-to-text antes de desplegarlos en infraestructura con CUDA, manteniendo coherencia con el modelo original.
- Extraccion de informacion de video con contexto largo: en pruebas de needle hasta 8K tokens la respuesta coincide con la implementacion de NVIDIA, y a 16K encuentra la aguja en los mismos prompts o mas, lo que habilita busquedas sobre transcripciones o descripciones extensas.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en un MacBook Pro M5 Max (128 GB) el 7 de noviembre de 2026, con thinking desactivado, decodificacion greedy y puntuacion de respuesta exacta. CV-Bench usa cada cuarto item de cada fuente.

| Build | Tamano | Mismo siguiente token que la referencia de NVIDIA | RealWorldQA (765) | CV-Bench (muestra 25%) |
|---|---|---|---|---|
| Cosmos3-Edge-MLX-8bit (recomendado) | 3,1 GB | 98,4% | 69,2 | 87,0 |
| Cosmos3-Edge-MLX-6bit | 2,6 GB | 97,7% | 68,6 | 87,3 |
| bf16 (pesos originales, mismo codigo) | 4,9 GB | 98,7% | 68,9 | 87,2 |
| Puntuaciones publicadas por NVIDIA | — | — | 70,5 | 85,3 (conjunto completo) |

La metrica de "mismo siguiente token" compara cada build con el modelo de NVIDIA tal como se implementa en transformers 5.22.2 (bf16, CPU) sobre 19 prompts (texto, imagen unica y multiple, video) con 48 tokens forzados por profesor; la KL media sobre el top 64 es 0,002 para 8 bits y 0,007 para 6 bits. El autor advierte que los ajustes de evaluacion de NVIDIA no estan publicados, por lo que las puntuaciones muestran que el port se comporta como el modelo, no que reproduzca la configuracion de NVIDIA.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el peso del modelo es de 2,6 GB; con la build de 8 bits un prompt de 16K tokens alcanzo un pico de 5,5 GB y uno de 32K tokens, 7,3 GB. Para la build de 6 bits se espera un consumo igual o ligeramente inferior.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el autor midio en un MacBook Pro M5 Max de 128 GB. No se documenta soporte para GPU NVIDIA, AMD u otras, ya que la libreria es MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada; no aplica a GPUs discretas convencionales por el backend MLX.
- Opciones de despliegue: MLX mediante el repositorio `internet-projects/cosmos3-edge-mlx`, con CLI (`cosmos3_edge_mlx.generate`) y servidor compatible con OpenAI (`cosmos3_edge_mlx.server`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica que la cache de buffers MLX esta limitada por `COSMOS_CACHE_LIMIT_GB` (por defecto 2) y se limpia tras cada peticion, y que `COSMOS_MEMORY_LIMIT_GB` (por defecto 24) fija un limite de memoria.
- Requisitos de software: Python 3.12, transformers 5.22.2 o superior para el procesador de NVIDIA, PyAV para decodificacion de video.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Edge-MLX-6bit (este) | 2,44 mil millones | hasta 32K en pruebas | RealWorldQA 68,6; CV-Bench 87,3 | OpenMDW-1.1 | Hugging Face, MLX |
| Cosmos3-Edge-MLX-8bit (mismo autor) | 2,44 mil millones | hasta 32K en pruebas | RealWorldQA 69,2; CV-Bench 87,0 | OpenMDW-1.1 | Hugging Face, MLX |
| Cosmos3-Edge bf16 (original, mismo codigo) | 2,44 mil millones | hasta 32K en pruebas | RealWorldQA 68,9; CV-Bench 87,2 | OpenMDW-1.1 | Hugging Face, transformers |
| nvidia/Cosmos3-Edge (referencia) | no disponible | no disponible | RealWorldQA 70,5; CV-Bench 85,3 (conjunto completo) | OpenMDW-1.1 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo incluye el razonador: el generador de video del checkpoint original no forma parte de esta build; para generacion de video existen las builds Omni del mismo autor.
- Backend exclusivo MLX: no es desplegable en CUDA, ROCm ni CPU convencional sin reimplementacion.
- Idiomas soportados no documentados; el rendimiento fuera del ingles es incierto.
- Riesgo de alucinacion inherente a los modelos de lenguaje y vision-lenguaje; no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Los sesgos conocidos no se detallan en la informacion proporcionada, aunque el autor incluye los documentos `BIAS.md`, `EXPLAINABILITY.md`, `PRIVACY.md` y `SAFETY.md` de NVIDIA sin modificar.
- La licencia OpenMDW-1.1 impone condiciones para uso comercial; es necesario revisar el texto completo en openmdw.ai antes de un despliegue en produccion.
- El modo thinking esta activado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva explicitamente.
- Los benchmarks del autor no reproducen la configuracion de evaluacion de NVIDIA, por lo que las comparaciones directas con las cifras oficiales deben tomarse con cautela.
- El modelo no esta afiliado a NVIDIA; la calidad del port depende del trabajo de NetProjects y de la revision `344d602` del checkpoint original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Cosmos3-Edge-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Build de 8 bits: https://huggingface.co/netprojects/Cosmos3-Edge-MLX-8bit
- Build Omni 8 bits (generador de video): https://huggingface.co/netprojects/Cosmos3-Edge-Omni-MLX-8bit
- Build Omni bf16 (generador de video): https://huggingface.co/netprojects/Cosmos3-Edge-Omni-MLX-bf16
- Repositorio de codigo: https://github.com/internet-projects/cosmos3-edge-mlx
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
