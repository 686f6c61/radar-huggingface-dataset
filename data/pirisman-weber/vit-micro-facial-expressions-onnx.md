# pirisman-weber/vit-micro-facial-expressions-onnx

## Resumen

`vit-micro-facial-expressions-onnx` es una conversión a formato ONNX del modelo `LaurenGurgiolo/vit-micro-facial-expressions`, un clasificador de imágenes basado en la arquitectura Vision Transformer (ViT) especializado en reconocimiento de expresiones faciales y emociones. Lo publica el usuario pirisman-weber con el objetivo explícito de habilitar la inferencia en navegador mediante transformers.js, manteniendo el crédito del modelo original para su autora.

El modelo resuelve una tarea de clasificación de imagen en 9 clases que corresponden a emociones faciales, aunque el etiquetado original presenta una particularidad: las etiquetas `LABEL_0..LABEL_8` se han mapeado a nombres reales que mezclan categorías duplicadas (`happiness`/`happy` y `sad`/`sadness`), de modo que agrupando se obtienen las 7 emociones clásicas. El repositorio incluye dos variantes de pesos: fp32 (opset 17) con una diferencia máxima de ~2e-6 respecto a PyTorch, y una cuantización int8 dinámica que coincide con fp32 en el 96 % de los casos sobre 135 imágenes del dataset.

Su relevancia actual reside en la distribución web: al estar en ONNX y usar la librería transformers.js, permite ejecutar clasificación facial directamente en el cliente sin backend, algo útil para aplicaciones de accesibilidad, análisis de UX o demos interactivas. El tamaño del repositorio es de 0,4 GB y acumula 35 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), variante "micro" del modelo base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen) |
| Tipos de cuantizacion | fp32 (opset 17) e int8 dinámica |
| Idiomas soportados | no disponible (tarea no lingüística) |
| Licencia | AFL-3.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, `onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo base es un Vision Transformer de tamaño "micro", una variante reducida de la familia ViT pensada para ser ligera y desplegable en entornos con recursos limitados. La conversión a ONNX se realizó con opset 17 y se validó numéricamente: la diferencia máxima entre la salida ONNX fp32 y la de PyTorch es de aproximadamente 2e-6, lo que indica una conversión fiel. La variante int8 utiliza cuantización dinámica y conserva la predicción top-1 en el 96 % de 135 imágenes del dataset de referencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado más allá de lo que indique la model card del modelo original. El etiquetado del modelo original publica `LABEL_0..LABEL_8`; esta conversión añade un `id2label` con nombres reales derivados del orden alfabético de las carpetas del dataset, que mezcla nombres entre los splits de train y test (verificado clasificando imágenes del split de test).

## Capacidades

- Clasificación de imágenes de caras en 9 clases de emoción: anger, disgust, fear, happiness, happy, neutral, sad, sadness y surprise.
- Agrupación de etiquetas duplicadas: `happiness + happy` y `sad + sadness` para obtener las 7 emociones clásicas.
- Inferencia en navegador mediante transformers.js con el pipeline `image-classification`.
- Soporte de cuantización int8 para reducir el tamaño y acelerar la ejecución en el cliente.
- Salida con probabilidades por clase y opción de `top_k` configurable.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de imagen puro.
- Capacidades multilingües no aplicables.

## Casos de uso

- Análisis de experiencia de usuario en aplicaciones web: integrar el modelo con transformers.js para detectar la reacción emocional de un usuario ante una interfaz, sin enviar imágenes a un servidor y preservando la privacidad.
- Demos interactivas en navegador: clasificar expresiones faciales desde la webcam en tiempo real usando la variante int8, que reduce el coste computacional en el cliente.
- Investigación en interacción persona-ordenador: recoger estadísticas agregadas de expresiones faciales en estudios de usabilidad con un modelo ligero y de licencia permisiva.
- Filtrado y etiquetado de imágenes en pipelines de datos: clasificar lotes de imágenes faciales para organizar datasets o moderar contenido en función de la emoción detectada.
- Aplicaciones de accesibilidad: detectar expresiones de frustración o sorpresa para adaptar dinámicamente el contenido o la asistencia mostrada.
- Prototipado rápido en entornos edge: desplegar el modelo ONNX en dispositivos con recursos limitados (navegador, Raspberry Pi, móvil) gracias a su tamaño reducido y a la cuantización int8.
- Educación y divulgación: ejemplo didáctico de conversión de un modelo ViT a ONNX y de su uso con transformers.js en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de fidelidad de la conversión: diferencia máxima de ~2e-6 entre ONNX fp32 y PyTorch, y coincidencia top-1 del 96 % entre int8 y fp32 sobre 135 imágenes del dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la variante fp32 requiere del orden de unos cientos de MB y la int8 aproximadamente la cuarta parte.
- GPU recomendadas: no disponible; al ser un ViT "micro", cabe en GPUs de consumo e incluso en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria libre, aunque no se especifica.
- Opciones de despliegue: transformers.js (navegador), ONNX Runtime (CPU/GPU), y cualquier runtime compatible con ONNX (por ejemplo, onnxruntime-web).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit-micro-facial-expressions-onnx (este) | no disponible (ViT micro) | no aplica | Clasificación de emociones faciales (9 clases) | AFL-3.0 | Hugging Face, ONNX, transformers.js |
| LaurenGurgiolo/vit-micro-facial-expressions | no disponible (ViT micro) | no aplica | Clasificación de emociones faciales | no disponible | Hugging Face (formato PyTorch) |
| Modelos ViT base de imagen (genéricos) | ~86 M (ViT-B) | no aplica | Clasificación de imagen general | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El etiquetado original mezcla categorías duplicadas (`happiness`/`happy`, `sad`/`sadness`), lo que exige agrupar clases para obtener las 7 emociones estándar y puede introducir confusión en métricas por clase.
- El mapeo de etiquetas se infiere del orden alfabético de carpetas del dataset y se verificó sobre el split de test; no procede de una documentación oficial del modelo original.
- Riesgo de sesgo y alucinación en la clasificación: la precisión puede degradarse con caras de perfiles no representados en el dataset de entrenamiento (iluminación, oclusión, diversidad demográfica).
- La cuantización int8 reduce la fidelidad respecto a fp32 en un 4 % de los casos (top-1), lo que puede ser relevante en aplicaciones sensibles.
- Licencia AFL-3.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones de la licencia del modelo base.
- No es un modelo generativo ni multilingüe; no debe usarse para tareas de texto, razonamiento o agentes.
- Uso responsable: la detección de emociones faciales tiene implicaciones éticas y de privacidad; evítese su uso para vigilancia o perfilado sin consentimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pirisman-weber/vit-micro-facial-expressions-onnx
- Modelo base: https://huggingface.co/LaurenGurgiolo/vit-micro-facial-expressions
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
