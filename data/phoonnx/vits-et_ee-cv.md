# Phoonnx/vits-et_ee-cv

## Resumen

`Phoonnx/vits-et_ee-cv` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado para la librería ONNX `phoonnx` por el usuario Phoonnx. El modelo está entrenado específicamente para estonio (et-EE) y utiliza como entrada los caracteres del texto (graphemes), sin conversión fonémica compleja. Su propósito es convertir texto escrito en estonio en audio inteligible, y su relevancia radica en que ofrece una alternativa ligera (0,1 GB), de licencia permisiva (BSD-3-Clause) y desplegable en formato ONNX, lo que facilita su integración en entornos de producción y sistemas embebidos.

El modelo procede de la release v0.8.0 de Coqui TTS, donde figura como `tts_models--et--cv--vits`, entrenado presumiblemente con el corpus Common Voice en estonio. Al estar empaquetado para `phoonnx`, se integra con el ecosistema OVOS (OpenVoiceOS) mediante el plugin `ovos-tts-plugin-phoonnx`, lo que lo hace útil para asistentes de voz y aplicaciones de accesibilidad en estonio.

La información disponible sobre arquitectura interna, número de parámetros y datos de entrenamiento es limitada; esta ficha se limita a lo declarado en la model card y en los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS, no aplica ventana de contexto) |
| Tipos de cuantización | no disponible (pesos en ONNX; cuantización no declarada) |
| Idiomas soportados | estonio (et, et-EE) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Tamaño del repositorio | 0,1 GB |
| Entrada de texto | caracteres (graphemes) |
| Pipeline | text-to-speech |
| Librería | phoonnx |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo basado en flujos normales y un discriminador adversarial para el entrenamiento. Este modelo concreto sigue la implementación de Coqui TTS y se distribuye como pesos ONNX para inferencia.

El modelo fue entrenado por Coqui y publicado en la release v0.8.0 de su repositorio. Según la model card, el corpus de entrenamiento corresponde a Common Voice (etiqueta `cv`), aunque no se especifican el número de horas, el número de tokens ni si hubo etapas de ajuste fino con RLHF o DPO. La entrada de texto se procesa mediante `GraphemePhonemizer` de la librería `scriptconv`, que normaliza el texto y lo convierte directamente en caracteres, sin fonemización explícita. No se declaran innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz a partir de texto escrito en estonio (et-EE).
- Entrada basada en grafemas (caracteres), sin necesidad de un diccionario fonético externo.
- Generación de audio en formato WAV mediante la API de `phoonnx`.
- Integración con el ecosistema OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en formato ONNX, lo que permite inferencia sin dependencia de PyTorch en producción.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- Capacidad multilingüe limitada al estonio; no se declaran otros idiomas.

## Casos de uso

- Asistentes de voz en estonio: el modelo puede integrarse en OVOS mediante `ovos-tts-plugin-phoonnx` para leer respuestas del asistente en voz alta, gracias a su formato ONNX ligero y su licencia permisiva.
- Accesibilidad web y lectura de contenido: se puede usar para convertir artículos o textos de interfaz en audio para usuarios con discapacidad visual, dado su bajo requisito de recursos (0,1 GB).
- Sistemas de navegación por voz en dispositivos embebidos: al ser un modelo ONNX pequeño, cabe en dispositivos con recursos limitados y permite anuncios de navegación en estonio sin conexión a la nube.
- Audiolibros y locuciones automatizadas: útil para generar narraciones de documentos largos en estonio, siempre que se trocee el texto en frases por la ausencia de contexto largo declarado.
- Integración en pipelines de CI/CD para pruebas de voz: se puede usar como generador de audio de referencia en tests automatizados de sistemas de reconocimiento de voz en estonio.
- Prototipado rápido de aplicaciones TTS: la instalación vía `pip install --pre phoonnx` y la carga del modelo permiten validar ideas de producto con voz en estonio en pocos minutos.
- Telefonía y sistemas IVR: para mensajes pregrabados dinámicos en estonio en centralitas y servicios de atención telefónica, aunque la calidad y naturalidad no están documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que el modelo es muy ligero y probablemente quepa en GPU de gama baja o incluso en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, aunque no hay datos oficiales.
- ¿Cabe en GPU consumer? Sí, por el tamaño del repositorio (0,1 GB), es altamente probable que quepa en cualquier GPU consumer, pero no se confirma en la documentación.
- Opciones de despliegue: `phoonnx` (Python y OVOS), con pesos ONNX; no se declaran integraciones con vLLM, llama.cpp, Ollama o TGI (estas herramientas no aplican a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamaño | Licencia | Formato |
|---|---|---|---|---|---|
| Phoonnx/vits-et_ee-cv | VITS | estonio | 0,1 GB | BSD-3-Clause | ONNX |
| Coqui TTS VITS (otros idiomas) | VITS | varios | variable | BSD-3-Clause (según modelo) | PyTorch / ONNX |
| Modelos TTS multilingües comerciales | variable | múltiples | no disponible | propietaria | API |

No se dispone de datos de rendimiento comparativo (MOS, RTF) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con Common Voice, puede reflejar sesgos de los hablantes del corpus (edad, género, acento).
- Riesgo de alucinación: en TTS se traduce en pronunciaciones incorrectas o artefactos de audio ante texto fuera de dominio, abreviaturas o números no normalizados.
- Limitaciones de contexto o idioma: solo estonio (et-EE); no soporta otros idiomas ni code-switching declarado.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución y sin endoso; conviene revisar los términos del corpus Common Voice subyacente.
- Caveats para producción: no se documentan métricas de calidad (MOS), latencia ni throughput; la entrada es por grafemas, lo que puede degradar la pronunciación en palabras extranjeras o siglas.
- El modelo está marcado como pre-release en la instalación (`pip install --pre phoonnx`), lo que implica posible inestabilidad de la librería.
- Fecha de creación del repositorio (2026-11-14) posterior a la fecha actual de referencia; verificar disponibilidad y vigencia.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-et_ee-cv
- Upstream Coqui TTS v0.8.0: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--et--cv--vits.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
