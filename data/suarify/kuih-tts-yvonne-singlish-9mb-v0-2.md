# Suarify/kuih-tts-yvonne-singlish-9mb-v0.2

## Resumen
kuih-tts-yvonne-singlish-9mb-v0.2 es un modelo de sintesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify. Implementa la voz femenina Yvonne, entrenada especificamente para singlish (ingles de Singapur), con salida mono a 24 kHz y un peso de 9,3 MB en cuantizacion int8, disenado para ejecutarse en CPU.

El modelo emplea el vocabulario de Kokoro v1.1 (a traves de un frontend incluido) y expone controles de velocidad, tono y rango de entonacion. Se genero clonando una voz de referencia sobre 2.000 lineas de ingles de Singapur, filtrando los clips con reconocimiento automatico del habla y entrenando un pequeno modelo estudiante en dos fases (fase de texto y fase adversaria de audio), con una segunda pasada adversaria en la version v0.2.

Su relevancia radica en ser una alternativa ligera, de licencia Apache-2.0 y ejecutable en CPU para voz singlish, un registro linguistico poco cubierto por los sistemas TTS generalistas. El modelo es muy reciente: el repositorio fue creado el 28 de diciembre de 2026 y no ha registrado descargas ni interacciones en la fecha de esta ficha.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo estudiante TTS en formato ONNX; vocabulario Kokoro v1.1) |
| Parametros totales | no disponible (peso del artefacto: 9,3 MB en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de sintesis de voz, no de texto generativo) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | en (ingles de Singapur), ms (malayo) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
No se especifica la arquitectura interna del modelo estudiante (transformer, VITS o similar) en la informacion disponible; solo se declara que es un modelo de texto a voz en ONNX con entradas `input_ids` (identificadores del vocabulario Kokoro v1.1 generados por el frontend incluido), `speed` (float32, 1 = normal), `pitch` (float32, en semitonos) y `range` (float32, movimiento de entonacion: 1 normal, 0,5 mas plano, 1,5 mas vivo). La salida es audio mono a 24 kHz.

El proceso de entrenamiento declarado parte de una voz de referencia clonada sobre 2.000 lineas de ingles de Singapur; los clips se filtraron con una comprobacion automatica mediante reconocimiento del habla. A continuacion se entreno un modelo estudiante pequeno en dos etapas (fase de texto y fase adversaria de audio). La version v0.2 anade una segunda pasada adversaria que continua desde la v0.1. No se informa del numero de tokens, de la composicion detallada del dataset ni de si hubo RLHF o DPO, algo por otra parte ajena a un modelo TTS.

## Capacidades
- Sintesis de voz femenina (voz Yvonne) en singlish con salida de audio mono a 24 kHz.
- Control de velocidad de habla mediante el parametro `speed`.
- Control de tono en semitonos (`pitch`) y de la amplitud del movimiento tonal (`range`).
- Inferencia en CPU mediante ONNX Runtime, con dependencias declaradas: `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`.
- Frontend de tokenizacion con vocabulario Kokoro v1.1 para convertir texto en `input_ids`.
- Cobertura real de singlish (ingles de Singapur). El malayo y el mandarin se probaron de manera puntual con resultados comprensibles para un STT, pero no forman parte del entrenamiento ni de la evaluacion; no hay soporte de tamil.
- No dispone de capacidades de razonamiento, tool calling, agentes, vision ni audio de entrada: es exclusivamente un modelo TTS.

