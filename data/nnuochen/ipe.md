# nnuochen/IPE

## Resumen

IPE (Inverse Physics Engine for Video) es un modelo de vision por computador desarrollado por Nuo Chen y colaboradores (entre ellos Leonidas Guibas, Gordon Wetzstein y Zhiwen Fan) que estima propiedades fisicas de materiales directamente a partir de video real. En concreto, recupera mapas densos alineados por pixel de densidad, friccion y rigidez, sin necesidad de ajustar un simulador a cada escena. El modelo calcula, en un espacio latente compartido, el producto por celda entre un prior de apariencia y una verosimilitud cinematica, produciendo una posterior densa sobre las propiedades fisicas.

La relevancia del modelo reside en que sustituye el ajuste iterativo de un simulador (tipicamente lento y costoso) por una red feed-forward que infiere las propiedades fisicas en una sola pasada. Esto lo hace util para pipelines de vision, robotica y generacion de contenido donde se necesita reconstruir la fisica subyacente de una escena a partir de video.

El repositorio tiene un tamano de 3,8 GB y se distribuye bajo licencia Apache 2.0. Se apoya en modelos auxiliares descargados aparte: Wan 2.1 T2V 1.3B, Qwen3-VL 8B y SAM 2.1, que se obtienen de Hugging Face en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red feed-forward con prior de apariencia (regresion y classnet), verosimilitud cinematica (video transformer) y cabeza de fusion latente (product of experts) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje como funcion principal) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y .pt (checkpoints PyTorch) |

## Arquitectura y entrenamiento

IPE combina dos componentes principales en un espacio latente compartido. Por un lado, un prior de apariencia formado por una red de regresion (`appearance_regression.pt`) y una red de clasificacion (`appearance_classnet.pt`). Por otro, una verosimilitud cinematica implementada como video transformer (`likelihood/transformer/`) con una cabeza de fusion latente (`likelihood/poe.pt`). La prediccion final se obtiene como el producto por celda de ambos terminos, lo que da lugar a una posterior densa sobre densidad, friccion y rigidez. Se incluyen ademas tablas de busqueda (lookup tables) por propiedad en `lut/{density,friction,stiffness}.pt`.

El modelo es feed-forward: no ajusta un simulador por escena, a diferencia de los enfoques de fisica inversa clasicos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El pipeline declarado es video-to-video y depende de modelos auxiliares (Wan 2.1 T2V 1.3B, Qwen3-VL 8B y SAM 2.1) para tareas de generacion, vision-lenguaje y segmentacion.

## Capacidades

- Estimacion densa de propiedades fisicas (densidad, friccion y rigidez) alineada por pixel a partir de video real.
- Inferencia feed-forward en una sola pasada, sin ajuste de simulador por escena.
- Fusion multimodal en espacio latente mediante producto de expertos (apariencia y cinematica).
- Procesamiento de video como entrada (pipeline video-to-video).
- Integracion con modelos auxiliares: Wan 2.1 T2V 1.3B para generacion de video, Qwen3-VL 8B para comprension vision-lenguaje y SAM 2.1 para segmentacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Reconstruccion de propiedades fisicas en robotica: a partir de un video de una escena, IPE estima mapas de densidad, friccion y rigidez que pueden alimentar un simulador para planificacion de manipulacion, evitando el ajuste manual de parametros por objeto.
- Generacion de contenido 3D con fisica coherente: los mapas fisicos densos permiten condicionar simulaciones o motores de renderizado para que los objetos se comporten de forma realista al ser animados.
- Analisis de materiales en video industrial: inspeccion de procesos donde se necesita inferir rigidez o friccion aparente de objetos filmados, como control de calidad en fabricacion.
- Investigacion en fisica inversa: IPE sirve como linea base feed-forward para comparar contra metodos que ajustan simuladores, reduciendo el coste computacional del experimento.
- Datos de entrenamiento para modelos de mundo: los mapas de propiedades fisicas pueden usarse como etiquetas densas para entrenar modelos generativos que respeten la fisica.
- Previsualizacion en estudios de animacion y VFX: estimacion rapida de propiedades fisicas de objetos filmados para configurar simulaciones de cuerpos rigidos o deformables sin modelado manual.
- Segmentacion y analisis asistido por SAM 2.1 y Qwen3-VL: combinacion de la salida fisica de IPE con mascaras y descripciones semanticas para enriquecer la comprension de la escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 3,8 GB, a lo que hay que sumar los modelos auxiliares (Wan 2.1 T2V 1.3B, Qwen3-VL 8B y SAM 2.1), que elevan notablemente el consumo.
- GPU recomendadas: no disponible. Por el tamano de los modelos auxiliares (Qwen3-VL 8B en particular), se requiere una GPU con VRAM suficiente para cargar varios modelos a la vez; no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible. La combinacion de IPE con Qwen3-VL 8B y Wan 2.1 1.3B probablemente excede la VRAM de GPUs de consumo de gama media, pero no hay datos confirmados.
- Opciones de despliegue: el flujo oficial usa PyTorch y el repositorio de codigo (`phai-lab/IPE`), con descarga de pesos via `hf download`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de fisica inversa a partir de video con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo; al operar sobre video real, puede heredar sesgos de los datasets de entrenamiento no documentados.
- Riesgo de alucinacion en la estimacion de propiedades fisicas: al ser una prediccion densa por pixel, puede producir mapas fisicamente inconsistentes en escenas fuera de distribucion o con iluminacion y oclusiones atipicas.
- Dependencia de modelos auxiliares externos (Wan 2.1 T2V 1.3B, Qwen3-VL 8B y SAM 2.1), lo que anade requisitos de hardware, latencia y posibles restricciones de licencia de esos terceros.
- Limitaciones de contexto o idioma: no documentadas; el modelo no es linguistico, por lo que las capacidades multilingues no aplican.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos auxiliares descargados aparte.
- Caveat para produccion: el modelo es reciente (creado en diciembre de 2026) y cuenta con 0 descargas y 0 likes en Hugging Face, por lo que su validacion externa es practicamente nula. No se documentan tasas de error ni protocolos de evaluacion.
- El pipeline declarado es video-to-video, pero la tarea real es estimacion de propiedades fisicas; conviene revisar el codigo del repositorio para confirmar el formato exacto de entrada y salida.

## Enlaces

- Hugging Face: https://huggingface.co/nnuochen/IPE
- Pagina del proyecto: https://inverse-physics-engine.github.io
- Codigo: https://github.com/phai-lab/IPE
- Quick Start del codigo: https://github.com/phai-lab/IPE#quick-start
- Modelos auxiliares (descarga en primer uso): Wan 2.1 T2V 1.3B, Qwen3-VL 8B y SAM 2.1 en Hugging Face (sin enlaces directos en la informacion disponible)
