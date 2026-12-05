# Phoonnx/vits-en_us-pda_subnautica

## Resumen

vits-en_us-pda_subnautica es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx en formato ONNX para su uso con su librería de inferencia homónima. El modelo original, denominado pda-subnautica, fue entrenado por el autor Aquaaa123 y deriva del proyecto Piper TTS, un ecosistema de voces ligeras orientadas a ejecución local en CPU. Phoonnx se limita a reempaquetar los pesos para que puedan consumirse desde su propia librería y desde el asistente de voz OVOS.

La relevancia de este modelo es acotada y muy específica: se trata de una voz inglesa (en-US) de un solo hablante, con un timbre que, por el nombre del checkpoint, reproduce la voz del PDA de Subnautica. No es un modelo de lenguaje ni un sistema de razonamiento: es un sintetizador acústico que convierte fonemas IPA generados por espeak-ng en audio WAV. Su utilidad práctica reside en integrarlo en asistentes de voz locales, videojuegos o proyectos de accesibilidad que necesiten TTS sin depender de servicios en la nube.

El repositorio ocupa aproximadamente 0,1 GB y acumula 109 descargas en el momento de la consulta, con licencia MIT. La entrada de texto no es texto plano directo: phoonnx delega la normalización y la fonemización en la librería scriptconv, que usa espeak-ng para producir los fonemas IPA que consume el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Autor del modelo original | Aquaaa123 |
| Empaquetado por | Phoonnx |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python) |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional, un decodificador acústico basado en flujos normalizadores y un discriminador adversarial multiperiodo para el entrenamiento. Genera audio directamente a partir de fonemas sin necesidad de un vocoder externo, lo que reduce la latencia y simplifica el despliegue. El modelo se distribuye en formato ONNX, lo que permite ejecución en CPU sin dependencias de CUDA.

No se dispone de información sobre el número de tokens de audio empleados en el entrenamiento, la composición del dataset, la duración total de las grabaciones ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables habitualmente a TTS). Tampoco se documentan innovaciones técnicas adicionales más allá del propio empaquetado para phoonnx y de la integración con espeak-ng como fonemizador. La model card indica que el modelo original proviene de Aquaaa123/piper-tts-pda-subnautica, pero no detalla el proceso de entrenamiento seguido por ese autor.

## Capacidades

- Síntesis de voz en inglés estadounidense (en-US) a partir de fonemas IPA generados por espeak-ng.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integración con el asistente de voz OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en el navegador mediante phoonnx.js, con entrada espeak o Unicode.
- Reproducción de un timbre concreto (voz del PDA de Subnautica), útil para proyectos temáticos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No es multilingüe: solo inglés estadounidense.
- No dispone de modo thinking ni de control de emociones o estilo más allá del que permita el propio checkpoint.

## Casos de uso

- Asistente de voz local en OVOS: el modelo se selecciona en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx` y se usa para leer respuestas del asistente sin conexión a internet, aprovechando su reducido tamaño (0,1 GB) y su ejecución en CPU.
- Mods de videojuegos con temática Subnautica: al reproducir el timbre del PDA original, encaja en mods o total conversions que quieran mantener la ambientación sonora sin extraer recursos propietarios del juego.
- Lectura de textos en aplicaciones de accesibilidad: puede integrarse en lectores de pantalla o herramientas de lectura para usuarios angloparlantes, generando WAV bajo demanda con phoonnx.
- Generación de audio para prototipos de interfaz conversacional: útil en fases de diseño de producto para simular respuestas habladas antes de contratar un servicio TTS en la nube.
- Síntesis en el navegador con phoonnx.js: permite crear demos web interactivas que sinteticen voz en el cliente sin servidor, usando la entrada espeak o Unicode que ofrece la librería JavaScript.
- Pruebas de pipelines TTS en CI: al ser un modelo ONNX pequeño y con licencia MIT, puede incorporarse a tests automatizados que verifiquen la integración de phoonnx o scriptconv sin coste de API.
- Contenido audiovisual de fans: generación de narraciones o avisos con la voz del PDA para vídeos, pódcast o proyectos de ficción sonora no comerciales o comerciales, dado que la licencia MIT lo permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ejecutarse en ONNX sobre CPU, no requiere GPU.
- GPU recomendadas: no aplica; el modelo está pensado para CPU. Cualquier GPU compatible con ONNX Runtime podría acelerar la inferencia, pero no se documentan cifras.
- ¿Cabe en GPU de consumo? Sí, con toda probabilidad, dado el tamaño del repositorio (0,1 GB), aunque no se especifican requisitos oficiales.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, phoonnx.js en el navegador. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput: no disponibles.
- Dependencia externa: es necesario instalar espeak-ng (`apt install espeak-ng`) o el extra `phoonnx[espeak]`, que incluye el port espyak. La model card advierte que algunos fonemas de espyak difieren de espeak-ng y pueden producir pronunciaciones incorrectas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| vits-en_us-pda_subnautica (este) | VITS | en-US | 0,1 GB | MIT | ONNX | Voz temática Subnautica, empaquetado phoonnx |
| Otras voces Piper TTS (p. ej. en_US-lessac-medium) | VITS | en-US | ~0,06-0,1 GB | MIT | ONNX | Voces genéricas de Piper, sin timbre temático |
| Coqui TTS (modelos VITS multilingües) | VITS / otros | Multilingüe | Variable | MPL-2.0 / otras | PyTorch, ONNX | Mayor tamaño y dependencias, más flexible |
| Kokoro TTS | StyleTTS2-like | en, y otros | ~0,08-0,3 GB | Apache 2.0 | ONNX | Voces más naturales, ecosistema distinto |

La comparación se basa en características generales de la familia VITS y de otros TTS ligeros; no se dispone de métricas objetivas (MOS, latencia) para este checkpoint concreto. La principal diferencia frente a otras voces Piper es el timbre temático y el empaquetado específico para phoonnx.

## Limitaciones y advertencias

- Modelo de un solo hablante y un solo idioma (en-US); no admite otros idiomas ni cambio de voz.
- Requiere espeak-ng o espyak para la fonemización; sin ellos, la inferencia falla o produce pronunciaciones incorrectas.
- Las diferencias entre espeak-ng y espyak pueden provocar errores de pronunciación en algunas palabras.
- No se documentan sesgos específicos, pero al ser una voz sintética entrenada con datos no descritos, puede reproducir sesgos prosódicos o de pronunciación del corpus original.
- Riesgo de alucinación acústica: como todo TTS, puede generar artefactos o entonaciones extrañas ante textos fuera de distribución (siglas, números, nombres propios).
- No hay información sobre el dataset de entrenamiento ni sobre la calidad objetiva (MOS) del modelo.
- Licencia MIT permite uso comercial, pero el timbre imita la voz de un personaje de Subnautica; conviene revisar posibles implicaciones de propiedad intelectual del personaje antes de un uso comercial destacado.
- No apto para tareas de razonamiento, código, matemáticas, visión ni agentes; es exclusivamente un sintetizador de voz.
- La fecha de creación del repositorio (2026-11-14) es posterior a la fecha actual en muchos entornos; verificar la vigencia y el soporte del paquete `phoonnx` en su versión pre-release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-pda_subnautica
- Modelo original: https://huggingface.co/Aquaaa123/piper-tts-pda-subnautica
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
