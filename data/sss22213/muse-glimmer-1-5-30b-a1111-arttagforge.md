# sss22213/Muse-Glimmer-1.5-30B-A1111-ArtTagForge

## Resumen

ArtTagForge es un ajuste fino (LoRA fusionado) del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por el usuario sss22213 a partir del modelo base de Meta Superintelligence Labs. Su funcion concreta es convertir una descripcion textual (en ingles o chino tradicional) o una imagen de referencia en una linea de etiquetas en ingles separadas por comas, listas para pegar en el campo de prompt positivo de AUTOMATIC1111 (A1111) y usarse con checkpoints de Stable Diffusion.

El modelo parte de una arquitectura `MuseGlimmerForConditionalGeneration` con 29.776.626.688 parametros (aproximadamente 30.000 millones) en pesos BF16, con entrada de imagen y texto y salida de texto. El ajuste se entreno sobre un subconjunto solo de texto del dataset `dartags/danbooru-2408-blind-captions`, priorizando etiquetas raras, y anade una instruccion de sistema por defecto que da prioridad a las peticiones del usuario.

Es relevante porque cubre un flujo muy habitual en la generacion de imagenes: la traduccion de una idea o de una imagen a vocabulario Danbooru normalizado. El repositorio se publico el 26 de diciembre de 2026 con licencia Apache 2.0, aunque por su fecha de creacion y sus cifras de descargas (0) y likes (0) se trata de una publicacion muy reciente y con poca validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `MuseGlimmerForConditionalGeneration` (modelo multimodal de imagen-texto a texto; detalles internos del transformer no disponibles) |
| Parametros totales | 29.776.626.688 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en BF16; el autor cita una conversion Q4_K_M ejecutada en Ollama 0.40.25 y un proyector de vision en F32 para los ejemplos de imagen |
| Idiomas soportados | Ingles (en) y chino (zh); los ejemplos de la model card usan chino tradicional |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, dos shards que suman 55,5 GiB en disco; tamano total del repo 59,6 GB) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura `MuseGlimmerForConditionalGeneration`, con soporte de entrada de imagen y texto y salida de texto, segun el pipeline declarado `image-text-to-text`. El autor no detalla la composicion interna (atencion, capas, mecanismos de vision) ni la longitud de contexto, y remite a la guia de inicio del modelo base para las opciones de runtime. Los pesos distribuidos son la release BF16 en safetensors, formada por dos shards, el indice, el tokenizador, la configuracion del procesador y la plantilla de chat, que deben mantenerse juntos.

