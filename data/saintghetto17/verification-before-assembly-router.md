# Saintghetto17/verification-before-assembly-router

## Resumen

El modelo `verification-before-assembly-router` es un clasificador de imágenes basado en ConvNeXt-Tiny, desarrollado por el usuario Saintghetto17, que actúa como componente de enrutamiento dentro de un sistema de verificación de figuras científicas generadas. Su función es predecir a qué dominio pertenece una imagen (contenido fotográfico, fotograma de vídeo, gráfico o esquema) y utilizar esas probabilidades para reponderar las puntuaciones de varios jueces downstream antes de que un árbitro decida si la figura debe conservarse o regenerarse.

El modelo forma parte del trabajo "Verification Before Assembly: A Low-Cost Verifier for Generated Scientific Video Frames", presentado en el taller de IA para Meta-Ciencia de NeurIPS 2026. Con 27,8 millones de parámetros y un peso de aproximadamente 111 MB, está diseñado para ser ligero y económico, integrable en pipelines de generación y verificación de contenido científico sin requerir hardware de gran escala.

Su relevancia radica en que aborda un problema específico de la meta-ciencia: la verificación automática de figuras generadas por modelos de IA en contextos de publicación científica, donde la fiabilidad de los jueces depende del tipo de imagen. El router permite adaptar dinámicamente el peso de cada verificador según el dominio detectado, mejorando la precisión del sistema global sin necesidad de un modelo de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (torchvision), cabeza clasificadora `Linear(768, 4)` |
| Parametros totales | 27,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`router.pth`, ~111 MB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ConvNeXt-Tiny de torchvision, una red convolucional moderna que incorpora bloques con normalización LayerNorm, activaciones GELU y convoluciones depthwise. La única modificación respecto al backbone original es la sustitución de la capa final `classifier[2]` por una capa lineal de 768 a 4 salidas, correspondientes a las cuatro clases de dominio: `byt` (contenido fotográfico cotidiano), `video` (fotogramas de vídeo renderizado o generado), `graph` (gráficos y diagramas de ejes, curvas y barras) y `scheme` (esquemas y diagramas de bloques, flechas y etiquetas). La inicialización parte de los pesos preentrenados en ImageNet-1k (`ConvNeXt_Tiny_Weights.DEFAULT`).

El entrenamiento se realizó sobre el split de router del dataset `Saintghetto17/verification-before-assembly`, con aproximadamente 1860 imágenes etiquetadas. Se aplicó aumento de datos consistente en redimensionado, volteo horizontal y ligero ajuste de color. La función de pérdida fue entropía cruzada con pesos de clase inversos a la frecuencia, optimizada con AdamW a una tasa de aprendizaje de 1e-4, con tamaño de lote de 128 durante 15 épocas. La precisión de validación registrada en el checkpoint es de 0,787. El experimento se denomina `agent_v5` y se reentrenó el 30 de agosto de 2026.

## Capacidades

- Clasificación de imágenes en cuatro dominios científicos: contenido fotográfico (`byt`), fotogramas de vídeo (`video`), gráficos (`graph`) y esquemas (`scheme`).
- Generación de probabilidades softmax por clase, utilizadas para reponderar las puntuaciones de jueces downstream (semántico, estructural y de objetos).
- Integración como proveedor de características dentro de un pipeline de verificación con árbitro basado en XGBoost y regresión logística.
- Procesamiento de imágenes RGB redimensionadas a 224×224 con normalización ImageNet.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo exclusivamente de visión para clasificación.

## Casos de uso

- Verificación de figuras en publicaciones científicas generadas por IA: el router clasifica cada figura candidata y ajusta el peso de los jueces semántico, estructural y de objetos, permitiendo que el árbitro decida con mayor fiabilidad si la figura debe conservarse o regenerarse.
- Filtrado previo en pipelines de generación de vídeo científico: antes de renderizar fotogramas, el router detecta si el contenido es un gráfico, un esquema o una imagen fotorrealista, y redirige la verificación al juez más adecuado para cada dominio.
- Control de calidad en plataformas de publicación asistida: integrado en un sistema de revisión automática, el router ayuda a detectar figuras que no cumplen los estándares de representación científica según su tipo.
- Enrutamiento de contenido en herramientas de edición científica: el modelo puede clasificar automáticamente las figuras de un manuscrito para aplicar reglas de formato, verificación o regeneración específicas por dominio.
- Evaluación de datasets de figuras científicas: el router permite etiquetar automáticamente imágenes en las cuatro categorías, facilitando la organización y el análisis de grandes colecciones.
- Componente de bajo coste en sistemas de verificación distribuidos: con 27,8 M de parámetros y 111 MB, puede desplegarse en entornos con recursos limitados (CPU o GPU consumer) como primer filtro antes de jueces más pesados.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Scientific figure domain routing | Verification Before Assembly — router split | Validation accuracy (4 classes) | 0,787 |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (27,8 M de parámetros, ~111 MB de pesos), adecuado para CPU y GPU de gama baja.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 4090, A100, H100 y también en GPUs consumer antiguas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1050 o superior) e incluso en CPU con latencia aceptable para clasificación individual.
- Opciones de despliegue: PyTorch nativo (código standalone proporcionado), integración con el repositorio oficial `Verification-Before-Assembly` mediante `run_agent.sh`, y exportación a TorchScript o ONNX no documentada pero viable.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo ConvNeXt-Tiny a 224×224 se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| verification-before-assembly-router | 27,8 M | no aplica (visión) | 0,787 accuracy (4 clases) | Apache 2.0 | Hugging Face |
| ConvNeXt-Tiny (ImageNet-1k) | 28,6 M | no aplica (visión) | 82,1% top-1 ImageNet | MIT (torchvision) | torchvision |
| ResNet-50 (ImageNet-1k) | 25,6 M | no aplica (visión) | 76,1% top-1 ImageNet | BSD-3 | torchvision |

No se dispone de comparativas directas con otros modelos de enrutamiento de figuras científicas en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un proveedor de características, no un verificador autónomo; su precisión de 0,787 en validación no implica que pueda decidir por sí solo si una figura es correcta.
- El dataset de entrenamiento es pequeño (~1860 imágenes), lo que puede limitar la generalización a dominios o estilos de figura no representados.
- No se han publicado análisis de sesgos ni evaluaciones de robustez frente a imágenes adversariales o fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de pesos preentrenados de torchvision (ConvNeXt-Tiny) cuyas condiciones deben verificarse.
- El checkpoint se guarda con `weights_only=False`, lo que requiere confianza en la fuente al cargarlo; se recomienda verificar el hash SHA-256 proporcionado.
- No soporta texto ni multilingüismo; su ámbito es exclusivamente la clasificación de imágenes en cuatro clases.
- La precisión de validación declarada (0,787) no está verificada por un tercero (`verified: false` en el model-index).

## Enlaces

- Hugging Face: https://huggingface.co/Saintghetto17/verification-before-assembly-router
- Dataset: https://huggingface.co/datasets/Saintghetto17/verification-before-assembly
- Repositorio GitHub: https://github.com/Saintghetto17/Verification-Before-Assembly
- OpenReview: https://openreview.net/forum?id=cNyEkRsJgC
- Modelo Judge A (SigLIP): https://huggingface.co/Saintghetto17/verification-before-assembly-sem
