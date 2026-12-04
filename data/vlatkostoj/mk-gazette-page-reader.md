# vlatkostoj/mk-gazette-page-reader

## Resumen

mk-gazette page reader es un modelo vision-lenguaje de 2.213 millones de parametros especializado en transcribir linea a linea paginas impresas del Boletin Oficial de Macedonia del Norte (1945–2025), que combina texto en cirilico macedonio con pasajes en albanes y latin. Lo desarrolla vlatkostoj como componente del proyecto de codigo abierto mk-gazette, donde actua como uno de varios lectores independientes cuyo acuerdo mutuo permite calificar cada palabra del corpus. El modelo parte de Qwen/Qwen3.5-2B-Base y se obtiene mediante un adaptador LoRA de rango 16 entrenado sobre 7.480 paginas y posteriormente fusionado en los pesos base.

Su relevancia practica esta en la relacion entre precision y coste: sobre el conjunto de verdad del proyecto comete un 3,3% de palabras erroneas a 1,40 segundos de GPU por pagina en una NVIDIA L4, lo que equivale a 0,28 dolares por cada 1.000 paginas. Eso lo situa por debajo de lectores mucho mayores en coste, aunque por encima de dots.mocr (1,9%) o Qwen3-VL 235B (1,5%) en exactitud. La eficiencia se apoya en la arquitectura de su base, que mezcla atencion lineal con atencion completa y reduce la cache por secuencia, permitiendo mantener muchas paginas en vuelo simultaneamente.

El modelo esta pensado para un flujo de trabajo OCR en produccion sobre documentos historicos escaneados, con una escalera de reintentos documentada (mayor penalizacion por repeticion y division de la pagina en dos mitades) para los casos en que la salida se degrada. La licencia Apache-2.0 heredada de su base facilita el uso comercial, aunque el entrenamiento se realizo sobre material del Boletin Oficial y un 9,7% de los ejemplos provenian de paginas de anuncios que pueden nombrar a personas privadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje basado en Qwen3.5-2B-Base (mezcla de atencion lineal y atencion completa), con torre de vision congelada y adaptador LoRA fusionado |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor solo documenta inferencia en bf16 con vLLM y transformers) |
| Idiomas soportados | macedonio (cirilico), albanes; pasajes en latin dentro de las paginas |
| Licencia | Apache-2.0 (con la licencia y el aviso del modelo base Qwen/Qwen3.5-2B-Base) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen3.5-2B-Base, un transformer vision-lenguaje cuya innovacion principal es la mezcla de atencion lineal con atencion completa. Esa combinacion reduce la cache por secuencia y es la razon por la que una sola GPU L4 puede sostener muchas paginas en vuelo con vLLM. El ajuste se hizo con un adaptador LoRA de rango 16 y alpha 32, dropout 0,05, aplicado a todas las proyecciones de atencion, MLP y atencion lineal del modelo de lenguaje: 16,8 millones de parametros entrenables. La torre de vision permanecio congelada. Se entreno una epoca, 935 pasos, AdamW con tasa 1e-4 y 8 paginas por paso, durante 5,5 horas en una L4, y el adaptador se fusiono posteriormente en los pesos base.

Los datos de entrenamiento cubren 7.480 paginas: 5.610 escaneos reales y 1.870 paginas nativas digitales renderizadas con y sin dano de escaneo simulado. Las etiquetas son heterogeneas: 2.812 ejemplos (38%) son lecturas de Claude Haiku 5.5, 1.012 (14%) lecturas de otros modelos, 1.781 (24%) la capa OCR ABBYY propia del Boletin con correcciones de alta certeza, y 1.870 (25%) texto nativo digital exacto. Las paginas del conjunto de verdad, la mitad de test y los grupos reservados nunca se usaron en entrenamiento. El autor advierte que el proceso no es reproducible bit a bit (bf16 en GPU y un reinicio desde checkpoint); la receta esta en `mkgazette.train`. El 9,7% de los ejemplos (729) procedia de paginas de anuncios que pueden nombrar a personas privadas, por lo que la lista publicada de ejemplos (`train/page_reader/examples.parquet`) las excluye.

## Capacidades

- Transcripcion OCR de pagina completa linea a linea, respetando el orden de las lineas impresas.
- Manejo conjunto de cirilico macedonio, albanes y pasajes en latin tal como aparecen impresos en la misma pagina.
- Procesamiento de escaneos reales y de documentos nativos digitales renderizados, incluidos casos con dano de escaneo simulado.
- Entrada de imagen a texto con prompt fijo en ingles y turno del asistente abierto con un bloque de pensamiento vacio (etiquetas think), decodificacion codiciosa.
- Inferencia por lotes de muchas paginas simultaneas gracias a la cache reducida de su arquitectura base.
- Integracion con vLLM 0.33.0 y con transformers estandar.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso, agentes, audio ni modo de pensamiento extenso.

## Casos de uso

