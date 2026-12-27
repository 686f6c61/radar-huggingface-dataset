# Younicorn/opus-mt-hi-en-CT2

## Resumen

opus-mt-hi-en-CT2 es una conversion a CTranslate2 del modelo de traduccion automatica Helsinki-NLP/opus-mt-hi-en, orientada a la traduccion de hindi a ingles. Lo publica el usuario Younicorn y se distribuye con dos carpetas de pesos preconvertidos: una en float16 y otra en int8_float16, con el tipo de computo seleccionable en tiempo de carga. El repositorio ocupa 0,2 GB y la licencia es Apache 2.0.

El modelo resuelve la traduccion neuronal de un solo par de idiomas (hi a en) con un coste de despliegue muy bajo: la variante int8 pesa 82 MB y la float16 157 MB, con un consumo de memoria de proceso de 409 MB y 473 MB respectivamente, medidos con CTranslate2 y CUDA sobre una RTX 4070 Ti. Es relevante para quien necesita traduccion hindi-ingles en produccion con latencia baja y sin dependencias de frameworks pesados, ya que CTranslate2 permite ejecutar en CPU o GPU con cuantizacion int8.

La model card reporta un chrf de 45,32 en fleurs-hi-en para float16 y 45,94 para int8_float16, con velocidades de 209,6 y 173,6 frases por segundo en GPU. No se proporcionan datos sobre numero de parametros, arquitectura interna ni composicion del dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Helsinki-NLP/opus-mt-hi-en, familia OPUS-MT; detalles internos no especificados) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (int16 para CPU Intel) |
| Idiomas soportados | Hindi (hi) como origen, ingles (en) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas float16 e int8_float16) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Helsinki-NLP/opus-mt-hi-en ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). El modelo es una conversion a CTranslate2 de ese checkpoint, con dos variantes almacenadas: float16 (157 MB) e int8_float16 (82 MB). Segun la model card, cada carpeta puede cargarse con distintos tipos de computo en el momento de la carga: float16 acepta float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este ultimo para CPU Intel), mientras que int8_float16 acepta los tipos int8.

No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Traduccion automatica de hindi a ingles (par unico hi a en).
- Ejecucion en CPU y GPU mediante CTranslate2 con CUDA.
- Seleccion del tipo de computo en tiempo de carga entre los formatos soportados por cada carpeta.
- Cuantizacion int8 con calidad medida (chrf 45,94 en fleurs-hi-en) cercana a la float16 (45,32).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de contenido editorial hindi a ingles: el modelo convierte articulos o documentos completos frase a frase con 173,6 frases/s en GPU usando la variante int8, adecuado para pipelines de publicacion masiva.
- Localizacion de sitios web y aplicaciones: integrado como paso de traduccion en el back-end, con 82 MB de pesos int8 y 409 MB de memoria de proceso, cabe en practicamente cualquier entorno de contenedores.
- Procesamiento de atencion al cliente en hindi: traduccion de mensajes entrantes a ingles para alimentar sistemas de clasificacion o agentes que operan en ingles, aprovechando la baja latencia de la variante float16 (209,6 frases/s).
- Normalizacion de corpus para entrenamiento de modelos: traducir grandes volumenes de texto hindi a ingles como preprocesado, con ejecucion en CPU mediante los tipos int8 o int16 sin necesidad de GPU.
- Traduccion en entornos con recursos limitados: la carpeta int8_float16 (82 MB) permite despliegue en servidores sin GPU o en dispositivos edge, con calidad chrf de 45,94 en fleurs-hi-en.
- Investigacion en traduccion automatica: servir como linea base cuantizada para comparar precisiones (float16 frente a int8) con las metricas reportadas en la model card.
- Procesamiento por lotes de documentos legales o administrativos en hindi: el modelo traduce por frases, por lo que se integra en pipelines de extraccion y analisis documental con throughput alto en GPU.

## Benchmarks y rendimiento

La model card incluye medidas de calidad y velocidad sobre una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, por carpeta y tipo de computo:

| Carpeta | Tamano | Ejecuta en | Calidad (fleurs-hi-en, chrf) | Velocidad | Memoria |
|---|---|---|---|---|---|
| float16/ | 157 MB | CUDA, CPU | 45,32 | 209,6 frases/s (GPU) | 473 MB |
| int8_float16/ | 82 MB | CUDA, CPU | 45,94 | 173,6 frases/s (GPU) | 409 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card advierte que la memoria medida corresponde a una carga ligera y que un lote mayor consume mas memoria.

## Requisitos de hardware

- VRAM estimada: no se especifica cifra de VRAM; la model card reporta memoria de proceso de 473 MB (float16) y 409 MB (int8_float16) con carga ligera, que aumentaria con lotes mayores.
- GPU recomendadas: la medicion oficial se realizo en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; por el tamano de los pesos (82-157 MB), cabe en cualquier GPU consumer con soporte CUDA, incluso en tarjetas de gama baja.
- Cabe en GPU consumer: si, con amplio margen; el modelo tambien ejecuta en CPU.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo, con CUDA y CPU); la model card no menciona otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 209,6 frases/s en GPU con float16 y 173,6 frases/s en GPU con int8_float16 (medidos en RTX 4070 Ti); no se reportan datos de latencia ni de throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-hi-en-CT2 | No disponible | No disponible | chrf 45,32 (float16) / 45,94 (int8) en fleurs-hi-en; 209,6 / 173,6 frases/s en RTX 4070 Ti | Apache 2.0 | Hugging Face, CTranslate2 |
| Helsinki-NLP/opus-mt-hi-en | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face (modelo base) |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la unica referencia es el modelo base Helsinki-NLP/opus-mt-hi-en, del que este repositorio es una conversion cuantizada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la informacion disponible; al ser un modelo de traduccion de OPUS-MT, puede heredar los sesgos del corpus de entrenamiento del modelo base, no detallado.
- Riesgo de alucinacion: no se cuantifica; como modelo de traduccion por frases, puede producir traducciones inexactas o inventadas en segmentos ambiguos o fuera de dominio.
- Limitaciones de idioma: solo traduce de hindi a ingles; no soporta direccion inversa ni otros idiomas.
- Limitaciones de contexto: no se especifica longitud maxima de contexto en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no obstante, deben cumplirse las obligaciones de atribucion y aviso de la licencia.
- Caveats para produccion: las metricas de memoria y velocidad corresponden a carga ligera y a una RTX 4070 Ti; con lotes mayores la memoria aumenta. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria. No se documenta el proceso de cuantizacion ni la validacion de la conversion frente al modelo base mas alla del chrf reportado.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-hi-en-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-hi-en
