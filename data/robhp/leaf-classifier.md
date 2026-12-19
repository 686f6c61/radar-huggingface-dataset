# robhp/leaf-classifier

## Resumen

Leaf-classifier es un modelo de clasificación de imágenes basado en MobileNetV2, desarrollado por el usuario robhp y publicado en Hugging Face bajo licencia MIT. Su propósito es distinguir entre distintas clases de hojas de judía (bean leaf) en fotografías, con una versión v2 reentrenada específicamente para mejorar el rendimiento en condiciones de poca luz, tras detectar una caída de precisión en fotos otoñales más oscuras.

El modelo cuenta con 2.261.827 parámetros totales y se distribuye en formatos ONNX y safetensors. La model card lo describe explícitamente como un modelo docente ("teaching model"), no apto para decisiones agrícolas reales. Su relevancia es limitada: se trata de un ejemplo práctico de clasificación de imágenes ligeras con augmentation específico para condiciones de iluminación adversas, útil como referencia educativa más que como herramienta de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 |
| Parametros totales | 2.261.827 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La arquitectura es MobileNetV2, una red convolucional ligera diseñada para inferencia eficiente en dispositivos con recursos limitados, mediante convoluciones separables en profundidad y bloques invertidos con conexiones residuales. El modelo está orientado a clasificación de imágenes (pipeline `image-classification`) y su tamaño reducido (2,26 millones de parámetros) lo hace adecuado para despliegue en entornos con poca capacidad de cómputo.

La model card indica que la versión v2 se reentrenó con augmentation para condiciones de poca luz ("poor-light augmentation") después de que la precisión cayera en fotografías más oscuras de otoño. Se reporta una precisión de 0,914 en fotos de test de verano y 0,914 en fotos con poca luz. No se especifican el número de tokens de entrenamiento (no aplica), la composición del dataset, ni si se emplearon técnicas de regularización específicas más allá del augmentation mencionado.

## Capacidades

- Clasificación de imágenes de hojas de judía (bean leaf) en fotografías.
- Rendimiento reportado de 0,914 de precisión tanto en fotos de verano como en condiciones de poca luz (según la model card).
- Inferencia ligera gracias a MobileNetV2 y disponibilidad en formato ONNX para despliegue optimizado.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Clasificación educativa de hojas en aulas o talleres: el modelo puede usarse como ejemplo práctico para enseñar conceptos de transfer learning, augmentation y evaluación de modelos de visión en un contexto agrícola sencillo.
- Prototipado de pipelines de clasificación de imágenes: sirve como punto de partida para validar infraestructura de inferencia (ONNX Runtime, servidores de modelos) antes de escalar a modelos mayores.
- Demostración de robustez ante cambios de iluminación: el reentrenamiento con augmentation para poca luz permite ilustrar cómo mejorar la generalización en condiciones adversas de captura.
- Aplicaciones de bajo consumo en dispositivos edge: con 2,26 millones de parámetros y formato ONNX, puede ejecutarse en Raspberry Pi o móviles para pruebas de concepto de clasificación foliar.
- Benchmark interno de comparación: puede emplearse como línea base ligera frente a modelos mayores en tareas de clasificación de hojas, midiendo el coste/beneficio de aumentar parámetros.
- Ejercicio de documentación y reproducibilidad: el repositorio incluye metadatos de entrenamiento y versionado (v1, v2), útil como caso de estudio sobre iteración de modelos y control de versiones en Hugging Face.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en fotos de test (verano) | 0,914 |
| Precision en fotos de test (poca luz) | 0,914 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, ImageNet, etc.) en la información disponible. Los únicos datos de rendimiento son las precisiones reportadas por el autor en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (2,26 M de parámetros equivalen a unos 9 MB de pesos); en la práctica, el consumo vendrá dominado por el tamaño de las imágenes de entrada y el runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en cualquier GPU consumer y en dispositivos edge (Raspberry Pi, móviles) gracias a su tamaño reducido y formato ONNX.
- Opciones de despliegue: ONNX Runtime, Transformers (con soporte de safetensors), y servidores de inferencia genéricos compatibles con modelos de visión; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robhp/leaf-classifier | 2,26 M | no aplica | 0,914 en test (verano y poca luz) | MIT | Hugging Face, ONNX y safetensors |
| MobileNetV2 (ImageNet) | ~3,4 M | no aplica | no disponible en esta ficha | Apache 2.0 (referencia) | Amplia |
| EfficientNet-B0 | ~5,3 M | no aplica | no disponible en esta ficha | Apache 2.0 (referencia) | Amplia |

No se dispone de comparativas publicadas específicas para clasificación de hojas de judía en la información proporcionada. La comparación con MobileNetV2 y EfficientNet-B0 es orientativa por categoría (clasificadores ligeros de imágenes) y no por tarea exacta.

## Limitaciones y advertencias

- La model card advierte explícitamente que es un "teaching model, not for real crop decisions": no debe usarse para decisiones agrícolas reales.
- Sesgos conocidos: no documentados; el entrenamiento con augmentation para poca luz sugiere una distribución de datos limitada a condiciones de verano y otoño, sin cobertura de otras estaciones o especies.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); no se documentan idiomas soportados.
- Restricciones de licencia: MIT permite uso comercial, pero la advertencia de "no para decisiones reales de cultivo" debe respetarse como caveat ético y de responsabilidad.
- Caveats para producción: precisión de 0,914 reportada solo en el conjunto de test del autor, sin validación independiente; sin datos de matriz de confusión, clases soportadas ni tamaño del dataset; el repositorio tiene 0,0 GB de tamaño reportado y solo 50 descargas, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/robhp/leaf-classifier
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
