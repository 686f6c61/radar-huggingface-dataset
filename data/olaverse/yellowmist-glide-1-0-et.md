# olaverse/YellowMIST-Glide-1.0-ET

## Resumen

YellowMIST-Glide-1.0-ET es un modelo diminuto de prediccion de siguiente palabra y autocompletado, disenado especificamente para teclados y cajas de texto en dispositivos. Lo desarrolla Olaverse y forma parte de la familia YellowMIST Glide, en la que cada modelo cubre una region o grupo de escritura concreto; esta variante cubre el grupo etiopico, con soporte para dos idiomas: amharico (`amh_Ethi`) y tigrina (`tir_Ethi`).

El modelo resuelve un problema muy concreto: los teclados de movil ofrecen un autocompletado deficiente en idiomas con alfabetos no latinos y pocos recursos digitales. Con aproximadamente 15,16 millones de parametros y un peso de unos 20 MB en formato int8 ONNX, el modelo esta pensado para ejecutarse en el propio dispositivo (CPU, via ONNX Runtime) con una latencia de unos 20 ms por sugerencia.

Arquitectonicamente es un decoder estilo GPT-2 de 8 capas, dimension 320, 5 cabezas de atencion y una ventana de contexto de 512 tokens, con tokenizador BPE a nivel de byte de 16.384 tokens. Se distribuye bajo licencia Apache 2.0 y esta integrado en la libreria `yellowmist` (Python, JavaScript y CLI), que gestiona la descarga, la seleccion de region por idioma y la calibracion por lengua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 (8 capas, d=320, 5 cabezas) |
| Parametros totales | 15.160.640 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 ONNX (recomendado para dispositivo) y fp32 ONNX |
| Idiomas soportados | amharico (`amh_Ethi`) y tigrina (`tir_Ethi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.int8.onnx`, `model.onnx`), PyTorch (`next.pt`), safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso de estilo GPT-2 con 8 capas, dimension oculta de 320 y 5 cabezas de atencion, lo que da un modelo de unos 15 millones de parametros. El tokenizador es un BPE a nivel de byte con un vocabulario de 16.384 tokens, adecuado para escrituras no latinas como la etiopica. La entrada al modelo es una secuencia que comienza con un token de idioma (formateado como `{label}` segun `config.json`) seguido del texto ya tecleado, y la salida son logits sobre el vocabulario en cada posicion; para la sugerencia se toma la ultima posicion.

La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. Si se indica que el modelo se ha evaluado sobre texto retenido que no solapa con el de entrenamiento (sin coincidencias de 13 palabras consecutivas) y que la libreria `yellowmist` anade logica adicional: finalizacion de la palabra a medio escribir mediante una busqueda en haz sobre las piezas que la componen, continuacion mientras el modelo mantiene confianza, respaldo a una lista de palabras con bigramas (`bigram/<label>.tsv.gz`) y aplicacion de los ajustes calibrados por idioma desde `calibration.json`. Existe ademas un cuaderno de ajuste fino para continuar el preentrenamiento y afinar el modelo con texto propio.

## Capacidades

- Prediccion de siguiente palabra y autocompletado de texto en amharico y tigrina.
- Finalizacion de palabras a medio escribir (busqueda en haz sobre las piezas del tokenizador).
- Continuacion de sugerencias mientras el modelo mantiene confianza, con umbral controlado por el parametro `eagerness` (0-1).
- Respaldo a lista de palabras y bigramas cuando el modelo no alcanza confianza suficiente.
- Ejecucion en dispositivo (on-device) sobre CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integracion mediante libreria en Python (`yellowmist`), JavaScript (`npm install yellowmist`) y linea de comandos (`yellowmist suggest`).
- Soporte multilingue limitado a dos idiomas del grupo etiopico, con token de idioma explicito.
- No dispone de tool calling, function calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Teclados de movil para amharico y tigrina: el modelo se integra en el teclado para sugerir la siguiente palabra mientras el usuario escribe, con unos 20 ms de latencia y ~20 MB de peso, lo que permite ejecutarlo en el propio telefono sin conexion.
- Autocompletado en cajas de texto de aplicaciones: cualquier campo de entrada en amharico o tigrina puede beneficiarse de sugerencias de siguiente palabra mediante la libreria `yellowmist`, que gestiona la calibracion por idioma.
- Finalizacion de palabras parciales: cuando el usuario ha tecleado solo parte de una palabra, el modelo completa la palabra mediante busqueda en haz sobre las piezas del tokenizador, util en escrituras con morfologia compleja.
- Reduccion de pulsaciones en escritura movil: segun YellowMIST-Bench, el modelo calibrado ahorra un 3,1 % de pulsaciones en amharico y un 2,4 % en tigrina, con un 60,7 % y un 51,2 % de acierto respectivamente, lo que se traduce en menos tecleo en dispositivos tactiles.
- Aplicaciones sin conexion en zonas con conectividad limitada: al ejecutarse en CPU via ONNX Runtime y pesar ~20 MB, el modelo funciona completamente offline en dispositivos de gama baja.
- Ajuste fino para dominios concretos: mediante el cuaderno de ajuste fino se puede adaptar el modelo a vocabulario especializado (por ejemplo, terminologia medica o legal en amharico) continuando el preentrenamiento con texto propio.
- Prototipado rapido con CLI: la orden `yellowmist suggest "texto" --lang amh_Ethi` permite probar el comportamiento del modelo sin escribir codigo, util para evaluar su idoneidad antes de integrarlo.

