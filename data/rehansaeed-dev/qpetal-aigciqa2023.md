# rehansaeed-dev/qpetal-aigciqa2023

## Resumen

Q-PETAL es un adaptador LoRA sobre el codificador de visión de OpenAI CLIP ViT-L/14 diseñado para la evaluación automática de calidad de imágenes generadas por texto (text-to-image quality assessment). Lo desarrolla Rehan Saeed y colaboradores, y se publica junto al artículo "Q-PETAL: Quality-aware Parameter-Efficient Text-to-Image Assessment Learning for Perceptual and Alignment Disentanglement" en IEEE TVCG (2026). El modelo no genera imágenes ni texto libre: es un cabezal de regresión que predice tres puntuaciones de calidad en el rango 0–5 (alineamiento texto-imagen, calidad perceptual y una fusión de ambas).

Este repositorio concreto contiene el checkpoint de la sesión 0 del protocolo de diez sesiones del paper, entrenado sobre el conjunto AIGCIQA2023. CLIP permanece congelado y solo se almacenan los pesos LoRA (rango 16, alpha 32), un cabezal perceptual 768→512→1 y un escalar de fusión. El total de parámetros almacenados es de 3.638.274.

Es relevante para quienes construyen pipelines de evaluación de modelos generativos de imagen, ya que ofrece una métrica aprendida y descompuesta (percepción frente a alineamiento) con un coste de parámetros muy bajo y reutilizando un backbone CLIP ya ampliamente desplegado. Conviene subrayar que se trata de un artefacto de investigación de un solo fold, no de un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 congelado + adaptadores LoRA + cabezal perceptual MLP + escalar de fusión |
| Parámetros totales | 3.638.274 parámetros almacenados (adaptadores y cabezales; excluye el backbone CLIP congelado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; procesa una imagen y cinco prompts de texto) |
| Tipos de cuantización | no disponible (checkpoint en punto flotante, formato .pt) |
| Idiomas soportados | no disponible (los prompts de alineamiento son cinco etiquetas en inglés: poor a excellent) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch), fichero `qpetal.pt`; el backbone CLIP se descarga aparte en `~/.cache/clip` |

## Arquitectura y entrenamiento

El modelo parte de OpenAI CLIP ViT-L/14 con los pesos congelados. Sobre el encoder de texto se insertan adaptadores LoRA de rango 16 y alpha 32 con dropout 0.05 en las proyecciones Q, K y V de los 12 bloques de texto y los 24 bloques de visión. La rama de alineamiento puntúa cinco prompts (`poor`, `excellent` y tres intermedios) contra la imagen, convierte las probabilidades en una calidad esperada en 1–5 y la reescala a 0–5; se entrena sobre el MOS de alineamiento de AIGCIQA2023. La rama perceptual promedia los embeddings de parches del encoder de imagen, los pasa por un MLP 768→512→1 y recorta la salida a 0–5; se entrena sobre el MOS perceptual. La puntuación fusionada es `alpha * perceptual + (1 - alpha) * alignment`, con `alpha = sigmoid(w)`; en este checkpoint `w = -0.0247` y `alpha = 0.4938`, es decir, una mezcla casi a partes iguales.

El entrenamiento sigue `configs/paper.yaml`: AdamW con learning rate 5e-5, weight decay 1e-3, batch size 6, 20 épocas, 10 parches de entrenamiento y 15 de validación por sesión. Para cada sesión se conserva la época con mejor media de SRCC y PLCC sobre la puntuación fusionada. Este repositorio publica el checkpoint seleccionado de la sesión 0, que es un único fold del protocolo de diez sesiones del paper, no la media de las diez. AIGCIQA2023 también anota autenticidad, pero el entrenador publicado no usa esa columna, por lo que este checkpoint no debe interpretarse como un modelo de detección de autenticidad.

## Capacidades

- Predicción de calidad perceptual de una imagen generada, en escala 0–5, mediante el cabezal sobre embeddings de parches de CLIP.
- Predicción de alineamiento texto-imagen, en escala 0–5, comparando la imagen con cinco prompts de calidad.
- Puntuación fusionada de ambas dimensiones con peso aprendido (`alpha ≈ 0.4938`).
- Evaluación por lotes dentro del pipeline oficial (`evaluate.py`) sobre el conjunto AIGCIQA2023.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No genera texto ni imágenes; es exclusivamente un modelo de regresión de calidad.
- Capacidades multilingües: no disponibles; los prompts de alineamiento están en inglés.
- No dispone de modo thinking, visión general, audio ni otras modalidades más allá de imagen y texto de CLIP.

