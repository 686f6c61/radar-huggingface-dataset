# swdq/manga-moss

## Resumen

manga-moss es un ajuste fino completo (full fine-tune) del transformer DiT de MOSS-Image-Base, un modelo de difusion texto-a-imagen desarrollado por el equipo OpenMOSS. El autor, identificado como swdq, ha reentrenado los 5.082 millones de parametros del transformer para una tarea muy concreta: generar paginas de manga en blanco y negro a partir de una descripcion de maquetacion en formato JSON, donde se especifican las cajas delimitadoras (bbox) de cada vineta y el contenido de cada una mediante capitulos descriptivos.

La relevancia de este modelo es metodologica: demuestra que es posible condicionar un modelo de difusion de proposito general mediante una representacion estructurada de la pagina (layout JSON) en lugar de un prompt de texto libre. El texto se pasa al pipeline tal cual, como una cadena JSON, y el modelo aprende a interpretar la jerarquia de vinetas, personajes y globos de dialogo. Es un checkpoint intermedio (step 1600, aproximadamente 0,35 epocas) y el propio autor advierte que la generacion de texto dentro de los globos aun no es correcta.

Se distribuye bajo licencia Apache-2.0, con pesos en safetensors y bf16, y un tamano de repositorio de 27,2 GB. El modelo incluye contenido para adultos, como indica la etiqueta `not-for-all-audiences`, y el dataset de entrenamiento contiene material explicito. No se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) sobre MOSS-Image-Base; text encoder Qwen3.5 y VAE congelados |
| Parametros totales | 5.082.308.624 (transformer entrenado; el pipeline completo incluye text encoder y VAE adicionales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF/FP8) |
| Idiomas soportados | no disponible (los capitulos del dataset estan en japones e ingles; el texto de los globos es japones) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers, pipeline `MOSSImagePipeline`) |

## Arquitectura y entrenamiento

El modelo parte de MOSS-Image-Base, cuyo componente generativo es un Diffusion Transformer de 5,1 mil millones de parametros. El ajuste fino afecta unicamente al transformer: el text encoder (Qwen3.5) y el VAE permanecen congelados. Los pesos se almacenan en bf16. La resolucion de entrenamiento es de aproximadamente 1 megapixel (por ejemplo, 1200x848, formato apaisado de pagina doble). Las coordenadas de las bbox se expresan en pixeles con origen en el centro de la imagen, en formato `[x0, y0, x1, y1]` y espacio `abs_centralized`.

El entrenamiento se realizo con una version modificada de KohakuMossTrainer sobre tres nodos DGX Spark en DDP, con un learning rate de 5e-5 (cosine, warmup de 500 pasos) y aproximadamente 24 paginas por paso. El checkpoint publicado corresponde al paso 1600, unas 38.000 paginas, lo que equivale a cerca de 0,35 epocas sobre un dataset de aproximadamente 108.000 paginas de manga tras eliminar duplicados. El dataset incluye contenido para adultos. No se documenta el uso de RLHF ni DPO; se trata de un ajuste supervisado sobre pares layout JSON - imagen.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por una descripcion estructurada de maquetacion (layout JSON) con vinetas, personajes y globos de dialogo.
- Dibujo de paginas de manga en blanco y negro con multiples vinetas y bordes finos, respetando el orden de lectura de derecha a izquierda y de arriba abajo.
- Interpretacion de capitulos descriptivos por vineta y por personaje, con etiquetas tipo danbooru (por ejemplo, `1girl`, `blush`, `school uniform`).
- Representacion de personajes recurrentes dentro de la misma pagina mediante entradas de tipo `character` con bbox propia.
- Generacion de globos de dialogo con texto vertical en japones (aunque el propio autor advierte que el texto aun no se renderiza correctamente).
- Control de metadatos de pagina: resumen, numero de pagina, numero de vinetas, rating y reparto.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento; es un modelo puramente generativo de imagenes.

## Casos de uso

