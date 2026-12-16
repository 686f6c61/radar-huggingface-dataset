# robrary/sam3.1-w4a4-hybrid-halo

## Resumen

`robrary/sam3.1-w4a4-hybrid-halo` es una version cuantizada en W4A4 del modelo de segmentacion de imagenes SAM 3.1 de Meta (`facebook/sam3.1`), publicada por el usuario robrary. El objetivo es ejecutar segmentacion de imagenes de alta calidad en hardware AMD Strix Halo (GPU integrada Radeon 8060S, arquitectura `gfx1151`) mediante el motor Braid (`braid-halo`), un contenedor Docker de 63,2 MB sin PyTorch ni LLVM, frente a los 26,7 GB de un contenedor ROCm PyTorch convencional.

La cuantizacion reduce los pesos de 3,50 GB a 1,01 GB en disco (2,06 GiB de memoria GPU en vivo) manteniendo una calidad de mascara casi identica al modelo original en FP16: entre 0,987 y 0,993 de Mask IoU sobre imagenes 1080p, 2K y 4K. El repositorio incluye varias variantes del backbone de vision (perfil de maxima velocidad `ms` y perfil de alta precision `hp` con bloques de atencion global en FP16), junto con los codificadores de prompt PVS y PCS, lo que permite elegir entre distintos compromisos de precision y tamano.

