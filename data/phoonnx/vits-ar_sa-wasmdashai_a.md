# Phoonnx/vits-ar_sa-wasmdashai_a

## Resumen

vits-ar_sa-wasmdashai_a es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por wasmdashai y empaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo está especializado en árabe saudí (ar-SA) y convierte texto en habla a partir de los caracteres del texto de entrada, sin necesidad de un fonemizador externo basado en diccionario. Su relevancia radica en que ofrece TTS neuronal en formato ONNX, lo que facilita el despliegue en entornos ligeros y su integración en asistentes de voz como OVOS.

El repositorio ocupa aproximadamente 0,1 GB, lo que indica un modelo compacto pensado para inferencia eficiente en CPU o GPU modesta. La licencia MIT permite uso comercial sin restricciones significativas, y su integración con el ecosistema phoonnx/scriptconv simplifica el pipeline de normalización de texto y conversión de grafemas a entrada del modelo.

Al tratarse de un modelo VITS de un solo hablante y un solo idioma, su alcance es acotado: no es un modelo multilingüe ni de propósito general, sino una pieza de infraestructura de voz para aplicaciones en árabe saudí. La información pública disponible es limitada y no incluye datos de entrenamiento, benchmarks ni especificaciones detalladas de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe saudí (ar-SA) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres (grafemas) |
| Tamano del repositorio | 0,1 GB |
| Autor original | wasmdashai |
| Empaquetado | Phoonnx |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de síntesis de voz que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas GAN, además de una pérdida de coincidencia espectrograma-a-forma de onda. Esto permite generar audio de forma end-to-end sin necesidad de un vocoder separado. El modelo concreto es un VITS de un solo hablante para árabe saudí, empaquetado en ONNX.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (no aplica en TTS) ni innovaciones técnicas específicas más allá de la propia arquitectura VITS. El front-end de texto utiliza `GraphemePhonemizer` de la librería scriptconv, que normaliza el texto y lo convierte directamente en la secuencia de entrada del modelo a partir de los grafemas, sin un paso fonémico basado en diccionario.

## Capacidades

- Síntesis de voz a partir de texto en árabe saudí (ar-SA) con entrada a nivel de carácter.
- Generación de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`), configurable mediante `mycroft.conf`.
- Inferencia en formato ONNX, apta para despliegue ligero.
- Normalización de texto y conversión de grafemas a través de scriptconv.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades de visión, audio de entrada ni modo de razonamiento.
- Monolingüe: no soporta otros idiomas distintos del árabe saudí.

## Casos de uso

- Asistentes de voz en árabe saudí: el modelo puede integrarse en OVOS como módulo TTS para leer respuestas del asistente en tiempo real, gracias a su formato ONNX ligero y su licencia MIT.
- Lectura de notificaciones y alertas: aplicaciones de domótica o sistemas de monitorización pueden sintetizar mensajes cortos en árabe saudí sin depender de servicios en la nube.
- Accesibilidad para personas con discapacidad visual: conversión de texto a voz en árabe saudí para lectores de pantalla o aplicaciones de lectura, con despliegue local que evita enviar datos a terceros.
- Sistemas de información al público: paneles informativos, aeropuertos o comercios que necesiten anuncios pregrabados o dinámicos en árabe saudí, generados bajo demanda.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten un TTS rápido y gratuito para validar flujos de voz en árabe saudí antes de invertir en soluciones comerciales.
- Integración en pipelines de CI/CD para pruebas de audio: generación automática de locuciones de prueba en árabe saudí dentro de suites de test de aplicaciones de voz, aprovechando la licencia MIT y el bajo peso del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el tamaño del repositorio (0,1 GB) sugiere un modelo compacto que probablemente cabe en menos de 1 GB de memoria.
- GPU recomendadas: no disponible; por su tamaño, es probable que funcione en GPU consumer (RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo, aunque no se confirma en la documentación.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamano |
|---|---|---|---|---|---|
| vits-ar_sa-wasmdashai_a (este) | VITS | ar-SA | MIT | ONNX | 0,1 GB |
| wasmdashai/vits-ar-sa-A (upstream) | VITS | ar-SA | MIT (según upstream) | no disponible | no disponible |
| Otros modelos VITS de la colección Phoonnx | VITS | varios | MIT | ONNX | variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo sintetiza árabe saudí (ar-SA); no admite otros idiomas ni cambio de voz.
- Un solo hablante: no permite selección de voces ni clonación.
- Sin datos de benchmarks: no es posible evaluar objetivamente su calidad frente a alternativas.
- Información de entrenamiento no disponible: se desconoce la composición del dataset, lo que impide evaluar sesgos o cobertura dialectal.
- Riesgo de pronunciación incorrecta en textos con números, siglas o préstamos lingüísticos, ya que la entrada es a nivel de grafema y depende de la normalización de scriptconv.
- Licencia MIT: permite uso comercial, pero conviene verificar los términos del modelo upstream (wasmdashai/vits-ar-sa-A) por si impone condiciones adicionales.
- Dependencia de la librería phoonnx (versión pre-release) y de scriptconv, lo que puede afectar a la estabilidad en producción.
- Repositorio con pocas descargas (87) y sin likes: comunidad reducida, menor soporte y validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ar_sa-wasmdashai_a
- Modelo upstream: https://huggingface.co/wasmdashai/vits-ar-sa-A
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