## Benchmarks y rendimiento

Resultados de YellowMIST-Bench (pista de siguiente palabra) sobre texto tecleado y texto retenido. La columna "default" corresponde a Glide con un umbral fijo de 0,4; "calibrated" a los ajustes enviados en `calibration.json`; "bigram" a la linea base de lista de palabras mas bigramas.

| Idioma | default (pulsaciones ahorradas) | calibrated (pulsaciones ahorradas) | calibrated (acierto) | bigram (pulsaciones ahorradas) | Usos |
|---|---|---|---|---|---|
| `amh_Ethi` | 1,3 % | 3,1 % | 60,7 % | 0,2 % | solo glide |
| `tir_Ethi` | 0,6 % | 2,4 % | 51,2 % | 0,4 % | glide + respaldo bigram |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de este tamano y proposito.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo corre en CPU. El peso int8 ONNX ocupa unos 20 MB y el fp32 es mayor, pero sigue siendo muy reducido.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Cualquier GPU moderna podria ejecutarlo, pero no es el escenario previsto.
- Cabe en cualquier GPU de consumo (e incluso en dispositivos moviles) por su tamano de ~15 M de parametros.
- Opciones de despliegue: ONNX Runtime (CPU) es la via principal; la libreria `yellowmist` (Python, JavaScript, CLI) envuelve la descarga, la seleccion de region y la calibracion. Tambien se puede usar el checkpoint PyTorch `next.pt` con la utilidad `ymkit.next`.
- Latencia y throughput estimados: aproximadamente 20 ms por sugerencia en dispositivo, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| YellowMIST-Glide-1.0-ET | 15,16 M | 512 | amh, tir | Apache 2.0 | ONNX, PyTorch, safetensors | Autocompletado on-device |
| Modelos de autocompletado genericos de teclado | no disponible | no disponible | multilingue (latino) | variable | variable | Autocompletado on-device |
| LLM generalistas pequenos (por ejemplo, <1 B) | cientos de millones | miles de tokens | multilingue | variable | safetensors, GGUF | Generacion de texto general |

No se dispone en la informacion proporcionada de una comparativa directa con otros modelos de autocompletado on-device para el grupo etiopico. La comparativa con LLM generalistas es solo orientativa: YellowMIST-Glide es ordenes de magnitud mas pequeno y esta especializado en una tarea concreta, por lo que no compite en capacidades generales de generacion.

## Limitaciones y advertencias

- Modelo muy especializado: solo predice siguiente palabra y autocompleta; no es un LLM general y no debe usarse para generacion libre, razonamiento o codigo.
- Cobertura linguistica limitada a dos idiomas (`amh_Ethi` y `tir_Ethi`); no soporta otros idiomas ni variantes fuera del grupo etiopico.
- Ventana de contexto corta (512 tokens), suficiente para autocompletado pero no para documentos largos.
- Riesgo de sugerencias incorrectas o poco naturales: el acierto calibrado es del 60,7 % en amharico y del 51,2 % en tigrina, por lo que una parte relevante de las sugerencias no coincide con lo que el usuario iba a escribir.
- El ahorro de pulsaciones es modesto (3,1 % y 2,4 % en calibrado), por lo que el beneficio practico depende del contexto de uso.
- Posibles sesgos derivados de los datos de entrenamiento no documentados en la model card; no se detalla la composicion del dataset ni los filtros aplicados.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento, no documentada.
- La calidad depende de la calibracion por idioma (`calibration.json`); usar el modelo sin la libreria `yellowmist` requiere replicar manualmente el token de idioma y la logica de respaldo.
- El modelo tiene muy pocas descargas (18) y ninguna valoracion en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-ET
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Cuaderno de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
