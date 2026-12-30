# VixoStudio/WinVLM-Motion-1.0-GGUF

## Resumen

WinVLM Motion 1.0 es una distribucion en formato GGUF del modelo multimodal SmolVLM2-2.2B-Instruct de Hugging Face, publicada por VixoStudio bajo la marca WinVLM. El modelo es un VLM (vision-language model) de 2.200 millones de parametros que acepta imagenes, secuencias de varios fotogramas y video, y los combina con texto para generar descripciones, respuestas o transcripciones de escena. Su funcion declarada dentro de la linea WinVLM es servir como capa de vision para video y multietapa, alimentando la descripcion resultante a un modelo de texto principal denominado WinLLM.

No se han realizado reentrenamientos ni ajustes: los archivos publicados son los GGUF originales de `ggml-org/SmolVLM2-2.2B-Instruct-GGUF`, renombrados y verificados por VixoStudio. La cuantizacion principal es Q4_K_M (1,04 GiB) acompanada de un proyector de vision mmproj en Q8_0 (565 MiB), con un contexto configurado de 4096 tokens (maximo 8192) y un formato de prompt `smolvlm` interpretado por `llama-mtmd-cli` o `llama-server` con el flag `--mmproj`.

Lanzado el 30 de diciembre de 2026, el repositorio no registra descargas ni interacciones en el momento de redactar esta ficha. Es relevante ahora porque permite desplegar vision por video en hardware consumer (4-5 GB de RAM) mediante llama.cpp/libmtmd sin depender de APIs externas ni de GPUs dedicadas de gran formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en Idefics3 (familia SmolVLM2), transformer con proyector de vision tipo Idefics3 |
| Parametros totales | 1.812.563.968 (2,2 mil millones), segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens por defecto, maximo 8192 |
| Tipos de cuantizacion | Q4_K_M (modelo principal), Q8_0 (proyector de vision mmproj) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / libmtmd) |
| Tamano del repo | 1,7 GB (1.705.125.856 bytes en total) |
| Formato de prompt | `smolvlm` |
| Base model | `HuggingFaceTB/SmolVLM2-2.2B-Instruct` |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia SmolVLM2 (arquitectura Idefics3), un VLM de 2,2 mil millones de parametros que acopla un codificador de vision con un modelo de lenguaje pequeno mediante un proyector de tokens visuales. El proyector de vision publicado es de tipo `PROJECTOR_TYPE_IDEFICS3` y se integra en `libmtmd` (llama.cpp v1.2.0). El formato de prompt esperado es `smolvlm`.

No se ha realizado ningun entrenamiento adicional por parte de VixoStudio. La model card indica explicitamente el estado "base": las partes codificador, proyector y lenguaje corresponden a `HuggingFaceTB/SmolVLM2-2.2B-Instruct`, una version instructiva de la base de 2,2B. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni procesos de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Acepta texto e imagenes en la misma conversacion, procesando secuencias de varios fotogramas pasados como unicos con `--image` o mediante un archivo de video con `--video` y control de FPS/intervalos.
- Descripcion de escenas y de cambios entre fotogramas consecutivos (razonamiento temporal basico).
- Lectura de texto visible en los fotogramas, con calidad limitada por el tamano de la base.
- Generacion de texto condicionada a la informacion visual, con el formato de chat `smolvlm` (y opcionalmente `--jinja` para plantillas externas).
- Uso como capa de vision que produce descripciones para una LLM principal (WinLLM) en pipelines multi-modelo.
- Multilingue: ruso e ingles.
- Interfaz de servicio HTTP compatible con OpenAI a traves de `llama-server` cuando se usa llama.cpp con `--mmproj`.
- No dispone de tool calling nativo, agentes multi-step, thinking mode ni salida de audio segun la informacion disponible.

## Casos de uso

- Descripcion automatica de video corto: pasar un clip de pocos segundos por `llama-mtmd-cli --video` con un FPS bajo (p. ej. 2) para obtener un resumen en ingles o ruso de lo ocurrido. Adecuado por su contexto de 4096 tokens y su tamano compacto.
- Moderation y etiquetado de contenido visual: clasificar fotogramas clave con prompts especificos en un servidor `llama-server` expuesto en la red interna de una aplicacion.
- Vision domestica en el PC del desarrollador: analizar una secuencia de capturas con un modelo Q4_K_M de 1,04 GiB que cabe en 4-5 GB de RAM, sin GPU dedicada.
- Deteccion de cambios entre fotogramas en automatizacion de QA visual: comparar varias capturas de una interfaz mediante `--image frame1.png --image frame2.png ...` y pedir las diferencias.
- Pipelines multi-modelo con un LLM separado: usar WinVLM Motion 1.0 como "ojos" para producir una descripcion textual que luego consume un modelo de lenguaje mayor (p. ej. WinLLM), reduciendo el trabajo del modelo principal.
- Prototipos de accesibilidad: generar descripciones en tiempo casi real de fotogramas de video capturados por una camara local, con voz sintetizada en un segundo paso.
- Transcripcion aproximada de texto en pantalla cuando no se dispone de OCR: puede servir como primera pasada, aunque el autor desaconseja su uso para documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (MMLU, HumanEval, GSM8K, POPE, MMBench, etc.) ni comparaciones numericas con otros modelos. La unica verificacion descrita es la ejecucion de `llama-mtmd-cli` en una compilacion CPU (`-ngl 0`) con varios fotogramas pasados por `--image` y una imagen unica con texto, sin resultados medidos publicados en el repositorio.

