# tysirai/BiomedCLIP-ZeroShot-CXR

## Resumen

BiomedCLIP-ZeroShot-CXR es un modelo de clasificación multietiqueta de radiografías de tórax en modo zero-shot, publicado por el usuario tysirai en Hugging Face. Se construye sobre el codificador visual de BiomedCLIP, el modelo multimodal biomédico de Microsoft presentado en el paper arXiv:2303.00915 y preentrenado con 15 millones de pares imagen-texto de PMC-15M. El modelo no se entrena con las etiquetas de NIH ChestX-ray14: cada hallazgo se puntúa comparando la imagen con un par de prompts textuales ("this is a photo of <finding>" y "this is a photo of no <finding>") y aplicando una softmax sobre el par, siguiendo el esquema de CheXzero.

El paquete publicado contiene únicamente el codificador de imagen de BiomedCLIP junto con los embeddings de los pares de prompts calculados previamente con el codificador de texto (open_clip 2.23.0); el codificador de texto no forma parte del modelo. Con 86.206.208 parámetros y un tamaño de repositorio de 0,3 GB, el modelo está pensado para despliegue ligero en pipelines de clasificación de imagen médica. Su relevancia actual radica en que permite obtener etiquetas multietiqueta de 14 hallazgos torácicos sin reentrenamiento específico sobre el dataset objetivo, lo que facilita la evaluación rápida y el prototipado en dominios clínicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagen ViT (BiomedCLIP, ViT-B/16 a 224x224) con embeddings de prompts precomputados |
| Parametros totales | 86.206.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen 224x224; sin contexto textual en el modelo publicado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (los prompts estan en ingles) |
| Licencia | MIT (pesos); Apache-2.0 (codigo); datos de entrenamiento: unknown |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador visual de BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 de Microsoft, un ViT-B/16 que procesa imágenes de 224x224 píxeles. BiomedCLIP se preentrenó con PMC-15M, 15 millones de pares imagen-texto extraídos de artículos de PubMed Central, mediante un objetivo contrastivo tipo CLIP. En esta publicación, el codificador de texto se ha eliminado y se han conservado únicamente los embeddings de los pares de prompts para cada uno de los 14 hallazgos de NIH ChestX-ray14, de modo que la inferencia se reduce a calcular la similitud entre la representación de la imagen y esos embeddings y aplicar una softmax por par.

No se documenta ningún ajuste fino supervisado sobre NIH ChestX-ray14 ni sobre otros datasets clínicos: el autor indica explícitamente que se trata de zero-shot y que no se conoce si imágenes de NIH ChestX-ray14 formaban parte de PMC-15M. Tampoco se documentan técnicas de RLHF, DPO, decodificación especulativa ni atención lineal; el modelo es puramente de clasificación de imagen y no genera texto. La versión publicada es v2, con un conjunto de fidelidad (`fidelity`) que fija tolerancias de 1e-05 en `multilabel:probs` y 0.0001 en `multilabel:logits`.

## Capacidades

- Clasificación multietiqueta de radiografías de tórax en 14 hallazgos: atelectasis, cardiomegaly, consolidation, edema, effusion, emphysema, fibrosis, hernia, infiltration, mass, nodule, pleural_thickening, pneumonia y pneumothorax.
- Inferencia zero-shot: no requiere entrenamiento sobre el dataset objetivo.
- Salida en dos formatos: probabilidades (`multilabel:probs`, tensor B x K) y logits (`multilabel:logits`, tensor B x K).
- Procesamiento por lotes (dimensión B en la entrada y en la salida).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión general fuera del dominio de radiografía de tórax, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; los prompts precomputados están en inglés.

## Casos de uso

- Evaluación rápida de modelos en nuevos datasets de radiografía de tórax: al ser zero-shot, permite obtener una línea base de AUROC por hallazgo sin entrenar, útil para comparar con modelos supervisados.
- Prototipado de sistemas de triaje radiológico: el modelo puntúa 14 hallazgos por imagen en una sola pasada, lo que permite priorizar estudios con mayor probabilidad de hallazgos críticos como neumotórax o derrame.
- Filtrado y curación de datasets: aplicar el modelo a grandes volúmenes de radiografías para etiquetar preliminarmente y seleccionar subconjuntos para anotación humana.
- Investigación en aprendizaje débilmente supervisado: usar las probabilidades zero-shot como pseudoetiquetas para entrenar modelos supervisados posteriores.
- Integración en pipelines de imagen médica con `tysirai.load("hf://tysirai/BiomedCLIP-ZeroShot-CXR@v2")`: la API devuelve tensores directamente utilizables en código Python para análisis por lotes.
- Auditoría de sesgo y robustez: al no estar ajustado a NIH14, sirve para medir cuánto del rendimiento de un modelo supervisado proviene del preentrenamiento contrastivo frente al ajuste fino.
- Educación y demos interactivas: el tamaño reducido (0,3 GB) permite desplegarlo en entornos con recursos limitados para ilustrar clasificación zero-shot en imagen médica.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (dataset NIH14, split test, revisión v1; métricas no verificadas):

