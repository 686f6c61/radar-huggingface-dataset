# ttsfree/mirror-thasaladev-rangsiman-tts

## Resumen

Mirror sin modificaciones de `thasaladev/rangsiman-tts` (también conocido como Rangsiman TTS 3.0-preview), un modelo de síntesis de voz (texto a habla) en tailandés distribuido en formato ONNX. El repositorio lo mantiene la cuenta `ttsfree` para TTSFree4U (https://ttsfree4u.vercel.app), una aplicación web que consume estos ficheros de runtime; el objetivo es preservar las voces si el repositorio original se mueve o desaparece. Todos los derechos pertenecen a los autores originales y el mirror no añade licencia nueva.

El modelo deriva de Kokoro-82M (hexgrad, Apache-2.0), afinado para tailandés, e incorpora un léxico de pronunciación tailandés generado con TLTK (BSD-3-Clause). El repositorio pesa 0,1 GB y contiene un único fichero de pesos (`onnx/model.onnx`, 82.922.900 bytes) verificado por SHA-256 contra la revisión original fijada `4d93ba95abd1a219f960661bfa4365eb110c69c9`.

Su relevancia es acotada pero práctica: es un artefacto de inferencia listo para usar en producción (ONNX, sin dependencias de PyTorch) para voces sintéticas en tailandés con licencia permisiva Apache-2.0, aunque la documentación publicada aquí es mínima y no incluye especificaciones de arquitectura, benchmarks ni requisitos de hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada; derivado de Kokoro-82M según las notas de licencia |
| Parámetros totales | No disponible (el fichero ONNX ocupa 82.922.900 bytes; no se declara el número de parámetros) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica / no disponible (modelo de texto a habla, no de contexto largo) |
| Tipos de cuantización | No disponible (solo se distribuye un `onnx/model.onnx`; se desconoce si está cuantizado) |
| Idiomas soportados | Tailandés (implícito por el léxico de pronunciación tailandés y el origen del proyecto); el campo de idiomas de Hugging Face está vacío |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. Las notas de licencia indican que Rangsiman TTS 3.0-preview se obtuvo por ajuste fino de Kokoro-82M (hexgrad, Apache-2.0), y que la variante Rangsiman MOSS TTS emplea pesos y léxico de pronunciación tailandés bajo Apache-2.0. El fichero distribuido es un grafo ONNX de 82,9 MB, pensado para inferencia de runtime sin el stack de entrenamiento.

Datos de entrenamiento: las notas de atribución de TTSFree4U mencionan voz sintética generada con MOSS-TTS / MOSS-VoiceGenerator (OpenMOSS, Apache-2.0), texto de entrenamiento procedente de Mozilla Common Voice (CC0) y un léxico generado con TLTK (BSD-3-Clause). No se especifica número de tokens, horas de audio, composición del dataset, ni si se aplicó RLHF/DPO (en un modelo TTS estos procedimientos no son el mecanismo habitual). Las voces son sintéticas: no se grabó a ninguna persona real.

## Capacidades

- Síntesis de voz (texto a habla) en tailandés con voces sintéticas.
- Distribución en ONNX, ejecutable en runtimes de inferencia sin PyTorch.
- Verificación de integridad: SHA-256 publicado para el fichero de pesos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica a un modelo TTS).
- Capacidades multilingües: no disponibles; solo tailandés documentado de forma implícita.
- Capacidades especiales (modo thinking, visión, audio de entrada): no disponibles.
- Control de emociones, prosodia, clonación de voz o marcas de tiempo: no disponible en la documentación.

## Casos de uso