- Digitalizacion masiva de boletines oficiales historicos: el modelo transcribe pagina a pagina escaneos de 200 dpi en escala de grises, con un coste estimado de 0,28 dolares por 1.000 paginas en una L4, lo que hace viable procesar decadas de publicaciones.
- Construccion de corpus juridicos buscables: al convertir cada pagina en texto alineado por lineas, se pueden indexar decretos y leyes de 1945 a 2025 para busqueda y recuperacion documental.
- Control de calidad por consenso entre lectores: el modelo esta disenado para ejecutarse junto a otros lectores independientes dentro de mk-gazette, de modo que el acuerdo entre ellos califique cada palabra y senale las zonas dudosas.
- Procesamiento de documentos bilingues macedonio-albanes: su entrenamiento sobre pasajes en ambos idiomas y en latin lo hace adecuado para publicaciones oficiales que mezclan alfabetos en la misma pagina.
- Pipeline OCR con reintentos automaticos: los validadores de `mkgazette.validators` detectan bloques perdidos o bucles, y el lector reintenta con mayor penalizacion por repeticion o dividiendo la pagina en dos mitades, lo que permite montar un servicio desatendido sobre escaneos dificiles.
- Archivo y preservacion digital: la transcripcion linea a linea preserva la estructura visual del original, util para generar ediciones de texto fieles al impreso en proyectos de humanidades digitales.
- Extraccion de texto en entornos con GPU de gama media: al caber en una unica L4 y soportar 160 secuencias concurrentes con vLLM, se puede desplegar en infraestructura modesta frente a alternativas de mayor tamano.

## Benchmarks y rendimiento

Datos publicados por el autor sobre las paginas de benchmark del conjunto de verdad (ambas mitades). Se excluyen 39 palabras de verdad sin respuesta unica correcta.

| Lector | Palabras erroneas | Segundos de GPU por pagina | Dolares por 1.000 paginas |
|---|---|---|---|
| Este modelo (2B) | 3,3% | 1,40 | 0,28 |
| Variante propia de 4B (misma receta) | 2,9% | 2,70 | 0,54 |
| LightOnOCR-3 4B | 2,7% | 3,69 | 0,74 |
| dots.mocr | 1,9% | 7,50 | 1,50 |
| Qwen3-VL 235B (alojado) | 1,5% | no disponible | no disponible |
| Claude Haiku 5.5 (alojado) | 2,6% | no disponible | no disponible |

Las mediciones de tiempo corresponden a una NVIDIA L4 con vLLM 0.33.0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.213 millones de parametros en bf16 los pesos ocupan aproximadamente 4,4 GB, a los que se suma la cache de atencion y el procesamiento de imagen.
- GPU recomendadas: el autor valida el modelo en una NVIDIA L4 con vLLM 0.33.0; por tamano deberia caber en GPU de consumo con suficiente VRAM, aunque no se documentan pruebas en RTX 4090 u otras.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de pesos, pero la informacion disponible no incluye pruebas concretas.
- Opciones de despliegue: vLLM 0.33.0 (via el paquete `mkgazette` con el extra `page_reader`) y transformers estandar con decodificacion codiciosa.
- Latencia y throughput: 1,40 segundos de GPU por pagina en una L4; el lector se configura con `max_seqs=160` para mantener muchas paginas en vuelo.
- Requiere una GPU CUDA para la ruta de vLLM documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Palabras erroneas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mk-gazette page reader | 2,2B | no disponible | 3,3% | Apache-2.0 | Hugging Face, pesos abiertos |
| Variante propia de 4B | no disponible | no disponible | 2,9% | no disponible | no disponible |
| LightOnOCR-3 4B | 4B | no disponible | 2,7% | no disponible | no disponible |
| dots.mocr | no disponible | no disponible | 1,9% | no disponible | no disponible |
| Qwen3-VL 235B | 235B | no disponible | 1,5% | no disponible | alojado |
| Claude Haiku 5.5 | no disponible | no disponible | 2,6% | propietaria | alojado |

La comparativa se limita a los datos de exactitud y coste publicados por el autor; no hay informacion disponible sobre contexto, licencia ni formato de pesos de las alternativas.

## Limitaciones y advertencias

- Puntos debiles en escaneos reales con tablas densas: puede omitir un bloque completo o entrar en bucles de repeticion; los validadores mitigan la mayoria de estos casos mediante reintentos.
- La exactitud del 3,3% de palabras erroneas queda por detras de dots.mocr (1,9%), Qwen3-VL 235B (1,5%) y Claude Haiku 5.5 (2,6%) en el conjunto de verdad del proyecto.
- El prompt esta fijado en ingles y el modelo espera una unica pagina renderizada a 200 dpi en grises y enderezada; no se documenta robustez fuera de ese formato.
- Cobertura linguistica limitada a macedonio, albanes y pasajes en latin; no hay datos sobre otros idiomas.
- Riesgo de alucinacion y de sustituciones en zonas de baja calidad de escaneo, especialmente en tablas y anuncios.
- El 9,7% de los ejemplos de entrenamiento provenia de paginas de anuncios que pueden contener datos personales; la lista publicada de ejemplos los excluye, pero conviene revisar el tratamiento de datos personales en despliegues sobre ese tipo de paginas.
- Entrenamiento no reproducible bit a bit (bf16 en GPU y un reinicio desde checkpoint).
- La licencia Apache-2.0 queda sujeta a la licencia y el aviso del modelo base Qwen/Qwen3.5-2B-Base, que deben conservarse.
- Sin descargas ni valoraciones en Hugging Face en el momento de la consulta; no hay evidencia de uso independiente fuera del proyecto del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vlatkostoj/mk-gazette-page-reader
- Repositorio del proyecto mk-gazette: https://github.com/VlatkoStojkoski/mk-gazette
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Documentacion del lector de paginas: `docs/page-reader.md` dentro del repositorio mk-gazette
- Lista publicada de ejemplos de entrenamiento: `train/page_reader/examples.parquet` en el dataset del proyecto
