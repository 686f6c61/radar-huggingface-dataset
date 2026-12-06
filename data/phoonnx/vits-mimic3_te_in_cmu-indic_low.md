# Phoonnx/vits-mimic3_te_IN_cmu-indic_low

## Resumen

El modelo `vits-mimic3_te_IN_cmu-indic_low` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su proyecto Mimic 3 y empaquetado por Phoonnx en formato ONNX para su uso con la librería `phoonnx`. Concretamente, se trata de una voz para telugu (código ISO `te`, variante `te-IN`) entrenada sobre el corpus CMU Indic, en su variante de calidad "low".

El modelo resuelve el problema de la síntesis de voz en telugu dentro del ecosistema OVOS/Mycroft, permitiendo a asistentes de voz y aplicaciones de lectura generar audio a partir de texto en ese idioma. Su empaquetado como ONNX facilita el despliegue en entornos Python sin necesidad de frameworks de deep learning pesados, lo que lo hace adecuado para dispositivos con recursos limitados.

La relevancia actual del modelo es limitada pero específica: cubre un idioma con poca oferta de TTS open source de calidad aceptable y se integra en una cadena de herramientas (phoonnx + scriptconv + OVOS) pensada para asistentes de voz. El repositorio ocupa aproximadamente 0,1 GB y la arquitectura VITS es un modelo end-to-end de texto a forma de onda, aunque en este caso la entrada no es texto crudo sino fonemas en alfabeto IPA generados por Epitran.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | telugu (`te`, variante `te-IN`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas Epitran en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de despliegue | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial multiperiodo durante el entrenamiento. El modelo genera directamente la forma de onda a partir de la representación fonética, sin necesidad de un vocoder separado. En este caso concreto, el modelo procede del repositorio `mimic3-voices` de Mycroft AI, en la ruta `voices/te_IN/cmu-indic_low`, lo que indica que fue entrenado sobre el corpus CMU Indic en su configuración de baja calidad (menor número de pasos o menor resolución).

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). La innovación técnica destacable es el empaquetado en ONNX y la integración con `scriptconv`, que realiza la normalización de texto y la conversión a fonemas IPA mediante `EpitranPhonemizer` antes de pasarlos al modelo. Esto implica que el modelo no acepta texto crudo directamente: requiere el preprocesado fonético previo.

## Capacidades

- Síntesis de voz en telugu (`te-IN`) a partir de fonemas IPA generados por Epitran.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Carga y gestión de voces a través de `TTSModelManager` con fusión de voces por defecto.
- Ejecución en Python sin dependencias de frameworks de deep learning pesados (pesos ONNX).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (es un modelo TTS).
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada al telugu; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz en telugu: el modelo se integra en OVOS mediante `ovos-tts-plugin-phoonnx`, permitiendo que un asistente doméstico responda en telugu con una voz local sin depender de servicios en la nube.
- Lectura de textos en aplicaciones de accesibilidad: se puede usar para convertir artículos o notificaciones en audio para usuarios telugu-hablantes con discapacidad visual, gracias a la API `synthesize_wav`.
- Sistemas de anuncios automatizados: en entornos como estaciones de transporte o comercios que requieran anuncios en telugu, el modelo puede generar locuciones pregrabadas o dinámicas sin coste por petición.
- Prototipado de interfaces conversacionales: desarrolladores que quieran validar un flujo de voz en telugu pueden usar este modelo junto con phoonnx para generar respuestas de audio rápidamente en local.
- Generación de audiolibros o contenido educativo: para material didáctico en telugu, el modelo permite sintetizar lecciones o cuentos, aunque la calidad "low" del corpus CMU Indic puede limitar su uso en producción editorial.
- Pruebas de integración en pipelines de TTS: sirve como voz de referencia para validar la cadena scriptconv + phoonnx + OVOS antes de sustituirla por una voz de mayor calidad o de otro idioma.
- Investigación en TTS de bajos recursos: útil para comparar el rendimiento de VITS en telugu frente a otros sistemas y para estudiar el efecto del preprocesado fonético con Epitran.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que es probable que quepa en GPUs con muy poca memoria, pero no se confirma.
- GPU recomendadas: no disponible; al ser un modelo ONNX pequeño, probablemente funciona en CPU sin GPU dedicada, pero no se documenta.
- ¿Cabe en GPU consumer? No disponible; por el tamaño del repositorio (0,1 GB) es altamente probable que sí, pero no se confirma.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-mimic3_te_IN_cmu-indic_low (este) | VITS | Telugu (te-IN) | CC-BY-SA-4.0 | ONNX | Hugging Face (Phoonnx) |
| Otras voces VITS de phoonnx | VITS | Varios | CC-BY-SA-4.0 (según upstream) | ONNX | Colección VITS de Phoonnx |
| Coqui TTS (voces multilingües) | VITS / otros | Varios (incluye algunos indic) | MPL-2.0 / varias | PyTorch | GitHub / Hugging Face |
| IndicTTS / sistemas CMU Indic originales | VITS / otros | Varios indic | Según upstream | Varía | Repositorios académicos |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) en la información proporcionada, por lo que la comparativa se limita a aspectos de licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Calidad "low": la variante `cmu-indic_low` del corpus CMU Indic implica una calidad de síntesis inferior a la de modelos entrenados con más datos o pasos; puede sonar robótica o presentar artefactos.
- Entrada restringida a fonemas IPA: el modelo no acepta texto crudo; requiere el preprocesado de `scriptconv` con `EpitranPhonemizer`, lo que añade una dependencia y un paso adicional en el pipeline.
- Cobertura lingüística limitada al telugu (`te-IN`); no se documentan otros idiomas ni variantes dialectales.
- Licencia CC-BY-SA-4.0: permite uso comercial pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Riesgo de alucinación en TTS: puede generar pronunciaciones incorrectas o audio ininteligible para palabras fuera del vocabulario o con fonemas no vistos durante el entrenamiento.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse sobre un corpus concreto (CMU Indic) puede reflejar las características demográficas y dialectales de dicho corpus.
- Sin datos de benchmarks: no hay métricas objetivas (MOS, inteligibilidad) publicadas, lo que dificulta evaluar su calidad frente a alternativas.
- Repositorio con pocas descargas (102) y sin likes: indica baja adopción y escasa validación por parte de la comunidad.
- Fecha de creación futura (2026-11-14) en los metadatos: posible error en los datos del repositorio; conviene verificar la vigencia del modelo antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-mimic3_te_IN_cmu-indic_low
- Repositorio upstream (Mycroft AI): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/te_IN/cmu-indic_low
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