- Lectura de noticias y artículos en tailandés: el modelo convierte texto plano en audio mediante un único fichero ONNX, lo que permite generar boletines hablados en un servicio web o una app móvil sin servidor GPU dedicado.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o clientes de correo que lean en voz alta contenido en tailandés, aprovechando que el artefacto es ligero (0,1 GB) y de licencia permisiva.
- Voiceovers para vídeo corto y contenido educativo: generación por lotes de narración tailandesa con voces sintéticas, sin riesgo de derechos de imagen o voz de personas reales.
- Asistentes de voz y kioscos interactivos: el pipeline TTS se puede encadenar tras un ASR y un LLM para responder en tailandés en entornos de atención presencial o telefónica.
- Avisos y notificaciones automatizadas: locuciones dinámicas para sistemas de megafonía, transporte público o alertas internas en organizaciones que operan en Tailandia.
- Pruebas de accesibilidad y demos de producto: generar muestras de audio reproducibles en CI para verificar la pronunciación de glifos, números y unidades en tailandés antes de publicar contenidos.
- Preservación de la cadena de suministro: el mirror sirve como copia de seguridad verificada por SHA-256 para garantizar la continuidad del servicio TTSFree4U si el repositorio original se retira.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El fichero ONNX ocupa 82,9 MB, por lo que la inferencia cabe holgadamente en memoria de cualquier GPU de consumo e incluso en CPU, pero no se publican medidas de consumo de memoria en runtime.
- GPU recomendadas: no disponibles. Por tamaño del artefacto, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) debería ser suficiente; también es viable la ejecución en CPU.
- Cabe en GPU de consumo: sí, según el tamaño del fichero (0,1 GB de repositorio).
- Opciones de despliegue: ONNX Runtime (el formato distribuido es ONNX); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput: no disponibles.
- Nota: falta el resto de artefactos habituales de un pipeline TTS (tokenizador, tabla de voces, léxico de pronunciación) en este mirror; el fichero listado es únicamente `onnx/model.onnx`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ttsfree/mirror-thasaladev-rangsiman-tts (este) | TTS tailandés | No disponible (ONNX de 82,9 MB) | Apache-2.0 | ONNX | Mirror en Hugging Face |
| thasaladev/rangsiman-tts (origen) | TTS tailandés | No disponible | Apache-2.0 | No disponible en esta ficha | Repositorio original |
| Kokoro-82M (hexgrad) | TTS multilingüe | 82 M (según el nombre del modelo) | Apache-2.0 | No disponible en esta ficha | Hugging Face |
| thasaladev/rangsiman-moss-tts | TTS tailandés | No disponible | Apache-2.0 | No disponible en esta ficha | Hugging Face |

La comparación se limita a los datos citados en la model card; no hay cifras de rendimiento ni de contexto que permitan comparar calidad objetivamente.

## Limitaciones y advertencias

- Documentación mínima: la model card es un mirror y no incluye arquitectura, parámetros, benchmarks ni instrucciones de uso; cualquier evaluación de calidad requiere probar el artefacto directamente.
- Repositorio incompleto para uso autónomo: solo se lista `onnx/model.onnx`; sin tokenizador, tabla de voces ni léxico, el modelo no es directamente ejecutable fuera del contexto de TTSFree4U.
- Cobertura lingüística: solo tailandés documentado de forma implícita; no hay evidencia de soporte para otros idiomas ni para mezcla de idiomas.
- Voces sintéticas: no se grabó a personas reales, lo que reduce riesgos de derechos de voz, pero también limita la naturalidad y la variedad de timbres disponibles.
- Riesgo de alucinación en el sentido de errores de pronunciación o prosodia: no hay evaluación publicada; el léxico generado con TLTK puede fallar en nombres propios, extranjerismos y neologismos.
- Licencia: Apache-2.0 permite uso comercial y modificación, siempre que se conserven avisos de atribución y licencia; el mirror no amplía ni restringe derechos.
- Trazabilidad: el mirror fija la revisión `4d93ba95abd1a219f960661bfa4365eb110c69c9` y publica el SHA-256 del fichero, pero no garantiza actualizaciones si el origen cambia.
- Sin métricas de producción: no se dispone de latencia, throughput, MOS ni tasas de error para dimensionar un despliegue real.

## Enlaces

- Mirror en Hugging Face: https://huggingface.co/ttsfree/mirror-thasaladev-rangsiman-tts
- Repositorio original: https://huggingface.co/thasaladev/rangsiman-tts
- Repositorio relacionado (Rangsiman MOSS TTS): https://huggingface.co/thasaladev/rangsiman-moss-tts
- Aplicación TTSFree4U: https://ttsfree4u.vercel.app
