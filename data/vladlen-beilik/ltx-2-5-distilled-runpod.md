# vladlen-beilik/ltx-2.5-distilled-runpod

## Resumen

LTX 2.5 Distilled BF16 for VoxFrame es un repositorio de despliegue (runtime y lanzador) publicado por el usuario `vladlen-beilik` sobre el modelo base Lightricks/LTX-2.5, un modelo de generacion de video a partir de texto e imagen. El repositorio no contiene pesos: actua como servidor de inferencia ("Scene Video server") que descarga y orquesta los pesos oficiales de Lightricks, incluyendo un transformer destilado de 22B en BF16, un codificador Gemma 4 12B con proyeccion, un DiffVAE de video, un VAE de audio y un upscaler espacial 2x.

Su relevancia radica en que empaqueta un flujo de trabajo de dos pasadas con conteo explicito de fotogramas, orientado a despliegue en RunPod con GPU CUDA BF16 y al menos 100 GB de SSD local, con gestion de cola, reanudacion de trabajos, verificacion por SHA-256 y API HTTP/WebSocket. Es un ejemplo de capa de infraestructura reproducible para modelos de difusion de video de gran tamano, mas que un modelo nuevo en si.

La ficha describe el paquete tal como aparece en Hugging Face; los datos tecnicos del modelo subyacente (parametros exactos, contexto, licencia) no estan publicados en este repositorio y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video (transformer destilado de 22B en BF16) con codificador de texto Gemma 4 12B, DiffVAE de video, VAE de audio y upscaler espacial 2x |
| Parametros totales | 22B en el transformer destilado (segun la model card); total del pipeline no disponible |
| Parametros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (unico formato mencionado); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en el repositorio; depende de la licencia de Lightricks/LTX-2.5 |
| Formato de pesos | Pesos oficiales en repositorios de Lightricks (no incluidos aqui); ver `weights.json` para revisiones, tamanos y digests SHA-256 |

## Arquitectura y entrenamiento

El pipeline combina un transformer de difusion destilado de 22B en BF16 para generar video, un modelo de lenguaje Gemma 4 12B con proyeccion para el condicionamiento textual, un DiffVAE de video y un VAE de audio (el resultado descargado es un MP4 H.264 sin audio). El flujo estandar es de dos pasadas con conteo explicito de fotogramas y no requiere la cabeza de duracion ni el upscaler temporal. El upscaler espacial 2x se usa en generacion por etapas mediante el endpoint `POST /upscale`.

El repositorio no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Si se indica que el transformer es una version destilada del modelo base Lightricks/LTX-2.5, y que el lanzador instala LTX-2 en el commit `a95ab85` del repositorio GitHub de Lightricks y fija Transformers 5.14.1 para Gemma 4. La capa de servicio anade gestion de cola con prioridades, reanudacion de inferencias interrumpidas desde el principio, cache de condicionamiento (`LTX_CACHE_MB`, 512 por defecto), offload automatico a CPU o disco (`LTX_OFFLOAD=auto`) y reintento con offload mas agresivo ante fallos de memoria de GPU.

## Capacidades

