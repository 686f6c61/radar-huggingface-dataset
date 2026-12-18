# tysirai/BiomedCLIP-ZeroShot-CXR

## Resumen

BiomedCLIP-ZeroShot-CXR (v2) es un modelo de clasificación multilabel de imágenes de radiografía de tórax (CXR) publicado por TysirAI bajo el identificador `tysirai/BiomedCLIP-ZeroShot-CXR`. Se trata de un empaquetado "hosted" que reutiliza el codificador visual de BiomedCLIP (Zhang et al., arXiv:2303.00915, Microsoft) junto con los embeddings de pares de prompts precalculados con su codificador de texto, de modo que el modelo puntúa hallazgos clínicos sin necesidad de reentrenamiento supervisado sobre las etiquetas de NIH ChestX-ray14.

El modelo sigue un enfoque zero-shot inspirado en CheXzero (Tiu et al., 2022): cada hallazgo se evalúa con un par de prompts del tipo "this is a photo of <finding>" frente a "this is a photo of no <finding>", y la probabilidad final se obtiene aplicando un softmax sobre el par. El resultado es una salida de probabilidades y logits por hallazgo, útil para cribado y etiquetado automático de estudios radiológicos.

Su relevancia radica en que ofrece una interfaz estandarizada (entrada `images`, salidas `multilabel:probs` y `multilabel:logits`) para un backbone biomédico contrastivo ampliamente utilizado, con pesos bajo licencia MIT y un tamaño de repositorio de 0,3 GB, lo que facilita su despliegue en entornos de investigación clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder de BiomedCLIP (ViT-B/16, patch 16, resolución 224) con embeddings de texto precalculados; clasificación zero-shot por pares de prompts |
| Parametros totales | 86.206.208 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (prompts en inglés según la model card) |
| Licencia | MIT (pesos); Apache-2.0 (código); datos de entrenamiento: unknown |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo encapsula el codificador de imagen de BiomedCLIP, un ViT-B/16 con resolución de entrada de 224 píxeles, y los embeddings de los pares de prompts calculados con el codificador de texto de BiomedCLIP (open_clip 2.23.0). El codificador de texto no forma parte del modelo publicado: solo se conservan las representaciones vectoriales de los pares de prompts, lo que reduce el tamaño del artefacto y fija la semántica de las clases evaluadas.

El backbone original de BiomedCLIP se entrenó de forma contrastiva sobre PMC-15M, un conjunto de 15 millones de pares imagen-texto extraídos de artículos de PubMed Central (figuras y sus pies de figura). No consta que el modelo haya sido ajustado de forma supervisada sobre las etiquetas de NIH ChestX-ray14; la evaluación de hallazgos es zero-shot mediante softmax sobre cada par de prompts. La model card advierte de que no se conoce si imágenes de NIH ChestX-ray14 forman parte de PMC-15M, lo que introduce incertidumbre sobre posible contaminación del conjunto de evaluación.

## Capacidades

- Clasificación multilabel de imágenes de radiografía de tórax mediante zero-shot con pares de prompts.
- Salida de probabilidades (`multilabel:probs`) y logits (`multilabel:logits`) por hallazgo, con forma `Tensor(B, K)`.
- Puntuación de hallazgos clínicos sin reentrenamiento, usando la plantilla de prompts de BiomedCLIP.
- Procesamiento por lotes de imágenes (`B` imágenes de entrada).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües declaradas; los prompts de referencia están en inglés.
- No incluye codificador de texto en el artefacto, por lo que no permite definir nuevos hallazgos sin recalcular embeddings externamente.

## Casos de uso

- Cribado preliminar de radiografías de tórax: el modelo puntúa cada hallazgo con un par de prompts y devuelve probabilidades, lo que permite priorizar estudios con mayor probabilidad de hallazgos relevantes en flujos de triaje.
- Etiquetado automático de datasets de investigación: al ser zero-shot, puede generar etiquetas multilabel sobre colecciones de CXR sin anotación previa, acelerando la curación de datos para estudios retrospectivos.
- Evaluación comparativa de modelos biomédicos: su interfaz estandarizada (`images` → `multilabel:probs`) facilita integrarlo en pipelines de benchmark junto a otros clasificadores.
- Sistemas de apoyo a la decisión en radiología: como segunda opinión cuantitativa, aportando probabilidades por hallazgo que el radiólogo puede contrastar.
- Filtrado y control de calidad en archivos de imagen médica: detectar estudios con hallazgos probables para revisión manual prioritaria.
- Prototipado rápido en entornos de investigación: el repositorio de 0,3 GB y los pesos en safetensors permiten desplegar el modelo en una GPU consumer para experimentos de zero-shot.
- Docencia y formación: ilustrar el funcionamiento de clasificación zero-shot con modelos visión-lenguaje en dominios médicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,3 GB en safetensors; con 86,2 M de parámetros, la inferencia en fp32 requiere aproximadamente 0,4-0,6 GB de VRAM, y en fp16 alrededor de 0,2-0,3 GB, más el overhead de activaciones para lotes de imágenes de 224x224.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: la model card indica carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/BiomedCLIP-ZeroShot-CXR@v2")`). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de clasificación de imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP-ZeroShot-CXR | 86,2 M | Imagen 224x224 | Zero-shot CXR con pares de prompts | MIT (pesos) | Hugging Face |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | no disponible en la información | Imagen 224x224 + texto | BiomedCLIP original con codificador de texto | no disponible en la información | Hugging Face |
| CheXzero (Tiu et al., 2022) | no disponible en la información | Imagen CXR | Zero-shot CXR con prompts | no disponible en la información | Paper |

La diferencia principal frente al BiomedCLIP original es que este artefacto elimina el codificador de texto y fija los embeddings de los pares de prompts, simplificando la inferencia a cambio de perder flexibilidad para definir nuevos hallazgos.

## Limitaciones y advertencias

- Riesgo de alucinación y falsos positivos/negativos: al ser zero-shot, la calibración de las probabilidades depende de la calidad de los pares de prompts y no de un ajuste supervisado sobre CXR.
- Incertidumbre sobre contaminación de datos: no se conoce si imágenes de NIH ChestX-ray14 están incluidas en PMC-15M, lo que puede inflar el rendimiento aparente en evaluaciones sobre ese conjunto.
- Sesgos: el backbone se entrenó con figuras y pies de figura de PubMed Central, con la distribución y sesgos propios de la literatura biomédica; puede degradarse en dominios o equipos de imagen no representados.
- Limitación de idioma: los prompts de referencia están en inglés y no se declaran capacidades multilingües.
- Restricciones de licencia: los pesos son MIT y el código Apache-2.0, pero la licencia de los datos de entrenamiento figura como "unknown", lo que conviene revisar antes de uso comercial.
- Caveat para producción: el modelo no incluye el codificador de texto, por lo que no se pueden añadir nuevos hallazgos sin recalcular embeddings con open_clip 2.23.0; además, no es una herramienta de diagnóstico validada clínicamente.
- Fidelidad numérica: la model card declara tolerancias de fidelidad (`atol` 1e-05 para probabilidades y 1e-04 para logits), lo que indica que las salidas pueden variar ligeramente entre implementaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-ZeroShot-CXR
- Paper de BiomedCLIP: https://arxiv.org/abs/2303.00915
- BiomedCLIP original (Microsoft): https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales de BiomedCLIP: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Dataset PMC-15M: https://huggingface.co/datasets/PMC-15M (referenciado en los tags del modelo)
