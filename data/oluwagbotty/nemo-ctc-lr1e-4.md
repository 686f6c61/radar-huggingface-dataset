# oluwagbotty/nemo-ctc-lr1e-4

## Resumen

nemo-ctc-lr1e-4 es un modelo de reconocimiento automatico del habla (ASR) para kinyarwanda, desarrollado por el usuario oluwagbotty en el marco del Rwanda Innovation Sprint del CDLI (Centre for Digital Language Inclusion, UCL). Se trata de un ajuste fino de nvidia/stt_rw_conformer_ctc_large sobre el conjunto de datos CDLI de habla no estandar, cuyos hablantes son mayoritariamente jovenes adultos con tartamudez. El objetivo es ofrecer un ASR de bajo coste que funcione razonablemente bien con habla disfluente, un escenario que los sistemas entrenados con habla fluida suelen penalizar.

Arquitectonicamente es un Conformer-CTC de aproximadamente 120 millones de parametros y 487 MB de pesos, con decodificacion CTC en una sola pasada. Esto implica que no puede entrar en bucles de repeticion (un fallo tipico de los modelos autorregresivos) y que su inferencia es rapida incluso en CPU. El modelo escribe solo minusculas, espacios y apostrofos, sin puntuacion.

Es relevante ahora porque demuestra que un ajuste fino corto (unos 22 minutos en una GPU) sobre un modelo base pequeno puede igualar a alternativas mucho mayores, como Whisper large-v3 o w2v-BERT 2.0, en un dominio dificil y de bajos recursos como el habla tartamuda en kinyarwanda. La licencia CC-BY-4.0 facilita su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC (NeMo EncDecCTCModelBPE) |
| Parametros totales | ~120 millones (0,12B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; segmentos de audio) |
| Tipos de cuantizacion | no disponible (pesos fp32; el autor reporta inferencia en fp32 en CPU) |
| Idiomas soportados | kinyarwanda (rw) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | .nemo (checkpoint NeMo) |
| Tamano del repositorio | 0,5 GB |
| Frecuencia de muestreo de entrada | 16 kHz, mono |

## Arquitectura y entrenamiento

El modelo parte de nvidia/stt_rw_conformer_ctc_large, un Conformer-CTC de NVIDIA NeMo entrenado con unas 2.000 horas de Common Voice kinyarwanda. Sobre esa base se realizo un ajuste fino supervisado con CTC sobre el split de entrenamiento del dataset CDLI de habla no estandar (11.536 grabaciones de 46 hablantes, 47,7 horas). El entrenamiento uso AdamW con learning rate 1e-4, warm-up del 10% seguido de decaimiento coseno, weight decay 1e-3, batch size 16, 6 epocas (4.326 pasos) y precision mixta en una sola GPU, con una duracion total de unos 22 minutos. Se conservo el checkpoint con mejor WER de validacion (0,4568 frente a 0,6715 antes del ajuste fino).

Una decision tecnica destacable fue mantener fijas las estadisticas de batch-norm del modelo preentrenado: con batches pequenos se sobrescribian y el WER de validacion empeoraba notablemente. Los objetivos se pasaron a minusculas y se redujeron al juego de caracteres del modelo, conservando las repeticiones propias de la tartamudez. El split de validacion (6 hablantes) se uso solo para elegir checkpoint y el de test (9 hablantes) se evaluo una unica vez tras el entrenamiento. No se uso el split `extra` y ningun hablante aparece en mas de un split.

## Capacidades

- Transcripcion de voz a texto en kinyarwanda, incluyendo habla con tartamudez y otras diferencias del habla.
- Decodificacion CTC en una sola pasada, sin bucles de repeticion.
- Salida en minusculas, con espacios y apostrofos, sin puntuacion.
- Transcripcion verbatim: reproduce repeticiones tal como se dijeron (por ejemplo, "mu mu mu mwaka").
- Inferencia rapida en CPU ademas de GPU.
- No soporta tool calling, function calling ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- No dispone de capacidades de vision, audio generativo ni modo thinking.
- Multilingue: solo kinyarwanda.

## Casos de uso

- Transcripcion de entrevistas y sesiones clinicas con personas que tartamudean: el modelo fue ajustado especificamente con habla disfluente y conserva las repeticiones, lo que resulta util para documentar el habla real del paciente.
- Subtitulado y actas de reuniones en kinyarwanda: con un coste de 0,05 s por grabacion en GPU y un factor de tiempo real de 0,022 en CPU de servidor, permite procesar lotes grandes de audio en pipelines por lotes.
- Investigacion linguistica sobre tartamudez: al mantener la salida verbatim, sirve para analizar repeticiones y patrones de habla, aunque bloques y prolongaciones no son visibles en texto.
- Herramientas de accesibilidad en Ruanda: un ASR ligero (487 MB) que corre en CPU abarata el despliegue en entornos con hardware limitado.
- Prototipado rapido de aplicaciones de voz en kinyarwanda: la licencia CC-BY-4.0 y el formato .nemo permiten integrarlo con NeMo Toolkit en proyectos de investigacion y productos internos.
- Generacion de transcripciones para anotacion de datasets: util como preetiquetador de audio kinyarwanda antes de la revision humana, dado su bajo coste computacional.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test del dataset CDLI (1.169 grabaciones de 9 hablantes, decodificacion greedy, apostrofos eliminados y normalizador basico de Whisper):

