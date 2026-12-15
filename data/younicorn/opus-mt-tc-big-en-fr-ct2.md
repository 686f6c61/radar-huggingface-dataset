# Younicorn/opus-mt-tc-big-en-fr-CT2

## Resumen

`Younicorn/opus-mt-tc-big-en-fr-CT2` es una conversión a CTranslate2 del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-en-fr`, publicado por el usuario Younicorn. El modelo original pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian (transformer encoder-decoder), y está especializado en la traducción de inglés a francés. La conversión a CTranslate2 busca reducir el tamaño de los pesos y acelerar la inferencia en GPU y CPU, manteniendo una calidad de traducción prácticamente idéntica al modelo original.

El repositorio incluye dos carpetas con precisiones distintas (`float16/` e `int8_float16/`), lo que permite elegir en tiempo de carga el tipo de cómputo según el hardware disponible. Con 467 MB en `float16` y 238 MB en `int8_float16`, es un modelo ligero que cabe en cualquier GPU de consumo actual y también puede ejecutarse en CPU. Es relevante para desarrolladores que necesitan un motor de traducción en-fr rápido, desplegable en local y con licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Marian / OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 |
| Idiomas soportados | ingles y frances (direccion en a fr) |
| Licencia | cc-by-4.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo subyacente, `Helsinki-NLP/opus-mt-tc-big-en-fr`, es un transformer encoder-decoder de la familia Marian, entrenado por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. La variante `tc-big` corresponde a un modelo de mayor capacidad dentro de la familia OPUS-MT, entrenado sobre corpus paralelos multilingues del proyecto OPUS. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion de este repositorio concreto es la conversion a CTranslate2, una libreria de inferencia optimizada que soporta cuantizacion int8 y float16, y que permite ejecutar el modelo tanto en CUDA como en CPU. El autor indica que cada carpeta almacena un modelo y que el tipo de computo se elige en el momento de la carga, de modo que un mismo artefacto puede servirse con distintas precisiones segun el hardware.

## Capacidades

- Traduccion automatica de ingles a frances, unica direccion soportada.
- Inferencia optimizada mediante CTranslate2, con soporte para CUDA y CPU.
- Seleccion de precision en tiempo de carga entre float16, bfloat16, int8 y float32.
- Procesamiento por lotes (batch) de frases, con throughput medido en frases por segundo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de vision, audio ni thinking mode.
- Capacidad multilingue limitada a la pareja en-fr.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de localizacion: el modelo puede integrarse en un flujo que reciba textos en ingles y genere versiones en frances, aprovechando su tamano reducido (238-467 MB) para desplegarse en contenedores ligeros junto al resto del pipeline.
- Servicio de traduccion en tiempo real en aplicaciones web: con 106-117 frases por segundo en una RTX 4070 Ti, es adecuado para traducir mensajes de chat o comentarios de usuarios con baja latencia.
- Traduccion por lotes de grandes volumenes de texto en CPU: la carpeta `int8_float16/` puede ejecutarse en CPU, lo que permite procesar corpus completos en servidores sin GPU dedicada.
- Generacion de subtitulos o transcripciones traducidas: al operar por frases y con alto throughput, puede encadenarse a un sistema de reconocimiento de voz para producir subtitulos en frances a partir de audio en ingles.
- Traduccion de correos y comunicaciones internas en herramientas corporativas: su licencia CC-BY-4.0 permite uso comercial, por lo que puede embeberse en productos SaaS sin restricciones de licencia adicionales.
- Prototipado rapido de sistemas de traduccion en entornos de investigacion: al ser una conversion CTranslate2 con dos precisiones preempaquetadas, permite comparar calidad y velocidad (chrf 63.91 frente a 63.66) sin reentrenar el modelo.
- Traduccion de catalogos de producto y fichas tecnicas: el modelo puede procesar lotes de descripciones en ingles y devolver las versiones en frances de forma automatizada.

## Benchmarks y rendimiento

Los datos de rendimiento proporcionados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, son los siguientes:

| Carpeta | Tamano | Ejecuta en | Calidad (WMT en-fr, chrf) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `float16/` | 467 MB | CUDA, CPU | 63.91 | 117.5 frases/s (GPU) | 1.145 MB |
| `int8_float16/` | 238 MB | CUDA, CPU | 63.66 | 106.7 frases/s (GPU) | 1.113 MB |

La diferencia de calidad entre ambas precisiones es de 0.25 puntos chrf, mientras que el tamano se reduce a la mitad en la version int8. La memoria indicada corresponde a una carga ligera; lotes mayores incrementan el consumo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en carga ligera, segun las mediciones del autor en una RTX 4070 Ti.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 2 GB de VRAM; el autor midio en una RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060 o superior, RTX 20/30/40, etc.) gracias a su tamano inferior a 500 MB.
- Opciones de despliegue: CTranslate2 (libreria nativa), con soporte CUDA y CPU; puede integrarse en servidores de traduccion propios o en frameworks que consuman CTranslate2.
- Latencia y throughput estimados: 117.5 frases/s con `float16/` y 106.7 frases/s con `int8_float16/` en GPU (RTX 4070 Ti), segun el autor.
- Ejecucion en CPU: soportada en ambas carpetas; la carpeta `float16/` admite ademas el tipo `int16` para CPUs Intel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-tc-big-en-fr-CT2` | no disponible | no disponible | chrf 63.91 (float16) / 63.66 (int8) | CC-BY-4.0 | Hugging Face (CTranslate2) |
| `Helsinki-NLP/opus-mt-tc-big-en-fr` | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face (modelo base) |
| Otros modelos OPUS-MT en-fr de la familia `opus-mt-en-fr` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas fuera de la familia OPUS-MT.

## Limitaciones y advertencias

- Solo traduce en la direccion ingles a frances; no soporta la direccion inversa ni otros pares de idiomas.
- No se dispone de informacion sobre sesgos conocidos del modelo base ni sobre su comportamiento en dominios especializados.
- Riesgo de alucinacion inherente a los modelos de traduccion neuronal, especialmente en frases ambiguas o terminologia tecnica fuera de dominio.
- La longitud de contexto no esta documentada en la informacion disponible; frases muy largas podrian requerir segmentacion previa.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribucion al autor y al modelo base.
- Es una conversion de terceros (Younicorn) del modelo original de Helsinki-NLP; conviene validar la calidad en el dominio concreto antes de usarla en produccion.
- Los datos de rendimiento provienen de una unica GPU (RTX 4070 Ti) y de una carga ligera; el throughput real dependera del hardware y del tamano de lote.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-tc-big-en-fr-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-fr
- Proyecto OPUS-MT (Helsinki-NLP): https://github.com/Helsinki-NLP/OPUS-MT
- CTranslate2: https://github.com/OpenNMT/CTranslate2
