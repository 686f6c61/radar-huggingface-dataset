# splatwoomy/couplet

## Resumen
Couplet es un repositorio de Hugging Face que agrupa dos modelos de generacion de poesia en ingles entrenados desde cero por el autor splatwoomy. El experimento compara dos aproximaciones generadas por asistentes de IA distintos: River, construido por "GPT 6.3 Astra" en modo persistent effort, y Poet, construido por "Claude Opus 5.6" en modo high effort, ambos a partir del mismo prompt ("write some poetry and train a 600k parameter model on it") y sobre el mismo hardware (AMD Radeon RX 7600).

Ambos son transformers autorregresivos diminutos de unos 600.000 parametros entrenados con datos poeticos escritos por los propios asistentes. River usa tokenizacion por palabras y signos (vocabulario de 987 tokens, 2 capas, 5 cabezas, anchura 160), mientras que Poet usa tokenizacion a nivel de caracter (alfabeto de 60 caracteres, 3 capas, 4 cabezas, anchura 128). Es relevante como caso de estudio reproducible de entrenamiento extremo a extremo en hardware de consumo, no como modelo de uso general.

No existe informacion sobre ventana de contexto en tokens de inferencia; el entrenamiento de Poet trabaja con ventanas de 256 caracteres sobre un flujo de 36.205 caracteres.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (encoder-decoder no; solo decoder), dos variantes independientes: River (token-level) y Poet (character-level) |
| Parametros totales | ~600.000 trainable (River: 600.000; Poet: 598.400) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en tokens; Poet entrenado con ventanas de 256 caracteres; River usa 987 tokens de vocabulario pero no se indica max_seq_len |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoints; repo de 0.0 GB segun Hugging Face) |

## Arquitectura y entrenamiento
River (rama de GPT 6.3 Astra, persistent effort) es un transformer de 2 capas, 5 cabezas y anchura 160, con vocabulario de 987 tokens que cubre palabras, puntuacion y saltos de linea. Los datos son 128 poemas escritos por el asistente (8 de validacion, 8 de test) mas 64 formas cortas variables que generan 1.456 variaciones nuevas por epoch. Se aplico un sesgo inicial de embeddings que acerca palabras relacionadas y una penalizacion debil hacia la media del grupo durante el entrenamiento. El mejor checkpoint corresponde al epoch 13 de 22 (loss medio minimo sobre los pools de validacion de libro y formas cortas), tras consumir 112 poemas de libro y 18.928 variaciones cortas distintas. Existe un segundo checkpoint River entrenado solo con el libro. El bucle completo de entrenamiento del checkpoint evaluado duro 30,22 s.

Poet (rama de Claude Opus 5.6, high effort) es un transformer de 3 capas, 4 cabezas y anchura 128, con alfabeto de 60 caracteres (letras, espacios, puntuacion y separadores). Se entrenan 98 poemas titulados en cuatro colecciones, con 10 reservados para validacion y 88 para entrenamiento; el flujo de 36.205 caracteres se muestrea en ventanas de 256 caracteres con reshuffle por batch. La loss de validacion minima se alcanzo en el paso 1.000 de 2.000 (1,4912), subiendo a 1,5315 al final mientras la loss de train seguia bajando; se incluyen ambos snapshots. El bucle completo duro 106 s. El shuffle original en Python no tenia semilla, por lo que no es reproducible exactamente.

No se documenta uso de RLHF, DPO ni tecnicas como decodificacion especulativa o atencion lineal. La innovacion principal es metodologica (comparacion sistematica de dos pipelines generados por asistentes) y, en River, el sesgo de embeddings por grupos semanticos.

## Capacidades
- Generacion de texto en ingles con formato de verso (saltos de linea y estrofas).
- River predice palabras y signos; Poet predice caracteres, lo que le permite inventar palabras y formas no presentes en el corpus.
- Muestreo con samplers propios (temperatura y semilla; semilla de ejemplo 878007874 en el par comparado).
- Completado de una apertura dada ("The first snow...").
- River soporta dos modos: libro y forma corta (short-form); Poet admite titulo neutral.
- Capacidades multilingues: no. Solo ingles.
- Tool calling, function calling, agentes, razonamiento multi-paso, vision, audio: no disponibles.
- Modo "thinking": no disponible; no se documenta etiquetas think.