- Prototipado de maquetacion de manga: un guionista puede describir la estructura de una pagina en JSON (vinetas, tamanos, orden de lectura) y obtener un borrador visual para iterar sobre la composicion antes de encargar el dibujo final. El modelo respeta las bbox proporcionadas.
- Generacion de storyboards para animacion o cine: a partir de una secuencia de layouts, producir viñetas en blanco y negro que sirvan como referencia de encuadre y blocking de personajes.
- Herramienta de asistencia para doujinshi: el modelo esta entrenado con material de este tipo y permite generar paginas completas con reparto recurrente descrito en el JSON, util para autores que quieran explorar variaciones de una escena.
- Investigacion en generacion condicionada por layout: sirve como caso de estudio de como un DiT de proposito general puede adaptarse a una representacion estructurada (JSON con bbox) mediante full fine-tune, con un coste de 38.000 paginas y tres nodos DGX Spark.
- Creacion de datasets sinteticos de manga: generar paginas con estructura controlada para entrenar otros modelos de deteccion de vinetas, OCR de globos o analisis de layout.
- Pruebas de pipelines de difusion con prompts no textuales: validar como se comporta `MOSSImagePipeline` cuando la entrada es una cadena JSON larga en lugar de un prompt convencional, util para ingenieria de pipelines en produccion.
- Exploracion artistica de composicion de pagina: estudiar como el modelo distribuye personajes y globos dentro de las bbox y que estilo de entintado aprende del dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del transformer en bf16 ocupan aproximadamente 10,2 GB (5,08 mil millones de parametros x 2 bytes). A ello hay que sumar el text encoder Qwen3.5 y el VAE, ademas de las activaciones durante el muestreo. Se estima un minimo de 24 GB de VRAM para inferencia en bf16 con resolucion de 1 MP; no se dispone de mediciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16. Para GPUs con menos VRAM seria necesario cuantizar, pero no se publican variantes cuantizadas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16, con margen ajustado; en RTX 3090 (24 GB) probablemente tambien, aunque no esta verificado. En GPUs de 16 GB o menos no cabria sin cuantizacion, que no esta disponible.
- Opciones de despliegue: `diffusers` con `MOSSImagePipeline` (requiere el archivo `pipeline_moss_image.py` del modelo base). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de difusion de este tipo.
- Latencia y throughput: no disponibles. El entrenamiento se realizo en tres DGX Spark con DDP, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manga-moss (swdq) | 5,08 B (transformer) | ~1 MP | Texto-a-imagen condicionado por layout JSON, manga B/N | Apache-2.0 | Hugging Face, checkpoint intermedio |
| MOSS-Image-Base (OpenMOSS) | 5,1 B (DiT) | ~1 MP | Texto-a-imagen general | Apache-2.0 | Hugging Face, modelo base |
| Stable Diffusion XL | 2,6 B (UNet) + encoders | 1024x1024 | Texto-a-imagen general | CreativeML Open RAIL++-M | Amplia disponibilidad, ecosistema maduro |
| FLUX.1 [dev] | 12 B | ~1 MP | Texto-a-imagen general | Non-commercial | Hugging Face, no comercial |

La comparacion con SDXL y FLUX.1 es orientativa en cuanto a categoria (texto-a-imagen de ~1 MP); no se dispone de datos de rendimiento comparativo para manga-moss. La diferencia clave es que manga-moss acepta una especificacion de layout estructurada, algo que los modelos generalistas no soportan de forma nativa.

## Limitaciones y advertencias

- Checkpoint intermedio: el autor indica que corresponde al paso 1600 (aproximadamente 0,35 epocas) y que el texto dentro de los globos de dialogo aun no se genera correctamente. No debe considerarse un modelo terminado.
- Contenido para adultos: el dataset de entrenamiento incluye material explicito y el modelo lleva la etiqueta `not-for-all-audiences`. Puede generar contenido sexual o violento de forma no solicitada.
- Sesgos: al entrenarse sobre un corpus de manga japones, probablemente reproduce sesgos de representacion de genero, cuerpo y etnicidad propios del medio; no se documenta ninguna mitigacion.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomia incorrecta, texto ilegible y layouts que no respetan exactamente las bbox solicitadas.
- Limitacion idiomatica: los capitulos y el texto de los globos estan en japones e ingles; no se documenta soporte para castellano ni otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el contenido generado puede infringir derechos de autor si reproduce personajes o estilos protegidos del dataset de entrenamiento; el usuario asume ese riesgo.
- Requisitos de VRAM elevados para ser un modelo de 5 B: al incluir text encoder y VAE, el pipeline completo no cabe en GPUs de 16 GB sin cuantizacion, que no esta publicada.
- Sin benchmarks: no hay datos objetivos de calidad que permitan evaluar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swdq/manga-moss
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repositorio del entrenador modificado: https://github.com/KohakuBlueleaf/KohakuMossTrainer