El entrenamiento es un LoRA sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B` cuyos adaptadores se fusionaron despues. Se utilizo un subconjunto solo de texto de `dartags/danbooru-2408-blind-captions`, donde cada ejemplo emparejaba una descripcion de escena en ingles (`summary_en`) o en japones (`summary_ja`) con una linea de etiquetas Danbooru en ingles con formato A1111. El muestreo priorizo etiquetas raras y se conservo el 2 % de las conversaciones convertidas. Se entreno durante una epoca sobre 250.810 ejemplos y se reservaron 2.554 ejemplos para validacion. No se documenta el uso de RLHF, DPO ni cantidades de tokens. El ajuste anade ademas una instruccion de sistema personalizada que prioriza las peticiones del usuario.

## Capacidades

- Generacion de etiquetas de prompt positivo para AUTOMATIC1111 a partir de una descripcion textual en una linea, con separacion por comas.
- Conversion de escenas descritas en chino tradicional a etiquetas en ingles.
- Generacion de etiquetas a partir de una imagen de referencia cuando se usa en un chat con vision activada.
- Etiquetado de escena y objetos: sujeto, ropa, entorno, iluminacion, reflejos, mobiliario y localizacion geografica (por ejemplo, `tokyo (city)`, `taipei`).
- Reconocimiento implicito de escenas sin personas mediante etiquetas como `no humans` cuando la descripcion lo indica.
- Capacidad conversacional general heredada del modelo base, orientada al dialogo de un turno por instruccion.
- Generacion de etiquetas de Danbooru para personajes (por ejemplo, `1girl`, `solo`), ropa (`yellow raincoat`), objetos (`red umbrella`, `bicycle`) y ambiente (`night`, `rain`, `puddle`).
- No tiene capacidades de audio, tool calling, ni agentes documentadas en la informacion disponible.

## Casos de uso

- Generacion de prompts desde texto para Stable Diffusion: el modelo recibe una descripcion en ingles o chino y devuelve una linea de etiquetas Danbooru formateadas para A1111, lo que reduce el trabajo manual de traducir una idea a vocabulario de entrenamiento.
- Copias de seguridad de prompts de imagenes: con imagenes de referencia en un chat con soporte de vision, el modelo produce etiquetas de los detalles visibles, utiles para documentar o reproducir aproximaciones de una generacion.
- Flujos de trabajo en A1111 automatizados: las etiquetas generadas se pueden pegar o insertar por script en el campo de prompt positivo antes de lanzar la generacion, integrar en plantillas de lotes o en un proceso de previsualizacion.
- Etiquetado de imagenes para conjuntos de datos Danbooru: el modelo sirve para crear captions de etiquetas en una linea a partir de imagenes de referencia, siguiendo el mismo formato que usan los datasets de entrenamiento de modelos de difusion.
- Soporte a usuarios bilingues: un autor que trabaja en chino tradicional puede escribir la escena y obtener las etiquetas en ingles, lo que evita traducciones manuales de vocabulario especifico de Danbooru.
- Prototipado de ideas en un cuaderno de prompts: la generacion de una primera version de etiquetas a partir de una descripcion permite iterar rapido sobre el prompt antes de invertir tiempo en la generacion de imagen.
- Preprocesado en pipelines de generacion: al devolver una unica linea de etiquetas, la salida se puede parsear y validar de forma sencilla, por ejemplo detectando etiquetas duplicadas o ausencias (`no humans`) antes de pasar el prompt a Stable Diffusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos en BF16: dos shards que suman 55,5 GiB en disco; para inferencia en precision completa se necesitan del orden de 60 GB de memoria de GPU (mas margen de activaciones), por lo que no cabe en GPUs de consumo sin cuantizar.
- En cuantizacion Q4_K_M, citada por el autor en Ollama 0.40.25, el modelo se ejecuta localmente; no se especifica la VRAM exacta, pero la reduccion frente a los 55,5 GiB de BF16 permite probabilidad de ejecucion en GPUs de 24 a 48 GB de VRAM, con menor margen.
- Para cargas de imagen se anade un proyector de vision (citado en F32 para el ejemplo de la taza), lo que incrementa los requisitos de memoria.
- GPUs recomendadas: para BF16, GPUs de centro de datos como A100 80 GB, H100 80 GB o equivalentes; para cuantizacion, RTX 4090 (24 GB) o superiores, aunque el autor no publica cifras de latencia ni throughput.
- Opciones de despliegue: segun la model card, el modelo se uso en Ollama 0.40.25 con la conversion Q4_K_M; el repositorio indica `transformers` como libreria y recomienda un runtime con soporte de Muse Glimmer 1.5. No se mencionan vLLM, llama.cpp, TGI ni otras opciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sss22213/Muse-Glimmer-1.5-30B-A1111-ArtTagForge | 29.776.626.688 | No disponible | Generacion de etiquetas A1111 a partir de texto o imagen | Apache 2.0 | Hugging Face (0 descargas, 0 likes a 27-12-2026) |
| meta-models/Muse-Glimmer-1.5-30B | No disponible | No disponible | Modelo base multimodal de imagen-texto a texto | No disponible (con politica de uso propia) | Hugging Face |
| Modelos de etiquetado Danbooru (por ejemplo, variantes de WD-Tagger) | No disponible | No disponible | Etiquetado de imagenes a etiquetas Danbooru | No disponible | No disponible en la informacion proporcionada |

El unico comparable con datos confirmados es el modelo base de Meta, del que este ajuste hereda arquitectura y peso. No se ha dispuesto de cifras de otros modelos de la misma categoria para una comparacion cuantitativa.

## Limitaciones y advertencias

- Los ejemplos de la model card muestran omisiones: el modelo descarta detalles de encuadre (`medium shot`), el color de la luz (`blue neon`) y la vista (`low angle`); conviene revisar y editar las etiquetas antes de usarlas.
- Las etiquetas generadas pueden no reproducir exactamente la escena: el modelo admitio `metal gate` en ingles y `blue gate` en chino para la misma descripcion, y las etiquetas no recuperan prompt original, seed ni checkpoint.
- Al ser una adaptacion independiente con LoRA fusionado y plantilla de sistema personalizada, los resultados de evaluacion del modelo base no se trasladan necesariamente a esta version; el autor recomienda revisar la plantilla de chat y evaluar antes de usar en produccion.
- La salida puede contener etiquetas duplicadas, ausentes o sujetos adicionales; el propio autor recomienda comprobarlas.
- El mismo conjunto de etiquetas se interpreta de forma distinta segun el checkpoint de Stable Diffusion, por lo que no existe una correspondencia univoca entre etiquetas y resultado visual.
- Solo se documentan los idiomas ingles y chino; no se indica soporte de espanol en la entrada.
- No se dispone de longitud de contexto, benchmarks ni detalles de sesgos; sin ellos no se puede valorar el comportamiento en conversaciones largas ni la equidad en la generacion de etiquetas sobre personas.
- La licencia del ajuste es Apache 2.0, pero el modelo base tiene una politica de uso propia que debe revisarse antes de uso comercial.
- La publicacion es muy reciente (26-12-2026) y no tiene descargas ni likes, por lo que no hay evidencia comunitaria de calidad ni de estabilidad.
- Los pesos BF16 pueden producir salidas distintas de los ejemplos obtenidos con la cuantizacion Q4_K_M.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sss22213/Muse-Glimmer-1.5-30B-A1111-ArtTagForge
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Politica de uso del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Dataset de entrenamiento: https://huggingface.co/datasets/dartags/danbooru-2408-blind-captions
- Licencia Apache 2.0: https://huggingface.co/sss22213/Muse-Glimmer-1.5-30B-A1111-ArtTagForge/blob/main/LICENSE