## Casos de uso
- Estudio academico de entrenamiento de transformers desde cero: utilizar ambos scripts (astra/train.py y opus/train.py) como referencia didactica completa (corpus, bucle, seleccion de checkpoint) en un curso o laboratorio.
- Evaluacion de pipelines generados por asistentes de IA: reproducir el experimento con el mismo prompt y hardware para comparar "modelos construidos por LLM" frente a construcciones humanas.
- Inspeccion de sesgos de tokenizacion: comparar word-level (River) frente a character-level (Poet) en un mismo dominio (poesia) con tamanos casi identicos.
- Demostracion en GPU de consumo: ejecutar en una RX 7600 o equivalente sin cuantizacion, para mostrar el ciclo completo de inferencia en hardware consumer.
- Auditoria de repeticion vs invencion: usar el line audit y las muestras ciegas del repo para estudiar los tradeoffs de memorizacion (River reutiliza 18 de 29 lineas) frente a deriva gramatical (Poet).
- Benchmark sintetico de evaluacion por LLM-as-judge: emplear los pares anonimos y el protocolo de puntuacion 1-7 como plantilla para medir modelos diminutos en dominios especializados.
- Base para fine-tuning en otros generos literarios: arrancar de los pesos MIT (600k parametros) para haikus, coplas o versos cortos en ingles.

## Benchmarks y rendimiento
| Metrica | River | Poet |
|---|---|---|
| Parametros trainables | 600.000 | 598.400 |
| Loss de validacion minima | No se publica el valor numerico (epoch 13/22) | 1,4912 en paso 1.000 / 2.000 (1,5315 al final) |
| Tiempo de bucle de entrenamiento completo | 30,22 s | 106 s |
| Nota media (juez LLM, escala 1-7, 10 pares ciegos) | 5,1 / 7 | 1,4 / 7 |
| Rondas ganadas | 10 de 10 | 0 de 10 |
| Lineas que coinciden con linea de entrenamiento (excluyendo la primera) | 18 de 29 | 0 de 30 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de latencia/throughput de inferencia no estan publicados. El juez fue una sesion "GPT 6.3 Astra medium effort" sobre el propio par, lo que introduce sesgo de evaluador conocido.

## Requisitos de hardware
- VRAM: inferior a 100 MB para cualquiera de los dos modelos en fp32 (600k parametros). No hay cifras publicadas; la estimacion es trivial.
- GPU recomendadas: cualquier GPU discreta o integrada con PyTorch; el experimento original se ejecuto en una AMD Radeon RX 7600.
- Cabe en GPU de consumo: si, en practicamente todas (incluidas ROCm en RX 7600/7600 XT, NVIDIA RTX serie 20/30/40, o incluso CPU).
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI; los scripts son PyTorch puro. Dado el tamano y la ausencia de formato GGUF, la via natural es cargar con torch en Python.
- Latencia y throughput estimados: no disponibles. Con 600k parametros el coste dominante sera el bucle de muestreo en Python, no la GPU.
- Tiempo de entrenamiento de referencia: 30,22 s (River) y 106 s (Poet) en RX 7600; el experimento completo (incluyendo escritura de datos) consumio 39m 36s y 10m 04s respectivamente.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| splatwoomy/couplet - River | 600.000 | No disponible (training en poema) | 5,1/7 en 10 pares ciegos; 18/29 lineas memorizadas | MIT | Hugging Face + GitHub |
| splatwoomy/couplet - Poet | 598.400 | 256 caracteres en training | 1,4/7 en 10 pares ciegos; 0/30 coincidencias | MIT | Hugging Face + GitHub |
| Modelos tiny como TinyStories (no en info) | ~1-10M | ~512 tokens | No comparado | Variable | No aplica |
| Modelos comparables a nivel de calidad | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay comparativas frente a otros modelos de poesia o transformers diminutos en la informacion disponible.

