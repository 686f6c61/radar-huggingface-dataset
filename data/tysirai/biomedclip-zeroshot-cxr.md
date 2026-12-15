# tysirai/BiomedCLIP-ZeroShot-CXR

## Resumen

BiomedCLIP-ZeroShot-CXR es un modelo de clasificación de imágenes médicas en formato multilabel publicado por el usuario tysirai en Hugging Face, derivado del modelo fundacional biomédico BiomedCLIP de Microsoft Research (Zhang et al., arXiv:2303.00915). El modelo aplica el paradigma de clasificación zero-shot de CheXzero (Tiu et al., 2022) sobre radiografías de tórax: cada hallazgo clínico se puntúa comparando la imagen con un par de prompts textuales ("this is a photo of <finding>" y "this is a photo of no <finding>") y aplicando un softmax sobre el par.

Técnicamente, el repositorio contiene el codificador de imagen de BiomedCLIP (ViT-B/16 con PubMedBERT como codificador de texto en el modelo original) junto con los embeddings precalculados de los pares de prompts; el codificador de texto no forma parte del modelo empaquetado. El modelo expone dos salidas: probabilidades (`multilabel:probs`) y logits (`multilabel:logits`) para un lote de imágenes. Con 86.206.208 parámetros y un tamaño de repositorio de 0,3 GB, está pensado para despliegue ligero en tareas de cribado radiológico.

Es relevante por su enfoque zero-shot: no se ha entrenado específicamente sobre los hallazgos de NIH ChestX-ray14, lo que permite evaluar la transferencia de representaciones biomédicas preentrenadas en PMC-15M a tareas clínicas sin anotaciones específicas. La licencia MIT de los pesos y Apache-2.0 del código facilitan su uso académico y comercial, aunque la procedencia de los datos de entrenamiento se declara como desconocida.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (codificador de imagen de BiomedCLIP) con embeddings de prompts precalculados |
| Parametros totales | 86.206.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantización no documentada) |
| Idiomas soportados | no disponibles (los prompts están en inglés) |
| Licencia | MIT (pesos), Apache-2.0 (código) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en BiomedCLIP, un modelo multimodal de visión y lenguaje entrenado con 15 millones de pares imagen-texto científicos de PMC-15M (figuras y pies de figura de artículos de PubMed Central). El codificador de imagen es un ViT-B/16 (parche de 16x16, resolución 224x224) y el codificador de texto original es PubMedBERT de 256 tokens. En este repositorio, el autor conserva únicamente el codificador de imagen junto con los embeddings de los pares de prompts, calculados con el codificador de texto de open_clip 2.23.0.

La clasificación se realiza en modo zero-shot siguiendo el esquema de CheXzero: para cada hallazgo se construye un par de prompts ("this is a photo of <finding>" y "this is a photo of no <finding>"), se calcula la similitud imagen-texto y se aplica un softmax sobre el par para obtener la probabilidad del hallazgo. El autor indica explícitamente que los pares de prompts son propios y no los de los autores originales, y que no se conoce si NIH ChestX-ray14 aparece en PMC-15M. No se documenta RLHF, DPO ni ajuste fino adicional sobre datos clínicos anotados.

## Capacidades