| Modelo | Parametros | WER agrupado (%) | WER por enunciado (%) | CER (%) | Bucles |
|---|---|---|---|---|---|
| Este modelo | 0,12B | 39,7 | 41,0 | 13,0 | 0 |
| w2v-BERT 2.0, mismos datos de ajuste (ejecucion propia) | 0,6B | 38,7 | 40,6 | 11,7 | 0 |
| CDLI Whisper large-v3 (bucles corregidos) | 1,55B | 39,9 | 38,4 | 13,7 | 17 corregidos |
| CDLI Whisper small (bucles corregidos) | 0,24B | 47,6 | 45,2 | 17,5 | 17 corregidos |
| Este modelo antes del ajuste fino (solo 50 clips) | 0,12B | 59,6 | n/a | 23,1 | 0 |

Desgloses adicionales reportados: prompts de texto (frases leidas) WER agrupado 36,2; prompts de imagen (descripciones libres) 43,6; puntuacion simple sin paso de apostrofos WER 42,4 y CER 13,5; WER por enunciado por gravedad (media por hablante, 3 hablantes por grupo): leve 37,8, moderada 38,9, severa 46,0; split de validacion WER agrupado 44,6; segunda ejecucion con learning rate 5e-5 WER agrupado 40,7. Frente a w2v-BERT la diferencia es de +1,0 puntos de WER agrupado (intervalo del 95%: -0,8 a +3,3) y frente a Whisper large de -0,2 (-3,7 a +4,7); frente a Whisper small de -7,9 (-11,9 a -2,5).

Velocidad: 0,05 s por grabacion en GPU; en CPU de servidor (molab, 10 grabaciones de 15 s de media, fp32) 0,28 s por grabacion con 10 hilos y 0,90 s con 2 hilos (factor de tiempo real 0,022 y 0,065). No se midio en portatil ni en telefono tipicos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 0,12B de parametros en fp32 el modelo ocupa alrededor de 0,5 GB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve; el autor reporta 0,05 s por grabacion en GPU sin especificar modelo. Una RTX 4090, A100 o H100 estan sobradamente capacitadas.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1060 en adelante, RTX 3060/4060, etc.).
- Opciones de despliegue: NeMo Toolkit (`nemo_toolkit[asr]`) con `EncDecCTCModelBPE.restore_from`; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,05 s por grabacion en GPU; 0,28 s con 10 hilos y 0,90 s con 2 hilos en CPU de servidor (fp32), con factores de tiempo real de 0,022 y 0,065 respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/datos | WER agrupado en test CDLI (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemo-ctc-lr1e-4 (este modelo) | 0,12B | ASR kinyarwanda, ajustado con habla no estandar | 39,7 | CC-BY-4.0 | Hugging Face |
| w2v-BERT 2.0 (ejecucion propia del autor) | 0,6B | mismos datos de ajuste | 38,7 | no disponible | no disponible |
| CDLI Whisper large-v3 | 1,55B | ASR multilingue, ajustado a kinyarwanda | 39,9 | no disponible | no disponible |
| CDLI Whisper small | 0,24B | ASR multilingue, ajustado a kinyarwanda | 47,6 | no disponible | no disponible |

El modelo iguala estadisticamente a w2v-BERT 2.0 y a Whisper large-v3 con un quinto de los parametros de este ultimo, y supera claramente a Whisper small. La ventaja principal es el coste computacional y la ausencia de bucles de repeticion.

## Limitaciones y advertencias

- Pocos hablantes en test: solo 9 (3 leves, 3 moderados, 3 severos); una diferencia inferior a unos 3 puntos de WER entre dos modelos no puede confirmarse con esta muestra, y los grupos por gravedad tienen solo 3 hablantes cada uno.
- Salida verbatim: las transcripciones de entrenamiento son literales, por lo que el modelo escribe a menudo las repeticiones tal como se dijeron; bloques y prolongaciones no son visibles en texto. Si se necesita la frase fluida, hay que limpiar el texto tras la decodificacion.
- Ortografia y formato limitados: solo minusculas, espacios y apostrofos, sin puntuacion ni mayusculas.
- Idioma unico: solo kinyarwanda; no cubre otros idiomas ni cambios de codigo.
- Sesgos de dominio: los hablantes son mayoritariamente jovenes adultos grabados en interiores con bajo ruido en Ruanda en 2026; el rendimiento puede degradarse con otros acentos, edades, ruido ambiental o microfonos.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el dataset CDLI esta sujeto a sus propios terminos y condiciones (acceso restringido) y no se incluye en el repositorio.
- Riesgo de alucinacion: en ASR CTC el riesgo se manifiesta como sustituciones o palabras mal transcritas, no como texto inventado libre; aun asi, conviene revision humana en usos criticos.
- Sin datos publicados de robustez fuera del dominio CDLI ni de cuantizacion; el autor no midio latencia en portatil ni telefono.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oluwagbotty/nemo-ctc-lr1e-4
- Modelo base: https://huggingface.co/nvidia/stt_rw_conformer_ctc_large
- Dataset CDLI de habla no estandar en kinyarwanda: https://huggingface.co/datasets/cdli/rwandan_kinyarwanda_nonstandard_speech_v1.0
- NeMo Toolkit (documentacion de ASR): https://github.com/NVIDIA/NeMo