## Requisitos de hardware

- VRAM/RAM estimada: 4-5 GB de RAM recomendados por el autor (1,04 GiB del modelo Q4_K_M + 565 MiB del mmproj Q8_0 = 1,59 GiB de pesos).
- Cabe en GPU consumer: si, cualquier GPU con al menos 4-6 GB de VRAM efectiva (p. ej. GTX 1660 6 GB, RTX 3060 12 GB, RTX 4060 8 GB). No es necesario desactivar capas: `-ngl auto` funciona en equipos con 8 GB o mas.
- Inferencia en CPU: verificada por el autor con `llama-mtmd-cli -ngl 0`; adecuada para laboratorio y pruebas, lenta para produccion.
- GPUs recomendadas para produccion: no hay recomendaciones del autor. Por tamano del modelo, una A10G, L4, RTX 4090 o A100 lo ejecutan con holgura; modelo sin requisitos de cluster.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server` con `--mmproj`), compatible con cualquier integracion sobre `libmtmd`. Ollama, vLLM y TGI no aparecen mencionados en la informacion disponible.
- Latencia y throughput: no disponibles. La model card no publica tiempos.
- Requisitos de software: llama.cpp v1.2.0 o superior (soporte `PROJECTOR_TYPE_IDEFICS3`), ffmpeg/ffprobe en el PATH para `--video`, y opcionalmente `--jinja` si el GGUF carece de plantilla de chat integrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Vision/video | Disponibilidad |
|---|---|---|---|---|---|
| WinVLM Motion 1.0 (esta ficha) | 2,2 B (base) | 4096 (max 8192) | Apache-2.0 | Si (frames y video) | GGUF en HF |
| SmolVLM2-2.2B-Instruct (base) | 2,2 B | 4096 (max 8192) | Apache-2.0 | Si | Peso original (safetensors) y GGUF de `ggml-org` |
| Idefics3-8B | 8 B | no disponible en este contexto | Apache-2.0 | Si | no disponible |
| Qwen2-VL-2B (familia) | 2 B | no disponible en este contexto | Apache-2.0 (comprobar variantes) | Imagen (video via multi-frame) | no disponible |

Nota: los dos ultimos modelos se incluyen como referencias categoricas; los datos de contexto y disponibilidad no se han verificado con las fuentes proporcionadas. Frente a SmolVLM2-2.2B-Instruct original, WinVLM Motion 1.0 no introduce cambios de pesos ni arquitectonicos: es esencialmente el mismo modelo con renombrado y empaquetado.

## Limitaciones y advertencias

- No es un modelo afinado: la model card lo etiqueta como estado "base" y advierte que calidad y comportamiento coinciden con SmolVLM2-2.2B-Instruct.
- Tamano reducido (2,2 B): describe bien escenas simples y secuencias cortas, pero falla con texto denso, fuentes pequenas, videos largos y OCR preciso.
- Riesgo de alucinacion: puede inventar detalles o describir mal lo que ocurre en los fotogramas; validar siempre informacion critica.
- Numero de fotogramas limitado por el contexto: cada fotograma consume bastantes tokens visuales; se recomienda muestrear fotogramas con `--video-fps` bajo.
- Idiomas: ruso e ingles; no se garantiza un rendimiento equivalente en castellano, malgrado que la model card no excluye otros idiomas.
- Licencia Apache-2.0: permite uso comercial, pero obliga a conservar avisos de autor y texto de licencia de la base (Hugging Face).
- Sin benchmarks publicados ni resultados de calidad: la unica verificacion documentada es una prueba de ejecucion en CPU, no una evaluacion comparativa.
- Repositorio sin descargas ni likes en el momento de redaccion: soporte y mantenimiento no verificados.
- Para OCR de documentos el autor recomienda usar otro modelo (WinLLM Vela 1.0 en su linea) o un OCR externo.

## Enlaces

- Hugging Face: https://huggingface.co/VixoStudio/WinVLM-Motion-1.0-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- GGUF original con `llama.cpp`: https://huggingface.co/ggml-org/SmolVLM2-2.2B-Instruct-GGUF
- Repositorio llama.cpp (libmtmd): https://github.com/ggerganov/llama.cpp
- No se han proporcionado papers, blogs, demos ni otros enlaces adicionales en la informacion disponible.