## Casos de uso

- Evaluación de pipelines text-to-image en investigación: integrar el checkpoint en `evaluate.py` para obtener SRCC y PLCC sobre AIGCIQA2023 y comparar variantes de generación con una métrica aprendida descompuesta en percepción y alineamiento.
- Diagnóstico de fallos de alineamiento: usar la rama de alineamiento para detectar imágenes que no corresponden al prompt, separando ese error del de calidad visual global.
- Diagnóstico de calidad perceptual: usar la rama perceptual para filtrar imágenes con artefactos, ruido o baja nitidez antes de un reentrenamiento o de una revisión humana.
- Filtrado de datasets sintéticos: puntuar imágenes generadas y descartar las que caigan por debajo de un umbral en la puntuación fusionada antes de usarlas como datos de entrenamiento.
- Comparación de checkpoints de un mismo modelo generativo: aplicar el mismo evaluador a distintas épocas o semillas para trazar la evolución de la calidad percibida frente al alineamiento.
- Reproducción de resultados académicos: cargar el checkpoint de la sesión 0 en la ruta esperada por el loader oficial para replicar una de las diez sesiones del protocolo del paper y verificar la implementación.
- Base para fine-tuning sobre otros datasets de calidad: reutilizar los adaptadores LoRA y los cabezales como inicialización en nuevos conjuntos de evaluación de calidad de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las tablas del paper recogen medias sobre diez sesiones de entrenamiento/validación y que este repositorio contiene únicamente el checkpoint seleccionado de la sesión 0, por lo que no se ofrecen cifras concretas de SRCC ni PLCC para este fichero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone CLIP ViT-L/14 ronda los 1,7 GB en fp16 y los 3,4 GB en fp32, a lo que se suman los 3,6 millones de parámetros del adaptador (unos 14 MB en fp32).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para CLIP ViT-L/14 en fp16; A100 o H100 no son necesarias para inferencia, solo para reentrenar el adaptador.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, 4060, 4070 o superiores con 8 GB o más.
- Opciones de despliegue: el código oficial de Q-PETAL (`evaluate.py`), que descarga CLIP en `~/.cache/clip`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo de texto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q-PETAL (este checkpoint) | LoRA sobre CLIP ViT-L/14 para calidad text-to-image | 3,6 M almacenados + CLIP congelado | no aplica | AGPL-3.0 | Hugging Face, sesión 0 |
| CLIPScore | Métrica basada en CLIP sin entrenamiento específico | Backbone CLIP | no aplica | según CLIP | Implementaciones públicas |
| ImageReward | Modelo de recompensa entrenado para preferencias humanas en text-to-image | no disponible | no aplica | no disponible | Repositorio público |
| HPS v2 | Modelo de preferencia humana para imágenes generadas | no disponible | no aplica | no disponible | Repositorio público |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas con estas alternativas.

## Limitaciones y advertencias

- Es un checkpoint de una sola sesión (fold 0), no la media de diez sesiones del paper; sus métricas pueden diferir de las publicadas.
- No debe usarse como modelo de autenticidad: el entrenador publicado ignora la anotación de autenticidad de AIGCIQA2023.
- Entrenado específicamente sobre AIGCIQA2023; la generalización a otros dominios o generadores no está validada en la información disponible.
- Los prompts de alineamiento son cinco etiquetas fijas en inglés, lo que limita su uso con prompts libres o en otros idiomas.
- Riesgo de sesgo heredado del backbone CLIP y del conjunto de anotación humana de AIGCIQA2023 (MOS perceptuales y de alineamiento).
- Licencia AGPL-3.0: cualquier uso en red del código derivado obliga a liberar el código fuente; conviene revisar las implicaciones para uso comercial.
- CLIP y AIGCIQA2023 conservan sus propias licencias, independientes de la del adaptador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- No incluye imágenes de benchmark; hay que aportar el dataset por separado.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/rehansaeed-dev/qpetal-aigciqa2023
- Paper (IEEE TVCG, 2026): https://doi.org/10.1109/TVCG.2026.3740565
- Código: https://github.com/rehansaeed-dev/q-petal
- Modelo base CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
