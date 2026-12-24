# PegasusSpectra/Kroma-v0.3.1-turbo-OPD-diffusers

## Resumen

Kroma v0.3.1 Turbo-OPD en formato diffusers es una conversión del checkpoint recomendado del proyecto lodestones/Kroma, un modelo de generación de imágenes texto-a-imagen derivado de Krea/Krea-2. El repositorio, publicado por PegasusSpectra, empaqueta el transformador destilado junto con el codificador de texto, el VAE, el tokenizador y el planificador oficiales de Krea 2 en un pipeline autocontenido de tipo `Krea2Pipeline`, listo para cargarse en Unsloth Studio o en cualquier entorno compatible con diffusers.

La innovación principal es el método de destilación "on-policy" (OPD): en lugar de imitar al modelo profesor sobre una trayectoria fija de muestreo, el estudiante genera sus propias trayectorias y el profesor corrige exactamente en esos puntos. Según el autor de la conversión, esto permite reducir el número de pasos de inferencia a 8-12 sin incurrir en el "impuesto de destilación" habitual (colapso de modos, pérdida de detalle, prompts que dejan de funcionar).

El modelo tiene 12.820.073.036 parámetros en los pesos y el repositorio ocupa 35,7 GB, lo que lo sitúa en la categoría de los grandes modelos de difusión tipo transformer. Su relevancia actual radica en ofrecer una ruta sencilla para usar Kroma desde diffusers y Unsloth sin tener que ensamblar manualmente el pipeline ni remapear pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (Krea2Transformer2DModel) para generacion texto-a-imagen |
| Parametros totales | 12.820.073.036 |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | No disponible (es un modelo de generacion de imagenes, no de texto) |
| Tipos de cuantizacion | Pesos en BF16/FP32 segun tensor; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible (modelo texto-a-imagen; depende del codificador de texto de Krea 2) |
| Licencia | Krea 2 Community License (conversion sin derechos sobre los pesos base; el fine-tune Kroma upstream es MIT) |
| Formato de pesos | safetensors, layout diffusers (`Krea2Pipeline`) |

## Arquitectura y entrenamiento

El componente principal es un transformador de difusión compatible con `Krea2Transformer2DModel`, cuyo diseño proviene de Krea-2. Los pesos se obtuvieron mediante un remapeo de nombres desde el checkpoint original `kroma-v0.3.1-turbo-opd.safetensors` (nomenclatura estilo ComfyUI `blocks.N.*`) al layout diffusers (`transformer_blocks.N.*`), con redimensionado de las tablas de modulación por bloque de `(36864,)` a `(6, 6144)`. El autor de la conversión verificó el mapeo byte a byte contra los 430 tensores comparando los artefactos raw y diffusers de `unsloth/Krea-2-Raw`; los tipos por tensor (BF16/FP32) y el particionado de shards replican ese repositorio.

El entrenamiento de Kroma v0.3.1 se basa en destilación on-policy (OPD): el estudiante genera sus propias trayectorias y el profesor aplica correcciones en esos puntos concretos, de modo que el modelo destilado permanece dentro de la distribución del modelo original. El checkpoint está optimizado para un régimen de pocos pasos: 8-12 pasos de inferencia, CFG entre 1.0 y 1.5 y shift mu de 1.15. El codificador de texto y el VAE son los pesos oficiales sin modificar de Krea 2 procedentes de `unsloth/Krea-2-Raw`; el codificador de texto se reparticionó en shards únicamente por comodidad de tamaño de fichero, con contenidos idénticos a los originales.

## Capacidades

- Generacion de imagenes a partir de prompts textuales mediante `Krea2Pipeline`.
- Destilacion turbo: calidad mantenida con solo 8-12 pasos de muestreo.
- Inferencia con guidance reducido (CFG 1.0-1.5), lo que ahorra cómputo al evitar la doble pasada del CFG clásico.
- Pipeline completo y autocontenido: transformador, codificador de texto, VAE, tokenizador y planificador incluidos.
- Carga directa en Unsloth Studio y en cualquier entorno que admita pipelines diffusers.
- No se documentan capacidades de vision por entrada, audio, tool calling, agentes ni modo de razonamiento; no disponible.

## Casos de uso

