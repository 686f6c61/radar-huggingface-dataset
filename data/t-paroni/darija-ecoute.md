# t-paroni/darija-ecoute

## Resumen

`t-paroni/darija-ecoute` es una conversión a ONNX con cuantización de 8 bits (q8) del modelo de reconocimiento automático de voz `Anass-Srk/fine-tuned-whisper-small-darija`, un Whisper Small ajustado para darija (árabe marroquí). El repositorio lo publica el usuario t-paroni bajo licencia Apache 2.0 y está pensado para ejecutarse en el navegador mediante transformers.js, con un tamaño de repositorio de 0,2 GB.

El valor principal de esta publicación no es un modelo nuevo, sino el empaquetado ligero y listo para inferencia en cliente (WebAssembly/WebGPU vía ONNX Runtime) de un ASR de dominio específico. Al estar comprimido a q8, reduce el peso del Whisper Small hasta el entorno de los cientos de megabytes, lo que permite transcripciones en el propio dispositivo sin enviar audio a servidores.

Es relevante porque los recursos de ASR para darija son escasos y la mayoría de los Whisper genéricos tienen un rendimiento pobre en esta variedad dialectal; disponer de una variante ONNX consumible por transformers.js facilita integrarla en aplicaciones web y demos sin infraestructura de GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) en formato ONNX |
| Parámetros totales | tamaño Small de la familia Whisper (aproximadamente 244 M; dato no especificado en la información disponible) |
| Parámetros activos | no aplica (no es un MoE) |
| Longitud de contexto | no disponible (Whisper Small trabaja con ventanas de audio de 30 s) |
| Tipos de cuantización | q8 (8 bits), según la model card |
| Idiomas soportados | no disponible; el nombre del modelo indica darija (árabe marroquí) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (library_name: transformers.js) |

## Arquitectura y entrenamiento

El modelo base es un Whisper Small ajustado por Anass-Srk para reconocimiento de habla en darija. Whisper emplea una arquitectura encoder-decoder de tipo transformer entrenada originariamente con supervisión débil sobre audio emparejado con transcripciones, y la variante Small es el escalón intermedio de la familia. El proceso de ajuste fino sobre darija se documenta en el repositorio del modelo base, no en esta conversión.

Sobre ese modelo, `t-paroni` realizó únicamente la conversión a ONNX y la cuantización a 8 bits para su uso con transformers.js. No se dispone de información sobre los datos de entrenamiento del ajuste, el número de tokens de audio ni si se aplicaron técnicas de RLHF/DPO (no aplicables de forma habitual a la síntesis de ASR). La innovación práctica aquí es el empaquetado: un archivo de 0,2 GB ejecutable en navegador.

## Capacidades

- Reconocimiento automático de voz (ASR): transcripción de audio a texto en darija (árabe marroquí).
- Inferencia en navegador mediante transformers.js y ONNX Runtime, sin servidor.
- Ejecución local en el dispositivo (privacidad), al no requerir envío de audio a la nube.
- Cuantización q8 que reduce el consumo de memoria respecto al modelo original en safetensors.
- Soporte de audio de entrada estándar de Whisper (ventanas de hasta 30 segundos).
- No se documentan capacidades adicionales como detección de idioma, alineación, tool calling ni modo de razonamiento (no disponibles en la información proporcionada).

## Casos de uso

- Subtitulación en vivo de audio en darija dentro de una aplicación web: el modelo puede transcribir pistas de audio capturadas por el micrófono y generar subtítulos localmente sin depender de API externas.
- Herramienta de notas para periodistas o investigadores: grabaciones de entrevistas en darija pueden transcribirse en cliente para obtener texto buscable, manteniendo el audio en el dispositivo.
- Asistentes de voz en navegador para servicios en Marruecos: integrable en interfaces web para dictado o comandos por voz en darija, con latencia baja al no requerir round-trip a un servidor.
- Transcripción de contenido audiovisual accesible: generación de transcripciones para videos educativos o informativos en árabe marroquí dentro de plataformas que procesan contenido en el navegador del usuario.
- Aplicaciones de accesibilidad para personas con discapacidad auditiva en entornos web: conversión de indicaciones habladas en darija a texto en tiempo real en una PWA.
- Prototipado rápido de investigación en ASR dialectal: cargar el modelo en una página con transformers.js permite evaluar la calidad del ajuste en darija sin montar infraestructura de inferencia.
- Integración en aplicaciones educativas de aprendizaje de idiomas: transcripción de ejercicios de pronunciación en darija para dar retroalimentación basada en texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,2 GB, lo que orienta el peso en memoria de los pesos q8 en ONNX al entorno de esa cifra.
- Al ser una cuantización q8 de Whisper Small, cabe en hardware muy modesto: CPU moderno con WebAssembly, GPUs integradas o GPUs de consumo de gama baja.
- La ejecución en navegador con WebGPU permite aceleración en GPU; en muchos equipos el cuello de botella será el ancho de banda de memoria y el procesamiento del encoder de audio.
- Opciones de despliegue: transformers.js (navegador), ONNX Runtime (web y escritorio), y posible conversión adicional a otros formatos si se requiere servidor.
- VRAM estimada: no disponible de forma explícita; por el tamaño del repo (0,2 GB) se espera un requisito inferior a 1 GB.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura / tamaño | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| `t-paroni/darija-ecoute` | Whisper Small ONNX q8 (~244 M) | ventanas Whisper 30 s | Apache 2.0 | Hugging Face, transformers.js |
| `Anass-Srk/fine-tuned-whisper-small-darija` | Whisper Small (safetensors, sin cuantizar) | ventanas Whisper 30 s | no disponible en la información | Hugging Face |
| Whisper Small original (openai/whisper-small) | Whisper Small (~244 M) | ventanas Whisper 30 s | MIT/Apache según versión (no verificado aquí) | Hugging Face |
| Whisper Large v3 | Whisper Large (~1,55 B) | ventanas Whisper 30 s | MIT (no verificado aquí) | Hugging Face |

La diferencia clave frente al modelo base es el formato ONNX q8, que reduce el peso y permite ejecución en navegador; frente a Whisper genéricos, el ajuste a darija debería mejorar la transcripción dialectal, aunque no hay métricas publicadas que lo confirmen.

## Limitaciones y advertencias

- No se han publicado métricas de evaluación (WER/CER) para la variante en darija ni para esta conversión q8; la calidad exacta es desconocida.
- La cuantización a 8 bits puede degradar ligeramente la precisión respecto al modelo en punto flotante, especialmente en nombres propios y audio con ruido.
- El modelo se limita a la lengua para la que fue ajustado; no se documentan otros idiomas y el soporte multilingüe no está garantizado.
- Whisper procesa audio en ventanas de 30 segundos; audios largos requieren segmentación y pueden producir errores en los cortes.
- El campo de idiomas está vacío en la metadata de Hugging Face; no hay confirmación oficial del conjunto de idiomas cubiertos.
- Riesgo de alucinación típico de los modelos ASR: en segmentos silenciosos o con ruido pueden aparecer transcripciones inventadas.
- La licencia Apache 2.0 permite uso comercial, pero el rendimiento del modelo base y de la cuantización no está validado en producción.
- Repositorio recién creado (0 descargas y 0 likes en el momento de la ficha); no hay evidencia comunitaria de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/t-paroni/darija-ecoute
- Modelo base: https://huggingface.co/Anass-Srk/fine-tuned-whisper-small-darija
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
