# Phoonnx/vits-de_de-glados_turret-high

## Resumen

vits-de_de-glados_turret-high es un modelo de síntesis de voz (text-to-speech) en alemán, empaquetado por Phoonnx a partir del modelo original de systemofapwne, alojado en el repositorio piper-de-glados (ruta de/de_DE/glados-turret/high). Se distribuye en formato ONNX y está pensado para ejecutarse con la librería phoonnx, que actúa como motor de inferencia en Python y como plugin de TTS para el ecosistema OVOS/Mycroft.

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un sistema end-to-end que transforma fonemas en forma de onda directamente, sin etapas intermedias de mel-espectrograma. La entrada de texto no es texto plano, sino fonemas en alfabeto IPA generados por espeak-ng (o por su port espyak), lo que condiciona tanto la integración como la calidad de pronunciación.

La relevancia de este modelo es acotada y muy específica: es una voz concreta (variante "glados-turret", de temática GLaDOS) para alemán de Alemania, con licencia MIT, un tamaño de repositorio de 0,1 GB y 117 descargas en el momento de la consulta. No es un modelo generalista ni compite en benchmarks de TTS; su interés está en el despliegue ligero en asistentes de voz y en pipelines de síntesis offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end, fonemas a forma de onda) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | alemán (de-DE) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Libreria de inferencia | phoonnx |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz condicional variacional que combina un codificador de texto, un prior normalizing flow, un decodificador generativo y un discriminador adversarial entrenado de forma conjunta. El resultado es un modelo que genera audio de forma end-to-end a partir de fonemas, sin necesidad de un vocoder separado ni de un modelo acústico intermedio. Esta característica explica su tamaño reducido y su idoneidad para inferencia en CPU o en dispositivos con recursos limitados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. El modelo original procede del repositorio piper-de-glados de systemofapwne, que a su vez se apoya en el ecosistema Piper para la generación de voces. El empaquetado de Phoonnx no modifica los pesos, sino que añade la infraestructura de carga y el front-end de texto (normalización mediante scriptconv y fonemización mediante espeak).

## Capacidades

- Síntesis de voz en alemán (de-DE) a partir de texto, con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante espeak-ng, con soporte alternativo de espyak (port de espeak-ng) cuando no se dispone del binario nativo.
- Integración con el gestor de voces de phoonnx (TTSModelManager) y con el plugin ovos-tts-plugin-phoonnx para asistentes OVOS/Mycroft.
- Ejecución en navegador mediante phoonnx.js, con entrada por espeak o por Unicode.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento extendido; es exclusivamente un modelo de síntesis de voz.
- Capacidad multilingüe limitada a un único idioma (alemán); no se documentan otras lenguas.

## Casos de uso

- Asistentes de voz domésticos en OVOS/Mycroft: el modelo se selecciona en mycroft.conf mediante el plugin ovos-tts-plugin-phoonnx y proporciona respuestas habladas en alemán con una voz concreta, sin depender de servicios en la nube.
- Síntesis offline en aplicaciones de escritorio: al ejecutarse con phoonnx en Python sobre pesos ONNX, permite generar audio sin conexión, útil en entornos con requisitos de privacidad o conectividad intermitente.
- Prototipado de interfaces conversacionales en alemán: la API de synthesize_wav permite integrar la voz en un pipeline de prueba para evaluar la naturalidad y la latencia antes de comprometerse con un proveedor comercial.
- Generación de avisos y locuciones pregrabadas: para sistemas de megafonía, tutoriales o contenido educativo en alemán donde se necesita una voz sintética ligera y de licencia permisiva (MIT).
- Demos web de TTS: mediante phoonnx.js y el demo en tigregotico.pt, se puede ofrecer síntesis en el navegador sin backend, aprovechando el tamaño reducido del modelo (0,1 GB).
- Investigación en fonética y evaluación de front-ends: al depender de espeak-ng, el modelo sirve para comparar la calidad de fonemización entre espeak y espyak, y para estudiar el impacto de los errores de pronunciación en la salida final.
- Integración en robots o dispositivos embebidos: la arquitectura VITS y el formato ONNX permiten inferencia en CPU, lo que facilita su despliegue en hardware de bajo consumo con una voz fija en alemán.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo VITS de 0,1 GB en ONNX, es plausible su ejecución en CPU, pero no se documentan cifras oficiales.
- GPU recomendadas: no disponible; no se especifican modelos de GPU probados (A100, H100, RTX 4090 u otros).
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; el tamaño reducido sugiere que podría ejecutarse en GPU de gama baja, pero no hay datos que lo respalden.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS/Mycroft) y phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput estimados: no disponibles.
- Dependencia externa: es necesario instalar espeak-ng (por ejemplo, apt install espeak-ng) o el extra phoonnx[espeak] para disponer de espyak; sin este componente no se puede fonemizar la entrada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto / notas |
|---|---|---|---|---|---|
| vits-de_de-glados_turret-high (este modelo) | VITS | de-DE | MIT | ONNX | Voz concreta empaquetada para phoonnx; 0,1 GB |
| Piper (voces de la comunidad) | VITS | Multilingüe | MIT (por voz) | ONNX | Ecosistema más amplio de voces; este modelo deriva de él |
| Modelos TTS comerciales (por ejemplo, Azure TTS, Google TTS) | no disponible | Multilingüe | Propietaria | API | No comparables en licencia ni en despliegue offline |
| Alternativas VITS de la colección Phoonnx | VITS | Varios | MIT | ONNX | Misma infraestructura de inferencia; distintas voces e idiomas |

La comparación cuantitativa con alternativas no está disponible: no se han publicado métricas objetivas (MOS, WER, latencia) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una voz sintética concreta, puede reproducir sesgos prosódicos o de pronunciación del corpus original, pero no se detallan.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; sin embargo, la fonemización con espeak o espyak puede producir pronunciaciones incorrectas en palabras fuera del vocabulario o con grafías ambiguas.
- Limitación de idioma: solo alemán (de-DE); no se garantiza un comportamiento correcto con texto en otros idiomas ni con mezclas de lenguas.
- Dependencia de espeak-ng: si se usa espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, según advierte la propia model card.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación, pero los términos del release original (upstream) prevalecen; conviene revisar la licencia del repositorio de origen.
- Caveat para producción: no se han publicado benchmarks ni métricas de calidad; antes de desplegarlo en un sistema real conviene evaluar la naturalidad y la inteligibilidad con muestras representativas del dominio de uso.
- Mantenimiento: el modelo se actualizó por última vez en noviembre de 2026 y cuenta con 0 likes y 117 descargas, lo que sugiere una comunidad reducida y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-de_de-glados_turret-high
- Repositorio upstream (systemofapwne/piper-de-glados): https://huggingface.co/systemofapwne/piper-de-glados/tree/main/de/de_DE/glados-turret/high
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
