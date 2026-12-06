# Phoonnx/vits-ca_es-multispeaker

## Resumen

vits-ca_es-multispeaker es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Projecte AINA y empaquetado por Phoonnx en formato ONNX para su uso con la librería phoonnx. El modelo convierte texto en catalán (ca-ES) a audio, tomando como entrada los caracteres del texto (graphemes) y produciendo una señal de voz. Es un modelo multispeaker, lo que significa que puede generar voces de varios hablantes distintos a partir del mismo conjunto de pesos.

La relevancia de este paquete radica en su formato: al estar exportado a ONNX y distribuido a través de phoonnx, se puede ejecutar en entornos Python y en el ecosistema OVOS sin necesidad de depender del framework original de Coqui. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace ligero y adecuado para despliegues en dispositivos con recursos limitados. Está publicado bajo licencia GPL-3.0, lo que condiciona su uso en productos propietarios.

El modelo se limita al catalán y no cubre otras lenguas, aunque su nombre incluya "es" (probablemente por la variante ca-ES). No se dispone de información sobre el número de parámetros, la longitud de contexto ni los datos de entrenamiento en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | catalán (ca-ES) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres (graphemes) |
| Multihablante | sí (multispeaker) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normales y un discriminador adversarial. El modelo original fue entrenado por Projecte AINA y posteriormente exportado a ONNX por Phoonnx. La entrada se procesa mediante un fonemizador de grafemas (`GraphemePhonemizer`) de la librería scriptconv, que normaliza el texto y lo convierte en la secuencia de entrada del modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni otras innovaciones técnicas (decodificación especulativa, atención lineal, etc.) en la documentación proporcionada. El modelo es multispeaker, lo que implica que el entrenamiento incluyó datos de varios hablantes, pero no se detallan las condiciones.

## Capacidades

- Síntesis de voz a partir de texto en catalán (ca-ES).
- Generación de audio con múltiples voces (multispeaker).
- Entrada basada en grafemas, sin necesidad de transcripción fonética manual.
- Integración con la librería phoonnx para Python y con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en formato ONNX, lo que facilita el despliegue en distintos entornos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, visión, audio de entrada ni modo thinking.

## Casos de uso

- Asistentes de voz en catalán: el modelo puede integrarse en un asistente doméstico (por ejemplo, OVOS) para leer respuestas en voz alta, gracias a su formato ONNX y a la integración con el plugin de phoonnx.
- Lectura de contenidos web o documentos: se puede usar para convertir artículos o notificaciones en audio en catalán, con la ventaja de que el modelo es ligero (0,1 GB) y cabe en dispositivos de bajos recursos.
- Sistemas de accesibilidad: generación de voz para personas con discapacidad visual que necesiten leer texto en catalán, seleccionando entre varias voces (multispeaker) según preferencia.
- Audiolibros y podcasts automatizados: síntesis de texto largo en catalán, aunque se desconoce la longitud máxima de entrada; se recomienda dividir en fragmentos.
- Interfaces de voz para aplicaciones móviles o embebidas: al estar en ONNX y ser pequeño, puede ejecutarse en Raspberry Pi u otros dispositivos edge con recursos limitados.
- Pruebas de concepto en investigación de TTS: sirve como base para experimentos con VITS en catalán, al ser un paquete listo para usar con phoonnx y scriptconv.
- Generación de avisos y anuncios en catalán para sistemas de megafonía o telecomunicaciones, con selección de voz según el contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que es probable que quepa en GPUs con poca memoria, pero no se confirma.
- GPU recomendadas: no disponible; al ser un modelo ONNX pequeño, podría ejecutarse en CPU y en GPUs consumer, pero no hay datos oficiales.
- ¿Cabe en GPU consumer? Probablemente sí, dado el tamaño del repositorio, pero no se especifica.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Multihablante | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|---|
| vits-ca_es-multispeaker (este) | VITS | ca-ES | sí | GPL-3.0 | ONNX | 0,1 GB |
| projecte-aina/tts-ca-coqui-vits-multispeaker | VITS | ca-ES | sí | GPL-3.0 | Coqui (no ONNX) | no disponible |
| Otros modelos VITS para catalán | VITS | ca-ES | variable | variable | variable | no disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta catalán (ca-ES); no se ha entrenado para otros idiomas.
- La licencia GPL-3.0 es copyleft y puede imponer restricciones al uso comercial en productos propietarios; es necesario revisar las obligaciones de distribución del código fuente.
- No se dispone de información sobre sesgos, riesgo de alucinación (en TTS, errores de pronunciación o entonación) ni limitaciones de contexto.
- El modelo es multispeaker, pero no se documenta cuántas voces incluye ni sus características.
- Al ser un paquete ONNX, puede requerir dependencias específicas de phoonnx y scriptconv; la compatibilidad con otras herramientas no está garantizada.
- No hay datos sobre latencia, throughput ni calidad perceptual (MOS) en la documentación.
- La fecha de creación indicada (2026) es futura y podría ser un error en los metadatos; conviene verificar la vigencia del repositorio.

## Enlaces

- [Hugging Face: Phoonnx/vits-ca_es-multispeaker](https://huggingface.co/Phoonnx/vits-ca_es-multispeaker)
- [Modelo upstream: projecte-aina/tts-ca-coqui-vits-multispeaker/model](https://huggingface.co/projecte-aina/tts-ca-coqui-vits-multispeaker/tree/main/model)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Colección VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
