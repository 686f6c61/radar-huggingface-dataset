# Phoonnx/vits-sl_si-cv

## Resumen

vits-sl_si-cv es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui a partir de su toolkit TTS (version 0.8.0) y empaquetado posteriormente por Phoonnx para su librería de inferencia ONNX homónima. Resuelve la conversión de texto a audio en esloveno (sl-SI) mediante un front-end basado en grafemas, sin necesidad de un fonemizador específico del idioma. El modelo se distribuye como un artefacto ONNX listo para ejecutarse en Python o integrarse en el ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.

Su relevancia actual es acotada pero concreta: cubre una lengua de bajos recursos como el esloveno con una licencia permisiva (BSD-3-Clause) y un formato de despliegue ligero (repo de 0,1 GB), lo que facilita su integración en asistentes de voz locales y entornos sin conectividad. No es un modelo generativo de propósito general ni compite con los grandes TTS neuronales actuales; es una pieza de infraestructura para pipelines de voz en esloveno.

La información pública disponible es escasa: no se detallan parámetros, contexto ni composición del dataset de entrenamiento más allá de la referencia a Common Voice como corpus de origen. Esta ficha refleja únicamente lo que la model card y los metadatos de Hugging Face permiten verificar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS, variante con front-end de grafemas) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantización | no disponible (se distribuye como ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | esloveno (sl, sl-SI) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un encoder de texto, un prior normalizing flow, un decoder generativo (HiFi-GAN) y un discriminador adversarial entrenado de forma conjunta con una pérdida de coincidencia variacional. Este modelo concreto emplea el front-end de grafemas (`GraphemePhonemizer` de `scriptconv`), lo que significa que el texto de entrada se convierte directamente en caracteres sin pasar por una transcripción fonética intermedia; es una decisión de diseño habitual para idiomas con ortografía relativamente transparente o cuando no se dispone de un fonemizador robusto.

El corpus de entrenamiento referenciado es Common Voice (según la tabla de licencias de la model card: `sl-cv-vits`, `sl-SI`, `Common Voice`). No se especifica el número de horas de audio, el número de tokens ni si hubo etapas de ajuste fino adicionales. Tampoco se documentan innovaciones técnicas más allá de las propias de VITS (entrenamiento adversarial con decoder HiFi-GAN y muestreo estocástico de duraciones). El empaquetado en ONNX por parte de Phoonnx es la aportación práctica principal: elimina la dependencia del framework original de Coqui en tiempo de inferencia.

## Capacidades

- Síntesis de voz a partir de texto en esloveno (sl-SI) con salida WAV.
- Conversión de texto basada en grafemas: no requiere fonemizador específico del idioma.
- Ejecución en CPU y GPU mediante el runtime ONNX, sin necesidad de PyTorch en producción.
- Integración con OVOS/Mycroft a través de `ovos-tts-plugin-phoonnx`.
- Normalización de texto delegada a `scriptconv` (conversión de script y normalización previa a la síntesis).
- No soporta tool calling, function calling, razonamiento multi-paso, visión ni audio de entrada.
- No dispone de modo thinking ni de capacidades multimodales.
- Multilingüismo: únicamente esloveno; no se documentan otras lenguas.

## Casos de uso

- Asistentes de voz locales en esloveno: el modelo puede integrarse en OVOS/Mycroft como motor TTS para respuestas habladas, gracias al plugin oficial y a su formato ONNX ligero (0,1 GB), que permite ejecución en dispositivos de bajos recursos sin conexión.
- Lectura de notificaciones y alertas en sistemas embebidos: al no requerir PyTorch ni GPU, encaja en dispositivos tipo Raspberry Pi para sintetizar mensajes cortos en esloveno con latencia aceptable.
- Accesibilidad para personas con discapacidad visual: conversión de texto a voz en aplicaciones de lectura de pantalla en esloveno, con la ventaja de una licencia BSD-3-Clause que permite redistribución en productos comerciales.
- Generación de audiolibros o contenido narrado en esloveno: útil para prototipos y proyectos de contenido donde no se requiere una voz de estudio, sino una síntesis inteligible y de bajo coste computacional.
- Pruebas de integración en pipelines de CI/CD: el modelo sirve como fixture determinista para validar sistemas de TTS, ya que su empaquetado ONNX y su pequeño tamaño facilitan la inclusión en contenedores de test.
- Investigación en lenguas de bajos recursos: punto de partida para comparativas de TTS en esloveno o para experimentos de adaptación de VITS a otros idiomas eslavos con corpus limitados.
- Sistemas de respuesta de voz interactiva (IVR) en esloveno: síntesis de mensajes predefinidos en centralitas telefónicas, donde el coste por inferencia y la licencia permisiva son determinantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repo (0,1 GB) y la naturaleza de VITS, se espera un consumo de memoria moderado (del orden de cientos de MB), pero no se documenta una cifra oficial.
- GPU recomendadas: no se especifican; al ejecutarse en ONNX Runtime, puede usar GPU compatibles con CUDA o DirectML, pero también CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria libre, aunque no hay confirmación oficial.
- Opciones de despliegue: ONNX Runtime a través de la librería `phoonnx` (Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto / tamaño |
|---|---|---|---|---|---|
| Phoonnx/vits-sl_si-cv | VITS (Coqui) | Esloveno (sl-SI) | BSD-3-Clause | ONNX | no disponible / 0,1 GB |
| Coqui TTS VITS original (sl-cv-vits) | VITS (Coqui) | Esloveno (sl-SI) | BSD-3-Clause | PyTorch (checkpoint) | no disponible |
| Otros VITS de la colección Phoonnx | VITS (Coqui) | Diversos idiomas | BSD-3-Clause | ONNX | no disponible |
| Modelos TTS multilingües Neuronales (p. ej. XTTS) | no disponible en esta ficha | Multilingüe | no disponible | no disponible | no disponible |

La comparación directa con alternativas concretas no está disponible en la información proporcionada; los modelos de la misma colección comparten arquitectura y licencia, pero difieren en idioma y corpus.

## Limitaciones y advertencias

- Modelo mono-idioma: solo esloveno; no admite entrada en otros idiomas ni cambio de voz documentado.
- Front-end de grafemas: al no usar fonemización, la pronunciación de palabras con ortografía irregular o préstamos puede ser incorrecta.
- Calidad de voz no evaluada: no hay muestras, métricas MOS ni benchmarks publicados que permitan estimar la naturalidad o inteligibilidad frente a alternativas.
- Corpus Common Voice: la calidad del audio de origen es variable (grabaciones de voluntarios), lo que puede introducir ruido, acentos y sesgos de hablante en la voz generada.
- Riesgo de alucinación acústica: como todo TTS generativo, puede producir artefactos, ruidos o prosodia anómala en textos largos o con puntuación atípica.
- Licencia BSD-3-Clause: permisiva para uso comercial, pero requiere mantener el aviso de copyright y la cláusula de no endorsement; conviene verificar la procedencia de los datos de Common Voice para usos sensibles.
- Dependencia de `phoonnx` y `scriptconv`: el pipeline de inferencia está atado a estas librerías, lo que limita la portabilidad fuera de su ecosistema.
- Sin datos de parámetros ni de contexto: no es posible dimensionar requisitos de memoria con precisión a partir de la información pública.
- Fecha de creación futura en los metadatos (2026): conviene tratar las fechas del repo con cautela, ya que pueden reflejar un error de registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-sl_si-cv
- Repositorio de phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio de scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Modelo original de Coqui (upstream): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--sl--cv--vits.zip
- Repositorio de Coqui TTS: https://github.com/coqui-ai/TTS