| Metrica | Valor |
|---|---|
| auroc_mean | 60.54 |
| auroc_atelectasis | 49.19 |
| auroc_cardiomegaly | 63.59 |
| auroc_consolidation | 65.68 |
| auroc_edema | 73.77 |
| auroc_effusion | 71.26 |
| auroc_emphysema | 59.35 |
| auroc_fibrosis | 50.23 |
| auroc_hernia | 38.86 |
| auroc_infiltration | 57.82 |
| auroc_mass | 68.94 |
| auroc_nodule | 54.12 |
| auroc_pleural_thickening | 61.02 |
| auroc_pneumonia | 64.14 |
| auroc_pneumothorax | 69.58 |

Los mismos valores se reportan como promedio en el dataset `cxr/nih14@v1 average` de `tysirai/Chest-x-ray-Leaderboard-results` (revisión 2026.2, run ebafbaa96fa1d5c6). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 86,2 M de parámetros (aproximadamente 345 MB de pesos) más el overhead de activaciones; el repositorio ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para lotes pequeños.
- Cabe en GPUs de consumo: sí, en cualquier RTX, GTX o incluso en iGPU con memoria suficiente.
- Opciones de despliegue: la librería `tysirai` (carga vía `tysirai.load("hf://tysirai/BiomedCLIP-ZeroShot-CXR@v2")`); al ser pesos safetensors de un ViT estándar, también puede cargarse con PyTorch/timm si se reconstruye el pipeline de similitud con los embeddings de prompts. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en NIH14 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP-ZeroShot-CXR | 86,2 M | Imagen 224x224 | AUROC medio 60,54 | MIT (pesos) | Hugging Face |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | no disponible en la informacion | Imagen 224x224 + texto | no disponible | MIT (según el repositorio original) | Hugging Face |
| CheXzero (Tiu et al., 2022) | no disponible | Imagen | no disponible en la informacion | no disponible | Paper / código público |

La comparativa se limita a estas referencias porque la información proporcionada no incluye resultados de otros modelos en NIH14. BiomedCLIP-ZeroShot-CXR se diferencia de BiomedCLIP completo en que elimina el codificador de texto y precomputa los prompts, lo que reduce el tamaño y simplifica la inferencia a cambio de perder la capacidad de consultar prompts arbitrarios en tiempo de ejecución.

## Limitaciones y advertencias

- Rendimiento moderado: AUROC medio de 60,54 en NIH14, con hallazgos por debajo de 50 (atelectasis 49,19, fibrosis 50,23) y hernia especialmente baja (38,86). No es adecuado como sistema diagnóstico autónomo.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos: al ser zero-shot, las probabilidades no están calibradas para uso clínico y pueden sobreestimar o subestimar hallazgos.
- Sesgos conocidos: no se documentan análisis de sesgo por sexo, edad, etnia ni tipo de equipo; el preentrenamiento con PMC-15M puede introducir sesgos de la literatura científica publicada.
- Limitación de idioma: los prompts precomputados están en inglés; no hay soporte multilingüe.
- Restricciones de licencia: pesos bajo MIT y código bajo Apache-2.0, pero la licencia de los datos de entrenamiento (PMC-15M) figura como "unknown", lo que introduce incertidumbre para uso comercial en producción.
- Caveat importante: el modelo no incluye el codificador de texto, por lo que no se pueden evaluar prompts nuevos sin recalcular los embeddings con BiomedCLIP original.
- No se conoce si imágenes de NIH ChestX-ray14 estaban en PMC-15M, lo que podría contaminar la evaluación zero-shot.
- Métricas no verificadas: el model-index marca `verified: false` en todos los resultados.
- Uso clínico: no está validado regulatoriamente (ni CE ni FDA) y no debe emplearse para decisiones médicas sin supervisión profesional.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-ZeroShot-CXR
- Paper de BiomedCLIP: https://arxiv.org/abs/2303.00915
- Modelo original de Microsoft: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Dataset de evaluación: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/Chest-X-ray-Leaderboard-results/tree/2026.2
- Dataset de preentrenamiento (PMC-15M): no disponible como enlace directo en la información proporcionada
