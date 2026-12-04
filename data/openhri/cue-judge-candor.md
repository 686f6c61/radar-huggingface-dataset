# OpenHRI/cue-judge-candor

## Resumen

OpenHRI/cue-judge-candor es un modelo de evaluacion (judge) desarrollado por OpenHRI que puntua si el rostro de una persona en una conversacion de dos participantes muestra de forma visible sus intenciones de toma de turno. No es un modelo generativo: es un conjunto de pequenas redes recurrentes (una capa GRU de 32 a 128 unidades, tres por pregunta, cuyas salidas se promedian) empaquetadas en ficheros `.npz` que se cargan con numpy. Resuelve un problema concreto de la investigacion en IA conversacional full-duplex: medir la senalizacion no verbal de turno (cue signalling) sin depender de transcripciones ni del estado interno de un agente.

El modelo se entrena sobre el CANDOR Corpus, un conjunto de videollamadas no guionizadas entre desconocidos en ingles, y responde cinco preguntas de evaluacion (`start`, `start_short`, `sp-0.3`, `sp+0.3`, `endmid`) que comparan eventos de turno reales frente a no-eventos del mismo participante, puntuando con AUC. Es relevante porque introduce una dimension de evaluacion nueva para sistemas conversacionales: no solo si el agente responde bien, sino si su cara anticipa el turno de forma legible para un interlocutor humano.

El repositorio es de 0,0 GB (solo pesos y metadatos), no tiene descargas ni likes, y su licencia es la CANDOR Corpus License con condiciones especificas de no redistribucion de derivados y prohibicion de crear identificadores biometricos. La libreria declarada es numpy y la fecha de creacion es 2026-12-01.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes recurrentes GRU (una capa, 32 a 128 unidades), tres por pregunta, salidas promediadas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de scoring sobre ventanas de 2 a 3 s de video) |
| Tipos de cuantizacion | no aplica (pesos en `.npz` de numpy, sin cuantizacion publicada) |
| Idiomas soportados | no disponible (el corpus de entrenamiento es ingles) |
| Licencia | candor-trained-model-terms (CANDOR Corpus License, clausulas 3(e), 5 y 6) |
| Formato de pesos | `.npz` (numpy), con fichero `SHA256SUMS` de checksums |

Variantes de fichero y entradas:

| Fichero | Entradas | Uso previsto |
|---|---|---|
| `cue_judge_candor_avatar4_v2.npz` | 21 columnas: angulos de cabeza y su cambio, mirada relativa al interlocutor y su cambio, angulo entre mirada o cabeza y el interlocutor, apertura de boca, parpadeos | Rostros (opcion por defecto) |
| `cue_judge_candor_gaze4_v2.npz` | 16 columnas: las mismas sin apertura de boca ni parpadeos | Cuerpos con cabeza y ojos sin boca legible |
| `cue_judge_candor_head3_v2.npz` | 8 columnas: angulos de cabeza, su cambio, movimiento de cabeza, angulo entre cabeza e interlocutor | Cuerpos con solo direccion de cabeza |

## Arquitectura y entrenamiento

La arquitectura es minimalista: por cada una de las cinco preguntas, el fichero contiene tres redes GRU de una sola capa con entre 32 y 128 unidades, cuyas salidas se promedian para producir la puntuacion. El modelo lee exclusivamente el video de una de las partes a traves de un rastreador facial (MediaPipe Face Landmarker a 10 fotogramas por segundo) y el audio de ambas partes para localizar los momentos de turno. No lee nada del estado interno de un agente.

El entrenamiento usa 608 conversaciones del CANDOR Corpus para entrenamiento y 144 para seleccion de tamano de red y punto de parada, etiquetadas con reglas de evento explicitas. Se limitan a 25 momentos por video de participante y clase, y los hablantes se separan por conversacion para evitar fuga de datos. Los videos no se conservaron: solo se extrajeron las pistas faciales. Las etiquetas se construyen con reglas como "primer sonido de una locucion de al menos 1 s" para `start`, "ultimo sonido tras el cual el interlocutor habla en 2 s" para `sp-0.3`, o "fin de locucion de al menos 2,3 s" para `endmid`. Una locucion agrupa regiones sonoras de un participante separadas por menos de 0,64 s.

La innovacion tecnica no esta en la arquitectura sino en el diseno de la tarea: la puntuacion es AUC por participante, comparando un evento real con un no-evento del mismo participante, de modo que no se premia que una cara "parezca humana" en general sino que muestre senal de turno. La definicion completa esta en la seccion 11 de `docs/protocol.md` de OpenVideoFDB.

## Capacidades

