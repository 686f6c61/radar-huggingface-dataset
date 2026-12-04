# rehansaeed-dev/qpetal-agiqa-3k

## Resumen

Q-PETAL (Quality-aware Parameter-Efficient Text-to-Image Assessment Learning) es un método de evaluación automática de calidad de imágenes generadas por texto (text-to-image, T2I) desarrollado por Rehan Saeed y colaboradores, publicado en IEEE TVCG en 2026. Este repositorio concreto, `rehansaeed-dev/qpetal-agiqa-3k`, contiene el checkpoint de la sesión 0 del protocolo de entrenamiento sobre el conjunto de datos AGIQA-3K: los pesos LoRA, la cabeza perceptiva y el escalar de fusión, no el modelo base completo.

El modelo parte de OpenAI CLIP ViT-L/14, que permanece congelado, y aprende adaptaciones LoRA de rango 16 sobre las proyecciones Q/K/V de los bloques de texto y visión, junto con una cabeza MLP que mapea embeddings de parche a una puntuación perceptiva. Q-PETAL predice tres puntuaciones en el rango 0–5: alineación (correspondencia entre prompt e imagen), percepción (calidad visual) y una puntuación fusionada.

Es relevante porque aborda la descomposición explícita entre alineación semántica y calidad perceptual en la evaluación de imágenes generadas, un problema abierto en la evaluación automática de modelos T2I. El checkpoint contiene 3.638.274 parámetros almacenados y el repositorio ocupa 0,0 GB, lo que refleja que se distribuyen únicamente los adaptadores y cabezas, no el backbone CLIP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 congelado + LoRA (rango 16, alpha 32) + cabeza perceptiva MLP 768→512→1 + escalar de fusión |
| Parametros totales | 3.638.274 parametros almacenados (adaptadores + cabezas); backbone CLIP no incluido |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (checkpoint PyTorch, fichero `qpetal.pt`) |

## Arquitectura y entrenamiento

El backbone es OpenAI CLIP ViT-L/14 (`clip.load("ViT-L/14")`), idéntico en arquitectura a `openai/clip-vit-large-patch14`, que se mantiene congelado durante todo el entrenamiento. Sobre él se aplican adaptadores LoRA con rango 16, alpha 32 y dropout 0,05 en las proyecciones Q/K/V de los 12 bloques de texto y los 24 bloques de visión. La rama de alineación puntúa cinco prompts (`poor` a `excellent`) contra la imagen del prompt, convierte las probabilidades en una calidad esperada en escala 1–5 y la reescala a 0–5. La rama perceptiva promedia los embeddings de parche del codificador de imagen y los pasa por una cabeza 768→512→1 con recorte a 0–5. La puntuación fusionada es `alpha * perceptual + (1 - alpha) * alignment`, con `alpha = sigmoid(w)`.

El entrenamiento usa AdamW con tasa 5e-5, weight decay 1e-3, tamaño de lote 6 y 20 épocas, con 10 parches de entrenamiento y 15 de validación. Para cada sesión se conserva la época con mejor media de validación de SRCC y PLCC sobre la puntuación fusionada. Este checkpoint corresponde a la sesión 0, un único fold del protocolo de diez sesiones del paper, no la media de las diez. En este checkpoint `w = -0.0087` y `alpha = 0.4978`, por lo que la fusión es prácticamente una mezcla equitativa; el escalar apenas se ha movido de su inicialización en cero. La rama de alineación se entrena con el MOS de alineación de AGIQA-3K y la perceptiva con el MOS de percepción; el objetivo fusionado durante el entrenamiento es la media de ambos MOS.

## Capacidades

