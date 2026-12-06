# Tabahi/mbfa-cjk

## Resumen

mbfa-cjk es un codificador de fonemas y alineador forzado (forced aligner) basado en una CNN sin contexto, desarrollado por Tabahi como parte del proyecto p4mbfa, sucesor de CUPE (p3cupe). No es un modelo generativo ni un LLM: su funcion es, dada una senal de audio y una secuencia conocida de fonemas, determinar en que instante del audio empieza y termina cada fonema. Cubre el grupo linguistico cjk de standard_g2p, con mandarin (cmn) y cantonés (yue) como idiomas entrenados.

La peculiaridad tecnica principal es su caracter local: cada trama de 5 ms se clasifica usando como maximo 120 ms de audio (campo receptivo de 38,9 ms), de modo que el modelo no puede aprender la fonotactica de ningun idioma. Los limites entre fonemas se obtienen con un decodificador de Viterbi segmentai sobre la secuencia de fonemas conocida, refinado a precision sub-trama en el cruce de posteriores vecinas.

Con 14,7 millones de parametros y un peso de repositorio de 0,2 GB, es un modelo muy ligero orientado a tareas de anotacion fonetica, segmentacion y pipelines de sintesis de voz o evaluacion de pronunciacion. Su licencia AGPL-3.0 condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN sin contexto (codificador de fonemas por trama), tres cabezas: ph, phg, tone |
| Parametros totales | 14.717.339 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; campo receptivo de 38,9 ms y ventana maxima de 120 ms por trama de 5 ms |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | cmn (mandarin), yue (cantonés); otros miembros del grupo cjk podrian alinear, sin probar |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (model.safetensors); checkpoint de entrenamiento en formato pickle PyTorch Lightning (.ckpt) |

## Arquitectura y entrenamiento

El modelo es un codificador convolucional que clasifica cada trama de 5 ms a partir de un maximo de 120 ms de audio circundante. Dispone de tres cabezas: `ph`, con 54 etiquetas correspondientes a los tokens locales del grupo cjk (incluyendo `<blank>`, `SIL`, `noise` y `<unk>`); `phg`, con 15 grupos de fonemas dorados compartidos por todos los grupos linguisticos; y `tone`, con 22 valores de tono compartidos, entrenada sobre la capa tonal de este grupo. La decodificacion de fronteras se realiza con un decodificador de Viterbi segmentai sobre la secuencia de fonemas conocida, con refinamiento sub-trama.

Los datos de entrenamiento son FLEURS cjk, un total de 14,92 horas, con un nivel de ruido de 0,02. El checkpoint corresponde al experimento `mc02a`, epoca 9, seleccionado por `val_loss` sobre FLEURS (mejor de 30 epocas). El tronco y la cabeza `phg` provienen del modelo latin `ma02a` (epoca final), mientras que `ph_head` y `tone_head` se entrenaron desde cero. Las etiquetas son pronunciaciones de diccionario de standard_g2p (inventario dorado `9438371ed6dd`), no transcripciones foneticas de lo realmente pronunciado. Las metricas de validacion son `val_loss` 2,8302, `val_frame_acc` 0,4667 y `val_frame_acc_groups` 0,5797, aunque se calculan contra las propias alineaciones del modelo (no hay etiquetas de frontera fuera del ingles), por lo que miden autoconsistencia y no precision de fronteras.

## Capacidades

- Reconocimiento de fonemas por trama a partir de audio a 16 kHz mono.
- Alineacion forzada de una secuencia de fonemas conocida sobre una senal de audio, con marcas de inicio y fin en milisegundos.
- Segmentacion con precision sub-trama mediante decodificacion de Viterbi.
- Prediccion de grupos de fonemas (`phg`) y de valores tonales (`tone`), relevantes para lenguas tonales como el mandarin y el cantonés.
- Salida de log-posteriores por trama para las tres cabezas mediante `aligner.encode(wav)`.
- Multilingue dentro del grupo cjk (cmn, yue), con posibilidad teorica de alinear otros miembros del grupo mediante el mapeo de standard_g2p.
- No soporta generacion de texto, tool calling, agentes ni vision; no es un modelo conversacional.

## Casos de uso

