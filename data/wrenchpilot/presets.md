# wrenchpilot/presets

## Resumen

`wrenchpilot/presets` no es un modelo de lenguaje en sí, sino un repositorio de configuracion y automatizacion para la inferencia local de LLM e imagenes sobre un host Linux con dos GPU NVIDIA: una RTX 2080 SUPER (compute capability `sm_75`, ~8 GB de VRAM) y una GTX 980 (`sm_52`, ~4 GB de VRAM). El repositorio agrupa presets de `llama.cpp`, una configuracion de pasarela `llama-swap` y scripts Docker para compilar y ejecutar `llama.cpp`, `stable-diffusion.cpp` y Unsloth Studio.

Su relevancia es de tipo operativo: documenta como repartir por capas un modelo entre dos GPU de generaciones distintas (Pascal y Turing), como asignar el modelo borrador y el proyector multimodal a la GPU secundaria, y como exponer varios modelos GGUF de terceros a traves de un enrutador con identificadores de modelo estables. Los modelos referenciados en los presets (Qwen3.6-35B, Ornith-1.5-35B, Gemma-4-12B, Gemma-4-26B, Qwopus3.6-35B, entre otros) son repositorios externos de Hugging Face resueltos desde la cache `/models`; este repositorio solo contiene su configuracion.

