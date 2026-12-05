# Phoonnx/vits-en_us-glados

## Resumen

`Phoonnx/vits-en_us-glados` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo original procede de `rokeya71/VITS-Piper-GlaDOS-en-onnx`, que a su vez deriva del ecosistema Piper, y reproduce la voz del personaje GlaDOS del videojuego Portal en inglés estadounidense. El empaquetado añade la integración con la cadena de herramientas de Phoonnx (scriptconv para normalización y fonemización mediante espeak-ng) y con el asistente OVOS.

Se trata de un modelo compacto: el repositorio completo ocupa aproximadamente 0,1 GB, lo que corresponde a un checkpoint VITS de pocos millones de parámetros en formato ONNX. Su relevancia es práctica más que investigadora: permite incorporar una voz sintética concreta y reconocible en aplicaciones de escritorio, asistentes domésticos o demos web con una huella de recursos mínima, sin necesidad de GPU dedicada.

La licencia declarada es MIT, lo que facilita su uso comercial, aunque conviene revisar la cadena de procedencia (Piper, rokeya71) y las implicaciones de usar una voz asociada a un personaje de ficción propiedad de Valve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés estadounidense (`en-US`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx (Python), phoonnx.js (navegador) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional condicionado por alineamiento monotónico, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo durante el entrenamiento. El resultado es un modelo que genera waveforms directamente a partir de fonemas, sin vocoder separado, con una calidad natural razonable para su tamaño.

No se dispone de información sobre el dataset de entrenamiento original (horas de audio, hablantes, composición), ni sobre si se aplicaron técnicas de fine-tuning o adaptación sobre el checkpoint Piper base. La model card únicamente documenta la cadena de procedencia (`rokeya71/VITS-Piper-GlaDOS-en-onnx` → empaquetado Phoonnx) y el front-end de texto: normalización mediante `scriptconv` y fonemización con `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul`, que requiere espeak-ng instalado en el sistema.

La innovación destacable de este empaquetado no está en el modelo en sí, sino en la integración: expone la voz a través de `TTSModelManager` con nombre `piper_community/rokeya71/en-US_GlaDOS`, permite síntesis directa a WAV y se integra como plugin de OVOS (`ovos-tts-plugin-phoonnx`). También existe un port JavaScript (`phoonnx.js`) que ejecuta voces VITS en el navegador.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense, con salida WAV.
- Voz con timbre característico del personaje GlaDOS (estilo robótico/femenino).
- Entrada fonémica en IPA generada automáticamente por espeak-ng a través de scriptconv.
- Integración con el asistente de voz OVOS mediante plugin de TTS.
- Ejecución en Python (phoonnx) y en navegador (phoonnx.js).
- No soporta tool calling, agentes, razonamiento multi-step ni otras capacidades de LLM: es exclusivamente un modelo TTS.
- No soporta otros idiomas distintos del inglés estadounidense.
- No dispone de control explícito de prosodia, emoción ni velocidad documentado en la información disponible.

## Casos de uso

- Asistente doméstico con OVOS: se selecciona la voz en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx` y el asistente responde con la voz de GlaDOS, aprovechando la integración nativa y el bajo consumo de recursos.
- Demo web interactiva: usando `phoonnx.js` en el navegador se puede ofrecer una demo de síntesis sin backend, útil para prototipos o páginas de presentación.
- Videojuegos y mods: al ser un modelo ONNX ligero y con licencia MIT, puede embeberse en proyectos de fan games o mods de Portal para generar diálogos dinámicos.
- Contenido audiovisual y pódcast: generación por lotes de narraciones con una voz reconocible para vídeos, tráilers o contenido de entretenimiento.
- Pruebas de accesibilidad y lectura de pantalla: sustitución de voces por defecto en aplicaciones de lectura en inglés con una alternativa de bajo coste computacional.
- Investigación en TTS: punto de partida para estudiar el pipeline VITS + espeak + ONNX y experimentar con adaptación de voz o cuantización.
- Integración en pipelines de CI para pruebas de audio: generar clips de referencia de forma determinista y rápida en servidores sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (~0,1 GB) es plausible ejecutarlo en CPU sin GPU dedicada.
- GPU recomendadas: no se documentan; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería sobrada, y probablemente innecesaria.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin OVOS (`ovos-tts-plugin-phoonnx`). Al ser ONNX, puede ejecutarse con ONNX Runtime directamente.
- Latencia y throughput: no disponibles en la información proporcionada.
- Dependencia externa: es necesario instalar espeak-ng (o el extra `phoonnx[espeak]` con espyak), y se advierte de que algunos fonemas de espyak difieren de espeak-ng y pueden producir pronunciaciones incorrectas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Phoonnx/vits-en_us-glados | VITS | en-US | ONNX | MIT | Voz GlaDOS, empaquetado Phoonnx |
| rokeya71/VITS-Piper-GlaDOS-en-onnx | VITS (Piper) | en-US | ONNX | MIT | Modelo upstream del anterior |
| Otras voces Piper (p. ej. en_US-amy, en_US-lessac) | VITS (Piper) | en-US | ONNX | MIT | Voces genéricas, sin personaje asociado |
| Coqui TTS (XTTS v2) | VITS/flow-based | multilingüe | PyTorch | CPML (no comercial) | Mayor calidad y clonación de voz, pero licencia restrictiva |
| Kokoro-82M | StyleTTS2-like | multilingüe | PyTorch/ONNX | Apache 2.0 | Modelo más reciente con mejor naturalidad y mayor tamaño |

No se dispone de métricas objetivas (MOS, WER) para comparar cuantitativamente con las alternativas.

## Limitaciones y advertencias

- Modelo exclusivamente TTS: no procesa texto libre sin fonemización previa; requiere espeak-ng o espyak.
- Solo inglés estadounidense; no soporta otros idiomas.
- La calidad de pronunciación depende del front-end: con espyak pueden aparecer errores en algunas palabras.
- No hay control documentado de prosodia, emoción, velocidad o estilo.
- Riesgo de artefactos y pronunciaciones incorrectas en palabras poco frecuentes, siglas o nombres propios.
- La voz imita a un personaje de ficción (GlaDOS, Portal, propiedad de Valve); la licencia MIT del checkpoint no resuelve necesariamente los derechos sobre la voz o la marca. Revisar antes de uso comercial.
- La cadena de procedencia (Piper → rokeya71 → Phoonnx) puede implicar condiciones adicionales no reflejadas en la model card.
- No se documentan datos de entrenamiento, sesgos del hablante ni evaluación objetiva de calidad.
- El repositorio tiene pocas descargas (115) y ningún like, lo que sugiere escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-glados
- Modelo upstream: https://huggingface.co/rokeya71/VITS-Piper-GlaDOS-en-onnx
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Paper de VITS: https://arxiv.org/abs/2106.06103