Es relevante porque demuestra que un modelo de segmentacion de ultima generacion puede ejecutarse de forma local y de baja latencia en hardware consumer de AMD, con tiempos de codificacion de imagen de 224 ms y decodificacion de clics de 2,19 ms, sin depender de pilas de software pesadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) de 32 bloques con FPN dual, mas codificador de prompt PVS y PCS (CLIP text encoder, DETR y pixel decoder); cuantizacion W4A4 ConvRot con transformada de Hadamard |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el tokenizador CLIP usa `context_length = 32` para el prompt de texto) |
| Tipos de cuantizacion | W4A4 (pesos y activaciones de 4 bits) en el backbone de vision, con opcion de bloques de atencion global en FP16 (perfil híbrido); PVS y PCS en FP16; grupos de cuantizacion `g=64` y `g=128` |
| Idiomas soportados | no disponible (entrada de texto via CLIP BPE; el modelo es de segmentacion, no de generacion de lenguaje) |
| Licencia | SAM License (`sam-license`, licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (varios ficheros por modulo: backbone de vision, PVS y PCS) |

## Arquitectura y entrenamiento

El modelo deriva de `facebook/sam3.1`, un sistema de segmentacion "promptable" que acepta clics, cajas y prompts de texto para producir mascaras. El backbone de vision es un ViT de 32 bloques con FPN dual que codifica la imagen; el modulo PVS (prompt encoder y mask decoder) procesa clics y cajas, y el modulo PCS (CLIP text encoder, DETR y pixel decoder) gestiona la segmentacion guiada por texto.

La innovacion principal de esta version es la cuantizacion W4A4 con ConvRot y transformada de Hadamard, que reduce pesos y activaciones a 4 bits en el backbone de vision manteniendo la calidad. Se ofrecen dos perfiles: `ms` (maxima velocidad, backbone W4A4 en los 32 bloques) y `hp` (alta precision, con los bloques de atencion global `[7, 15, 23, 31]` en FP16). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo tecnicas de ajuste como RLHF o DPO; el modelo base es de segmentacion, no de lenguaje, y esta ficha se limita a los datos de la cuantizacion publicada.

## Capacidades

- Segmentacion de imagenes promptable mediante clics, cajas y prompts de texto.
- Segmentacion guiada por texto (PCS): genera hasta 5 mascaras a partir de una descripcion textual, con el texto cacheado.
- Refinamiento de regiones en imagenes 2K y 4K.
- Segmentacion de video (etiqueta `sam3_video` en el repositorio).
- Generacion de mascaras de alta fidelidad: Mask IoU de 0,989 (PVS), 0,993 (refinamiento ROI) y 0,987 (PCS) frente a FP16.
- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento conversacional; el soporte de tool calling o agentes no aplica.
- Capacidades multilingues: no disponibles; el prompt de texto usa un tokenizador CLIP BPE con contexto de 32 tokens.

## Casos de uso

- Edicion de imagen local en estaciones de trabajo AMD Strix Halo: el modelo permite seleccionar objetos con clics en 3,9 ms de media por HTTP, lo que hace viable una interfaz interactiva de recorte y mascaras sin servidor remoto.
- Segmentacion guiada por texto en herramientas de catalogacion: con el PCS y el texto cacheado, se pueden generar mascaras a partir de descripciones en 47,3 ms, util para etiquetado automatico de productos o activos visuales.
- Refinamiento de regiones en imagenes de alta resolucion: el modelo procesa regiones 2K y 4K en 278 ms, adecuado para flujos de retoque fotografico o inspeccion visual donde se necesita precision en detalles.
- Segmentacion de video para analisis de escenas: la etiqueta `sam3_video` indica soporte de video, util para seguimiento de objetos en grabaciones de vigilancia o deportivas en equipos locales.
- Prototipado de pipelines de vision en entornos sin GPU NVIDIA: al ejecutarse en un contenedor de 63,2 MB sin PyTorch ni LLVM, permite desplegar segmentacion en portatiles o mini-PCs con Radeon 8060S sin instalar pilas ROCm completas.
- Investigacion en cuantizacion de modelos de vision: las variantes `g=64`/`g=128` y los perfiles `ms`/`hp` sirven para estudiar el compromiso entre precision y tamano en cuantizacion W4A4 con transformada de Hadamard.
- Automatizacion de mascaras en produccion de contenido: la API HTTP en el puerto 8000 de `braid-halo` permite integrar la segmentacion en pipelines de generacion de miniaturas o fondos transparentes.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en AMD Ryzen AI MAX+ 395 / Radeon 8060S (`gfx1151`, ROCm 10.2.0) frente a `rocm/pytorch:2.15.0` con `facebookresearch/sam3`:

| Carga de trabajo | Baseline original | `braid-halo` actual |
|---|---:|---:|
| Codificacion de imagen (1008 x 1008, FPN dual) | 341-370 ms | 224 ms |
| Decodificacion de clic (solo kernel) | 5,9-6,3 ms | 2,19 ms |
| Clic a resolucion completa (media HTTP) | no medido | 3,9 ms |
| Refinamiento de region 2K/4K (HTTP) | 427-434 ms | 278 ms |
| Segmentacion por texto (5 mascaras, texto cacheado) | 50,4-53,2 ms | 47,3 ms |

Calidad de mascara frente a FP16 PyTorch: Mask IoU de 0,989 para PVS, 0,993 para refinamiento ROI y 0,987 para PCS. El tronco de vision por si solo tardo 198 ms. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: 2,06 GiB de memoria GPU en vivo para el perfil `ms` (1,01 GB en disco); 2,15 GiB para el perfil `hp` (1,09 GB en disco); 272 MB de pesos si solo se usa PVS con `enable_pcs = false`.
- GPU recomendadas: Radeon 8060S integrada en AMD Ryzen AI MAX+ 395 (Strix Halo, `gfx1151`) con ROCm 10.2.0, entorno para el que esta optimizado. No hay datos de rendimiento en otras GPU.
- Cabe en GPU consumer: si, en hardware Strix Halo; no hay datos para GPU NVIDIA consumer.
- Opciones de despliegue: motor Braid (`braid-halo`) mediante Docker Compose (`docker compose up -d --build`), con API HTTP en el puerto 8000; los pesos son safetensors y no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: codificacion de imagen 224 ms, clic 2,19 ms (kernel) y 3,9 ms (HTTP), refinamiento 2K/4K 278 ms y segmentacion por texto 47,3 ms, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `robrary/sam3.1-w4a4-hybrid-halo` | no disponible (1,01 GB en disco) | no disponible (prompt de texto de 32 tokens) | Mask IoU 0,987-0,993 frente a FP16; 224 ms por imagen | SAM License | Hugging Face, 52 descargas |
| `facebook/sam3.1` (FP16) | no disponible (3,50 GB en disco) | no disponible | Referencia de calidad; 341-370 ms por imagen en ROCm PyTorch | SAM License | Hugging Face |
| SAM 3 (version anterior) | no disponible | no disponible | no disponible | SAM License | Hugging Face |
| SAM 2 | no disponible | no disponible | no disponible | SAM License | Hugging Face |

No se dispone de datos comparativos de benchmarks de otros modelos de segmentacion en la informacion proporcionada; la comparativa se limita a tamano, licencia y los datos de latencia publicados.

## Limitaciones y advertencias

- La cuantizacion W4A4 introduce una perdida pequena pero medible de calidad: el Mask IoU baja a 0,987-0,993 frente al FP16, por lo que en aplicaciones que exijan exactitud maxima conviene usar el perfil `hp` o el modelo original.
- Los datos de rendimiento estan medidos exclusivamente en AMD Strix Halo (`gfx1151`) con ROCm 10.2.0; no hay garantia de que las latencias se mantengan en otras GPU o backends.
- La licencia SAM License impone restricciones de uso comercial; es necesario revisar el fichero `LICENSE` antes de desplegar en produccion.
- El prompt de texto usa un tokenizador CLIP BPE con contexto de 32 tokens, lo que limita la complejidad de las descripciones textuales.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion en la informacion proporcionada; al ser un modelo de segmentacion, el riesgo se traslada a mascaras erroneas en escenas ambiguas.
- El repositorio tiene solo 52 descargas y 0 likes, por lo que la validacion comunitaria es escasa.
- El despliegue depende del motor `braid-halo` y de Docker; no se documentan alternativas de inferencia con otras herramientas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/robrary/sam3.1-w4a4-hybrid-halo
- Modelo base: https://huggingface.co/facebook/sam3.1
- Motor Braid (`braid-halo`): https://github.com/robertefreeman/braid-halo
- Metodos y resultados de benchmarks: https://github.com/robertefreeman/braid-halo/blob/main/docs/BENCHMARKS.md
- Repositorio de referencia de SAM 3: https://github.com/facebookresearch/sam3