Al tratarse de un repositorio de configuracion, no hay parametros propios, pesos ni licencia de modelo declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de configuracion (presets INI, YAML y scripts Docker para `llama.cpp`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Configurable por preset: 32.768, 65.536, 98.304 y 131.072 tokens segun el modelo |
| Tipos de cuantizacion | no disponible como dato propio; los presets apuntan a variantes GGUF de terceros (por ejemplo `UD-Q4_K_XL`) y soportan cuantizacion de cache KV mediante `ctk` y `ctv` |
| Idiomas soportados | Ingles (`en`) declarado en los metadatos del repositorio |
| Licencia | no disponible |
| Formato de pesos | GGUF (resueltos desde la cache de Hugging Face montada en `/models`) |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye pesos. Su arquitectura interna son dos capas de configuracion: `preset.ini`, que define un enrutador multi-modelo de `llama.cpp` con secciones activas para `Qwen3.6-35B`, `Ornith-1.5-35B`, `Gemma-4-12B`, `Gemma-4-26B` y `Qwopus3.6-35B`, y el directorio `llama-swap-presets/`, con un fichero INI por modelo que consume la pasarela definida en `llama-swap.yaml`. La seccion `[*]` aporta valores por defecto y cada seccion nombrada los sobrescribe.

Los valores por defecto del enrutador incluyen `c = 131072`, `image-min-tokens = 1024`, `device = CUDA0,CUDA1`, `split-mode = layer`, `main-gpu = 0`, `device-draft = CUDA1`, `mmproj-device = CUDA1` y `models-max = 1`. El reparto por capas distribuye el modelo entre ambas GPU, mientras que el modelo borrador de decodificacion especulativa y el proyector multimodal se asignan a `CUDA1` (la GTX 980, conectada por PCIe x1). Los presets exponen parametros de decodificacion especulativa (`spec-type`, `spec-draft-*`), carga y mapeo en memoria (`load-mode`, `lazy-mode`), checkpoints de contexto largo (`ctx-checkpoints`, `checkpoint-min-step`), comportamiento de razonamiento (`reasoning`, `reasoning-format`, `chat-template-kwargs`) y cuantizacion de cache KV (`ctk`, `ctv`).

La compilacion CUDA se dirige a ambas GPU con `CMAKE_CUDA_ARCHITECTURES=52;75`. El host mantiene CUDA 13.4, pero la compilacion de `llama.cpp` usa CUDA 12.9 dentro de un contenedor Ubuntu 24.04 porque CUDA 12.9 es incompatible con las cabeceras de Ubuntu 26 del host. El driver propietario es la version 580 y CUDA 12.9.1.

## Capacidades

- Enrutamiento multi-modelo: `preset.ini` define un enrutador de `llama.cpp` y `llama-swap.yaml` expone varios modelos con identificadores propios; `server.sh` selecciona modelos por su ID de `llama-swap` y no por nombre de fichero de preset.
- Presets activos en la pasarela: `Qwen3.6-35B` (131.072), `Qwen3.8-27B-Pi` (65.536), `Ornith-1.5-35B` (131.072), `Qwopus3.6-35B` (131.072), `Gemma-4-12B` (65.536) y `Gemma-4-26B` (98.304).
- Presets inactivos: `Qwen3.8-Flash-Next` (32.768, entrada comentada en el YAML) y `Laya` (contexto por defecto, no listado en `llama-swap.yaml`).
- Decodificacion especulativa con modelo borrador asignado a `CUDA1`, con limites y umbrales de aceptacion configurables.
- Soporte multimodal en los presets que definen `mmproj-device` y `image-min-tokens`.
- Checkpointing de contexto largo para los presets MTP que lo habilitan.
- Control de razonamiento y plantilla de chat via parametros de preset.
- Generacion de imagenes mediante `stable-diffusion.cpp` y servicio `sd-server`.
- Automatizacion de compilacion y ejecucion con Docker y fichero `.env`.
- Gestion de autenticacion de Hugging Face mediante `HF_TOKEN`.

## Casos de uso

- Servidor local multi-modelo en una estacion de trabajo con dos GPU: `llama-swap.yaml` permite tener varios modelos GGUF registrados y cambiar entre ellos por identificador, con `models-max = 1` para que solo uno ocupe VRAM a la vez. Es adecuado cuando se quiere alternar entre un modelo de 35B para tareas complejas y uno de 12B para consultas rapidas sin reconfigurar el servicio.
- Inferencia de modelos de 35B en hardware heterogeneo de gama media: el reparto por capas (`split-mode = layer`) con `main-gpu = 0` permite cargar modelos que no caben en los ~8 GB de la RTX 2080 SUPER aprovechando los ~4 GB de la GTX 980, asumiendo la penalizacion del enlace PCIe x1.
- Contexto largo en tareas de analisis documental: los presets con `c = 131072` y checkpointing de contexto (`ctx-checkpoints`, `checkpoint-min-step`) permiten procesar documentos extensos con reanudacion de estado intermedio.
- Aceleracion de la generacion con decodificacion especulativa: asignar `device-draft = CUDA1` y ajustar `spec-draft-*` sirve para aumentar el throughput en los presets MTP sin cargar la GPU principal.
- Flujos multimodales con proyector en GPU secundaria: `mmproj-device = CUDA1` e `image-min-tokens = 1024` permiten procesar imagenes dejando la VRAM principal para las capas del modelo.
- Generacion de imagenes en el mismo host: los scripts de `stable-diffusion.cpp` y `sd-server` permiten levantar un servidor de difusion junto al de texto, compartiendo la cache de modelos en `/models`.
- Reproduccion de entorno en produccion: los scripts `build-from-source.sh` y el `.env.example` permiten reconstruir la imagen CUDA y los binarios `llama-server` y `sd-server` de forma reproducible en un contenedor Ubuntu 24.04.
- Ajuste de memoria en presets de baja VRAM: el uso de `ctk` y `ctv` para cuantizar la cache KV reduce el consumo en los presets marcados como de poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Host de referencia: Linux con RTX 2080 SUPER (~8 GB VRAM, `sm_75`, dispositivo CUDA 0) y GTX 980 (~4 GB VRAM, `sm_52`, dispositivo CUDA 1, conectada por PCIe x1). VRAM total aproximada de 12 GB.
- Driver propietario NVIDIA 580 y CUDA 12.9.1 para la compilacion; el host conserva CUDA 13.4.
- Compilacion CUDA dirigida a `sm_52` y `sm_75` mediante `CMAKE_CUDA_ARCHITECTURES=52;75`.
- Contenedor base Ubuntu 24.04 con CUDA 12.9 para evitar la incompatibilidad con las cabeceras de Ubuntu 26 del host.
- `models-max = 1`: solo un modelo cargado simultaneamente, lo que condiciona la VRAM efectiva disponible por modelo.
- Opciones de despliegue: `llama.cpp` (`llama-server`), pasarela `llama-swap`, `stable-diffusion.cpp` (`sd-server`), Unsloth Studio y Docker.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Proyecto | Tipo | Gestion multi-modelo | Reparto multi-GPU | Licencia | Estado |
|---|---|---|---|---|---|
| `wrenchpilot/presets` | Repositorio de presets y scripts | Si, via `llama-swap.yaml` e ID de modelo | Si, `split-mode = layer` y `device` por preset | no disponible | 0 descargas, 1 like |
| `llama.cpp` | Motor de inferencia GGUF | Si, servidor con enrutador | Si, `-sm layer` y asignacion de dispositivos | MIT (segun proyecto upstream) | Proyecto ampliamente adoptado |
| `llama-swap` | Pasarela de enrutado | Si, por definicion YAML | No aplica (delega en el motor) | no disponible en esta informacion | Proyecto upstream |
| `stable-diffusion.cpp` | Motor de difusion | No aplica | Si, por dispositivo | no disponible en esta informacion | Proyecto upstream |

No se dispone de datos de rendimiento comparativos entre estos proyectos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, no define arquitectura ni publica metricas de calidad. Cualquier evaluacion de capacidades debe hacerse sobre los modelos GGUF referenciados, no sobre este repositorio.
- La licencia no esta declarada en la informacion disponible; antes de un uso comercial hay que verificar la licencia del repositorio y, por separado, la de cada modelo GGUF referenciado.
- Los presets apuntan a modelos de terceros (Qwen, Gemma, Ornith, Qwopus, Laya) alojados en Hugging Face; su disponibilidad y sus condiciones de uso son independientes de este repositorio.
- La GTX 980 esta conectada por PCIe x1, lo que limita el ancho de banda en el reparto por capas y penaliza el rendimiento respecto a un enlace x16.
- `CUDA0` y `CUDA1` dependen del orden de enumeracion del driver; una reordenacion de dispositivos invalida las asignaciones de `device`, `main-gpu`, `device-draft` y `mmproj-device`.
- Los cambios en un preset solo surten efecto en el siguiente arranque del proceso; los ID de modelo, rutas de preset, contextos y capacidades deben mantenerse consistentes entre el fichero INI y `llama-swap.yaml`.
- `LLAMA_DIR` y `STABLE_DIFFUSION_DIR` deben apuntar a checkouts Git existentes: `build-from-source.sh` los actualiza con Git pero no los clona.
- El fichero `.env` puede contener tokens de acceso y rutas especificas de la maquina; solo debe versionarse `.env.example`.
- Las variables derivadas como `PRESETS_DIR="${MODELS_ROOT}/presets"` exigen definir antes las variables base.
- La compilacion con CUDA 12.9 dentro de Ubuntu 24.04 es una solucion de compromiso frente a las cabeceras de Ubuntu 26; puede requerir revision al actualizar el sistema base.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wrenchpilot/presets
