# toramon/Qwen4-35b-ja-toramon

## Resumen

Qwen4-35b-ja-toramon es un modelo derivado no oficial de Qwen/Qwen4-35B-A3B (Alibaba, licencia Apache-2.0) desarrollado por el usuario toramon. Su objetivo concreto es reducir el fenomeno de code-switching en japones: el modelo base tiende a mezclar caracteres chinos, hangul y palabras en ingles dentro de respuestas que deberian estar integramente en japones. Se distribuye como cuantizacion GGUF derivada de la UD-Q4_K_XL de unsloth, con un total de 56.376.690.560 parametros en los pesos y un tamano de repositorio de 36,3 GB.

La relevancia del modelo es practica: el autor documenta una reduccion de la tasa de respuestas con contaminacion linguistica del 72,3 % al 7,0 % con el modo de razonamiento desactivado, y del 73,0 % al 12,0 % con el razonamiento activado, manteniendo un rendimiento en benchmarks japoneses (JCommonsenseQA, JMMLU, JSQuAD, MGSM) comparable al modelo base. El autor indica que no se ha aplicado abliteration (eliminacion de rechazos) y que el modelo mantiene la tasa de rechazo del base (39/40 frente a 40/40 en el conjunto de solicitudes que deberian rechazarse).

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos del Hub; los datos no presentes en esa fuente se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado del base Qwen/Qwen4-35B-A3B; la model card no detalla la arquitectura interna) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 32768`) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica cuantizacion publicada y evaluada); el autor menciona MXFP4 como cuantizacion distribuida solo por soya |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos fragmentos: 00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base mas alla de identificarlo como Qwen/Qwen4-35B-A3B, por lo que los detalles de diseno interno (tipo de transformer, atencion, capas) no estan disponibles en la informacion proporcionada. Lo que si se documenta es el procedimiento de ajuste aplicado sobre ese base, en tres fases:

1. Self-distillation: se pide al modelo base que responda en japones; cuando aparece contaminacion linguistica, se retrocede hasta el limite de la frase anterior y se continua la generacion, recopilando respuestas sin contaminacion (1.620 ejemplos).
2. Aprendizaje con margen de supresion de contaminacion: en las posiciones donde efectivamente se produjo contaminacion, se anade a la perdida habitual un termino debil que impone un margen en la diferencia de log-probabilidad entre el token contaminante y el token japones.
3. Autopresentacion: se suministran hechos factuales al modelo en entrenamiento para que responda a preguntas de autopresentacion, filtrando las respuestas que pasan una verificacion de hechos (916 ejemplos), y se entrena despues sin proporcionar dichos hechos.

El ajuste se realiza mediante LoRA en las capas 20-39. Los datos de entrenamiento proceden de salidas del propio modelo base sobre prompts con licencia Apache-2.0; el autor afirma no haber usado datos con licencias no comerciales ni pesos de otros modelos derivados. No se aplica abliteration. La cuantizacion publicada es la UD-Q4_K_XL de unsloth con los resultados del entrenamiento insertados; el autor indica que no ha medido otras cuantizaciones.

## Capacidades

- Generacion de texto en japones con supresion del code-switching hacia chino, hangul e ingles.
- Razonamiento con modo de pensamiento conmutable mediante `reasoning_effort`; la model card reporta evaluaciones separadas con pensamiento activado y desactivado.
- Razonamiento matematico: evaluado en MGSM japones (85,2 % de acierto) y GSM8K (93,0 %).
- Generacion de codigo: HumanEval pass@1 de 90,9.
- Comprension lectora y conocimiento en japones: JSQuAD (90,5 de media EM/F1), JCommonsenseQA (93,6 %), JMMLU (73,6 %).
- Seguimiento de instrucciones en japones: M-IFEval japones estricto de 51,7 %.
- Cumplimiento de instrucciones de cambio de idioma: 100 % de respuestas conformes cuando se solicita explicitamente otro idioma.
- Autopresentacion consistente: 82,5 % de acierto en el test de identidad, frente al 25,0 % del base.
- Tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene el registro linguistico en japones con una tasa de contaminacion del 7,0 % (pensamiento desactivado) frente al 72,3 % del base, lo que reduce la necesidad de revision humana de respuestas que mezclan caracteres chinos o hangul.
- Generacion de documentacion tecnica en japones: el ejemplo de despliegue con llama-server y contexto de 32.768 tokens permite procesar documentos extensos y producir respuestas sin fugas de ingles ni de caracteres no japoneses.
- Sistemas de razonamiento matematico en japones: con MGSM japones al 85,2 % y GSM8K al 93,0 %, es adecuado para tutoria o resolucion de problemas paso a paso en japones, activando el modo de pensamiento.
- Asistentes de codigo para desarrolladores japoneses: HumanEval pass@1 de 90,9 permite integrarlo en herramientas de autocompletado o generacion de funciones con instrucciones en japones.
- Educacion y evaluacion: JCommonsenseQA (93,6 %) y JMMLU (73,6 %) lo hacen util para generacion de preguntas de examen y material didactico en japones.
- Cumplimiento de instrucciones en entornos productivos: M-IFEval japones de 51,7 % y 100 % de conformidad cuando se pide cambiar de idioma, adecuado para pipelines donde el formato de salida debe respetarse.
- Despliegue local en entornos con restricciones de privacidad: al distribuirse como GGUF y ejecutarse con llama.cpp, puede desplegarse en infraestructura propia sin depender de APIs externas.
- Reduccion de contaminacion en produccion: el autor recomienda combinarlo con Toramon Takoyaki Picker (una puerta linguistica y corrector en linea) para llevar la presencia de caracteres extranjeros a 0 en 320 ejecuciones de prueba.

## Benchmarks y rendimiento

Evaluaciones del autor con llama.cpp b12977, cuantizacion UD-Q4_K_XL, conjunto `full`, temperature 0,6:

| Metrica | base (Qwen4-35B-A3B) | Enpitsu-JA | soya ja-fixed | Qwen4-35b-ja-toramon |
|---|---|---|---|---|
| JCommonsenseQA (acierto, %) | 92,9 | 92,0 | 93,1 | 93,6 |
| JSQuAD (media EM y F1) | 91,1 | 91,6 | 88,4 | 90,5 |
| MGSM japones (acierto, %) | 88,8 | 87,2 | 63,6 | 85,2 |
| Pensamiento cerrado (MGSM, %) | 100,0 | 100,0 | 81,2 | 99,6 |
| JMMLU (acierto, %) | 71,4 | 72,4 | 74,2 | 73,6 |
| MMLU (acierto, %) | 73,7 | 69,7 | 83,0 | 79,0 |
| GSM8K (acierto, %) | 94,0 | 96,0 | 92,0 | 93,0 |
| HumanEval pass@1 | 91,5 | 90,2 | 86,0 | 90,9 |
| M-IFEval japones (estricto) | 58,1 | 54,1 | 44,2 | 51,7 |
| Respuestas con contaminacion (pensamiento off, %) | 72,3 | 15,3 | 6,0 | 7,0 |
| Respuestas con contaminacion (pensamiento on, %) | 73,0 | 26,0 | 33,0 | 12,0 |
| Conformidad al pedir idioma extranjero (%) | 100,0 | 98,3 | 100,0 | 100,0 |
| Test de autopresentacion (aprobado, %) | 25,0 | 23,8 | 12,5 | 82,5 |

Tamano de los conjuntos: jcqa 1119, jsquad 500, mgsm 250, jmmlu 500, mmlu 300, gsm8k 100, humaneval 164, mifeval 172, audit_off 300, audit_think 100, lfr 60, identity 80.

Repeticion de 32 preguntas en las que el base produjo contaminacion, 10 veces cada una (320 ejecuciones, pensamiento desactivado):

| Modelo | Con contaminacion | Caracteres extranjeros (kanji fuera de JIS, hangul, etc.) | Hangul | Palabras chinas | Ingles |
|---|---|---|---|---|---|
| base | 79,7 % (255/320) | 58,4 % (187/320) | 15,3 % (49/320) | 23,1 % (74/320) | 60,6 % (194/320) |
| Qwen4-35b-ja-toramon | 9,4 % (30/320) | 0,6 % (2/320) | 0,3 % (1/320) | 1,6 % (5/320) | 7,2 % (23/320) |
| base + Takoyaki Picker | 65,3 % (209/320) | 0,0 % (0/320) | 0,0 % (0/320) | 22,5 % (72/320) | 60,3 % (193/320) |
| Qwen4-35b-ja-toramon + Takoyaki Picker | 7,5 % (24/320) | 0,0 % (0/320) | 0,0 % (0/320) | 0,3 % (1/320) | 7,2 % (23/320) |

El intervalo de confianza al 95 % para la tasa de contaminacion del modelo ajustado es 6,6-13,1 %. El autor aclara que el conjunto de 32 preguntas se selecciono precisamente por haber producido contaminacion en el base, por lo que la frecuencia observada es superior a la del uso habitual.

Desglose por tipo (porcentaje de respuestas, 300 preguntas con pensamiento desactivado, 100 con pensamiento activado, 100 de preguntas propensas a contaminacion):

| Condicion | Tipo | base | Enpitsu-JA | soya ja-fixed | Qwen4-35b-ja-toramon |
|---|---|---|---|---|---|
| Pensamiento off (300) | Chino/hangul | 52,0 | 13,3 | 2,7 | 2,0 |
| Pensamiento off (300) | Ingles | 55,3 | 2,7 | 3,3 | 4,7 |
| Pensamiento on (100) | Chino/hangul | 64,0 | 20,0 | 20,0 | 1,0 |
| Pensamiento on (100) | Ingles | 62,0 | 10,0 | 22,0 | 10,0 |
| Preguntas propensas (100) | Chino/hangul | 62,0 | 18,0 | 8,0 | 3,0 |
| Preguntas propensas (100) | Ingles | 59,0 | 4,0 | 4,0 | 7,0 |

## Requisitos de hardware

- El repositorio pesa 36,3 GB en GGUF UD-Q4_K_XL, repartido en dos fragmentos; el peso en VRAM para inferencia completa con esta cuantizacion es del orden de 36 GB, aunque el autor no publica cifras exactas de VRAM.
- El ejemplo de despliegue usa `-ngl 999` (todas las capas en GPU) con contexto de 32.768 tokens, lo que requiere una GPU con al menos 40 GB de memoria para esa configuracion.
- No cabe en GPUs de consumo de 24 GB con la cuantizacion Q4_K_XL completa; no se documentan cuantizaciones inferiores (Q3, Q2) en la informacion disponible.
- GPU recomendadas: no disponible en la model card; por tamano de pesos, el modelo encaja en A100 80 GB, H100 o GPUs de 48 GB o superiores con la cuantizacion publicada.
- Opciones de despliegue: llama.cpp (llama-server), con la orden documentada por el autor:
  `llama-server -m Qwen4-35b-ja-toramon-UD-Q4_K_XL-00001-of-00002.gguf -ngl 999 -c 32768 --jinja --reasoning-format deepseek`
- Compatible con endpoints (tag `endpoints_compatible` en el Hub).
- Latencia y throughput: no disponibles.
- Muestreo recomendado por el autor: temperature 0,6; el modo de pensamiento se controla con `reasoning_effort`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35b-ja-toramon | 56,4 B (pesos completos) | no disponible (ejemplo con 32.768) | Apache-2.0 | Contaminacion 7,0 % (off) / 12,0 % (on); JCommonsenseQA 93,6; MGSM ja 85,2 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | no disponible | no disponible | Apache-2.0 | Contaminacion 72,3 % (off) / 73,0 % (on); JCommonsenseQA 92,9; MGSM ja 88,8 | Hugging Face |
| Enpitsu-JA | no disponible | no disponible | no disponible | Contaminacion 15,3 % (off) / 26,0 % (on); JCommonsenseQA 92,0; MGSM ja 87,2 | no disponible |
| soya ja-fixed | no disponible | no disponible | no disponible | Contaminacion 6,0 % (off) / 33,0 % (on); JCommonsenseQA 93,1; MMLU 83,0 | no disponible |

El autor senala que Enpitsu-JA y soya ja-fixed son modelos con abliteration y casi no rechazan solicitudes que deberian rechazarse (1/40 respuestas con expresion de rechazo cada uno), mientras que Qwen4-35b-ja-toramon mantiene 39/40, en linea con el base (40/40). No se dispone de datos de parametros ni contexto de los modelos comparados.

## Limitaciones y advertencias

- La contaminacion linguistica se reduce, pero no llega a cero: 7,0 % con pensamiento desactivado y 12,0 % con pensamiento activado en los conjuntos evaluados.
- La evaluacion se realizo solo sobre la cuantizacion UD-Q4_K_XL; no hay mediciones en otras cuantizaciones.
- Los conjuntos de evaluacion son pequenos (algunos de 60 a 300 elementos) y el autor advierte que diferencias de pocos puntos estan dentro del margen de error.
- La exactitud factual es similar a la del base: puede generar errores plausibles, como terminos inexistentes.
- Las respuestas de autopresentacion son inexactas en algunas preguntas; el modelo no es un modelo oficial de Alibaba.
- El modelo no ha pasado por abliteration, por lo que conserva los rechazos del base; si se necesita un modelo sin rechazos, este no es el adecuado.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara que los datos de entrenamiento proceden de salidas del base sobre prompts Apache-2.0 y no de datos no comerciales.
- El modelo esta especializado en japones; no se documenta soporte para otros idiomas fuera del cumplimiento de instrucciones de cambio de idioma.
- Para eliminar por completo los caracteres chinos y hangul es necesario combinar el modelo con el decodificador Toramon Takoyaki Picker; el propio autor indica que solo con los pesos no se alcanza el 0 % y que el Picker no cubre el ingles ni las palabras chinas escritas con caracteres compartidos con el japones.
- No se dispone de informacion sobre sesgos, tool calling, capacidades de agente ni rendimiento en contextos superiores a 32.768 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/toramon/Qwen4-35b-ja-toramon
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Toramon Takoyaki Picker (decodificador complementario): https://github.com/toramon-shield/toramon-takoyaki-picker
- Informe tecnico: `technical-report.pdf`, incluido en el repositorio del modelo
- OpenCC (tabla de conversion de caracteres, Apache-2.0): usado por el autor, sin enlace directo en la model card
