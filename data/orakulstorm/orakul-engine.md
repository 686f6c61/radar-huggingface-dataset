# OrakulStorm/Orakul-Engine

## Resumen

Orakul Engine es un motor de inferencia local de generacion de imagenes text-to-image desarrollado por OrakulStorm (Chernihiv, Ucrania). No es un modelo de pesos en si mismo, sino un pipeline propietario —independiente de ComfyUI, sin grafos de nodos— que ejecuta modelos de difusion abiertos como MOSS Base, Z-Image y Z-Image Turbo sobre un backend Python 3.12 + PyTorch + CUDA, gestionado por un modulo compilado de gestion de memoria VRAM denominado Viking Engine.

Su relevancia radica en la propuesta de accesibilidad y rendimiento: interfaz web minima en el puerto 7860, cuantizacion integrada a FP8 (E5M2 y E4M3FN) pensada para Ada Lovelace y una unica RTX 4090, streaming asincrono de pesos con doble buffer, precarga en memoria fijada de CPU y soporte de pilas multiples de LoRA. El repositorio de Hugging Face tiene 0 descargas y 0 likes, un tamano de 0,0 GB y fue creado el 1 de enero de 2027, por lo que se trata de un proyecto recien publicado y sin validacion externa.

No se han publicado datos sobre arquitectura interna de los modelos soportados, numero de parametros, ventana de contexto ni idiomas; la informacion disponible describe exclusivamente la infraestructura de ejecucion y los modelos de terceros que consume.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia de difusion (flow-matching) para text-to-image; no disponible la arquitectura interna de los modelos soportados |
| Parametros totales | No disponible (el motor no es un modelo con pesos propios) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8 E5M2 (`float8_e5m2`, orientado a Ada Lovelace/RTX 4090) y FP8 E4M3FN (`e4m3fn`), generados mediante la herramienta interna Quantize Mode |
| Idiomas soportados | No disponible (el prompt se procesa a traves del text encoder del modelo cargado) |
| Licencia | MIT |
| Formato de pesos | Pesos BF16 en formato propietario del pipeline (no se indica safetensors ni GGUF); los modelos de terceros provienen de Comfy-Org (MOSS-Image, Z-Image, Z-Image-Turbo) |

## Arquitectura y entrenamiento

No hay informacion sobre entrenamiento del proyecto: Orakul Engine no entrena modelos, los ejecuta. Lo que si se documenta es su arquitectura de ejecucion: un backend Python 3.12 con PyTorch y CUDA, un servidor HTTP basado en `ThreadingHTTPServer` sin frameworks web, y el modulo Viking Engine (`manager_modules.pyd`) como unico propietario de la VRAM. Viking Engine implementa streaming asincrono de pesos con doble buffer, precarga en memoria fijada de CPU para evitar pagefile/swap, y un pipeline de ejecucion en BF16/FP8 a nivel de hardware orientado a Ada Lovelace en una unica RTX 4090.

Innovaciones tecnicas destacadas: sampler propio de flow-matching con implementacion limpia de `euler` + `sgm_uniform` con aritmetica en `float32`, pila de LoRA con suma de deltas en `float32` y rollback a pesos originales, cuantizacion integrada con escritura atomica y borrado verificado del fichero fuente, reinicio duro del proceso mediante `os.execv` al cambiar de modelo o de modo (sin memoria fantasma residual), importacion de workflows de ComfyUI en JSON o PNG con lectura de metadatos (prompt, negative prompt, resolucion, pasos, CFG, seed y pila de LoRA), y previsualizacion de VAE en vivo al 30% y 60% de los pasos.

## Capacidades

- Generacion de imagenes texto-a-imagen mediante pipeline propio de flow-matching.
- Control de relacion de aspecto y de megapixeles mediante deslizadores (inspirado en Flux 3 Klein), sin introducir ancho y alto manualmente.
- Pila de multiples LoRA con suma de deltas en `float32`.
- Cuantizacion de pesos a FP8 directamente desde la interfaz (modo `/quantize`).
- Importacion de workflows de ComfyUI en JSON o PNG con autocompletado de parametros.
- Modo offline forzado por defecto (`HF_HUB_OFFLINE=1`).
- Telemetria en terminal: modelo activo, resolucion, modo cuantizado, tiempo transcurrido y barra de progreso.
- Previsualizacion intermedia con VAE.
- No se documenta vision, audio, tool calling ni razonamiento multi-paso: la unica modalidad es la generacion de imagenes.

## Casos de uso

- Generacion rapida de imagenes en estacion local: el motor expone una interfaz web en `127.0.0.1:7860` sin grafos de nodos, adecuada para usuarios que quieren seleccionar modelo, ajustar un deslizador y pulsar Generate.
- Despliegue con VRAM limitada: la cuantizacion a FP8 E5M2/E4M3FN con el modo `Use Quantized Only` permite descargar los pesos de mayor precision de la memoria tras reiniciar el proceso, util en equipos con una RTX 4090.
- Reutilizacion de flujos existentes: la importacion de workflows de ComfyUI (JSON o PNG con metadatos embebidos) permite migrar configuraciones de prompt, pasos, CFG, seed y LoRA sin reconstruir el grafo.
- Personalizacion estilistica por multiples LoRA: la suma de deltas en `float32` con rollback a los pesos originales facilita aplicar y retirar adaptadores sin reiniciar manualmente el proceso.
- Entornos sin conectividad: el modo offline forzado por defecto y el servidor HTTP liviano permiten ejecutar generacion en maquinas aisladas de red.
- Control por relacion de aspecto en produccion de contenido: los deslizadores de aspecto y megapixeles evitan escribir resoluciones concretas y ayudan a mantener formatos coherentes en lotes de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara un consumo de memoria aproximado por modelo, que conviene matizar:

