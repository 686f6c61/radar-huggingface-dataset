# rezuca/eikon-1.0

## Resumen

Eikon 1.0 es un adaptador LoRA para generacion y edicion de imagenes, publicado por Rezuca (Rishad Alam) bajo licencia Apache 2.0. Se construye sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B` de Black Forest Labs y se distribuye como pesos LoRA (`rank=16`, `lora_alpha=16`) que se cargan sobre el pipeline `Flux2KleinPipeline` de la libreria diffusers, funcionando tambien sobre la variante destilada `FLUX.2-klein-4B`.

El modelo anade un estilo propio identificado mediante la frase activadora `eikon style`, y esta pensado tanto para generacion texto-a-imagen como para edicion imagen-a-imagen. Su relevancia practica radica en el coste de entrenamiento extremadamente bajo: 200 pasos completados en 7 minutos y 21 segundos sobre una TPU v5e-1 de Google Colab (16 GiB de HBM, `bfloat16` nativo) mediante TorchTPU, con un 99.9% de aciertos en la cache de XLA.

El autor reporta ademas un flujo de verificacion de salida a 2K (`2688x1536`, aproximadamente 4.1 megapixeles) con reescalado TPU Real-ESRGAN, comprobacion NSFW con un clasificador aparte y metadatos PNG incrustados. El artefacto no registra descargas ni valoraciones en el momento de la consulta (0 descargas, 0 likes), por lo que se trata de un lanzamiento muy reciente y sin adopcion publica aun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base de difusion `FLUX.2-klein-base-4B` (pipeline `Flux2KleinPipeline`) |
| Parametros totales | Del adaptador LoRA: `rank=16`, `lora_alpha=16` (parametro total del adaptador no disponible); el modelo base tiene 4B segun su nombre |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen; resolucion de entrenamiento 512x512, salida verificada 2688x1536) |
| Tipos de cuantizacion | No disponible; el adaptador se carga en `bfloat16` segun el ejemplo oficial |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con `REZUCA_NOTICE.md` y `RESPONSIBLE_USE.md` en el repositorio) |
| Formato de pesos | Pesos LoRA compatibles con diffusers (no se indica formato de safetensors, GGUF ni otro) |

## Arquitectura y entrenamiento

Eikon 1.0 no es un modelo completo, sino un adaptador LoRA de rango 16 (`lora_alpha=16`) montado sobre `black-forest-labs/FLUX.2-klein-base-4B`, un modelo de generacion de imagenes de 4B parametros de Black Forest Labs. El adaptador se carga sobre la tuberia `Flux2KleinPipeline` de diffusers y basicamente reestiliza la salida del modelo base; el autor indica que tambien funciona sobre la variante destilada `FLUX.2-klein-4B`, lo que permite inferencia con un numero muy bajo de pasos (en el ejemplo se usan 4 pasos con `guidance_scale=1.0`).

El entrenamiento se realizo en una TPU v5e-1 de Google Colab con 16 GiB de HBM, precision nativa `bfloat16`, imagenes de 512x512, tasa de aprendizaje 1e-4, y un total de 200 pasos completados en 7 minutos y 21 segundos. El autor destaca una tasa de aciertos de cache XLA del 99.9%. No se detalla la composicion del dataset de entrenamiento, el numero de imagenes ni si se aplicaron etapas de RLHF o de preferencias, dado que en un LoRA de difusion no es el procedimiento habitual.

El ejemplo oficial incluye un parche de compatibilidad sobre `torch.nn.functional.group_norm` que fuerza contiguidad de los tensores antes de ejecutar la normalizacion de grupo, un detalle relevante para despliegues que reproduzcan la tuberia. Tambien se menciona un flujo de verificacion que combina reescalado TPU Real-ESRGAN, clasificacion NSFW con `Falconsai/nsfw_image_detection` e incrustacion de metadatos PNG, con salida 2K en 91.1 segundos para texto-a-imagen y 99.6 segundos para imagen-a-imagen.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) sobre el pipeline `Flux2KleinPipeline`.
- Edicion de imagenes (image-to-image) manteniendo la estructura de entrada y aplicando el estilo del Adaptador.
- Estilizacion controlada mediante la frase activadora `eikon style`.
- Generacion a resoluciones altas: salida verificada de 2688x1536 (4.1 MP) con reescalado Real-ESRGAN en TPU.
- Compatibilidad con el modelo base estandar y con la variante destilada `FLUX.2-klein-4B`, que admite configuraciones de baja cantidad de pasos (4 pasos en el ejemplo).
- Integracion con diffusers y carga de pesos LoRA mediante `load_lora_weights`.
- No se documentan capacidades de tool calling, agentes, vision de entrada (VLM), audio ni modo de razonamiento; el artefacto es exclusivamente de imagen.
- No se documentan capacidades multilingues ni soporte de idiomas concretos en las indicaciones de texto.

## Casos de uso

- Generacion rapida de ilustraciones con estilo consistente: usando la frase `eikon style` en el prompt se obtiene una estetica uniforme, util para ilustraciones de blog, cabeceras o contenido editorial con poca configuracion.
- Edicion de imagenes de producto o paisaje: la variante image-to-image permite reestilizar una foto manteniendo la composicion en tareas como catalogos, mockups y ambientaciones.
- Prototipado visual en diseno de interfaces: con 4 pasos y `guidance_scale=1.0` sobre la variante destilada se pueden generar varias propuestas en poco tiempo para validar direccion artistica.
- Produccion editorial a 2K: el flujo reportado con reescalado TPU Real-ESRGAN entrega imagenes de 2688x1536 en menos de dos minutos, suficiente para portadas web o articulos sin pasar por herramientas externas de upscaling.
- Investigacion sobre LoRA en aceleradores TPU: el caso documentado (200 pasos en 7 minutos y 21 segundos con 99.9% de acierto en cache XLA) sirve como referencia reproducible para experimentos de fine-tuning ligero con TorchTPU.
- Filtrado seguro de salidas generativas: el ejemplo oficial encadena la generacion con el clasificador `Falconsai/nsfw_image_detection` y solo guarda la imagen si la puntuacion NSFW es inferior a 0.5, un patron exportable a pipelines de moderacion.
- Generacion de fondos y texturas en lote: al ser un adaptador pequeno sobre un base de 4B, puede montarse en servidores modestos para producir fondos repetibles con semilla fija (`manual_seed(42)` en el ejemplo) y metadatos PNG incrustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento reportados son tiempos de entrenamiento (7 minutos y 21 segundos para 200 pasos en TPU v5e-1) y de inferencia (91.1 segundos en texto-a-imagen y 99.6 segundos en imagen-a-imagen para salida 2688x1536 con reescalado, en el mismo hardware).

## Requisitos de hardware

- El adaptador LoRA es ligero (`rank=16`), pero la carga sobre el modelo base `FLUX.2-klein-base-4B` o `FLUX.2-klein-4B` exige memoria para un modelo de 4B; no se proporciona una estimacion concreta de VRAM en la informacion disponible.
- El ejemplo oficial usa `torch_dtype=torch.bfloat16` y activa `enable_model_cpu_offload()`, lo que permite ejecutar en GPUs con VRAM limitada descargando modulos a RAM de sistema.
- El entrenamiento de referencia se realizo en una TPU v5e-1 de Google Colab con 16 GiB de HBM, precision `bfloat16` y TorchTPU; no se indica equivalente GPU de referencia.
- El ejemplo usa el generador en CPU (`torch.Generator("cpu")`) y el clasificador NSFW en CPU (`device=-1`), lo que reduce la presion sobre la GPU.
- Opciones de despliegue documentadas: diffusers (`Flux2KleinPipeline`) y TorchTPU para el entrenamiento. No se documentan otras alternativas (llama.cpp, Ollama, TGI, vLLM) en la informacion disponible.
- Latencia y throughput reportados: 91.1 segundos para texto-a-imagen y 99.6 segundos para imagen-a-imagen a 2688x1536 con reescalado en TPU v5e-1; no hay cifras de throughput.
- No se confirma si cabe en GPUs de consumo como RTX 4090: no disponible. El uso de `enable_model_cpu_offload()` es la unica indicacion de que se contemplan entornos con menos VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de artefacto | Contexto / resolucion | Licencia | Notas |
|---|---|---|---|---|---|
| Eikon 1.0 | LoRA `rank=16` sobre base de 4B | Adaptador LoRA para diffusers | 512x512 en entrenamiento; salida verificada 2688x1536 | Apache 2.0 | Estilo `eikon style`, entrenado en TPU v5e-1 |
| FLUX.2-klein-base-4B | 4B | Modelo base completo | No disponible | Apache 2.0 segun el autor del adaptador | Modelo base original de Black Forest Labs; Eikon no esta afiliado ni avalado por ellos |
| FLUX.2-klein-4B | 4B | Variante destilada del base | No disponible | No disponible en la informacion proporcionada | Compatible segun el autor; admite 4 pasos con `guidance_scale=1.0` |

No se dispone de datos de otros adaptadores LoRA ni de terceros comparables en la informacion proporcionada; no se han publicado benchmarks que permitan comparar rentabilidad o calidad frente a alternativas.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base `black-forest-labs/FLUX.2-klein-base-4B` o `FLUX.2-klein-4B` y la tuberia de diffusers; solo no funciona por si mismo.
- El ejemplo oficial parchea `torch.nn.functional.group_norm` en tiempo de ejecucion. Si no se aplica, es posible que aparezcan errores o degradaciones en algunos entornos; conviene revisar ese parche en produccion.
- El autor incluye explicitamente una comprobacion NSFW con puntuacion mayor que 0.5 como descarte, lo que sugiere un riesgo de contenido sensible o inapropiado en algunas salidas; no se detallan tasas de falsos positivos ni de falsos negativos.
- No se documentan sesgos conocidos ni el idioma o alcance de la composicion del dataset de entrenamiento.
- Riesgo de alucinacion: como modelo de imagenes no aplica al texto, pero si a la fidelidad del estilo; no hay evaluacion objetiva publicada.
- La frase activadora `eikon style` es el unico control de estilo documentado; sin ella, el comportamiento del adaptador no esta descrito.
- El archivo incluye `REZUCA_NOTICE.md` y `RESPONSIBLE_USE.md`, que pueden contener condiciones adicionales; conviene leerlos antes de un despliegue comercial aunque la licencia declarada sea Apache 2.0.
- El modelo no esta afiliado ni respaldado por Black Forest Labs, lo que implica que no hay soporte oficial del fabricante del modelo base.
- Estado de adopcion: 0 descargas y 0 likes en el momento de la consulta, sin incidencias publicas ni comunidad documentada.
- La arquitectura del modelo base (`FLUX.2-klein`), los idiomas y los tipos de cuantizacion no estan documentados en la informacion disponible y limitan la planificacion de un despliegue productivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rezuca/eikon-1.0
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Clasificador NSFW usado en el ejemplo: https://huggingface.co/Falconsai/nsfw_image_detection
