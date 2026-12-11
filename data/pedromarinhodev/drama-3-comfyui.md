# PedroMarinhoDev/Drama-3-ComfyUI

## Resumen

Drama 3 es un modelo de texto a voz (TTS) de 35B parámetros desarrollado por Fish Audio, distribuido en formato compatible con los nodos nativos de ComfyUI a través del repositorio `PedroMarinhoDev/Drama-3-ComfyUI`. El modelo clona voces a partir de unos pocos segundos de audio, interpreta diálogos con hasta 16 hablantes distintos y sigue indicaciones interpretativas escritas en el propio texto, como `[sighs]` o `[deadpan]`. Esta ficha cubre la redistribución cuantizada del modelo base `fishaudio/drama-3`, no el modelo original.

La relevancia de esta versión concreta reside en el empaquetado: el repositorio ofrece cuatro ficheros únicos que contienen el modelo completo, diferenciados por el formato de almacenamiento de los expertos enrutados (que representan el 90% de los parámetros), más un fichero de códec separado. Esto permite ejecutar un modelo de 35B en tarjetas NVIDIA desde 8 GB de VRAM, algo inviable con los pesos originales en bf16.

La actualización de noviembre de 2026, alineada con los pesos de Fish Audio del 29 de octubre de 2026, corrige problemas de estabilidad en la generación: de 120 tomas de prueba, las completas pasan de 69 a 108 y las tomas que quedaban en silencio caen de 48 a 1. El modelo está publicado bajo la Fish Audio Community License, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); los expertos enrutados constituyen el 90% de los parametros |
| Parametros totales | 35B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 en expertos con resto en bf16; INT8 en expertos con resto en bf16; W6A8 en expertos con resto en bf16; W4A8 en expertos con resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Fish Audio Community License (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (ficheros unicos para ComfyUI) y codec safetensors separado de 1,6 GB |
| Tamano del repositorio | 270,6 GB |
| Pipeline | text-to-speech |
| Modelo base | fishaudio/drama-3 (relacion: quantized) |

## Arquitectura y entrenamiento

Drama 3 es un modelo de texto a voz de 35B parámetros con arquitectura de mezcla de expertos. La práctica totalidad de la capacidad paramétrica reside en los expertos enrutados, que representan aproximadamente el 90% del total. La distribución de este repositorio no modifica la arquitectura, sino únicamente la precisión con la que se almacenan esos expertos: FP8, INT8, W6A8 y W4A8, siempre manteniendo el resto de componentes en bf16. El códec de audio se distribuye por separado (1,6 GB) y es común a los cuatro ficheros de modelo.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de RLHF o DPO. La model card del repositorio redistribuido no detalla el proceso de entrenamiento del modelo base. La innovación técnica destacable de esta distribución es la capacidad de mantener los expertos en memoria del sistema mientras el resto del modelo reside en VRAM, con velocidades medidas en una RTX 4090 que van de 2,7× tiempo real (FP8 en 24 GB) a 3,8× (W4A8 en 24 GB). La versión W4A8 alcanza 1,0× tiempo real en 8 GB con la tarjeta parcialmente ocupada por otro proceso.

## Capacidades

- Síntesis de voz a partir de texto con calidad de narración e interpretación.
- Clonación de voz a partir de unos pocos segundos de audio de referencia.
- Diálogo con hasta 16 hablantes distintos en una misma generación, delimitados mediante etiquetas como `<|speaker:0|>` y `<|speaker:1|>`.
- Control interpretativo mediante indicaciones escritas en el texto: `[sighs]`, `[chuckles]`, `[deadpan]`, `[suspicious]`, `[laughing]`, `[lowering his voice, confidential]`, `[triumphant]`, `[pause]`, entre otras.
- Generación de voces inventadas por el propio modelo, además de la clonación de voces reales.
- Integración con ComfyUI mediante nodos nativos del proyecto ComfyUI-Drama3.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni procesamiento de visión o audio de entrada más allá de la referencia de voz para clonación.

## Casos de uso

- Audiolibros y ficción sonora: el modelo interpreta indicaciones como `[sighs]` o `[lowering his voice, confidential]` insertadas en el texto, lo que permite generar narraciones con matices interpretativos sin edición manual posterior de cada fragmento.
- Podcasts y diálogos dramatizados: con soporte para hasta 16 hablantes y etiquetas de turno, se puede generar un episodio completo con voces clonadas distintas y cambios de registro por intervención.
- Doblaje y localización de contenido: la clonación de voz a partir de pocos segundos permite mantener la identidad vocal de un narrador original en nuevas versiones de guion, útil en documentales y material formativo.
- Prototipado de personajes para videojuegos: los nodos de ComfyUI permiten iterar sobre guiones con direcciones interpretativas dentro de un flujo de trabajo visual, generando tomas de prueba rápidas antes de la grabación definitiva.
- Accesibilidad y lectura en voz alta: la ventana de contexto no está documentada, pero el modelo puede narrar textos extensos por tramos con una voz clonada consistente, manteniendo el timbre entre fragmentos.
- Contenido formativo y corporativo: generación de locuciones para cursos o presentaciones con una voz de marca clonada, ejecutable en tarjetas de 8 GB, lo que reduce el coste de infraestructura frente a alternativas de mayor VRAM.
- Investigación en síntesis de voz: los cuatro formatos de cuantización permiten estudiar el impacto de la precisión de los expertos en la calidad y estabilidad de la generación, con métricas de tomas completas y silencios publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento publicados son de velocidad y estabilidad, medidos en una RTX 4090 con los expertos en memoria del sistema:

| Fichero | Tamano | RAM del sistema | 24 GB | 12 GB | 8 GB |
|---|---|---|---|---|---|
| drama3_fp8experts_bf16 | 38,6 GB | ~48 GB | 2,7× | 1,0× | 0,6× |
| drama3_int8experts_bf16 | 38,7 GB | ~48 GB | 2,7× | 1,5× | 0,9× |
| drama3_w6a8experts_bf16 | 32,7 GB | ~40 GB | 3,2× | 1,3× | 0,7× |
| drama3_w4a8experts_bf16 | 24,6 GB | ~32 GB | 3,8× | 2,0× | 1,0× |

La velocidad se expresa en segundos de habla decodificados por segundo; 1,0× equivale a tiempo real. Las cifras de 12 GB y 8 GB se obtuvieron con el resto de la tarjeta ocupada por otro proceso. En estabilidad, sobre 120 tomas de prueba con las mismas semillas, la versión actual completa 108 frente a 69 de la anterior, y las tomas en silencio bajan de 48 a 1. Una historia de dos voces de diez minutos pasa de 225 s a 111 s de generación.

## Requisitos de hardware

- VRAM mínima: 8 GB con el fichero W4A8, según las pruebas del autor; 12 GB con INT8; 24 GB con FP8 para máximo rendimiento.
- RAM del sistema: ~32 GB con W4A8, ~40 GB con W6A8, ~48 GB con FP8 e INT8, ya que los expertos se mantienen en memoria del sistema.
- GPU recomendadas: RTX 4090 (24 GB) para el mejor rendimiento; tarjetas de 12 GB y 8 GB funcionan con los ficheros cuantizados, con la salvedad de que las pruebas se hicieron con la tarjeta parcialmente ocupada.
- Cabe en GPU de consumo: sí, desde una RTX 4090 hasta tarjetas de 8 GB con W4A8.
- Despliegue: nodos nativos de ComfyUI del proyecto ComfyUI-Drama3; es necesario actualizar los nodos antes de cargar los ficheros nuevos, ya que las versiones anteriores los rechazan con el error `unexpected ['line_head.weight']`.
- Almacenamiento: el repositorio completo ocupa 270,6 GB, aunque solo es necesario descargar un fichero de modelo (24,6 a 38,7 GB) más el códec (1,6 GB).
- Latencia y throughput: 3,8× tiempo real con W4A8 en 24 GB; 1,0× tiempo real con W4A8 en 8 GB y con FP8 en 12 GB.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base `fishaudio/drama-3` es la referencia directa, pero no se detallan sus especificaciones ni las de alternativas de la misma categoría (TTS con clonación de voz y control interpretativo). Los datos de parámetros, contexto, rendimiento y licencia de posibles competidores no están disponibles en la información consultada.

## Limitaciones y advertencias

- Licencia Fish Audio Community License: no es una licencia de código abierto estándar y establece condiciones específicas para uso comercial que deben revisarse en el fichero LICENSE antes de desplegar el modelo en producción.
- El repositorio es una redistribución cuantizada de un modelo de terceros; la responsabilidad sobre los pesos originales y sus condiciones recae en Fish Audio.
- No se documentan los idiomas soportados, por lo que no se puede garantizar calidad multilingüe ni confirmar el comportamiento en castellano.
- No se dispone de información sobre sesgos de género, acento, edad o etnia en las voces clonadas o generadas.
- Riesgo de alucinación acústica: el modelo puede generar vocalizaciones no solicitadas, silencios o artefactos; la propia model card reporta que 1 de cada 120 tomas de prueba quedaba en silencio tras la actualización.
- La clonación de voz plantea riesgos de suplantación de identidad y requiere consentimiento explícito de la persona cuya voz se clona; la model card cita únicamente voces de dominio público y corpus con licencia CC BY.
- Dependencia de versión: los ficheros nuevos exigen nodos actualizados de ComfyUI-Drama3; con nodos antiguos fallan al cargar.
- Los expertos residen en RAM del sistema, por lo que el rendimiento depende tanto de la VRAM como de la memoria y el ancho de banda del sistema.
- No hay datos publicados sobre latencia de primera respuesta, límites de longitud de texto de entrada ni comportamiento con guiones muy largos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PedroMarinhoDev/Drama-3-ComfyUI
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Repositorio de nodos ComfyUI-Drama3: https://github.com/PedroMarinhoDev/ComfyUI-Drama3
- Página de demostración: https://pedromarinhodev.github.io/ComfyUI-Drama3/
- Ficheros de la primera versión: https://huggingface.co/PedroMarinhoDev/Drama-3-ComfyUI/tree/main/v1
- Corpus VCTK (CSTR, Universidad de Edimburgo): https://datashare.ed.ac.uk/handle/10283/3443
- Película de dominio público citada en las muestras: https://archive.org/details/gov.dod.dimoc.29761
