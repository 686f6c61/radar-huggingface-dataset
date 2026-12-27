# Younicorn/opus-mt-ur-en-CT2

## Resumen

`opus-mt-ur-en-CT2` es una conversion a CTranslate2 del modelo de traduccion automatica `Helsinki-NLP/opus-mt-ur-en`, que traduce de urdu a ingles. Lo publica el usuario `Younicorn` el 26 de diciembre de 2026 como un repositorio que empaqueta dos variantes de pesos cuantizados (float16 e int8_float16) listas para inferencia con la libreria CTranslate2, orientadas a despliegue en produccion con GPU o CPU.

El modelo resuelve el caso de traduccion neuronal urdu-ingles en pipelines con requisitos de latencia y footprint reducidos: el directorio `int8_float16/` ocupa 82 MB y alcanza 113,3 frases por segundo en una RTX 4070 Ti, frente a los 78,0 frases por segundo de la variante float16 de 158 MB, con una caida de calidad minima medida en chrf (35,94 frente a 36,02 sobre fleurs-ur-en).

Es relevante porque CTranslate2 permite ejecutar el modelo original de Helsinki-NLP con cuantizacion int8 y aceleracion en GPU o CPU sin cambios en la arquitectura: las dos variantes del repositorio pueden cargarse con distintos tipos de computo en tiempo de carga. No se trata de un modelo entrenado desde cero, sino de una conversion del modelo original bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT, segun el modelo base Helsinki-NLP/opus-mt-ur-en) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 y int8_float16 (int8 cuantizado a 8 bits) |
| Idiomas soportados | urdu (ur) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (directorios `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo es una conversion de `Helsinki-NLP/opus-mt-ur-en`, un sistema de traduccion neuronal de la familia MarianMT/OPUS-MT entrenado por el grupo Helsinki-NLP para el par urdu-ingles. La arquitectura subyacente es un transformer encoder-decoder con mecanismo de atencion estandar, orientado a traduccion de secuencia a secuencia.

La contribucion de este repositorio no es el entrenamiento, sino la exportacion a CTranslate2 con cuantizacion a 8 bits (int8_float16) y float16. La model card no documenta composicion del dataset, numero de tokens de entrenamiento, uso de RLHF o DPO, ni innovaciones tecnicas del entrenamiento original. Los dos directorios incluidos exponen tipos de computo seleccionables en la carga: `float16/` admite float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este ultimo para CPUs Intel); `int8_float16/` se carga con los tipos int8.

## Capacidades

- Traduccion automatica unidireccional de urdu a ingles.
- Inferencia acelerada con CTranslate2 sobre GPU CUDA y CPU.
- Carga con multiple tipo de computo (float16, int8_float16, int8_float32, int8, float32, bfloat16, int16) segun la variante.
- Ejecucion de la variante `int8_float16` con la mitad del tamano de descarga (82 MB frente a 158 MB).
- El modelo base declara soporte unicamente para urdu e ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Traduccion de contenido web urdu a ingles: `int8_float16/` procesa 113,3 frases por segundo en una RTX 4070 Ti, lo que permite traducir articulos y noticias en lotes con bajo coste de memoria (409 MB por proceso).
- Localizacion de aplicaciones y documentacion: el modelo permite convertir cadenas de interfaz y manuales de urdu a ingles mediante un pipeline CTranslate2 integrado en un sistema de gestion de traducciones.
- Moderacion y analisis de contenido en redes sociales: al traducir publicaciones urdu a ingles se pueden aplicar clasificadores downstream entrenados solo en ingles.
- Soporte al cliente en entornos con usuarios urdus: integracion en un backend CTranslate2 para traducir consultas entrantes a ingles antes de pasarlas a un sistema de tickets o un LLM.
- Traduccion en entornos con recursos limitados: la variante float16 (158 MB) o int8_float16 (82 MB) cabe en CPU o GPU consumer, adecuada para despliegues on-premise sin GPU de datacenter.
- Procesamiento por lotes offline de corpus academicos: el throughput medido de 78 a 113 frases por segundo permite traducir conjuntos de datos de investigacion en minutos sobre una sola GPU.
- Normalizacion de texto para entrenamiento de modelos: generar pares paralizos urdu-ingles para modelos que solo disponen de datos en ingles.

## Benchmarks y rendimiento

| Variante | Tamano | Calidad (chrf, fleurs-ur-en) | Velocidad (GPU, RTX 4070 Ti) | Memoria | Tipos de computo soportados |
|---|---|---|---|---|---|
| float16/ | 158 MB | 36,02 | 78,0 frases/s | 409 MB | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 |
| int8_float16/ | 82 MB | 35,94 | 113,3 frases/s | 409 MB | int8 (int8_float16 y equivalentes) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las mediciones de la tabla se realizaron con CTranslate2 y CUDA en una NVIDIA RTX 4070 Ti (12 GB) con carga ligera.

## Requisitos de hardware

- VRAM estimada: la model card indica 409 MB de memoria por proceso con carga ligera para ambas variantes; un batch mayor incrementa el consumo.
- GPU recomendadas: cualquier GPU compatible con CUDA; la medicion publicada se hizo en una NVIDIA RTX 4070 Ti (12 GB).
- Cabe en GPU consumer: si, los pesos son de 82 a 158 MB y la huella de proceso observada es de 409 MB.
- Tambien ejecutable en CPU: la variante float16 admite tipos de computo de CPU (int16 en CPUs Intel); la model card indica que ambas variantes corren en CUDA y CPU.
- Opciones de despliegue: CTranslate2 (libreria nativa del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 78,0 frases/s en float16 y 113,3 frases/s en int8_float16 sobre RTX 4070 Ti; la latencia individual no se reporta.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Calidad (chrf, fleurs-ur-en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-ur-en-CT2 (esta ficha) | CTranslate2 float16 / int8_float16 | 158 MB / 82 MB | 36,02 / 35,94 | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ur-en | safetensors/transformers (modelo base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de traduccion urdu-ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia Apache 2.0 permite uso comercial y modificacion sin restricciones adicionales conocidas, siempre que se respeten las condiciones de atribucion y aviso de licencia de Apache 2.0.
- No se documentan sesgos del modelo en la model card; al tratarse de un modelo derivado de OPUS-MT, hereda los sesgos y errores del corpus original.
- Riesgo de alucinacion inherente a los modelos de traduccion neuronal, especialmente en nombres propios, terminologia especializada y textos fuera de dominio.
- Longitud de contexto no disponible: no hay datos sobre el limite de tokens de entrada del modelo base en la informacion proporcionada.
- Solo soporta urdu e ingles; no se ha validado para otros pares de idiomas.
- La variante `int8_float16/` solo admite tipos int8, por lo que no ofrece precision completa si se necesita mayor fidelidad numerica.
- Medido unicamente en una GPU (RTX 4070 Ti) y sobre un benchmark (fleurs-ur-en); el rendimiento en otros entornos no esta verificado.
- No se documentan pruebas de calidad en dominios distintos a fleurs; el chrf de 36 puede no reflejar el comportamiento en texto tecnico, legal o coloquial.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 26 de diciembre de 2026, por lo que su validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-ur-en-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ur-en
- Repositorio CTranslate2: no disponible en la informacion proporcionada
- Paper o blog asociado: no disponible en la informacion proporcionada
- Demos: no disponible en la informacion proporcionada
