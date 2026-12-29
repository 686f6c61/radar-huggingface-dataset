# TakumiNoguchi/duet

## Resumen

DuET (Dual-axis Equivariant Transformer) es un proyecto de investigación sobre aprendizaje en el espacio de pesos (weight-space learning) desarrollado por TakumiNoguchi. El repositorio en Hugging Face recoge los checkpoints de todos los modelos empleados en el informe técnico del autor, que se encuentra en desarrollo y se publica en el repositorio de GitHub del proyecto.

El modelo resuelve un problema propio de la investigación en metaaprendizaje de redes neuronales: procesar matrices de pesos como datos de entrada, de modo que la transformación sea equivariante respecto a permutaciones de filas y columnas. La propuesta DuET aplica esta simetría dual a lo largo de ambos ejes de la matriz de pesos. Los experimentos incluyen aprendizaje contrastivo sobre pesos de CLIP, reconstrucción de pesos enmascarados y clasificación de MNIST con permutaciones de filas y columnas.

El repositorio tiene un tamaño de 0,1 GB, no registra descargas ni interacciones y no está etiquetado con un pipeline de inferencia. No se dispone de información sobre arquitectura concreta, número de parámetros, contexto ni idiomas. La relevancia actual reside en su valor como material reproducible para estudiar cómo un transformer puede operar directamente sobre espacios de parámetros, un área de investigación activa en 2025-2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer equivariante de doble eje (Dual-axis Equivariant Transformer); detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DuET es un transformer diseñado para procesar matrices de pesos como datos de entrada, con equivarianza respecto a permutaciones simultáneas de filas y columnas (de doble eje). El autor organiza tres bloques experimentales: (1) aprendizaje contrastivo sobre los pesos de CLIP, incluyendo variantes sin peso y sobre la subred FFN; (2) reconstrucción de pesos enmascarados; y (3) clasificación de MNIST con filas y columnas permutadas, comparando DuET frente a CNN permutadas y CNN originales.

Los checkpoints publicados cubren doce variantes, e incluyen una línea base aleatoriamente inicializada (`contrastive_untrained`) y modelos de comparación como `mnist_cnn_permuted` y `mnist_cnn_original`. No se proporcionan detalles sobre datos de entrenamiento (número de tokens o composición del dataset), uso de RLHF/DPO ni innovaciones adicionales. Los checkpoints de los experimentos 1 y 2 guardan un campo `info["scale"]` con la constante empleada para el escalado constante, que debe consultarse en el código del repositorio.

## Capacidades

- Procesamiento de matrices de pesos como entrada, con equivarianza de doble eje (filas y columnas).
- Aprendizaje contrastivo sobre representaciones de pesos (checkpoints `contrastive_*`).
- Reconstrucción de pesos enmascarados a partir de pesos parcialmente observados (`reconstruction_*`).
- Clasificación de imágenes permutadas (MNIST) y no permutadas (`mnist_*`).
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, visión estándar ni soporte multilingüe.
- No se indica soporte de modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación reproducible en weight-space learning: cargar los checkpoints con `duet.load_model(...)` para reproducir las tablas 1 a 5 y las figuras 1 y 2 del informe.
- Estudio de equivarianza en redes neuronales: evaluar cómo un transformer equivariante de doble eje procesa matrices de pesos permutadas frente a modelos proporcionales no equivariantes.
- Benchmarking de reconstrucción de pesos: usar los checkpoints `reconstruction_*` para comparar métodos de enmascarado y reconstrucción de matrices de pesos.
- Análisis de representaciones de CLIP: emplear los modelos contrastivos para investigar si los espacios de pesos de CLIP contienen estructura semántica explotable.
- Educación y docencia: material de partida para cursos de metaaprendizaje o simetría en arquitecturas neuronales.
- Desarrollo de meta-modelos de pesos: base para experimentos que tomen pesos de redes ya entrenadas como punto de partida y apliquen transformaciones equivariantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente referencia las tablas y figuras del informe del proyecto (tablas 1 a 5, figuras 1 y 2) sin adjuntar sus valores numéricos.

## Requisitos de hardware

- Tamaño del repositorio: 0,1 GB; apto para ejecución en GPU de consumo y posiblemente en CPU, aunque no se especifica la arquitectura interna de los checkpoints.
- No se detallan modelos de GPU recomendados (A100, H100, RTX 4090) ni requisitos de VRAM.
- Opciones de despliegue: el autor proporciona un cargador de Python (`duet.load_model`) dentro de su repositorio de GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de una comparativa detallada con modelos públicos comparables, ya que DuET es un proyecto experimental sin especificaciones técnicas publicadas. A modo de referencia contextual:

| Modelo | Categoría | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuET | Transformer equivariante en espacio de pesos | No disponible | No disponible | MIT | Hugging Face + GitHub |
| Variantes `mnist_cnn_*` en el mismo repo | CNN base permutada / no permutada | No disponible | No aplica | MIT | Incluidas en el repositorio |
| Modelos comparables externos | No identificados en la información disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Proyecto con estado "work in progress" según la propia model card; los resultados y el código pueden cambiar.
- Ausencia de documentación de arquitectura, hiperparámetros, dataset y métricas; la reproducibilidad depende del repositorio externo.
- Repositorio sin descargas ni likes registrados; sin evidencia pública de uso en producción.
- Licencia MIT: permite uso comercial y edición, pero debe conservarse el aviso de copyright.
- No está destinado a tareas de producción como generación de texto, agentes o clasificación general; es material de investigación.
- Riesgo de sobreinterpretación de los resultados: las tablas están referenciadas pero no incluidas en la model card.
- Idiomas y sesgos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/TakumiNoguchi/duet
- Repositorio GitHub: https://github.com/TakumiNoguchi2004/duet
- Código de carga (`duet.load_model`): disponible en el repositorio GitHub anterior.
