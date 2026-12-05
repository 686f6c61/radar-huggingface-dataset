# netprojects/Cosmos3-Edge-mlx-8bit

## Resumen

Cosmos3-Edge es un modelo vision-language de NVIDIA disenado para razonamiento sobre texto, imagenes y video. La ficha que nos ocupa, `netprojects/Cosmos3-Edge-MLX-8bit`, es un port a MLX (Apple Silicon) del modulo *reasoner* del checkpoint original, cuantizado a 8 bits en su torre de lenguaje y mantenido en bf16 en el codificador visual SigLIP2. Lo publica NetProjects (Internet Projects Ltd), sin afiliacion con NVIDIA, y conserva la licencia OpenMDW-1.1 del modelo base.

El modelo resuelve tareas de comprension visual y temporal: descripcion de escenas, respuesta a preguntas sobre imagenes y analisis de video con marcas de tiempo. Su interes practico es que permite ejecutar un VLM de ~2.430 millones de parametros en un Mac con Apple Silicon mediante MLX, con un tamano de repo de 3,1 GB y un pico de memoria de 5,5 GB para prompts de 16K tokens segun el autor.

La arquitectura combina un decoder de 28 capas (hidden 2048, 16 cabezas de consulta y 8 de clave-valor, MLP ReLU², vocabulario de 131.072 tokens) con M-RoPE 3D intercalado y una torre SigLIP2 de 27 capas con patch de 16. El autor declara una paridad del 98,4% en el siguiente token frente a la implementacion de referencia de NVIDIA en transformers, y puntuaciones de 69,2 en RealWorldQA y 87,0 en una muestra del 25% de CV-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (28 capas, hidden 2048, 16 Q / 8 KV heads, MLP ReLU²) + vision tower SigLIP2 (27 capas, patch 16) con patch merger 2×2 |
| Parametros totales | 2.435.616.496 (~2,44 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el autor valida needle test hasta 8K tokens y menciona prompts de 16K y 32K |
| Tipos de cuantizacion | 8 bits affine con grupo 64 en el LM; SigLIP2 y proyector en bf16; existe tambien build de 6 bits |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 3,1 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | nvidia/Cosmos3-Edge (revision 344d602) |

## Arquitectura y entrenamiento

El modulo *reasoner* usa un decoder de 28 capas con hidden 2048, 16 cabezas de consulta y 8 de clave-valor, activacion MLP ReLU² y vocabulario de 131.072 tokens, con M-RoPE 3D intercalado (secciones 24/20/20, theta 1e8) tal como aparece en el codigo de NVIDIA. La parte visual es una torre SigLIP2 de 27 capas con patch de 16 a resolucion nativa: la rejilla de posiciones aprendida de 16×16 se redimensiona por imagen o fotograma con filtro bilineal antialias, la atencion queda confinada a cada imagen o frame y un merger de parches 2×2 proyecta hacia el modelo de lenguaje.

Para video, los fotogramas se codifican uno a uno con las marcas de tiempo de NVIDIA entre ellos y las posiciones siguen la funcion `get_rope_index` original. El checkpoint de NVIDIA incluye tambien un generador de video; este build solo contiene los tensores del reasoner. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion es affine de 8 bits con grupo 64 en el LM, manteniendo el codificador visual en bf16.

## Capacidades

- Generacion de texto a partir de entradas de texto, imagen unica, multiples imagenes y video.
- Razonamiento con modo thinking activado por defecto, desactivable con `--no-think` o `enable_thinking: false`; el servidor devuelve el razonamiento en `reasoning_content`.
- Comprension de video con muestreo de fotogramas configurable (`--fps`) y marcas de tiempo entre frames.
- Respuesta a preguntas visuales (VQA) y descripcion de escenas.
- Procesamiento de imagenes a resolucion nativa mediante el procesador oficial de NVIDIA en transformers 5.22.2 o superior.
- Servidor compatible con OpenAI (`/v1/chat/completions`) con partes `text`, `image_url` y `video_url`, y streaming.
- Contexto largo: needle test validado hasta 8K tokens con paridad frente al codigo de NVIDIA y comportamiento igual o mejor a 16K.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponibles en la informacion proporcionada.
- Idiomas: no disponibles en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en catalogos o archivos: el modelo acepta una imagen a resolucion nativa y devuelve una descripcion textual; util para etiquetado y busqueda semantica en Macs de desarrollo.
- Analisis de video para vigilancia o monitorizacion: con `--fps` ajustable y marcas de tiempo entre fotogramas, permite responder "que ocurre" en un clip sin infraestructura GPU dedicada.
- Asistencia en accesibilidad: generar descripciones de imagenes y resumenes de video para lectores de pantalla, ejecutandose localmente en Apple Silicon y sin enviar contenido a la nube.
- Prototipado de agentes visuales en local: el servidor compatible con OpenAI permite integrar el modelo en pipelines existentes que ya hablan el protocolo de chat completions, con streaming.
- Revision de documentacion tecnica con capturas: al admitir multiples imagenes en un mismo prompt, sirve para comparar diagramas o capturas y responder preguntas cruzadas.
- Analisis forense o de contenido multimedia en entornos con requisitos de privacidad: al correr en local con MLX, los datos no salen del equipo; el pico de memoria medido es de 5,5 GB con 16K tokens y 7,3 GB con 32K.
- Evaluacion de modelos VLM en investigacion: el repositorio incluye scripts de paridad (`parity.py`), tests y benchmark (`bench.py`), lo que facilita reproducir resultados y comparar builds de 6 y 8 bits.

## Benchmarks y rendimiento

Datos publicados por el autor del port (MacBook Pro M5 Max, 128 GB, 7 de noviembre de 2026; thinking off, decodificacion greedy, scoring de respuesta exacta):

| Build | Tamano | Mismo siguiente token que NVIDIA | RealWorldQA (765) | CV-Bench (muestra 25%) |
|---|---|---|---|---|
| Cosmos3-Edge-MLX-8bit | 3,1 GB | 98,4% | 69,2 | 87,0 |
| Cosmos3-Edge-MLX-6bit | 2,6 GB | 97,7% | 68,6 | 87,3 |
| bf16 (pesos originales) | 4,9 GB | 98,7% | 68,9 | 87,2 |
| Puntuaciones publicadas por NVIDIA | — | — | 70,5 | 85,3 (set completo) |

La metrica "mismo siguiente token" compara cada build con el modelo de NVIDIA en transformers 5.22.2 (bf16, CPU) sobre 19 prompts (texto, imagen unica, multiples imagenes y video), 48 tokens forzados por prompt; la KL media sobre el top 64 es 0,002 para 8 bits y 0,007 para 6 bits. CV-Bench usa cada cuarto elemento de cada fuente. El autor advierte que la configuracion de evaluacion de NVIDIA no esta publicada, por lo que las cifras muestran que el port se comporta como el modelo, no que reproduzcan el setup de NVIDIA.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de 5,5 GB con prompt de 16K tokens y 7,3 GB con 32K, segun el autor, para el build de 8 bits.
- Hardware objetivo: Apple Silicon con MLX; las mediciones se hicieron en un MacBook Pro M5 Max de 128 GB.
- GPU NVIDIA (A100, H100, RTX 4090): no aplica a este build, que es especifico de MLX; para CUDA habria que usar los pesos originales de NVIDIA.
- Cabe en consumer: si, en equipos Apple Silicon; el tamano del repo es de 3,1 GB y el autor limita la cache MLX con `COSMOS_CACHE_LIMIT_GB` (por defecto 2) y la memoria con `COSMOS_MEMORY_LIMIT_GB` (por defecto 24).
- Despliegue: libreria MLX con CLI (`cosmos3_edge_mlx.generate`) y servidor compatible con OpenAI (`cosmos3_edge_mlx.server`, puerto configurable). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RealWorldQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Edge-MLX-8bit (este) | ~2,44 B | No disponible (validado a 8K-16K) | 69,2 | OpenMDW-1.1 | MLX, Apple Silicon |
| Cosmos3-Edge-MLX-6bit | ~2,44 B | No disponible | 68,6 | OpenMDW-1.1 | MLX, Apple Silicon |
| nvidia/Cosmos3-Edge (bf16) | ~2,44 B (reasoner) | No disponible | 68,9 (port) / 70,5 (NVIDIA) | OpenMDW-1.1 | Pesos originales, transformers |
| Cosmos3-Edge-Omni-MLX-8bit | No disponible | No disponible | No disponible | OpenMDW-1.1 | MLX, incluye generador de video |

Las tres primeras variantes son el mismo modelo en distintos formatos y precisiones; la comparativa relevante es de fidelidad y tamano, no de capacidades. Para alternativas de otros fabricantes en la misma categoria (VLM de ~2-3 B) no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo contiene el *reasoner*: los tensores del generador de video del checkpoint original no estan incluidos; para generacion hay que usar Cosmos3-Edge-Omni-MLX.
- Build especifico de MLX para Apple Silicon; no es desplegable en CUDA ni en GPUs NVIDIA sin reconvertir los pesos originales.
- La cuantizacion a 8 bits introduce una divergencia del 1,6% en el siguiente token respecto a NVIDIA; el 6 bits eleva la divergencia al 2,3%.
- Las puntuaciones de benchmark no reproducen el setup de NVIDIA, que no esta publicado; deben interpretarse como indicador de fidelidad del port.
- El modo thinking esta activado por defecto, lo que incrementa tokens generados y latencia si no se desactiva.
- Riesgo de alucinacion y sesgos: la model card remite a los documentos `BIAS.md`, `SAFETY.md` y `EXPLAINABILITY.md` de NVIDIA, incluidos sin cambios; no se detallan en la informacion disponible.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles sin evaluacion propia.
- Licencia OpenMDW-1.1: conviene revisar sus terminos antes de uso comercial; el port conserva la licencia del modelo base y anade un `NOTICE` describiendo la conversion.
- El proyecto no esta afiliado a NVIDIA; el soporte y las garantias dependen de NetProjects.
- Requiere transformers 5.22.2 o superior para el preprocesado de entrada y PyAV para decodificar video.

## Enlaces

- Hugging Face (este build): https://huggingface.co/netprojects/Cosmos3-Edge-MLX-8bit
- Build de 6 bits: https://huggingface.co/netprojects/Cosmos3-Edge-MLX-6bit
- Build Omni (razonador + generador de video, 8 bits): https://huggingface.co/netprojects/Cosmos3-Edge-Omni-MLX-8bit
- Build Omni en bf16: https://huggingface.co/netprojects/Cosmos3-Edge-Omni-MLX-bf16
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Repositorio del port: https://github.com/internet-projects/cosmos3-edge-mlx
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
