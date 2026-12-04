# repli-ai/nano-uzbek-tts

## Resumen

Nano Uzbek TTS es un modelo de sintesis de voz (text-to-speech) de 4,5 millones de parametros (unos 18 MB) desarrollado por repli-ai, entrenado desde cero para uzbek escrito en alfabeto latino. Su relevancia radica en que cubre un idioma con muy poca representacion en el ecosistema TTS open source y lo hace con un modelo tan pequeno que se ejecuta en CPU convencional sin GPU, con una latencia de 0,38 s para generar 30 s de audio usando 4 hilos en un Xeon a 2,20 GHz.

El modelo incorpora cuatro voces integradas (jasur y bekzod masculinas, nilufar y madina femeninas) y se apoya en el codigo open source tiny-voca (Apache-2.0), un transformer feed-forward que predice duracion, tono, sonoridad y energia, y sintetiza la onda a 24 kHz mediante una cabeza source-filter sin vocoder neuronal separado. La entrada son fonemas producidos por un front end uzbeko basado en reglas, con acento en la ultima vocal y una lista de prestamos rusos con la pronunciacion habitual.

Se publica bajo licencia Apache-2.0, tanto pesos como codigo, lo que permite uso comercial sin restricciones adicionales. Su limitacion principal es el alcance: solo uzbek latino, voces sinteticas y sin control expresivo mas alla de la velocidad. Es una pieza util para integrar voz en aplicaciones uzbekas con recursos minimos, no un sistema TTS generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca: transformer feed-forward con prediccion de duracion, tono, voicing y energia; cabeza source-filter guiada por tono (sin vocoder neuronal separado) |
| Parametros totales | 4,5 M (aprox. 18 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch, `model/nano.pt`) |
| Idiomas soportados | uzbek (alfabeto latino) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`) |
| Frecuencia de muestreo | 24.000 Hz, mono |
| Ancho del encoder de texto | 192 |
| Voces | jasur (masculina), nilufar (femenina), madina (femenina), bekzod (masculina) |
| Hardware objetivo | CPU |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura tiny-voca, un transformer feed-forward que no genera audio de forma autorregresiva ni mediante difusion. En su lugar, predice cuatro magnitudes acusticas (duracion, tono, voicing y energia) y construye la forma de onda con una cabeza source-filter guiada por el tono, lo que elimina la necesidad de un vocoder neuronal independiente y reduce drasticamente el coste computacional. El encoder de texto tiene un ancho de 192 y recibe fonemas generados por un front end uzbeko basado en reglas (`code/tiny_voca/text.py`), que coloca el acento en la ultima vocal y reescribe un conjunto cerrado de prestamos de origen ruso segun su pronunciacion habitual (`loan_o.json`).

El entrenamiento se hizo desde cero, sin pesos preentrenados, sobre aproximadamente 45.700 enunciados sinteticos de uzbek (unas 90 horas de audio) repartidos en las cuatro voces, con entre 11.200 y 11.600 enunciados por voz. El checkpoint publicado corresponde al paso 104.737. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales. Como salvaguarda de inferencia, `infer.py` incluye una proteccion que impide que el tono predicho caiga mas de unos cinco semitonos por debajo de la media de la propia frase; se puede desactivar con `--no-pitch-guard`.

## Capacidades

- Sintesis de voz en uzbek latino a 24 kHz mono a partir de texto plano.
- Cuatro voces integradas seleccionables: jasur, nilufar, madina y bekzod.
- Normalizacion de numeros enteros a palabras en uzbek (por ejemplo, `120000` se convierte en "bir yuz yigirma ming").
- Control de velocidad mediante el parametro `--speed` (valores por debajo de 1 ralentizan la locucion).
- Control de semilla (`--seed`) para reproducibilidad y de hilos (`--threads`) para ajustar el uso de CPU.
- Procesamiento por lotes desde fichero de texto (`--text-file`) y modo de limpieza (`--clean`).
- Inferencia en CPU sin GPU, con 0,38 s para 30 s de audio usando 4 hilos.
- API Python sencilla: `infer.load()` e `infer.synthesize(model, texto, voz)`.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- **Atencion al cliente automatizada en uzbek**: integrar el modelo en un IVR o chatbot telefonico para leer respuestas dinamicas generadas por un LLM; su coste de CPU permite desplegarlo en el mismo servidor de aplicaciones sin GPU dedicada.
- **Lectura de notificaciones y avisos transaccionales**: generar mensajes de voz para confirmaciones de cita, recordatorios o alertas de pago, aprovechando la normalizacion automatica de numeros (fechas, importes en sum) que el front end ya resuelve.
- **Accesibilidad para hablantes de uzbek**: convertir articulos, correos o documentos a audio para personas con discapacidad visual o baja alfabetizacion, con las cuatro voces como opcion de preferencia.
- **Aprendizaje de uzbek para extranjeros**: producir material de escucha con pronunciacion controlada y velocidad ajustable (`--speed 0.9`) para ejercicios de comprension auditiva.
- **Prototipado rapido de productos de voz**: al ocupar 18 MB y no requerir GPU, se puede embeber en contenedores ligeros o en dispositivos de borde para validar hipotesis de producto antes de invertir en un TTS comercial.
- **Locucion de contenidos para podcasts o audiolibros cortos**: generar borradores de narracion en uzbek para revision editorial, sustituyendo la locucion humana en fases tempranas del flujo de produccion.
- **Sistemas de anuncios publicos o kioscos**: sintetizar avisos en estaciones, aeropuertos o comercios donde se necesite una voz uzbeka consistente y de bajo mantenimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (tipo MMLU, HumanEval, GSM8K u otros). El unico dato de rendimiento medido es la velocidad de inferencia en CPU:

| Hilos | Tiempo para 30 s de audio |
|---|---|
| 4 | 0,38 s |
| 1 | 0,75 s |

Medido con `code/infer.py`, torch 2.14.1 (build CPU), en una VM cloud con Intel Xeon a 2,20 GHz y 12 vCPU, mediana de 4 ejecuciones tras un calentamiento. El autor advierte que la velocidad en otras CPU puede diferir.

## Requisitos de hardware

- **VRAM**: no aplica; el modelo no requiere GPU. Los pesos ocupan aproximadamente 18 MB en memoria.
- **GPU recomendadas**: ninguna necesaria. Cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja practica frente a CPU.
- **CPU**: funciona en CPU convencional; el autor midio 0,38 s para 30 s de audio con 4 hilos en un Xeon a 2,20 GHz. Cabe en cualquier maquina con unos pocos cientos de MB de RAM libre.
- **Consumer GPU**: irrelevante, ya que el modelo esta disenado para CPU; se puede ejecutar en cualquier portatil actual.
- **Opciones de despliegue**: el repositorio incluye `code/infer.py` con CLI y API Python; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo TTS de este tipo).
- **Latencia y throughput**: 0,38 s por cada 30 s de audio con 4 hilos; 0,75 s con 1 hilo. El throughput escala con el numero de hilos configurado.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto / alcance | Licencia | Ejecucion |
|---|---|---|---|---|---|
| repli-ai/nano-uzbek-tts | 4,5 M | uzbek (latino) | TTS mono, 4 voces, 24 kHz | Apache-2.0 | CPU |
| Piper (rhasspy) | variable por voz, tipicamente 5-20 M | multiples idiomas, incluido uzbek en algunos modelos de la comunidad | TTS mono, voces por modelo | MIT / GPL segun voz | CPU |
| Coqui TTS (XTTS v2) | ~470 M | 17 idiomas, uzbek no incluido oficialmente | TTS multilingue con clonacion | Coqui Public Model License (no comercial) | GPU recomendada |
| Meta MMS-TTS | ~36 M por idioma | 1.100+ idiomas, incluido uzbek | TTS mono por idioma | CC-BY-NC 4.0 | CPU/GPU |

La comparativa es aproximada: no se dispone de datos de calidad subjetiva (MOS) del modelo de repli-ai frente a estas alternativas, por lo que la eleccion practica depende de la licencia (Apache-2.0 es mas permisiva que Coqui o MMS para uso comercial) y del coste de despliegue (CPU frente a GPU).

## Limitaciones y advertencias

- Solo acepta uzbek en alfabeto latino. Las letras cirilicas, los simbolos y los decimales no estan soportados y se sustituyen por una pausa, por lo que hay que escribir el texto como palabras uzbekas en latino.
- Las cuatro voces son sinteticas y los nombres son solo etiquetas internas; no corresponden a grabaciones de personas reales.
- El modelo se entrena con enunciados sinteticos, no con habla humana real, lo que puede limitar la naturalidad y la variabilidad prosodica frente a modelos entrenados con corpus humanos.
- No se han publicado evaluaciones de calidad (MOS, WER de un ASR de referencia) ni benchmarks comparativos; la calidad real debe validarse con escuchas propias.
- La proteccion de tono en `infer.py` limita las caidas de pitch a unos cinco semitonos por debajo de la media de la frase; desactivarla puede producir artefactos prosodicos.
- No hay soporte de clonacion de voz, control emocional, SSML ni marcas de estilo; el unico control es la velocidad y la eleccion de voz.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad ni soporte documentado mas alla de la model card.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar la licencia del codigo base tiny-voca (tambien Apache-2.0) y de las dependencias de `requirements.txt`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/repli-ai/nano-uzbek-tts
- Repositorio del codigo base tiny-voca: https://github.com/n4ze3m/tiny-voca
- Muestras de audio: https://huggingface.co/repli-ai/nano-uzbek-tts/tree/main/samples
- Paper: no disponible
- Blog o demo: no disponible
- Repositorio del modelo: no disponible
