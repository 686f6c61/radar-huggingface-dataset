# tysirai/QuiltNet-B-32-ZeroShot-PCam

## Resumen

QuiltNet-B-32-ZeroShot-PCam es una adaptación empaquetada de QuiltNet-B-32, un modelo CLIP (ViT-B/32) entrenado sobre Quilt-1M, un conjunto de un millón de pares imagen-texto de histopatología presentado por Ikezogwo et al. en NeurIPS 2023 (arXiv:2306.11207). El modelo original procede de la Universidad de Washington y el repositorio de código asociado es `wisdomikezogwo/quilt1m`. Esta versión concreta, publicada por TysirAI, envuelve el modelo como clasificador zero-shot multiclase para el protocolo `histo/pcam@v1` sobre el dataset PCam (PatchCamelyon).

La relevancia de esta ficha radica en que el modelo evalúa cada parche histopatológico contra dos embeddings de texto (linfocito y linfocito con tejido tumoral metastásico) sin haber sido entrenado con los datos de PCam, lo que permite medir la transferibilidad zero-shot de un encoder CLIP entrenado en patología. El paquete incluye el encoder de imagen, los embeddings de texto de las clases y la escala de logits; el encoder de texto no es necesario para puntuar.

La publicación es reciente (creada en diciembre de 2026) y tiene un uso muy limitado en el Hub (135 descargas, 0 likes), por lo que debe considerarse un artefacto de evaluación más que un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (encoder de imagen Vision Transformer B/32 con embeddings de texto precomputados) |
| Parametros totales | 87.850.240 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (prompts en inglés) |
| Licencia | MIT (pesos); código Apache-2.0; datos de entrenamiento: unknown |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP estándar con un encoder de imagen ViT-B/32 y un encoder de texto emparejado, entrenado de forma contrastiva sobre Quilt-1M (aproximadamente un millón de pares imagen-texto de histopatología). En esta versión empaquetada, el encoder de texto se sustituye por los embeddings de texto precomputados de las clases y la escala de logits, de modo que la inferencia solo requiere pasar la imagen por el encoder visual y compararla con los embeddings de clase.

El protocolo zero-shot evalúa cada parche contra dos clases ("lymph node" y "lymph node containing metastatic tumor tissue") usando las cuatro plantillas de prompt del paper (Tabla 10): "a histopathology slide showing {c}", "histopathology image of {c}", "pathology tissue showing {c}" y "presence of {c} tissue on image". Los embeddings de los prompts de cada clase se promedian, siguiendo el clasificador zero-shot de CLIP_benchmark empleado por los autores. El preprocesado es el del procesador CLIP: redimensionado bicúbico, recorte central a 224 y normalización con media y desviación estándar de CLIP. La fidelidad frente al modelo original (CLIPModel de transformers, `wisdomik/QuiltNet-B-32` en el commit 8ce77289) es de 1,4e-06 en el conjunto de fidelidad.

## Capacidades

- Clasificación zero-shot de parches histopatológicos en dos clases mediante similitud imagen-texto.
- Extracción de representaciones visuales mediante el encoder ViT-B/32.
- Salida de logits, probabilidades y etiqueta predicha (`cls:logits`, `cls:probs`, `cls:label`).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidad multilingüe no disponible: los prompts y nombres de clase están en inglés.
- No es un modelo multimodal conversacional; es un clasificador de imágenes.

## Casos de uso

- Evaluación de transferibilidad zero-shot en patología computacional: usar el modelo para medir cómo un encoder CLIP entrenado en Quilt-1M clasifica parches de PCam sin fine-tuning, como referencia en experimentos de dominio histopatológico.
- Benchmarking de encoders visuales médicos: comparar QuiltNet-B-32 frente a otros encoders (por ejemplo, CLIP genérico o modelos específicos de patología) en el protocolo `histo/pcam@v1` usando las métricas accuracy, AUROC, balanced accuracy y F1 macro.
- Filtrado preliminar de parches en pipelines de investigación: aplicar el clasificador para priorizar regiones candidatas a revisión por un patólogo en conjuntos de datos de investigación, nunca para diagnóstico.
- Generación de líneas base en estudios de detección de metástasis en ganglio linfático: servir como baseline zero-shot en publicaciones o informes internos antes de entrenar clasificadores supervisados.
- Validación de reproducibilidad de artefactos: comprobar que las probabilidades del paquete coinciden con el modelo original dentro de las tolerancias declaradas (atol 0,001 en logits y 0,0001 en probabilidades).
- Docencia e investigación en visión por computador médica: ilustrar el funcionamiento de clasificadores zero-shot basados en CLIP sobre datos histopatológicos con un paquete ligero (0,4 GB) y dependencia mínima.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`):

| Dataset / protocolo | Accuracy | AUROC | Balanced accuracy | F1 macro |
|---|---|---|---|---|
| PCam (split test, revisión v1) | 64,61 | 70,8 | 64,61 | 64,58 |
| histo/pcam@v1 average (revisión 2026.2) | 64,61 | 70,8 | 64,61 | 64,58 |

Fuente declarada: TysirAI histo-pcam board 2026.2, run a3117067aa396360 (`https://huggingface.co/datasets/tysirai/Histopathology-PCam-Leaderboard-results/tree/2026.2`). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,4 GB en safetensors con 87,85 millones de parámetros; en fp32 serían aproximadamente 0,35 GB de pesos más activaciones, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas. También es viable en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer modernas e incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: el paquete se carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/QuiltNet-B-32-ZeroShot-PCam@v1")`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en PCam | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/QuiltNet-B-32-ZeroShot-PCam | 87,85 M | Imagen 224x224 | Accuracy 64,61; AUROC 70,8 (zero-shot) | MIT (pesos) | Hugging Face, librería tysirai |
| wisdomik/QuiltNet-B-32 (original) | no disponible | Imagen 224x224 | No disponible en la información | No disponible | Hugging Face, transformers CLIPModel |
| CLIP ViT-B/32 genérico | no disponible | Imagen 224x224 | No disponible en la información | No disponible | Hugging Face, transformers |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- La model card de los autores indica que el modelo es solo para investigación y que cualquier uso desplegado queda fuera de alcance; no es apto para diagnóstico clínico.
- El rendimiento zero-shot es moderado (accuracy 64,61 y AUROC 70,8 en PCam), insuficiente para aplicaciones clínicas reales.
- Los resultados del model-index están marcados como no verificados (`verified: false`).
- La licencia de los datos de entrenamiento (Quilt-1M) figura como "unknown", lo que puede afectar a la redistribución o al uso comercial de los pesos derivados.
- Los prompts y nombres de clase están en inglés; no hay soporte multilingüe documentado.
- El modelo solo clasifica dos clases del protocolo PCam; no es un clasificador general de patología.
- Riesgo de sesgo y de alucinación no evaluado en la información disponible; al ser un clasificador, el riesgo se traduce en falsos positivos o negativos en la detección de metástasis.
- La dependencia de la librería `tysirai` y el bajo número de descargas (135) sugieren un ecosistema poco maduro para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/QuiltNet-B-32-ZeroShot-PCam
- Paper Quilt-1M (arXiv:2306.11207): https://arxiv.org/abs/2306.11207
- Código original: https://github.com/wisdomikezogwo/quilt1m
- Pesos originales: https://huggingface.co/wisdomik/QuiltNet-B-32/resolve/8ce77289ce35a90b2f1db1137dfa4bc2df175e33/pytorch_model.bin
- Dataset de resultados del leaderboard: https://huggingface.co/datasets/tysirai/Histopathology-PCam-Leaderboard-results/tree/2026.2