| Modelo soportado | Componentes | RAM declarada |
|---|---|---|
| MOSS Base | `bf16 + Qwen3.5-9B` | ~37-40 GB |
| Z-Image | `bf16 + Qwen3-4B` | ~35 GB |
| Z-Image Turbo | `bf16 + Qwen3-4B` | ~26 GB |
| Linea base en reposo (Windows + UI) | - | ~11 GB |

No se especifican latencias por imagen ni tokens por segundo.

## Requisitos de hardware

- GPU objetivo: Ada Lovelace, con una unica RTX 4090 como referencia declarada por el autor.
- VRAM estimada: no disponible de forma explicita; el autor reporta consumo de RAM de 26 a 40 GB segun modelo, y advierte que la cifra incluye el proceso de de-cuantizacion al cargar (los datos son de RAM del sistema, no de VRAM).
- Memoria de CPU: precarga en memoria fijada (pinned memory) para evitar pagefile/swap; reservar al menos 40 GB de RAM libre para MOSS Base y 35 GB para Z-Image.
- No se documenta compatibilidad con GPUs consumer distintas de la RTX 4090 ni con GPUs de centro de datos (A100, H100).
- Opciones de despliegue: instalador `install.bat` (crea entorno virtual Python 3.12) y lanzador `run.bat`; servidor HTTP propio en el puerto 7860. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, lo cual es esperable porque el motor no ejecuta modelos de lenguaje sino pipelines de difusion propios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | Orakul Engine | ComfyUI | Automatic1111 / Forge | Diffusers (biblioteca) |
|---|---|---|---|---|
| Tipo | Motor/pipeline de inferencia | Interfaz de grafos de nodos | Interfaz web de difusion | Biblioteca Python |
| Grafos de nodos | No | Si | No | No |
| Cuantizacion integrada FP8 | Si (E5M2 y E4M3FN) | Parcial segun extensiones | Parcial | Si, via integracion de terceros |
| Gestion de memoria | Viking Engine (`.pyd` cerrado) | Gestor propio | Gestor propio | Carga manual |
| Modelos soportados | MOSS Base, Z-Image, Z-Image Turbo | Amplio ecosistema | Amplio ecosistema | Practicamente todos |
| Licencia | MIT | GPL-3.0 | AGPL-3.0 | Apache-2.0 |
| Madurez | Recien publicado (0 descargas) | Muy extendido | Muy extendido | Muy extendido |

No se dispone de datos de rendimiento comparado con estos sistemas en la informacion proporcionada.

## Limitaciones y advertencias

- El proyecto cuenta con 0 descargas, 0 likes y 0,0 GB de tamano en el repositorio, lo que sugiere que los pesos no estan alojados en el Hugging Face del autor sino que se descargan de terceros (Comfy-Org) o de un cache al primer arranque.
- El componente central de gestion de memoria, `manager_modules.pyd`, es un modulo compilado y cerrado; no es auditable y su nombre y formato derivan de una extension de biblioteca compartida de Windows.
- La seccion "Install & Run" de la model card muestra comandos `.bat` y rutas de Windows: no se documenta soporte para Linux ni macOS.
- La RAM reportada (26-40 GB) es de sistema, no de VRAM; en equipos con menos memoria libre la de-cuantizacion al cargar puede provocar errores de asignacion.
- Requiere descargar pesos `bf16` completos y no admite builds pre-cuantizados de terceros; la cuantizacion debe hacerse con la herramienta propia.
- Los ficheros `.json` de configuracion incluidos en los directorios de modelo no deben borrarse: son necesarios para decodificar los pesos.
- Licencia MIT sobre el codigo del motor; no se especifican condiciones para los modelos y text encoders de terceros (MOSS-Image, Z-Image, Qwen3), que tienen licencias propias que deben verificarse antes de uso comercial.
- No hay informacion sobre sesgos, tasa de alucinacion visual, idiomas del prompt ni evaluacion de calidad de imagen; cualquier uso en produccion debe validarse con pruebas propias.
- El modo offline forzado por defecto (`HF_HUB_OFFLINE=1`) puede impedir la descarga automatica de dependencias en el primer arranque si el cache no esta poblado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrakulStorm/Orakul-Engine
- Modelo MOSS Base (Comfy-Org): https://huggingface.co/Comfy-Org/MOSS-Image
- Modelo Z-Image (Comfy-Org): https://huggingface.co/Comfy-Org/Z-Image
- Modelo Z-Image Turbo (Comfy-Org): https://huggingface.co/Comfy-Org/Z-Image-Turbo
- Interfaz local del motor: http://127.0.0.1:7860 (solo en ejecucion local)
- Interfaz de cuantizacion local: http://127.0.0.1:7860/quantize (solo en ejecucion local)
