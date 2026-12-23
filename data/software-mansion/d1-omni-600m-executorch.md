# software-mansion/d1-omni-600M-ExecuTorch

## Resumen

d1-omni-600M-ExecuTorch es la exportación a ExecuTorch del modelo multimodal LiquidAI/d1-omni-600M, publicada por Software Mansion para su uso con la librería React Native ExecuTorch. El modelo base es un modelo de 600 millones de parámetros de Liquid AI capaz de realizar clasificación zero-shot sobre texto, imagen y audio (hasta 30 segundos de audio mono a 16 kHz), es decir, evaluar una opción, una pregunta de sí o no o una escala ordenada a partir de una entrada multimodal.

La relevancia de esta ficha radica en que no se distribuye el checkpoint original en safetensors, sino artefactos `.pte` cuantizados y compilados para ejecución en dispositivo (on-device) en Android e iOS. Se ofrecen variantes para tres backends: MLX (con Core ML para visión y XNNPACK para audio, solo en iOS 18+), QNN (Snapdragon, con encoder de visión en FP16) y XNNPACK (8da8w, Android e iOS). El repositorio ocupa 7,1 GB e incluye el tokenizador compartido.

El modelo se publica bajo la licencia LFM Open License v1.0, con condiciones de uso comercial recogidas en la sección 5, y está pensado para aplicaciones móviles que necesiten clasificación multimodal sin depender de la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/d1-omni-600M; backbone de decisión, encoder de visión y encoder de audio) |
| Parámetros totales | 600 M (según el nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (MLX), 8da8w (QNN y XNNPACK), FP16 en el encoder de visión de QNN |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | ExecuTorch `.pte` (programas compilados), `tokenizer.json` compartido |
| Backends | mlx, qnn (v69, v73, v75, v79, v81), xnnpack |
| Runtime requerido | ExecuTorch v1.6.0 (sin garantía de compatibilidad hacia adelante) |
| Entradas soportadas | texto, imagen y audio mono 16 kHz de hasta 30 s |
| Tarea | zero-shot-classification |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base LiquidAI/d1-omni-600M en la documentación proporcionada. La model card de esta exportación indica que el modelo combina un backbone de decisión con un encoder de visión y un encoder de audio, y que la tarea es la clasificación zero-shot sobre texto, imagen o audio. En la variante MLX, el backbone de decisión se ejecuta con MLX, la visión con Core ML y el audio con XNNPACK; en QNN, el encoder de visión corre en FP16; en XNNPACK, el backbone de decisión y el encoder de audio se ejecutan en 8da8w.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a ExecuTorch y la cuantización por backend fueron realizadas por Software Mansion a partir del checkpoint original de Liquid AI (commit 02b55d70), manteniendo el tokenizador sin cambios.

## Capacidades

- Clasificación zero-shot sobre texto: evaluación de opciones, preguntas de sí/no y escalas ordenadas.
- Clasificación zero-shot sobre imagen: el modelo puntúa opciones a partir de una entrada visual.
- Clasificación zero-shot sobre audio: hasta 30 segundos de audio mono a 16 kHz.
- Ejecución on-device en Android e iOS mediante React Native ExecuTorch.
- Selección de backend según plataforma: XNNPACK (Android e iOS), MLX (iOS 18+ en dispositivo físico), QNN (Snapdragon, según versión de Hexagon).
- No se documentan capacidades de generación de texto libre, tool calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Clasificación de intención en asistentes móviles: el modelo permite etiquetar una consulta de usuario entre un conjunto de intenciones predefinidas sin salir del dispositivo, lo que reduce la latencia y evita enviar datos a la nube.
- Moderación de contenido en aplicaciones móviles: dado un texto o una imagen, el modelo puntúa una escala ordenada de riesgo, integrándose en el pipeline de la app mediante React Native ExecuTorch.
- Detección de palabras clave en audio: con hasta 30 segundos de audio mono a 16 kHz, el modelo puede clasificar fragmentos de voz frente a etiquetas predefinidas, útil en grabaciones de notas de voz o llamadas.
- Enrutamiento de tickets de soporte: el modelo evalúa una pregunta de sí/no o una lista de categorías sobre el texto de un ticket para asignarlo a un departamento, ejecutándose en el propio dispositivo del agente.
- Accesibilidad en apps móviles: clasificación de imágenes capturadas por la cámara frente a categorías predefinidas (por ejemplo, tipo de documento o escena) para activar flujos de asistencia.
- Filtrado previo en pipelines de datos: el modelo puede puntuar muestras de texto o imagen en el dispositivo antes de decidir si se envían a un modelo mayor en servidor, actuando como etapa de triaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño de los artefactos: 829 MB (MLX int8), 1,01 GB por variante QNN (8da8w), 1,2 GB (XNNPACK 8da8w); el repositorio completo ocupa 7,1 GB.
- Dispositivos objetivo: Android e iOS (XNNPACK); iOS 18 o superior en dispositivo físico (MLX); dispositivos Snapdragon con Hexagon v69, v73, v75, v79 o v81 (QNN).
- Memoria: para MLX se recomienda un runtime con caché de búfer acotada; se probó el ajuste de caché de 256 MiB en un iPhone SE (3.ª generación).
- Despliegue: React Native ExecuTorch (constante del registro de modelos de la librería) o runtime ExecuTorch propio v1.6.0.
- Latencia y throughput: no disponibles.
- Validación: los exports se probaron en Linux; la validación en dispositivos Snapdragon está pendiente según la model card.

## Comparativa con modelos similares

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa con alternativas de la misma categoría. Como referencia, el modelo base es LiquidAI/d1-omni-600M (600 M de parámetros, licencia LFM Open License v1.0), pero no se han publicado datos de rendimiento ni de contexto que permitan compararlo con otros modelos de clasificación multimodal.

## Limitaciones y advertencias

- La tarea declarada es zero-shot-classification; no se documentan capacidades generativas ni de razonamiento multi-paso.
- La entrada de audio está limitada a 30 segundos de audio mono a 16 kHz.
- Los archivos `.pte` están compilados para ExecuTorch v1.6.0 y no hay garantía de compatibilidad hacia adelante: un runtime anterior puede fallar al cargarlos.
- La variante MLX requiere un dispositivo iOS físico con iOS 18 o superior y un runtime MLX con caché de búfer acotada para peticiones repetidas de longitud variable.
- La variante QNN requiere seleccionar el archivo correspondiente a la versión de Hexagon del dispositivo Snapdragon; la validación en esos dispositivos está pendiente.
- La licencia LFM Open License v1.0 incluye condiciones de uso comercial en la sección 5 que deben revisarse antes de un despliegue en producción.
- No se dispone de información sobre sesgos, riesgo de alucinación ni cobertura de idiomas.
- El modelo es una conversión y cuantización de terceros (Software Mansion) del checkpoint original de Liquid AI; el tokenizador no se ha modificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/software-mansion/d1-omni-600M-ExecuTorch
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
- Commit del checkpoint original: https://huggingface.co/LiquidAI/d1-omni-600M/tree/02b55d7076f15129e59ab3f94783f32c4b088674
- Librería React Native ExecuTorch: https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
- Pull request de configuración de caché MLX (256 MiB): https://github.com/software-mansion/react-native-executorch/pull/1718