## Limitaciones y advertencias
- Capacidad muy restringida: solo ingles, solo poesia, ventana corta y corpora de ~100 poemas; no es un modelo de uso general.
- River tiende a reutilizar lineas del entrenamiento (18 de 29 no primeras lineas coincidian con el corpus), por lo que muchas salidas son copias o casi copias.
- Poet genera palabras inventadas y frecuentes errores gramaticales; el juez LLM lo puntuo 1,4/7.
- El juez de evaluacion fue una sesion del mismo asistente que construyo River ("GPT 6.3 Astra", medium effort), lo que introduce sesgo de evaluador a favor de River.
- No hay evaluacion humana independiente publicada.
- El shuffle original del entrenamiento de Poet no tenia semilla: el reentrenamiento no es exactamente reproducible.
- El sesgo de embeddings de River hacia medias de grupo es una decision manual documentada que puede inducir asociaciones no deseadas.
- Licencia MIT permite uso comercial, pero la calidad y los riesgos de deriva gramatical hacen inviable el uso en produccion.
- Repo marcado como 0.0 GB en Hugging Face: conviene verificar el tamaño real de los checkpoints antes de descargar.
- No hay informacion sobre cuantizacion ni formatos GGUF; no se puede desplegar con llama.cpp u Ollama sin conversion.
- El modelo encaja en cualquier hardware, pero no se publican medidas de latencia ni throughput en inferencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/splatwoomy/couplet
- Repositorio GitHub: https://github.com/skysplatwoomy/couplet
- Decisiones de entrenamiento y graficas: https://github.com/skysplatwoomy/couplet/blob/main/experiment/decisions.md
- Muestras (veinte): https://github.com/skysplatwoomy/couplet/tree/main/experiment
- Investigacion sobre Poet: https://github.com/skysplatwoomy/couplet/tree/main/investigation
- Traza de Astra: https://huggingface.co/splatwoomy/couplet/blob/main/astra/trace.md
- Traza de Opus: https://huggingface.co/splatwoomy/couplet/blob/main/opus/trace.md
- Desglose de uso de tokens: https://huggingface.co/splatwoomy/couplet/blob/main/experiment/usage.md
- Conteo por llamada (CSV): https://huggingface.co/splatwoomy/couplet/resolve/main/experiment/calls.csv
- Pesos River: https://huggingface.co/splatwoomy/couplet/tree/main/astra
- Poemas fuente de River: https://huggingface.co/splatwoomy/couplet/blob/main/astra/tidebook.txt
- Splits de entrenamiento de River: https://huggingface.co/splatwoomy/couplet/tree/main/astra/data
- Trainer de River: https://huggingface.co/splatwoomy/couplet/blob/main/astra/train.py
- Historial de entrenamiento de River: https://huggingface.co/splatwoomy/couplet/blob/main/astra/metrics.json
- Pesos Poet: https://huggingface.co/splatwoomy/couplet/tree/main/opus
- Poemas originales de Poet: https://huggingface.co/splatwoomy/couplet/tree/main/opus/poems
- Split de entrenamiento de Poet: https://huggingface.co/splatwoomy/couplet/blob/main/opus/data/poems.jsonl
- Trainer de Poet: https://huggingface.co/splatwoomy/couplet/blob/main/opus/train.py
- Historial de entrenamiento de Poet: https://huggingface.co/splatwoomy/couplet/blob/main/opus/poet_history.json
- Lectura ciega: https://github.com/skysplatwoomy/couplet/blob/main/experiment/blind.md
- Auditoria de coincidencia de lineas: https://huggingface.co/splatwoomy/couplet/blob/main/experiment/line-overlap.json
- Diagrama de constructores: https://huggingface.co/splatwoomy/couplet/resolve/main/experiment/builders.svg