- Puntuacion de senalizacion de turno: responde cinco preguntas (`start`, `start_short`, `sp-0.3`, `sp+0.3`, `endmid`) sobre si la cara anticipa el turno.
- Evaluacion con AUC: devuelve AUC por pregunta con intervalo de confianza del 95 %.
- Extraccion de pistas faciales: integra un rastreador MediaPipe Face Landmarker a 10 fps sobre video.
- Deteccion de actividad de voz (VAD) para localizar regiones sonoras y construir locuciones.
- Tres modos de entrada segun la informacion disponible: rostro completo, cuerpo con ojos, o solo direccion de cabeza.
- Uso programatico desde Python con numpy y desde CLI (`ovfdb score-cues`).
- No soporta generacion de texto, codigo, matematicas, vision general, tool calling ni agentes: es un evaluador especializado, no un LLM.

## Casos de uso

- Evaluacion de agentes conversacionales full-duplex: puntuar con AUC si el avatar o el video del agente muestra senal de turno antes de hablar, comparando el agente consigo mismo en distintos clips.
- Investigacion en comunicacion no verbal: medir la correlacion entre senalizacion facial y toma de turno en corpus de conversaciones naturales, usando las cinco preguntas como variables dependientes.
- Control de calidad de avatares generados: detectar si un avatar produce senales de turno legibles o si su cara es inerte, usando `avatar4_v2` sobre el video renderizado.
- Comparacion de politicas de turno: enfrentar dos politicas de gestion de turno en el mismo agente y comparar sus AUC en `start` y `sp-0.3` para decidir cual senaliza mejor.
- Analisis de datos de CANDOR: reutilizar el modelo para estudiar diferencias de senalizacion entre participantes o condiciones, respetando las clausulas de privacidad de la licencia.
- Evaluacion de sistemas con cuerpo completo o solo cabeza: usar `gaze4_v2` o `head3_v2` cuando el video no muestra boca legible, por ejemplo en avatares estilizados o captura de motion capture.
- Integracion en pipelines de evaluacion automatica: ejecutar `ovfdb score-cues` sobre carpetas de runs para generar informes de AUC por pregunta con intervalos de confianza.

## Benchmarks y rendimiento

Los resultados publicados en la model card son AUC con intervalo del 95 % sobre un hold-out de 840 conversaciones del corpus que no participaron en entrenamiento ni seleccion. La informacion proporcionada se corta en la descripcion del hold-out y no incluye la tabla de valores numericos, por lo que no se reproducen cifras.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: minima; los ficheros son `.npz` con redes GRU de 32 a 128 unidades y el repositorio ocupa 0,0 GB. Cabe en CPU.
- GPU recomendadas: no necesarias; numpy puede ejecutar la carga y el scoring en CPU. El rastreador MediaPipe puede usar CPU o GPU segun la configuracion.
- Cabe en cualquier GPU consumer y en equipos sin GPU dedicada.
- Opciones de despliegue: Python con numpy para carga y scoring; CLI `ovfdb score-cues`; MediaPipe para la extraccion de pistas faciales. No se documentan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del rastreador facial y del numero de fotogramas procesados a 10 fps.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de evaluacion de senalizacion de turno en la informacion proporcionada. El modelo pertenece a una linea de investigacion propia de OpenHRI (cue signalling en OpenVideoFDB) y no se identifican alternativas publicas equivalentes.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenHRI/cue-judge-candor | no disponible (GRU 32-128 unidades) | no aplica | Evaluacion de senal de turno facial | candor-trained-model-terms | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo ni un LLM: no produce texto, codigo ni respuestas; solo puntua senalizacion de turno.
- El corpus de entrenamiento es en ingles y de videollamadas no guionizadas; el comportamiento en otros idiomas o culturas no esta documentado.
- La licencia prohibe la redistribucion de derivados del corpus, exige respetar la privacidad de los participantes y prohibe crear huellas faciales, huellas de voz u otros identificadores biometricos, asi como entrenar o probar sistemas de reconocimiento o verificacion de identidad.
- El factor de mirada se ajusto sobre un conjunto de datos disponible solo para uso no comercial; el uso comercial del modelo esta sujeto a esa restriccion.
- La puntuacion AUC compara a un participante consigo mismo, por lo que no mide calidad absoluta de la senalizacion entre personas distintas.
- El modelo depende de MediaPipe para la extraccion de pistas; errores del rastreador facial degradan la puntuacion.
- No se han publicado cifras numericas de benchmarks en la informacion disponible; la evaluacion del hold-out queda descrita pero sin valores.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos o negativos en la clasificacion de eventos de turno.
- El repositorio no tiene descargas ni likes y fue creado en 2026-12-01; la madurez y el soporte de la comunidad son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenHRI/cue-judge-candor
- Dataset CANDOR procesado: https://huggingface.co/datasets/betterup/candor-processed
- Licencia del corpus CANDOR: https://huggingface.co/datasets/betterup/candor-processed#candor-corpus-license
- Articulo de investigacion (cue signalling): https://openhri.ai/research/cue-signalling/
- Repositorio OpenVideoFDB: https://github.com/OpenHRIai/OpenVideoFDB
- Referencia del corpus: Reece, A., et al. (2023). The CANDOR corpus: Insights from a large multimodal dataset of naturalistic conversation. Science Advances, 9(13), eadf3197.