- Clasificación multilabel de imágenes médicas: devuelve probabilidades y logits por hallazgo para un lote de imágenes (`Tensor(B, K)`).
- Clasificación zero-shot: no requiere entrenamiento específico sobre los hallazgos de NIH ChestX-ray14.
- Procesamiento por lotes: la interfaz acepta un lote de imágenes y devuelve salidas por lote.
- Integración mediante la librería `tysirai` con carga desde el Hub (`hf://tysirai/BiomedCLIP-ZeroShot-CXR@v1`).
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso: es un modelo puramente de clasificación de imagen.
- Capacidades multilingües: no disponibles; los prompts están en inglés.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Cribado de radiografías de tórax en investigación: puntuar hallazgos como neumonía, derrame pleural o cardiomegalia sin anotaciones específicas, aprovechando la transferencia zero-shot desde PMC-15M.
- Evaluación comparativa de modelos fundacionales biomédicos: usar el modelo como línea base zero-shot frente a clasificadores supervisados en NIH ChestX-ray14, dado que no se ha entrenado sobre esos hallazgos.
- Prototipado rápido de pipelines de triaje radiológico: integrar el modelo en un script de Python con `tysirai.load` para obtener probabilidades por hallazgo en lotes de imágenes antes de invertir en anotación.
- Selección y priorización de casos para revisión humana: ordenar estudios por probabilidad de hallazgos críticos y dirigir la atención del radiólogo a los casos con mayor puntuación.
- Investigación en interpretabilidad de modelos visión-lenguaje médicos: analizar cómo los embeddings de prompts de BiomedCLIP separan hallazgos clínicos en el espacio imagen-texto.
- Docencia y formación en radiología computacional: demostrar el funcionamiento del paradigma zero-shot de CheXzero con un modelo ligero (0,3 GB) desplegable en GPU de consumo.
- Benchmarking de robustez ante variaciones de prompts: sustituir los pares de prompts propios del autor por otros y medir el impacto en las probabilidades de clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (86,2 M de parámetros, repositorio de 0,3 GB); aproximadamente 0,2-0,5 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, incluso integradas con suficiente memoria).
- Opciones de despliegue: librería `tysirai` (interfaz documentada); al ser safetensors con codificador ViT-B/16, es exportable a ONNX o TorchScript; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión de clasificación).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP-ZeroShot-CXR | 86,2 M | no aplica (visión) | Clasificación zero-shot CXR con BiomedCLIP | MIT (pesos) / Apache-2.0 (código) | Hugging Face |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | no disponible | 256 tokens (texto) | Modelo fundacional multimodal biomédico | MIT | Hugging Face |
| CheXzero (Tiu et al., 2022) | no disponible | no disponible | Clasificación zero-shot de CXR | no disponible | Paper / código de referencia |
| NIH ChestX-ray14 clasificadores supervisados | variable | no aplica | Clasificación supervisada de 14 hallazgos | variable | Múltiples repositorios |

El modelo de tysirai es una especialización ligera de BiomedCLIP para clasificación zero-shot de radiografías de tórax, mientras que el modelo original de Microsoft es un modelo fundacional multimodal de propósito general biomédico. Frente a clasificadores supervisados de ChestX-ray14, la ventaja es la ausencia de entrenamiento específico sobre los hallazgos, a costa de un rendimiento potencialmente inferior al de modelos ajustados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento con PMC-15M puede introducir sesgos de la literatura biomédica publicada.
- Riesgo de alucinación: no aplica en sentido generativo, pero las probabilidades zero-shot pueden ser mal calibradas y no deben interpretarse como diagnóstico clínico.
- Limitaciones de contexto o idioma: los prompts están en inglés y el modelo no procesa texto libre; el codificador de texto no está incluido, por lo que no se pueden cambiar los prompts sin recalcular embeddings con open_clip 2.23.0.
- Restricciones de licencia: pesos MIT y código Apache-2.0, pero la licencia de los datos de entrenamiento (PMC-15M) se declara como desconocida, lo que introduce incertidumbre para uso comercial.
- Caveat para producción: no se ha entrenado sobre los hallazgos de NIH ChestX-ray14 y no se conoce si esas imágenes están en PMC-15M; los pares de prompts son propios del autor y no los de BiomedCLIP o CheXzero.
- El modelo no es una herramienta diagnóstica: requiere validación clínica independiente antes de cualquier uso en entornos sanitarios reales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-ZeroShot-CXR
- Paper BiomedCLIP (arXiv:2303.00915): https://arxiv.org/abs/2303.00915
- Modelo original BiomedCLIP de Microsoft: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales de BiomedCLIP: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Dataset PMC-15M: https://huggingface.co/datasets/PMC-15M
