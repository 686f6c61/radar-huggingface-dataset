# vaibhav44byte/Crop_disease_detection

## Resumen

Crop Disease Detection es un clasificador de imágenes basado en ResNet-34, entrenado en PyTorch por el usuario vaibhav44byte, que identifica 42 clases de enfermedades de cultivos y plantas a partir de fotografías de hojas. El modelo está pensado para su uso en la aplicación Android SoilSathi (FFHR), donde se ejecuta de forma offline mediante un export en TorchScript Lite. Se publica en el repositorio de Hugging Face el 21 de diciembre de 2026 con licencia MIT.

El problema que aborda es el diagnóstico rápido y accesible de fitopatologías en entornos agrícolas con conectividad limitada, un caso de uso muy habitual en regiones rurales. El modelo resuelve la clasificación de la imagen en una de las 42 categorías de enfermedad con un backbone convolucional estándar de 21,8 millones de parámetros y una entrada de imagen de 224×224 píxeles.

El repositorio incluye dos checkpoints `.pth` (uno base en la época 20 y otro con aumento de datos en la época 30, recomendado para servidor) y un export `.ptl` de 85,2 MB optimizado para inferencia en el dispositivo. No se proporciona información sobre el dataset de entrenamiento, los idiomas de salida ni los resultados de benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 (CNN convolucional con conexiones residuales) |
| Parametros totales | 21,8 millones (ResNet-34 estándar; no disponible en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imagen) |
| Tipos de cuantizacion | No disponible (se distribuye en FP32) |
| Idiomas soportados | No disponible (salida numérica de 42 clases; etiquetas no documentadas) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (dos checkpoints) y TorchScript Lite `.ptl` |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura ResNet-34, una red neuronal convolucional con bloques residuales de 34 capas ampliamente utilizada para clasificación de imágenes. Se entrenó en PyTorch con entrada de 224×224 píxeles y salida de 42 clases. Se publican dos checkpoints: uno base tras 20 épocas y otro con aumento de datos tras 30 épocas, señalado por el autor como el recomendado para Python o servidor.

La model card no detalla el tamaño del dataset, la composición de las clases, el número de imágenes ni si se aplicaron técnicas de regularización específicas. Tampoco se documentan procesos de ajuste fino adicional, destilación ni cuantización. El export a TorchScript Lite sugiere una optimización para inferencia móvil, pero no se describe el procedimiento de exportación ni los cambios de precisión.

## Capacidades

- Clasificación de imágenes de hojas de cultivo en 42 clases de enfermedad.
- Inferencia offline en dispositivos Android mediante el export TorchScript Lite.
- Inferencia en servidor Python mediante los checkpoints `.pth`.
- Entrada de imagen RGB de 224×224 píxeles.
- Salida de logits o etiqueta de clase (42 categorías; las etiquetas concretas no están documentadas en la model card).
- No dispone de generación de texto, visión generalista, tool calling, ni capacidades multilingües.
- No disponible información sobre umbrales de confianza, detección de imágenes fuera de dominio o detección de objetos.

## Casos de uso

- Diagnóstico en campo con Android offline: la aplicación SoilSathi ejecuta el modelo `.ptl` en el dispositivo y clasifica una foto de la hoja sin conexión a internet, útil en zonas rurales con cobertura limitada.
- Asistente agrícola en app móvil: integrar el modelo en el flujo de captura de imagen para devolver la enfermedad detectada y, en función de la clase, mostrar recomendaciones de tratamiento predefinidas por el desarrollador.
- Triaje en cooperativas agrarias: procesar lotes de fotografías tomadas por técnicos para priorizar inspecciones presenciales según la enfermedad detectada.
- Monitorización en invernaderos: combinar el modelo con cámaras fijas que envíen imágenes periódicamente a un servidor Python y registren la evolución de las clases detectadas.
- Educación y formación agraria: usar el modelo como herramienta didáctica para que estudiantes identifiquen enfermedades a partir de imágenes reales.
- Investigación sobre visión aplicada a agricultura: emplear los checkpoints como línea base para comparar con arquitecturas más recientes o para ajustar el modelo a nuevas clases.
- Preprocesado en pipelines de datos agrícolas: etiquetar automáticamente grandes volúmenes de imágenes de hojas y filtrar las clases presentes antes de análisis posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en FP32: aproximadamente 90-100 MB para los pesos (85,4 MB) más la activación intermedia; en la práctica, cabe holgadamente en cualquier GPU con más de 1 GB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPUs de gama baja como GTX 1050, GTX 1650 o superiores.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM; incluso en CPU con latencias aceptables para clasificación puntual.
- Despliegue en servidor: PyTorch nativo y TorchServe; no se anuncia soporte específico para vLLM, TGI ni llama.cpp (no aplica a modelos de clasificación de imagen).
- Despliegue en móvil: TorchScript Lite (`.ptl`) para Android, con inferencia en el dispositivo sin red.
- Latencia y throughput: no disponible; el autor no proporciona mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crop Disease Detection (este modelo) | ResNet-34 | 21,8 M | 42 | MIT | Hugging Face, `.pth` y `.ptl` |
| ResNet-50 Plant Disease (referencia genérica) | ResNet-50 | 25,6 M | No disponible | Variable | No disponible en la información |
| MobileNetV2 Plant Disease | MobileNetV2 | 3,4 M | No disponible | Variable | No disponible en la información |

No se dispone de comparativas cuantitativas con otros modelos de la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el autor no describe la composición del dataset ni la distribución geográfica o de especies cultivadas.
- Riesgo de alucinación: no aplica en sentido estricto, pero el clasificador siempre devolverá una de las 42 clases, incluso ante imágenes fuera de dominio, sin umbral de rechazo documentado.
- Limitaciones de contexto: no aplica a contexto textual; las etiquetas de las 42 clases no están documentadas en la model card, por lo que el desarrollador debe obtener el mapeo por su cuenta.
- Restricciones de licencia: MIT permite uso comercial y modificación; se recomienda mantener el aviso de copyright.
- Caveat para producción: el modelo clasifica enfermedades a partir de hojas; las condiciones de iluminación, fondo y calidad de imagen pueden afectar a la precisión, y no hay métricas publicadas para estimar el rendimiento real.
- No se especifica el dataset de entrenamiento, por lo que no es posible evaluar la cobertura frente a cultivos específicos ni frente a enfermedades no incluidas en las 42 clases.

## Enlaces

- Hugging Face: https://huggingface.co/vaibhav44byte/Crop_disease_detection
- No se han encontrado enlaces adicionales a papers, blogs, repositorios o demos en la información proporcionada.