- Generacion de video a partir de texto (text-to-video) y a partir de imagen (image-to-video), con soporte opcional de `end_image` para interpolar entre fotogramas inicial y final.
- Generacion por etapas: previsualizacion y posterior escalado espacial 2x mediante `POST /upscale`.
- Control de parametros de salida: `duration`, `fps`, `width` y `height` (dimensiones en multiplos de 64).
- Salida en MP4 H.264 sin audio; el pipeline incluye VAE de audio pero el resultado descargado es silencioso.
- API HTTP y WebSocket con eventos de estado (`queued`, `started`, `progress`, `completed`, `failed`, `cancelled`), cola con pausa, reanudacion, prioridad y cancelacion.
- Verificacion de integridad de resultados mediante tamano y SHA-256 con acuse de recibo (`POST /result/{request_id}/ack`).
- Adaptador opcional Cinemagraph (requiere acceso separado al LoRA `Lightricks/LTX-2.5-22b-LoRA-Cinemagraph`).
- Adaptador opcional Motion Track Control IC-LoRA (entrenado sobre LTX 2.3, archivo `ref0.5` de 327 MB, verificado por SHA-256).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Generacion de clips publicitarios a partir de una imagen de producto: se envia una imagen inicial y un prompt con `duration`, `fps` y resolucion; el servicio devuelve un MP4 H.264 listo para revision. Es adecuado porque el flujo image-to-video con `end_image` permite controlar el fotograma final.
- Prototipado de escenas para cine o animacion: la generacion por etapas (previsualizacion y luego `POST /upscale` a 2x) permite iterar rapido sobre composicion y encuadre antes de gastar compute en resolucion final.
- Produccion por lotes en infraestructura gestionada: la cola con prioridades (`POST /tasks/{request_id}/priority`), pausa y reanudacion permite encolar cientos de trabajos en un Pod de RunPod y drenar antes del apagado (`POST /queue/drain`).
- Integracion en pipelines de postproduccion: la API con eventos WebSocket y reconciliacion por `GET /status/{request_id}` o `POST /status/batch` facilita conectar el generador con un sistema de gestion de assets.
- Creacion de cinemagraphs: con el adaptador Cinemagraph habilitado, se pueden generar bucles animados a partir de una imagen fija; el servidor rechaza con HTTP 422 las peticiones no soportadas.
- Control de movimiento con trayectorias: con el IC-LoRA Motion Track Control se pueden guiar movimientos especificos de sujetos o camara, util para tomas con requisitos de direccion.
- Estimacion de costes por tarea: el servicio calcula coste a partir de tiempo transcurrido y `LTX_HOURLY_USD`, lo que permite presupuestar generaciones antes de ejecutarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU CUDA con soporte BF16; no se especifica modelo concreto de GPU en la documentacion.
- Al menos 100 GB de SSD local, mas espacio adicional para offload a disco y clips largos.
- Volumen escribible montado en `LTX_STORAGE_ROOT` (por defecto `/workspace-global`) con unos 72 GB reservados para pesos, mas espacio para entradas, latentes de previsualizacion y resultados sin acusar recibo.
- Un unico Pod y un unico worker de Uvicorn por directorio de trabajos; un Pod de reemplazo debe esperar a que el escritor anterior se detenga.
- Opciones de despliegue: imagen Docker opcional (`docker build -t voxframe/ltx-runtime:2.5 .`) o plantilla CUDA con PyTorch existente, Python 3.11+ con venv y curl; el lanzador descarga el runtime al arrancar.
- Offload automatico a CPU o disco segun memoria disponible (`LTX_OFFLOAD=auto`), con reintento unico con offload mas fuerte ante fallo de memoria de GPU.
- Timeout de tarea por defecto de 7200 segundos (`LTX_MAX_TASK_SECONDS`).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX 2.5 Distilled BF16 (este paquete) | 22B transformer destilado + Gemma 4 12B | No disponible | No disponible | No disponible en el repo | Repositorio de runtime en Hugging Face; pesos en Lightricks/LTX-2.5 |
| Lightricks/LTX-2.5 (modelo base) | No disponible en esta ficha | No disponible | No disponible | No disponible en esta ficha | Hugging Face, repositorio oficial de Lightricks |
| Lightricks/LTX-2.3 (referencia para IC-LoRA) | No disponible en esta ficha | No disponible | No disponible | No disponible en esta ficha | Hugging Face, repositorio oficial de Lightricks |

No se dispone de datos suficientes para comparar con otros modelos de generacion de video de terceros.

## Limitaciones y advertencias

- El repositorio no contiene pesos: requiere un `HF_TOKEN` con acceso de lectura a Lightricks/LTX-2.5 y, para Motion Track, al repositorio del IC-LoRA.
- La licencia no esta indicada en el repositorio; el uso comercial depende de los terminos de Lightricks/LTX-2.5, que deben verificarse antes de desplegar.
- El resultado descargado es un MP4 H.264 sin audio, pese a incluirse un VAE de audio en el pipeline.
- No se deben reutilizar latentes de previsualizacion de la version 2.3 con 2.5.
- El adaptador Motion Track fue entrenado sobre LTX 2.3, no sobre 2.5; su comportamiento en 2.5 no esta garantizado por el autor.
- El adaptador Cinemagraph requiere acceso separado; sin el, las peticiones correspondientes devuelven HTTP 422.
- Los resultados sin acuse de recibo consumen espacio en el volumen; la limpieza automatica de previsualizaciones al recuperarse esta desactivada por defecto.
- El volumen debe mantenerse privado y la red restringida con TLS terminado; la API usa `X-API-Key` en peticiones protegidas y en el handshake WebSocket.
- La reanudacion de inferencias interrumpidas reinicia la tarea desde el principio, no desde el punto de interrupcion.
- No hay datos publicados sobre sesgos, tasas de alucinacion visual, idiomas soportados ni evaluaciones de calidad; deben validarse en el caso de uso concreto.
- Los trabajos largos deben validarse en la GPU objetivo, ya que el autor no publica perfiles de memoria ni tiempos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vladlen-beilik/ltx-2.5-distilled-runpod
- Modelo base Lightricks/LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- Adaptador Cinemagraph: https://huggingface.co/Lightricks/LTX-2.5-22b-LoRA-Cinemagraph
- IC-LoRA Motion Track Control: https://huggingface.co/Lightricks/LTX-2.3-22b-IC-LoRA-Motion-Track-Control
- Codigo LTX-2 (commit a95ab85): https://github.com/Lightricks/LTX-2/tree/a95ab856bf29407b6b066ede0abe1846050db56c