- Evaluación de calidad de imágenes generadas por texto: predice puntuaciones de alineación prompt-imagen y de calidad perceptual en escala 0–5.
- Puntuación fusionada configurable mediante el escalar aprendido `alpha`.
- Extracción de embeddings visuales mediante el codificador de imagen de CLIP ViT-L/14.
- Evaluación de correspondencia semántica texto-imagen mediante la rama de alineación basada en prompts cualitativos.
- No es un modelo generativo: no produce texto ni imágenes.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Evaluación automática de pipelines T2I en producción: dado un par prompt-imagen, el modelo devuelve una puntuación de alineación y otra perceptual, lo que permite filtrar salidas de baja calidad antes de servirlas al usuario sin revisión humana.
- Investigación en métricas de evaluación T2I: al separar alineación y percepción en dos ramas con una fusión explícita, facilita analizar qué dimensión falla en cada modelo generador y comparar arquitecturas con una métrica descompuesta.
- Control de calidad en conjuntos de datos sintéticos: puntuar imágenes generadas antes de incorporarlas a un dataset de entrenamiento, descartando aquellas con baja alineación respecto al prompt original.
- Ajuste fino de modelos generadores: usar las puntuaciones como señal de recompensa o filtro en bucles de RLHF o DPO sobre modelos de difusión, aprovechando que el coste computacional es bajo al congelar CLIP y entrenar solo 3,6 M de parámetros.
- Monitorización de deriva en modelos desplegados: ejecutar la evaluación periódicamente sobre muestras de prompts e imágenes para detectar degradación de calidad perceptual o de alineación tras actualizaciones del generador.
- Benchmarking interno de proveedores de generación de imágenes: comparar las salidas de distintos servicios con una métrica común reproducible mediante el script `evaluate.py` del repositorio oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las tablas del paper son medias sobre diez sesiones de entrenamiento y validación, mientras que este repositorio contiene únicamente el checkpoint seleccionado de la sesión 0, por lo que no se ofrecen cifras concretas de SRCC ni PLCC para este checkpoint.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al requerir CLIP ViT-L/14 congelado (~428 M parámetros en fp32, aproximadamente 1,7 GB de pesos) más los 3,6 M parámetros de adaptadores, la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4–6 GB de VRAM para CLIP ViT-L/14 en fp32 o fp16; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas.
- Opciones de despliegue: el repositorio oficial (`rehansaeed-dev/q-petal`) mediante `evaluate.py`; CLIP se descarga automáticamente a `~/.cache/clip`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q-PETAL (este checkpoint) | 3,6 M adaptadores sobre CLIP ViT-L/14 | no aplica | Evaluación T2I (alineación + percepción) | AGPL-3.0 | Hugging Face + GitHub |
| CLIPScore (referencia) | Basado en CLIP ViT-L/14 | no aplica | Alineación texto-imagen | MIT (CLIP) | Bibliotecas públicas |
| ImageReward | ~1,7 B (BLIP-based) | no aplica | Preferencia humana T2I | MIT/Apache según versión | Hugging Face |
| HPS v2 | Basado en CLIP ViT-H | no aplica | Preferencia humana T2I | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada para cuantificar diferencias con estas alternativas.

## Limitaciones y advertencias

- El checkpoint corresponde a una sola sesión (sesión 0) del protocolo de diez sesiones del paper; los resultados pueden no coincidir con la media publicada.
- El escalar de fusión apenas se ha movido de su inicialización (`w = -0.0087`), lo que sugiere que la fusión aprendida es prácticamente una media fija y no una ponderación adaptativa.
- No se documentan sesgos conocidos ni composición del dataset AGIQA-3K más allá de su uso como benchmark.
- Riesgo de alucinación no aplicable en el sentido generativo, pero las puntuaciones pueden ser poco fiables fuera de la distribución de AGIQA-3K (imágenes generadas por modelos concretos).
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte para uso en red; revisar compatibilidad antes de integrar en productos comerciales cerrados. CLIP y AGIQA-3K mantienen sus propias licencias.
- El repositorio no incluye las imágenes del benchmark; es necesario obtener AGIQA-3K por separado.
- No se especifican idiomas soportados ni limitaciones de contexto, al no ser un modelo de texto generativo.
- Uso previsto limitado a evaluación; no debe emplearse como generador ni como clasificador general de imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/rehansaeed-dev/qpetal-agiqa-3k
- Paper (IEEE TVCG 2026): https://doi.org/10.1109/TVCG.2026.3740565
- Código: https://github.com/rehansaeed-dev/q-petal
- Modelo base CLIP: https://huggingface.co/openai/clip-vit-large-patch14
