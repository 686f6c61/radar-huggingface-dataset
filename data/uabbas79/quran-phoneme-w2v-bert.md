# uabbas79/quran-phoneme-w2v-bert

## Resumen

`uabbas79/quran-phoneme-w2v-bert` es un modelo de reconocimiento automático del habla especializado en recitación del Corán (lectura Hafs 'an 'Asim) desarrollado por el usuario uabbas79. Se trata de un fine-tuning de `facebook/w2v-bert-2.0` con arquitectura `Wav2Vec2BertForCTC` (606 M de parámetros) que transcribe la recitación a una secuencia de 43 símbolos fonéticos, incluyendo vocales cortas, longitud vocálica y sukun, sin necesidad de conocer previamente la aleya.

Su relevancia radica en que no se limita a transcribir: detecta palabras recitadas de forma distinta a cualquiera de las lecturas legales (errores de tajweed), ya sea proporcionando la aleya o localizándola a partir del propio audio. El proyecto ha evolucionado mediante cabezales auxiliares (mid-layer head, second head, branch head) y comprobaciones opcionales de longitud de madd y ghunna, manteniendo un PER de test del 0,54 % y una tasa de recitaciones correctas marcadas erróneamente del 1,24 % (umbral 0,3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2BertForCTC (transformer con CTC) |
| Parametros totales | 605.722.475 (606 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio a 16 kHz mono; un frame de salida cada 40 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (recitacion coranica, Hafs 'an 'Asim) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/w2v-bert-2.0` y se ajusta con una cabeza CTC (`Wav2Vec2BertForCTC`) para predecir 43 símbolos fonéticos definidos en el vocabulario de `obadx/muaalem-model-v3_2` (`vocab.json`, con blank = `[PAD]` = 0). La entrada es audio mono a 16 kHz y la salida emite un frame cada 40 ms. Las vocales largas se representan como letra madd repetida (por ejemplo `َاا`).

El entrenamiento utiliza los datasets `obadx/muaalem-annotated-v3`, `tarteel-ai/tlog` y `fawazahmed0/quran-audio`. Sobre el modelo principal se añaden componentes auxiliares: `add_h1c/` y `add_h2p/` (fine-tunes para flags de vocal y longitud), `mid_head/` (6,3 M parámetros sobre capas intermedias), `rvc_head/` (6,3 M parámetros para distinguir errores reales de habla correcta), `reloc_head.json` (modelo logístico de 10 características para reubicar flags) y `branch_head/` (315 M parámetros, copia ajustada de las capas 13 a 24 del encoder). Las comprobaciones opcionales `--madd` y `--ghunna` no añaden pesos nuevos y se calculan a partir de la propia salida del modelo; desde v4.9.1 el umbral de ghunna depende del tipo de grabación (estudio o teléfono), seleccionado por un router lineal de 21 características espectrales.

## Capacidades

- Transcripción fonética de recitación coránica con vocales cortas, longitud vocálica y sukun.
- Detección de errores de tajweed comparando la recitación con las lecturas legales, con o sin aleya conocida.
- Localización automática de la aleya a partir del audio recitado (desde v4.3.2).
- Cabezales auxiliares para confirmar flags de vocal/longitud (`mid_head`), distinguir errores reales (`rvc_head`), reubicar flags (`reloc_head`) y una rama de segunda opinión (`branch_head`).
- Comprobación opcional de longitud de madd (`--madd`) y de ghunna en noon y meem mushaddad (`--ghunna`).
- Salida CTC con blank `[PAD]` y vocabulario de 43 fonemas.
- No dispone de tool calling, capacidades de agente ni multimodalidad más allá del audio de entrada.

## Casos de uso

- Corrección de recitación en aplicaciones de aprendizaje: el modelo transcribe la recitación del usuario y señala las palabras recitadas de forma distinta a las lecturas legales, permitiendo feedback inmediato sobre tajweed.
- Verificación automática en plataformas de audio coránico: dado un archivo de audio, el modelo localiza la aleya y comprueba si la recitación se ajusta a las lecturas legales antes de publicarla.
- Evaluación de calidad de grabaciones: la comprobación de madd y ghunna permite auditar si las vocales largas se mantienen 2 tiempos frente a 4 o más, y si la ghunna está presente en noon y meem mushaddad.
- Herramientas de alineación fonética: la salida CTC con frames cada 40 ms sirve para alinear texto y audio en corpus de recitación.
- Investigación en reconocimiento fonético del árabe: el modelo y sus cabezales auxiliares ofrecen una base para estudiar errores de pronunciación en un dominio acotado.
- Sistemas de búsqueda por audio en archivos coránicos: la localización automática de la aleya permite indexar grabaciones sin metadatos de texto.
- Control de calidad en pipelines de transcripción: el PER de test del 0,54 % y la tasa de falsos flags del 1,24 % lo hacen adecuado como filtro previo en producción con revisión humana.

## Benchmarks y rendimiento

| Version | Cambio principal | Test PER | Recitaciones marcadas erroneamente (umbral 0,3) |
|---|---|---|---|
| v4.9.1 | Umbral de ghunna segun tipo de grabacion | 0,54 % | 1,24 % |
| v4.9 | Comprobacion opcional de ghunna | 0,54 % | 1,24 % |
| v4.8 | Comprobacion opcional de madd | 0,54 % | 1,24 % |
| v4.7 | Rama de segunda opinion (`branch_head`) | 0,54 % | 1,24 % |
| v4.6 | Reubicacion de flags (`reloc_head`) | 0,54 % | 1,24 % |
| v4.5 | Segundo cabezal de respaldo (`rvc_head`) | 0,54 % | 1,24 % |
| v4.4 | Cabezal de capas intermedias (`mid_head`) | 0,54 % | 1,24 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 606 M de parametros en fp32 serian aproximadamente 2,4 GB de pesos, y en fp16/bf16 alrededor de 1,2 GB, mas overhead de activaciones.
- GPU recomendadas: no especificadas en la informacion disponible; el modelo menciona ejecucion en GPU cuando esta disponible para el scoring del segundo cabezal.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 4 GB o mas de VRAM, aunque el dato no esta confirmado en la model card.
- Opciones de despliegue: libreria `transformers` (pipeline `automatic-speech-recognition`), con `inference.py` propio para las comprobaciones de tajweed. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uabbas79/quran-phoneme-w2v-bert | 606 M | no disponible | Transcripcion fonetica y deteccion de errores de tajweed | MIT | Hugging Face |
| obadx/muaalem-model-v3_2 | no disponible | no disponible | Modelo fonetico de referencia (define el vocabulario de 43 simbolos) | no disponible | Hugging Face |
| facebook/w2v-bert-2.0 | no disponible en la informacion | no disponible | ASR multilingue general (modelo base) | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy acotado: solo recitacion coranica en la lectura Hafs 'an 'Asim; no es un ASR general ni soporta otros dialectos o idiomas.
- El rendimiento de las comprobaciones de ghunna depende del tipo de grabacion (estudio o telefono); el umbral se selecciona automaticamente y puede no ser optimo en condiciones acusticas no previstas.
- Riesgo de flags erroneos: la tasa de recitaciones correctas marcadas erroneamente es del 1,24 % con umbral 0,3, por lo que en produccion conviene revision humana.
- Los cabezales auxiliares (`mid_head`, `rvc_head`, `branch_head`, `reloc_head`) anaden complejidad al pipeline y deben activarse o desactivarse segun el caso (`--no_branch`, `--no_reloc`, `--no_rvc`, `--no_mid`).
- La licencia MIT permite uso comercial, pero no se detallan condiciones adicionales sobre los datasets de entrenamiento.
- No se proporcionan datos de sesgos, cuantizacion ni latencia, lo que limita la planificacion de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uabbas79/quran-phoneme-w2v-bert
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Vocabulario de referencia: https://huggingface.co/obadx/muaalem-model-v3_2
- Dataset: https://huggingface.co/datasets/obadx/muaalem-annotated-v3
- Dataset: https://huggingface.co/datasets/tarteel-ai/tlog
- Dataset: https://huggingface.co/datasets/fawazahmed0/quran-audio
