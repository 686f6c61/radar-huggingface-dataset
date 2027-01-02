# rl-rollouts/ResNet50-ImageNet-MaxRL

## Resumen
ResNet50-ImageNet-MaxRL es el checkpoint final (época 20) de un clasificador de imágenes ResNet-50 de 1000 clases entrenado mediante MaxRL (aprendizaje por refuerzo online) sobre el conjunto de datos ImageNet. Lo publica el usuario rl-rollouts como material de reproducción del artículo *Reinforcement Learning Can Be Recovered From Its Own Rollouts* (2027), en el que cada imagen actúa como prompt, la etiqueta muestreada es la acción y la recompensa es 1 si coincide con la clase verdadera.

La arquitectura es exactamente la de `torchvision.models.resnet50()` (25.557.032 parámetros entrenables en fp32, 25.610.152 parámetros totales según los metadatos del Hub), sin modificaciones estructurales respecto al modelo original de visión. El interés del release es metodológico: demuestra que un clasificador estándar de CNN puede optimizarse íntegramente con un bucle de RL por muestreo, sirviendo además como referencia reproducible junto al dataset de rollouts asociado.

El repo ocupa 0,2 GB e incluye el `state_dict` original (`model_state.pth`) y la conversión a `safetensors` (`model.safetensors`), que carga sin pickle. No se ha fijado licencia y no se detallan los idiomas porque no es un modelo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN residual, `torchvision.models.resnet50()`, 1.000 clases) |
| Parametros totales | 25.610.152 (metadatos Hub); 25.557.032 entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, una imagen por inferencia) |
| Tipos de cuantizacion | fp32 (checkpoint en fp32); no disponible cuantizaciones específicas publicadas |
| Idiomas soportados | no disponible (no aplica, clasificación de imágenes) |
| Licencia | no disponible (no se ha fijado licencia para este release) |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch state_dict (`model_state.pth`) |

## Arquitectura y entrenamiento
La arquitectura es una ResNet-50 clásica de una sola rama convolucional residual con 1.000 salidas, en fp32. El entrenamiento utiliza MaxRL online: cada imagen del conjunto ILSVRC-2012 es un prompt, el modelo muestrea una clase como acción y recibe recompensa 1 si esa clase es la etiqueta verdadera. El checkpoint corresponde al final de la época 20, la última del run.

No hay datos publicados sobre número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal; se trata de un pipeline de RL sobre una CNN. Los rollouts exactos del run están publicados en el dataset `rl-rollouts/ResNet50-ImageNet-MaxRL-rollouts`, lo que permite auditar el proceso de entrenamiento y reproducirlo.

## Capacidades
- Clasificación de imágenes en 1.000 categorías de ImageNet.
- Inferencia determinista con `model.eval()` y salida de logits sobre 1.000 clases.
- Carga directa con `torchvision` y `safetensors`, sin necesidad de pickle.
- Registro completo de rollouts (imágenes, etiquetas muestreadas, recompensas) en el dataset asociado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo "thinking", visión adicional ni audio.

## Casos de uso
- Reproducción de investigación en RL aplicado a clasificación: usar el checkpoint y el dataset de rollouts para verificar que el bucle MaxRL sobre ResNet-50 converge y comparar la política aprendida con un entrenamiento supervisado estándar.
- Referencia de clasificación base en experimentos de aprendizaje por refuerzo: partir de un ResNet-50 ya entrenado con MaxRL como punto inicial para comparar nuevas variantes de señales de recompensa o algoritmos de policy gradient en visión.
- Auditoría de curricula y rollouts: analizar el dataset de rollouts para estudiar tasas de acierto por clase, sesgos hacia etiquetas frecuentes y estrategias de exploración del muestreo.
- Prototipos de clasificación de imágenes en entornos de investigación donde se requiera una CNN estándar con trazabilidad experimental; basta con `torchvision.models.resnet50()` más los pesos safetensors.
- Extracción de características visuales: aunque el checkpoint está afinado con MaxRL, las capas convolucionales pueden reutilizarse como extractor en tareas de visión por computador cuando se cargan con `torchvision` y se congelan.
- Comparación de costes de entrenamiento: el repo permite contrastar la eficiencia computacional de MaxRL frente a cross-entropy en ImageNet con el mismo modelo base, ya que 25,5 millones de parámetros y 0,2 GB son manejables en un solo nodo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 100-200 MB para pesos (25,5 M parámetros, 0,2 GB de checkpoint), más activaciones en función del tamaño de imagen; holgado en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. La inferencia a gran escala es viable en CPU con `torchvision`.
- Cabe en cualquier GPU consumer actual; también en tarjetas integradas si se optimiza el pipeline de carga de imagen.
- Opciones de despliegue: `torchvision` + PyTorch (forma documentada de carga), `safetensors`, TorchScript/ONNX si se exporta. No indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo CNN.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet50-ImageNet-MaxRL (este) | 25,5 M | no aplica (1 imagen) | no disponible | no disponible | Hugging Face, 0 descargas |
| ResNet-50 `torchvision` supervisado | 25,5 M | no aplica | precisión de referencia publicada en la documentación de torchvision | BSD-3-Clause (torchvision) | Descarga directa en torchvision |
| ViT-B/16 (ImageNet-1k) | ~86 M | no aplica | resultados publicados en el paper original | según distribución (revisar) | torchvision / Hugging Face |
| ResNet-101 | ~44,5 M | no aplica | resultados publicados en torchvision | BSD-3-Clause (torchvision) | Descarga directa en torchvision |

La diferencia fundamental del modelo es el algoritmo de entrenamiento (MaxRL online por RL) y no la capacidad: comparte arquitectura y tamaño con el ResNet-50 estándar, por lo que su utilidad radica en la trazabilidad del proceso y en los rollouts publicados, no en mejoras de precisión demostradas en la información disponible.

## Limitaciones y advertencias
- No se ha publicado ninguna licencia; el uso comercial requiere aclaración previa con el autor.
- El entrenamiento depende de las imágenes del ILSVRC-2012, que no se incluyen y siguen sujetas a los términos de acceso de ImageNet.
- No hay datos de precisión, benchmarks ni evaluación de sesgos en la información disponible, por lo que no puede asumirse paridad con un ResNet-50 supervisado.
- No se ha especificado la semilla ni el número total de pasos más allá de la época 20, lo que dificulta la reproducción exacta.
- Herramienta de investigación: publicada con 0 descargas y 0 likes, sin mantenimiento documentado.
- Sesgos y riesgos de alucinación no disponibles; al ser un clasificador, el tipo de error relevante es la confusión entre clases de ImageNet.
- La model card indica que `img_idx` se refiere a imágenes de ImageNet, sin detallar el emparejamiento, lo que puede dificultar integrar los rollouts con las imágenes si el usuario no dispone de acceso al conjunto.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/rl-rollouts/ResNet50-ImageNet-MaxRL)
- [Dataset de rollouts](https://huggingface.co/datasets/rl-rollouts/ResNet50-ImageNet-MaxRL-rollouts)
- [Artículo citado: Reinforcement Learning Can Be Recovered From Its Own Rollouts (2027, arXiv ID pendiente)](https://huggingface.co/rl-rollouts/ResNet50-ImageNet-MaxRL)
- Repositorio `rl-rollouts` en Hugging Face: https://huggingface.co/rl-rollouts
