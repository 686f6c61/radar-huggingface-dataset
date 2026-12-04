# wozymandias/vidim-voice-sr-dragana

## Resumen

VIdim Serbian voice "Dragana" es un modelo de sintesis de voz (text-to-speech) en serbio, desarrollado por el proyecto VIdim, una aplicacion Android offline que describe el mundo por voz a personas ciegas y con baja vision. Se trata de una voz Piper VITS de tamano "medium" (63,5 MB en formato ONNX) que lee directamente las letras serbias sin recurrir a espeak, aprovechando que la ortografia serbia es fonemica: la acentuacion y la melodia se aprenden de las grabaciones.

El modelo parte del checkpoint `en_US/ljspeech/medium` de Piper (licencia MIT) y se ha entrenado desde cero sobre la voz "Dragana" del dataset `daremc86/serbian_common_voice` (CC BY 4.0), con 3.532 clips y 6,55 horas de audio tras recorte. La entrada es texto serbio en alfabeto latino, en minusculas y Unicode NFD; el cirilico se translitera previamente. El normalizador de texto de VIdim (numeros a palabras, una frase por llamada) se ejecuta antes de la sintesis.

Es relevante porque demuestra que es posible obtener una voz TTS de calidad cercana a la grabacion real con muy pocos recursos: en 48 frases de test retenidas, la tasa de error de caracteres medida con Whisper large-v3 es del 3,78% frente al 3,98% de las grabaciones reales, y la puntuacion UTMOS media es de 3,21 frente a 3,58 de las grabaciones. El modelo esta pensado para inferencia en dispositivo mediante sherpa-onnx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Piper, variante "medium") |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase; el normalizador procesa una frase por llamada) |
| Tipos de cuantizacion | no disponible (se distribuye un unico `model.onnx` de 63.516.291 bytes) |
| Idiomas soportados | serbio (sr) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`model.onnx`), mas `tokens.txt` y `voice.json` |

## Arquitectura y entrenamiento

El modelo es una red VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) en la configuracion "medium" de Piper, un modelo generativo condicionado por texto que produce audio de forma end-to-end. Usa un frontend de caracteres: los tokens se definen en `tokens.txt` y los metadatos del frontend se incorporan en `model.onnx`, de modo que el runtime sherpa-onnx puede sintetizar sin depender de espeak ni de un fonemizador externo. La entrada esperada es texto serbio en latin, minusculas y Unicode NFD, con transliteracion previa del cirilico.

El entrenamiento parte del checkpoint `en_US/ljspeech/medium` de `rhasspy/piper-checkpoints` (MIT, entrenado desde cero sobre LJ Speech, de dominio publico) y se realiza sobre la voz "Dragana" de `daremc86/serbian_common_voice` (CC BY 4.0): 3.532 clips, 6,55 horas tras recorte, con duraciones de 2 a 15 segundos y sin digitos; se reservan 48 clips para test. Se entrenaron 309 epocas en una unica GPU H100 con el script `tools/tts/voice_modal.py` del proyecto VIdim. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Sintesis de voz (text-to-speech) en serbio a partir de texto en alfabeto latino en minusculas.
- Lectura directa de letras serbias con acentuacion y melodia aprendidas de las grabaciones, sin espeak.
- Transliteracion de cirilico a latin antes de la sintesis.
- Integracion con el normalizador de texto de VIdim (conversion de numeros a palabras, una frase por llamada).
- Inferencia offline en dispositivo mediante sherpa-onnx (runtime VITS con frontend de caracteres).
- Orientado a aplicaciones Android de accesibilidad para personas ciegas y con baja vision.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada.

## Casos de uso

- Lectura de pantalla en Android para personas ciegas: el modelo se descarga en el telefono y sintetiza texto de la interfaz sin conexion, con un unico archivo ONNX de 63,5 MB que cabe en el almacenamiento del dispositivo.
- Descripcion del entorno en la app VIdim: la voz lee frases cortas generadas por el sistema de descripcion, aprovechando el normalizador que convierte numeros a palabras y procesa una frase por llamada.
- Lectura de documentos y noticias en serbio: al aceptar texto latino en minusculas y transliterar cirilico, cubre los dos alfabetos de uso comun en Serbia.
- Audiolibros y contenido largo por fragmentos: la sintesis por frase permite encadenar llamadas sucesivas con latencia baja en movil.
- Sistemas de navegacion y avisos por voz en serbio: frases cortas con numeros (distancias, horas) que el normalizador convierte a palabras antes de la sintesis.
- Prototipado de asistentes de voz en serbio con sherpa-onnx: el formato ONNX y el frontend de caracteres facilitan el despliegue en entornos embebidos y de escritorio.
- Evaluacion de TTS de bajos recursos: sirve como referencia reproducible de una voz entrenada con 6,55 horas de audio y metricas publicadas (CER con Whisper, UTMOS).

## Benchmarks y rendimiento

Resultados medidos el 2026-12-04 sobre 48 frases retenidas:

| Metrica | Grabaciones reales | Esta voz | Primera voz de VIdim |
|---|---|---|---|
| Tasa de error de caracteres con Whisper large-v3 | 3,98% | 3,78% | 6,38% |
| UTMOS (media) | 3,58 | 3,21 | 3,00 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es esperable en un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo ONNX ocupa 63,5 MB y esta disenado para ejecucion en CPU en dispositivos Android.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una H100, pero la inferencia no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo e incluso en moviles, al ser un modelo de 63,5 MB en formato ONNX.
- Opciones de despliegue: sherpa-onnx (runtime documentado), Piper y, por el formato ONNX, otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vidim-voice-sr-dragana | VITS (Piper medium) | sr | CC BY 4.0 | ONNX | 6,55 h de entrenamiento; CER 3,78%, UTMOS 3,21 |
| Piper en_US ljspeech medium (checkpoint de partida) | VITS (Piper medium) | en | MIT | checkpoint Piper | Entrenado sobre LJ Speech; sirve de base |
| Primera voz de VIdim | no disponible | sr | no disponible | no disponible | CER 6,38%, UTMOS 3,00 |

No se dispone de datos de otros modelos TTS en serbio en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- Entrenado con solo 6,55 horas de audio de una unica hablante ("Dragana"), por lo que la variedad de voces y estilos es muy limitada.
- La entrada debe ser texto serbio en latin, minusculas y Unicode NFD; el cirilico requiere transliteracion previa y el modelo no procesa digitos (el normalizador los convierte antes).
- La calidad medida (UTMOS 3,21) queda por debajo de las grabaciones reales (3,58), aunque la inteligibilidad (CER 3,78%) es muy alta.
- Riesgo de errores de pronunciacion en palabras fuera del dominio de entrenamiento o en nombres propios; no se documentan sesgos especificos.
- Licencia CC BY 4.0: permite uso comercial con atribucion al autor, a la hablante del dataset y al checkpoint de partida (MIT) y LJ Speech (dominio publico).
- El modelo es especifico para TTS: no realiza comprension, razonamiento ni otras tareas de lenguaje.
- No se documentan limites de longitud de contexto mas alla del procesamiento de una frase por llamada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wozymandias/vidim-voice-sr-dragana
- Dataset de voz: https://huggingface.co/datasets/daremc86/serbian_common_voice
- Checkpoints de Piper: https://huggingface.co/datasets/rhasspy/piper-checkpoints
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