- Generacion rapida de imagenes en entornos de prototipado: con 8-12 pasos y CFG 1.0-1.5, el modelo permite iterar sobre prompts con un coste de inferencia bajo en comparacion con un modelo no destilado.
- Integracion en Unsloth Studio: el formato diffusers estandarizado permite cargar el pipeline sin remapear pesos ni descargar componentes adicionales, lo que acelera la puesta en marcha.
- Pipelines de difusion en Python con la libreria diffusers: `Krea2Pipeline.from_pretrained` con `torch.bfloat16` en CUDA es un punto de entrada directo para scripts de generacion por lotes.
- Investigacion sobre destilacion on-policy: el checkpoint sirve como referencia reproducible para evaluar el comportamiento de la destilacion OPD frente a recetas offline.
- Generacion de ilustraciones y material visual para contenidos: el modelo cubre la tarea tipica texto-a-imagen de la familia Krea para activos de blog y presentaciones, sujeto a los terminos de la licencia comunitaria.
- Comparativas de calidad y velocidad entre checkpoints Kroma y Krea-2: al estar empaquetado en layout diffusers, se puede conmutar con los checkpoints raw de lodestones/Kroma o unsloth/Krea-2-Raw en el mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta ajustes de inferencia recomendados (8-12 pasos, CFG 1.0-1.5, shift 1.15), no metricas cuantitativas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: con 12,8 mil millones de parametros en BF16, los pesos ocupan aproximadamente 25,6 GB; a eso hay que sumar la memoria del codificador de texto, el VAE y las activaciones, por lo que se necesita una GPU de al menos 32 GB en BF16. No se proporcionan estimaciones oficiales de cuantizacion.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de workstation con 32 GB o mas (por ejemplo, RTX 6000 Ada / RTX PRO 6000). No disponible la confirmacion por parte del autor.
- GPU de consumo: no cabe en GPUs de consumo con 24 GB o menos en BF16 con el pipeline completo; las opciones dependerian de cuantizacion, que no esta documentada para este repositorio.
- Opciones de despliegue: diffusers con `Krea2Pipeline` (metodo documentado), Unsloth Studio (objetivo declarado de la conversion). vLLM, llama.cpp, Ollama y TGI no son aplicables por tratarse de un modelo de difusion, no de un modelo de lenguaje.
- Latencia y throughput: no disponibles; solo se conocen los ajustes recomendados de 8-12 pasos y CFG 1.0-1.5, que reducen el coste frente a muestreos de decenas de pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos recomendados | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kroma v0.3.1 Turbo-OPD (este repo) | 12.820.073.036 | 8-12, CFG 1.0-1.5 | No aplica (imagen) | Krea 2 Community License | diffusers, safetensors, Unsloth Studio |
| lodestones/Kroma | No disponible | No disponible | No aplica (imagen) | MIT (fine-tune upstream) | safetensors raw (ComfyUI) |
| unsloth/Krea-2-Raw | No disponible | No disponible (modelo base sin destilar) | No aplica (imagen) | Krea 2 Community License | diffusers y raw |
| Krea/Krea-2 | No disponible | No disponible (modelo base sin destilar) | No aplica (imagen) | Krea 2 Community License | pesos base oficiales |

La diferencia clave frente a Krea-2 y Krea-2-Raw es la destilacion turbo con OPD, que permite 8-12 pasos; frente al checkpoint raw de lodestones/Kroma, este repositorio aporta el formato diffusers con el remapeo de pesos verificado byte a byte y el pipeline completo autocontenido. Los datos de comparacion de rendimiento no estan disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Krea-2, hereda las caracteristicas del modelo base sin documentacion especifica aqui.
- Riesgo de alucinacion: no disponible como metrica; en modelos de difusion la cuestion relevante es la fidelidad al prompt, que no se cuantifica en la model card.
- Ajustes obligados: el checkpoint esta destilado para 8-12 pasos, CFG 1.0-1.5 y shift 1.15; usarlo fuera de ese rango puede degradar la calidad.
- Licencia: se aplica la Krea 2 Community License; la conversion no otorga derechos sobre los pesos base y el uso comercial requiere revisar `NOTICE` y los terminos de la licencia comunitaria. El fine-tune Kroma upstream es MIT, pero el modelo base condiciona el uso.
- Este repositorio solo publica el checkpoint Turbo-OPD; no incluye los checkpoints raw/base de Kroma, que deben obtenerse de lodestones/Kroma o unsloth/Krea-2-Raw.
- Requisitos de memoria elevados (12,8 mil millones de parametros, repo de 35,7 GB) que excluyen GPUs de consumo en BF16.
- No se documentan idiomas soportados ni capacidades textuales adicionales; el codificador de texto proviene de Krea 2 y su cobertura linguistica no esta detallada.
- Repositorio con 39 descargas y 1 like en el momento de la consulta: escasa validacion comunitaria del empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/PegasusSpectra/Kroma-v0.3.1-turbo-OPD-diffusers
- Checkpoint original: https://huggingface.co/lodestones/Kroma
- Base diffusers/raw de Krea-2: https://huggingface.co/unsloth/Krea-2-Raw
- Modelo base oficial: https://huggingface.co/Krea/Krea-2
