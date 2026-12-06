# Phoonnx/vits-es-css10

## Resumen

vits-es-css10 es un modelo de síntesis de voz (text-to-speech) en castellano basado en la arquitectura VITS, desarrollado originalmente por Coqui a partir del corpus CSS10 y empaquetado para su uso con phoonnx, la librería de TTS sobre ONNX mantenida por TigreGotico. El modelo toma caracteres del texto como entrada (front-end de grafemas, sin fonemización) y genera audio directamente, lo que simplifica el pipeline de inferencia a costa de depender de una correspondencia grafema-fonema aprendida durante el entrenamiento.

Se trata de un modelo compacto (el repositorio completo ocupa 0,1 GB, incluyendo los pesos en formato ONNX) pensado para síntesis de voz de un único hablante en español, orientado a entornos con recursos limitados y a integraciones dentro del ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`. Su relevancia práctica radica en que ofrece una alternativa ligera, con licencia permisiva BSD-3-Clause y ejecutable vía ONNX Runtime, para asistentes de voz locales y aplicaciones de lectura en castellano.

La información publicada por el autor es escasa: no se detallan el número de parámetros, la longitud de contexto ni los resultados de benchmarks. Esta ficha recoge únicamente los datos verificables de la model card y de los metadatos de Hugging Face, marcando como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; procesa una frase por invocación) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | español (es) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (librería phoonnx) |
| Entrada de texto | caracteres (front-end de grafemas, `GraphemePhonemizer` de scriptconv) |
| Hablantes | no disponible (el corpus CSS10 es de un único hablante por idioma) |
| Tamaño del repositorio | 0,1 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador variacional, un prior normalizing flow, un decodificador generativo y un discriminador adversarial entrenado con pérdidas de reconstrucción y de confrontación. El modelo original fue entrenado por Coqui sobre el corpus CSS10 para español y publicado en la release v0.8.0 de Coqui TTS; esta versión de Phoonnx no reentrena el modelo, sino que lo convierte a ONNX y lo empaqueta para la librería phoonnx.

No se dispone de información sobre el número de tokens, la composición exacta del dataset de entrenamiento ni sobre si se aplicaron técnicas de ajuste fino adicionales (RLHF, DPO u otras), más allá de las propias del entrenamiento adversarial de VITS. El front-end de texto utiliza un `GraphemePhonemizer` de la librería scriptconv, que normaliza el texto y lo convierte en la secuencia de caracteres de entrada; no se emplea un fonemizador basado en IPA.

## Capacidades

- Síntesis de voz a partir de texto en español, con salida en formato WAV.
- Entrada basada en grafemas: no requiere un diccionario fonético externo para el castellano.
- Ejecución sobre ONNX Runtime, con integración directa en Python mediante `phoonnx.model_manager.TTSModelManager`.
- Integración con el ecosistema OVOS a través del plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Normalización de texto previa a la síntesis mediante scriptconv.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No se documenta soporte multilingüe más allá del español.

## Casos de uso

- Asistentes de voz locales en OVOS: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz `coqui/es-css10-vits` en `mycroft.conf` y sustituir servicios de TTS en la nube por síntesis en local, reduciendo latencia y dependencia de red.
- Lectura de textos en aplicaciones de accesibilidad: el modelo convierte frases en castellano a audio WAV mediante `voice.synthesize_wav`, adecuado para lectores de pantalla o herramientas de lectura de documentos en entornos de escritorio.
- Síntesis en dispositivos con recursos limitados: al ocupar 0,1 GB y ejecutarse sobre ONNX Runtime, puede desplegarse en mini-PC, Raspberry Pi o contenedores ligeros donde un modelo TTS de mayor tamaño no cabría.
- Generación de avisos y notificaciones habladas: integrado en pipelines de automatización del hogar, el modelo puede sintetizar mensajes cortos (recordatorios, alertas) a partir de plantillas de texto.
- Prototipado de interfaces conversacionales: al instalarse con `pip install --pre phoonnx` y cargarse mediante el gestor de modelos, sirve para validar flujos de voz en aplicaciones de investigación antes de migrar a un modelo de producción.
- Generación de audio para pruebas automatizadas de sistemas de reconocimiento de voz: la salida WAV permite construir corpus sintéticos en castellano para testear pipelines ASR sin depender de grabaciones humanas.
- Enseñanza de idiomas y materiales didácticos: síntesis de frases en español para ejercicios de pronunciación o audiolibros de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un repositorio de 0,1 GB en ONNX, la huella de memoria es del orden de cientos de MB, compatible con CPU.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en CPU mediante ONNX Runtime, y cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 en adelante) sería suficiente.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño reducido de los pesos.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamaño | Contexto |
|---|---|---|---|---|---|---|
| Phoonnx/vits-es-css10 | VITS | es | BSD-3-Clause | ONNX | 0,1 GB | no disponible |
| Coqui TTS es-css10-vits (original) | VITS | es | BSD-3-Clause | PyTorch (checkpoint) | no disponible | no disponible |
| Otros modelos VITS empaquetados en la colección Phoonnx | VITS | varios | según modelo | ONNX | variable | no disponible |

La comparativa se limita al modelo original de Coqui, del que este deriva, y al resto de la colección VITS de Phoonnx. No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas como Piper o XTTS.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al entrenarse sobre CSS10, un corpus de audiolibros, la voz puede presentar un estilo de lectura poco natural para conversación espontánea.
- Riesgo de alucinación en TTS: la síntesis puede producir pronunciaciones incorrectas en palabras con grafía ambigua, extranjerismos o siglas, al no emplear un fonemizador IPA.
- Limitación de idioma: solo español; no se garantiza un comportamiento correcto con texto en otros idiomas o con mezcla de lenguas.
- Limitación de contexto: no se documenta la longitud máxima de texto por invocación; se recomienda sintetizar por frases.
- Licencia BSD-3-Clause: permite uso comercial y modificación, pero exige conservar el aviso de copyright y la cláusula de exención de responsabilidad; conviene verificar la atribución a Coqui.
- El modelo se distribuye como conversión a ONNX de un checkpoint de Coqui TTS v0.8.0; no se documenta un proceso de validación de calidad de la conversión.
- Para producción, la ausencia de benchmarks y de datos de latencia impide garantizar objetivos de rendimiento sin una evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-es-css10
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Modelo original de Coqui TTS (release v0.8.0): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--es--css10--vits.zip