## Casos de uso
- Atencion al cliente automatizada en Singapur: integrado en un sistema de respuesta de voz interactiva (IVR), el modelo puede leer confirmaciones, recordatorios y mensajes de estado en singlish natural con los controles de habla necesarios, ejecutandose en CPU.
- Mensajes de recordatorio de citas y pagos: los ejemplos de la model card (confirmacion de cita a las tres y media, aviso de pago de 68 dolares con vencimiento el viernes) permiten construir un generador de avisos por voz para banca, salud o logistica.
- Locuciones de transporte y avisos publicos: frases como el trayecto de autobus Bedok-Tampines en aproximadamente veinte minutos muestran su uso coherente en anuncios de estaciones, paradas o aplicaciones de movilidad.
- Agentes conversacionales para mensajeria: con su portabilidad (9,3 MB, ONNX, CPU) se puede desplegar en dispositivos de bajo consumo o edge para respuesta de voz en aplicaciones de mensajeria comunitaria con registro singlish.
- Prototipado y evaluacion de experiencias de voz: al no requerir GPU, permite a equipos de investigación comparar rapido registros y controles de prosodia (pitch, range, speed) antes de invertir en modelos mayores.
- Automatizacion de avisos en aplicaciones moviles o call centers: al ejecutarse en CPU y pesar 9,3 MB, simplifica el empaquetado en entornos con recursos limitados y permite escalado horizontal sin GPUs.

## Benchmarks y rendimiento
La model card reporta evaluaciones sobre 120 lineas no usadas en entrenamiento (UTMOS22 de naturalidad en escala 1-5 y tasa de error de caracteres con reconocimiento del habla, mediana). No se comparan con modelos externos, sino con versiones anteriores del propio modelo y con audio clonado de entrenamiento.

| Modelo / material | UTMOS22 (naturalidad, 1-5) | Error de caracteres STT (mediana) |
|---|---|---|
| Yvonne v0.2 (este modelo) | 3,38 | 0,08 |
| Yvonne v0.1 | 3,27 | 0,09 |
| Audio de entrenamiento clonado (56 de las lineas) | 3,86 | 0,05 |

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica en CPU; el artefacto int8 ONNX ocupa 9,3 MB y la memoria depende del tiempo de ejecucion ONNX, no de GPUs de referencia.
- GPU recomendadas: no se especifican; el modelo se declara ejecutable en CPU.
- Consumer GPU: si cabe en cualquier GPU consumer, aunque no aporta ventaja frente a CPU.
- Opciones de despliegue: ONNX Runtime (libreria declarada). No se documentan formatos alternativos (no GGUF). El repositorio expone ejemplos de uso mediante `python synth.py "texto" out.wav`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de comparaciones publicadas con otros sistemas TTS (por ejemplo, voces singlish de servicios comerciales o modelos de la familia Kokoro) en la informacion proporcionada.

| Modelo | Parametros | Contexto/idiomas | Licencia | Disponibilidad en HF |
|---|---|---|---|---|
| kuih-tts-yvonne-singlish-9mb-v0.2 | no disponible (9,3 MB int8) | no aplica / en, ms | Apache-2.0 | si |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Entrenado exclusivamente en singlish: el soporte de malayo y mandarin es anecdótico (pocas comprobaciones puntuales con STT, no entrenados ni evaluados) y no hay tamil.
- Algunas expresiones coloquiales pueden sintetizarse de forma incorrecta (el autor cita "wah siao" como ejemplo).
- Es un modelo TTS, no generativo de texto: no admite razonamiento, tool calling ni contexto largo; no aplican esos parametros.
- No se documentan sesgos vocales o de registro; el riesgo de alucinacion se limita a la recepcion incorrecta de slang o terminos fuera del vocabulario Kokoro v1.1.
- Licencia Apache-2.0 permite uso comercial y no comercial, con la condicion de respetar terminos y creditos del repositorio `suarify/kuih-tts` (ficheros `LICENSE` y `NOTICE`).
- Calidad acustica inferior al audio de entrenamiento clonado (UTMOS22 3,38 frente a 3,86; error de caracteres 0,08 frente a 0,05), a tener en cuenta en produccion.
- El modelo no tiene descargas ni likes registrados en la fecha de la ficha, por lo que no existe evidencia comunitaria de uso en produccion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-9mb-v0.2
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-9mb-v0.2/resolve/main/samples/01.wav (y sucesivas 02.wav a 10.wav)