- Anotacion fonetica de corpus de voz: dado un audio y su transcripcion fonemica generada con standard_g2p, el modelo devuelve los intervalos de cada fonema, lo que permite construir corpus alineados para entrenar sistemas TTS o ASR.
- Evaluacion de pronunciacion: comparando la alineacion forzada de la pronunciacion esperada con la senal real se pueden detectar desviaciones de duracion o segmentos mal pronunciados en aprendices de mandarin o cantonés.
- Pipeline de sintesis de voz (TTS): la alineacion a nivel de fonema y trama sirve para extraer duraciones y construir modelos acusticos o para validar la temporizacion de un sintetizador.
- Investigacion fonetica: al ser un modelo sin contexto, permite estudiar la senal acustica local de cada fonema sin que el modelo explote regularidades fonotacticas del idioma.
- Preprocesado para reconocimiento de voz: la segmentacion en fonemas puede alimentar etapas posteriores de un pipeline de ASR o de evaluacion de calidad.
- Analisis de tono en lenguas tonales: la cabeza `tone` permite extraer informacion tonal por trama, util en estudios de prosodia de mandarin y cantonés.
- Filtrado y control de calidad de datasets de voz: la alineacion forzada permite descartar clips cuya transcripcion no encaja con el audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos en la informacion disponible. Las unicas metricas reportadas son de validacion interna sobre FLEURS cjk:

| Metrica | Valor |
|---|---|
| val_loss | 2,8302 |
| val_frame_acc | 0,4667 |
| val_frame_acc_groups | 0,5797 |

Estas metricas se calculan contra las propias alineaciones del modelo, por lo que miden autoconsistencia y no precision de fronteras reales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 14,7 millones de parametros y el repositorio pesa 0,2 GB.
- Cabe en cualquier GPU de consumo, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090, e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas: no requiere GPU de datacenter; una GPU consumer moderna es mas que suficiente. A100 o H100 solo tendrian sentido para procesar grandes volumenes en paralelo.
- Opciones de despliegue: la libreria oficial `p4mbfa` (repositorio `bfa_models`), con carga via `MbfaAligner.from_pretrained`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Tipo | Parametros | Idiomas | Licencia |
|---|---|---|---|---|
| mbfa-cjk (Tabahi) | CNN de alineacion forzada | 14,7 M | cmn, yue | AGPL-3.0 |
| Montreal Forced Aligner (MFA) | Alineador GMM-HMM clasico | no disponible | multilingue con diccionarios | MIT |
| wav2vec2 / MMS (Meta) | Modelos acusticos auto-supervisados | cientos de millones | multilingue | MIT / CC-BY-NC segun variante |

No se han publicado comparaciones directas de precision de fronteras entre mbfa-cjk y estas alternativas en la informacion disponible.

## Limitaciones y advertencias

- Las metricas de validacion se calculan contra las propias alineaciones del modelo, no contra etiquetas de frontera humanas; la precision real de fronteras no esta cuantificada.
- Las etiquetas de entrenamiento son pronunciaciones de diccionario de standard_g2p, no transcripciones de lo realmente pronunciado; el modelo alinea lo que se espera decir, no necesariamente lo que se dijo.
- Solo se ha entrenado con 14,92 horas de FLEURS cjk; la cobertura de acentos, ruido y estilos de habla es limitada.
- Los idiomas validados son cmn y yue; otros miembros del grupo cjk podrian alinear pero no se han probado.
- No es un modelo generativo: no responde preguntas, no genera texto ni codigo, y no soporta tool calling.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si puede producir alineaciones incorrectas cuando la secuencia de fonemas no coincide con el audio.
- Licencia AGPL-3.0: el uso comercial exige cumplir las obligaciones de copyleft del software, lo que puede ser restrictivo para productos propietarios.
- El checkpoint de entrenamiento se distribuye como pickle de PyTorch Lightning; debe cargarse solo si se confia en el repositorio, por el riesgo de ejecucion de codigo arbitrario.
- No se documentan sesgos especificos, pero el corpus FLEURS puede introducir sesgos de dominio (lectura de frases, condiciones de estudio).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tabahi/mbfa-cjk
- Codigo de inferencia y entrenamiento (p4mbfa): https://github.com/tabahi/bfa_models
- Proyecto standard_g2p: https://github.com/tabahi/Standard-G2P
- Dataset de entrenamiento FLEURS: https://huggingface.co/datasets/google/fleurs
- DOI del modelo: 10.57967/hf/12104
