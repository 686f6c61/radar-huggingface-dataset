# Phoonnx/vits-en_GB-alba-medium

## Resumen

Phoonnx/vits-en_GB-alba-medium es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su librería ONNX de TTS. El modelo original procede de Rhasspy, concretamente de la colección piper-voices en la ruta en_GB/alba/medium, y ha sido reconvertido al formato ONNX para su uso con la librería phoonnx. Genera voz sintética en inglés británico (en-GB) a partir de fonemas espeak en alfabeto IPA.

El modelo resuelve el problema de la síntesis de voz local y ligera: con un repositorio de solo 0,1 GB, permite generar audio WAV en Python o integrarse en el asistente OVOS mediante el plugin ovos-tts-plugin-phoonnx. Es relevante para desarrolladores que necesitan TTS offline, sin dependencia de APIs en la nube, con licencia MIT y una huella de almacenamiento mínima.

Cabe destacar que el propio autor indica que este repositorio ha sido reemplazado por una versión retrenada sobre los modelos base Piper 1.5 (Phoonnx/vits-en_gb-alba-medium-espeak-v2), por lo que este modelo debe considerarse una versión heredada. No se dispone de datos sobre número de parámetros, longitud de contexto ni composición del dataset de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | en-GB (ingles britanico) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |
| Autor original | Rhasspy (upstream) |
| Empaquetado por | Phoonnx |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. El modelo genera directamente la forma de onda a partir de la secuencia de fonemas, sin necesidad de un vocoder separado en tiempo de inferencia.

El modelo original fue entrenado por Rhasspy como parte de la colección piper-voices, en la variante en_GB/alba/medium. Según la model card, el upstream retrenó esta voz sobre los modelos base Piper 1.5, lo que dio lugar a la versión v2 que reemplaza a este repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). La entrada no es texto crudo, sino fonemas generados por espeak-ng (o por el port espyak incluido en el extra de phoonnx), lo que constituye la innovación técnica principal del pipeline: la normalización y fonemización se delega a la librería scriptconv.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles britanico (en-GB) a partir de texto.
- Generacion de audio WAV mediante el metodo synthesize_wav de la voz cargada.
- Entrada basada en fonemas espeak en alfabeto IPA, lo que permite control fino de la pronunciacion si se generan los fonemas manualmente.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx y configuracion en mycroft.conf.
- Ejecucion en navegador a traves de phoonnx.js, con demo en vivo en tigregotico.pt/demo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada exclusivamente al ingles britanico.

## Casos de uso

- Asistente de voz local en OVOS: el modelo se integra como plugin de TTS configurando la voz piper/en_GB-alba-medium en mycroft.conf, lo que permite respuestas habladas offline sin enviar texto a servicios externos.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: con 0,1 GB de repositorio y formato ONNX, el modelo puede empaquetarse dentro de una aplicacion de escritorio para leer en voz alta eventos del sistema con baja latencia.
- Accesibilidad para personas con discapacidad visual: sintesis de texto a voz en ingles britanico para lectores de pantalla o herramientas de lectura de documentos, funcionando completamente en local.
- Generacion de audiolibros o contenido narrado: el pipeline permite procesar texto por frases y volcar cada una a un fichero WAV mediante synthesize_wav, adecuado para narracion por lotes.
- Pruebas automatizadas de sistemas de voz: al ser un modelo ligero y determinista en su pipeline, sirve para validar integraciones de TTS en CI/CD sin coste de API.
- Prototipado de interfaces conversacionales en navegador: mediante phoonnx.js se puede ejecutar la voz en el cliente y generar audio sin backend, util para demos y MVPs.
- Educacion y aprendizaje de pronunciacion: la entrada por fonemas IPA permite construir herramientas que muestren y sinteticen la pronunciacion britanica de palabras concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo VITS de tipo medium con repositorio de 0,1 GB, la huella de memoria es reducida, pero no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime, sin requisitos de GPU especificados.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS, phoonnx.js en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS VITS).
- Latencia y throughput estimados: no disponibles.
- Dependencia adicional: espeak-ng instalado en el sistema (por ejemplo apt install espeak-ng) o el extra phoonnx[espeak] con el port espyak.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Tamano repo | Estado |
|---|---|---|---|---|---|---|
| Phoonnx/vits-en_GB-alba-medium | VITS | en-GB | ONNX | MIT | 0,1 GB | Heredado (reemplazado por v2) |
| Phoonnx/vits-en_gb-alba-medium-espeak-v2 | VITS (Piper 1.5) | en-GB | ONNX | MIT (upstream) | no disponible | Activo, reemplaza al anterior |
| rhasspy/piper-voices (en_GB/alba/medium) | VITS | en-GB | ONNX | MIT | no disponible | Upstream original |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo heredado: el autor indica explicitamente que este repositorio ha sido reemplazado por Phoonnx/vits-en_gb-alba-medium-espeak-v2, retrenado sobre Piper 1.5; para nuevos desarrollos deberia evaluarse la version v2.
- Dependencia de espeak-ng: sin espeak-ng instalado, el pipeline usa el port espyak, cuyos fonemas difieren en algunos casos y pueden provocar pronunciaciones incorrectas.
- Idioma unico: solo soporta ingles britanico (en-GB); no es adecuado para otros idiomas o acentos.
- Entrada por fonemas: el modelo no acepta texto crudo directamente; requiere la capa de normalizacion y fonemizacion de scriptconv, lo que anade complejidad al despliegue.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero puede producir pronunciaciones erroneas o artefactos de audio ante entradas fuera de dominio o fonemas mal formados.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al ser una voz sintetica unica, no representa diversidad de hablantes.
- Licencia MIT: permite uso comercial, pero la model card remite a la licencia declarada por el upstream (rhasspy/piper-voices), por lo que conviene verificar los terminos en el repositorio original antes de un despliegue comercial.
- Sin datos de benchmarks: no hay metricas objetivas de calidad (MOS) ni de latencia publicadas, lo que dificulta la evaluacion previa en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_GB-alba-medium
- Version retrenada (v2): https://huggingface.co/Phoonnx/vits-en_gb-alba-medium-espeak-v2
- Upstream en Rhasspy piper-voices: https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_GB/alba/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
