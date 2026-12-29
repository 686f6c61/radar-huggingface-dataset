# sarkuruengti/karbinmt-english-to-karbi-v2

## Resumen
KarbiNMT v2 es un sistema experimental de traduccion automatica de ingles a karbi (codigo ISO `mjw`) desarrollado por Sarkuru Engti Kathar. No es un modelo neuronal puro: combina un modelo Marian fine-tuneado a partir de `Helsinki-NLP/opus-mt-en-mul` con un motor hibrido de memoria de traduccion, recuperacion aumentada (RAG), diccionarios y patrones aprobados por hablantes nativos.

El componente neuronal tiene 77.026.926 parametros y un tamano de repositorio de 0,3 GB en formato safetensors. La propuesta relevante es que el sistema permite ensenar traducciones locales mediante retroalimentacion aprobada (`suggest`/`approve`), sin reentrenar el modelo neuronal ni enviar datos al autor. El autor lo publica como release candidate experimental y advierte de que cargar unicamente los pesos con `MarianMTModel` omite el diccionario, las traducciones aprobadas, la recuperacion y los patrones, por lo que no reproduce el sistema completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT), con motor hibrido externo de memoria de traduccion y recuperacion |
| Parametros totales | 77.026.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) y karbi (`mjw`) |
| Licencia | No disponible (el modelo base incluido es Apache 2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El componente neuronal es un MarianMT derivado de `Helsinki-NLP/opus-mt-en-mul`, continuacion de KarbiNMT v1. Solo se fine-tunearon las dos ultimas capas del decoder con 930 ejemplos de replay y 70 variantes conversacionales aprobadas por hablantes, repetidas cuatro veces. La seleccion de epoca por perdida de validacion eligio la epoca 1 de 3. Los datos fuente incluyen frases candidatas de WMT, LDC-IL y colecciones de frases que requieren revision por hablantes.

Sobre el modelo neuronal, el sistema incorpora un motor de escritorio que da prioridad a aprobaciones exactas (gana la ultima aprobacion), recupera ejemplos alineados, aprende frases y orden de palabras cambiantes, preserva nombres y aplica traducciones parciales como respaldo. Un pequeno modelo de caracteres puntua candidatos competidores. La alternativa neuronal opcional (`translator.draft`) recupera hasta tres ejemplos compatibles, codifica sus tokens destino y mezcla estados del decoder cercanos en las probabilidades del siguiente token de Marian; si no hay ejemplo adecuado, se usa Marian solo. No se dispone de informacion sobre RLHF o DPO.

## Capacidades
- Traduccion de texto de ingles a karbi mediante un sistema hibrido (memoria de traduccion + recuperacion + modelo neuronal).
- Aprendizaje local a partir de retroalimentacion aprobada por hablantes (`suggest`, `pending`, `approve`), sin reentrenar Marian.
- Prioridad a traducciones exactas aprobadas; las aprobaciones exactas evitan la generacion.
- Recuperacion de ejemplos alineados y mezcla de estados del decoder en el borrador neuronal.
- Preservacion de nombres propios y uso de traducciones parciales.
- Ranking de candidatos con un modelo de caracteres.
- Generacion de borradores neuronales alternativos (`draft`) con recuperacion asistida.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso
- Traduccion asistida para hablantes de karbi: el motor da prioridad a frases aprobadas y usa el modelo neuronal como respaldo para entradas nuevas.
- Creacion de un glosario o memoria de traduccion versionada: `suggest` y `approve` permiten acumular traducciones revisadas en una base SQLite persistente.
- Revision linguistica colaborativa: el sistema muestra el metodo usado (`translator.details`) para que un hablante identifique si la salida vino de aprobacion, recuperacion o Marian.
- Investigacion sobre RAG en traduccion de lenguas de bajos recursos: la mezcla de estados del decoder con ejemplos recuperados es un mecanismo reproducible para experimentar.
- Prototipado democratico en entornos Colab: el cuaderno `KarbiNMT-v2.ipynb` permite probar traducciones con almacenamiento temporal.
- Preservacion y documentacion linguistica: el snapshot incluye 27 entradas aprobadas en texto legible que sirven como ejemplo de formato de memoria de traduccion.
- Evaluacion de la diferencia entre generacion pura y memoria de traduccion: comparar `translate` con `draft` y medir cuantas traducciones provienen de cada metodo.

## Benchmarks y rendimiento

| Metrica | KarbiNMT v2 | KarbiNMT v1 |
|---|---|---|
| chrF | 30,67 | 32,50 |
| BLEU | 2,68 | 3,57 |
| Coincidencias exactas | 0 | No disponible |

Evaluacion sobre 40 pares de frases reservados, con dos haces y sin recuperacion. El propio autor indica que la actualizacion neuronal no mejoro la generalizacion en esa muestra y que puede cambiar nombres e inventar significados. `parity.json` mide reproducibilidad y recuperacion de ejemplos almacenados, no precision linguistica.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Con 77 millones de parametros en safetensors (repo de 0,3 GB), la inferencia en fp32 o fp16 cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponibles en la informacion. Por tamano, el componente neuronal es ejecutable en CPU o en cualquier GPU moderna; el cuello de botella es el motor hibrido y la base SQLite.
- Cabe en GPU consumer: si, por el tamano de pesos; no hay cifras oficiales.
- Opciones de despliegue: `transformers` (solo componente neuronal via `MarianMTModel`), el cuaderno de Colab y el script `try_v2.py`. El widget estandar de Transformers no puede ejecutar el sistema hibrido completo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KarbiNMT v2 | 77.026.926 | en-mjw | No disponible | No disponible | Hugging Face, repo de 0,3 GB |
| Helsinki-NLP/opus-mt-en-mul | No disponible en esta ficha | multi a multi | No disponible | Apache 2.0 | Hugging Face |
| KarbiNMT v1 | No disponible | en-mjw | No disponible | No disponible | No disponible en esta ficha |

No se dispone de otros modelos comparables especificos de karbi en la informacion proporcionada.

## Limitaciones y advertencias
- Release candidate experimental: el autor solicita revision por hablantes y advierte de que ninguna traduccion esta garantizada como correcta.
- Cargar solo los pesos con `MarianMTModel` omite diccionario, aprobaciones, recuperacion y patrones; el sistema completo requiere la clase `KarbiNMT`.
- El widget estandar de Transformers no ejecuta el sistema hibrido.
- El modelo neuronal puede cambiar nombres e inventar significados; la memoria de traduccion puede recordar respuestas conocidas aunque el borrador neuronal sea erroneo.
- Vanilla benchmark bajo: 2,68 BLEU y 30,67 chrF en 40 frases; v2 rindio peor que v1 en la misma particion.
- La edicion portatil omitio el corpus fuente masivo y el glosario historico pendientes de permisos, por lo que entradas desconocidas pueden diferir de la edicion de escritorio completa.
- Los datos de entrenamiento incluyen frases candidatas que requieren revision de hablantes.
- La licencia del modelo no se indica en los metadatos; solo consta la licencia Apache 2.0 del modelo base upstream.
- El almacenamiento temporal (por ejemplo en Colab) puede perderse al terminar la sesion; las aprobaciones no se envian al autor ni reentrenan Marian.

## Enlaces
- Hugging Face: https://huggingface.co/sarkuruengti/karbinmt-english-to-karbi-v2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-mul
- No se han encontrado otros enlaces (papers, repos, demos) en la informacion disponible.
