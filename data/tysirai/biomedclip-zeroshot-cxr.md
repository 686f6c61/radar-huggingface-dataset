# tysirai/BiomedCLIP-ZeroShot-CXR

## Resumen

BiomedCLIP-ZeroShot-CXR es un modelo de clasificación multietiqueta de imágenes médicas, en concreto radiografías de tórax (CXR), publicado por el usuario tysirai bajo el formato de "rebuild" de su librería tysirai. Se construye a partir del encoder visual de BiomedCLIP (ViT-B/16-PubMedBERT, Zhang et al., arXiv:2303.00915) y de los embeddings de pares de prompts calculados con su encoder de texto, de modo que el modelo original se convierte en un clasificador de patologías en modo zero-shot sobre los hallazgos de NIH ChestX-ray14.

El modelo no se ha reentrenado con las etiquetas de ChestX-ray14: cada hallazgo se puntúa mediante un par de prompts ("this is a photo of <hallazgo>" y "this is a photo of no <hallazgo>") y un softmax sobre el par, siguiendo el esquema de CheXzero (Tiu et al., 2022). La versión v3 elimina la copia local de los pesos originales: la primera carga descarga el fichero open_clip_pytorch_model.bin desde Hugging Face y reconstruye el mismo model.safetensors (mismo SHA-256), guardando solo en head.safetensors los tensores que no están en el fichero original.

Es relevante porque permite obtener un clasificador multietiqueta de radiografía de tórax sin entrenamiento supervisado específico sobre las etiquetas objetivo, con una licencia permisiva (MIT en pesos, Apache-2.0 en código), un repositorio de solo 0,3 GB y una interfaz sencilla de entrada/salida (`images` → `multilabel:probs`, `multilabel:logits`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLIP bimodal: encoder visual ViT-B/16 (BiomedCLIP), con cabecera de clasificación multietiqueta basada en similitud coseno contra embeddings de pares de prompts |
| Parámetros totales | no disponible (el recuento de parámetros figura como no verificado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (prompts en inglés según la model card) |
| Licencia | MIT (pesos); Apache-2.0 (código); datos de entrenamiento: desconocida |
| Formato de pesos | safetensors (model.safetensors reconstruido + head.safetensors); origen: open_clip_pytorch_model.bin |
| Tarea / pipeline | image-classification (medical/classification/multilabel) |
| Entrada | imagen RGB (tensor B×3×H×W) |
| Salidas | `multilabel:probs` (B×K), `multilabel:logits` (B×K) |
| Librería | tysirai (requiere release posterior a v0.1.6 para v3) |
| Tamaño del repositorio | 0,3 GB |
| Dataset de entrenamiento declarado | PMC-15M |
| Versión del modelo | v3 |
| Descargas / likes (en la fecha consultada) | 916 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de BiomedCLIP: un encoder visual Vision Transformer ViT-B/16 emparejado con un encoder de texto PubMedBERT de 256 tokens de contexto, preentrenado de forma contrastiva sobre PMC-15M (15 millones de pares imagen-texto extraídos de artículos de PubMed Central). En esta build, el encoder de texto no forma parte del modelo: solo se conservan los embeddings de los pares de prompts, calculados con open_clip 2.23.0, y el encoder visual. La clasificación se resuelve comparando la representación de la imagen con esos embeddings y aplicando un softmax sobre cada par de prompts (hallazgo presente / ausente), lo que produce K puntuaciones multietiqueta independientes.

No se especifica en la información disponible el número de tokens de entrenamiento efectivo, la composición detallada del dataset ni si hubo ajuste con RLHF o DPO (BiomedCLIP es un modelo contrastivo, no un LLM). Tampoco se indica si las imágenes de NIH ChestX-ray14 aparecen en PMC-15M, un punto que el propio autor señala como desconocido. La build v3 es reproducible: la primera carga reconstruye el model.safetensors con el mismo SHA-256 que la versión original descargada y separa los tensores adicionales (cabecera y embeddings de prompts) en head.safetensors. Se publica un conjunto de fidelidad (`fidelity`) con tolerancias `atol=1e-05` para `multilabel:probs` y `atol=0.0001` para `multilabel:logits`.

## Capacidades

- Clasificación multietiqueta de radiografías de tórax en modo zero-shot sobre los hallazgos de NIH ChestX-ray14.
- Puntuación por hallazgo mediante pares de prompts contrastivos (plantilla del README de BiomedCLIP), con salida de logits y probabilidades.
- No requiere entrenamiento supervisado sobre las etiquetas de ChestX-ray14: los prompts se generan y se codifican con la plantilla original.
- Procesamiento de lotes de imágenes (tensores B×3×H×W) con salida matricial B×K.
- Recuperación del encoder visual de BiomedCLIP sin necesidad de almacenar los pesos originales en el repositorio.
- No dispone de generación de texto, tool calling, capacidades de agente, audio ni visión general fuera del dominio radiológico entrenado.
- No se declara soporte multilingüe: los prompts están en inglés.

## Casos de uso

- Triaje automatizado de radiografías de tórax en un servicio de urgencias: el modelo devuelve una probabilidad por hallazgo (K etiquetas) sobre cada imagen, lo que permite priorizar estudios con alta probabilidad de hallazgos críticos antes de la lectura del radiólogo; la ventana de contexto del encoder visual ViT-B/16 procesa la imagen completa por parche de 16×16.
- Etiquetado asistido para construcción de datasets: como clasificador zero-shot sobre los hallazgos de ChestX-ray14, se puede usar para preanotar grandes volúmenes de radiografías y reducir el coste de anotación humana, dejando la revisión final al personal clínico.
- Investigación en modelos médicos multimodales: sirve como línea base reproducible (con tolerancias de fidelidad documentadas) para comparar estrategias de prompting zero-shot frente a modelos ajustados con supervisión en los mismos conjuntos de ChestX-ray14.
- Control de calidad de pipelines de imagen médica: integrado como paso de inferencia por lotes en un pipeline de ingesta (por ejemplo, con un servidor de inferencia propio), puede detectar desviaciones de distribución o estudios con patrones inhabituales comparando las probabilidades frente a la distribución esperada.
- Filtrado y curaduría de repositorios de radiografías: al ser un clasificador multietiqueta ligero (repo de 0,3 GB), permite descartar o clasificar automáticamente estudios en archivos PACS antes de incorporarlos a un conjunto de entrenamiento o de auditoría.
- Educación y demostración técnica: el ejemplo público con `cxr/chest-pa.jpg` permite mostrar en un cuaderno o taller el flujo completo (carga de imagen, inferencia, salida de logits y probabilidades) sin necesidad de pesos locales en el repositorio.
- Evaluación de robustez de prompts: el hecho de que las parejas de prompts sean propias permite comparar plantillas alternativas y medir su impacto en las probabilidades por hallazgo antes de fijar una configuración en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas (AUC, F1, precisión o sensibilidad) sobre NIH ChestX-ray14 ni sobre otros conjuntos; únicamente documenta tolerancias numéricas de fidelidad entre la reconstrucción y la versión de referencia:

| Salida | atol | rtol |
|---|---|---|
| `multilabel:probs` | 1e-05 | 0 |
| `multilabel:logits` | 0.0001 | 0 |

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/BiomedCLIP-ZeroShot-CXR v3 | no disponible | no disponible | MIT (pesos), Apache-2.0 (código) | Hugging Face (tysirai) |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | no disponible en la información | 256 tokens de texto (PubMedBERT) | no disponible en la información | Hugging Face (microsoft) |
| CheXzero (Tiu et al., 2022) | no disponible en la información | no disponible | no disponible en la información | referenciado como metodología, no como release en la información |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 0,3 GB y la primera carga descarga los pesos originales de BiomedCLIP desde Hugging Face, por lo que el requisito real de memoria depende de ese fichero externo; no debe inferirse del tamaño del repositorio ni del recuento de parámetros (marcado como no verificado).
- GPU recomendadas: no disponibles en la información. Al tratarse de un ViT-B/16, la inferencia por lotes es viable en GPUs con memoria suficiente para el fichero de pesos descargado, pero el autor no publica cifras.
- Cabe en GPU de consumo: no disponible (no se especifica VRAM mínima ni modelo de GPU probado).
- Opciones de despliegue: la vía documentada es la librería tysirai (`tysirai.load("hf://tysirai/BiomedCLIP-ZeroShot-CXR@v3")`), con requisito de una release posterior a v0.1.6 (las anteriores cargan v2). No se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI; el formato safetensors reconstruido y `head.safetensors` son compatibles con cargadores PyTorch.
- Latencia y throughput estimados: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP-ZeroShot-CXR v3 | Clasificador multietiqueta CXR zero-shot (encoder visual BiomedCLIP + embeddings de prompts) | no disponible | no disponible | MIT (pesos) / Apache-2.0 (código) | Hugging Face, 0,3 GB |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | Modelo bimodal contrastivo imagen-texto biomédico | no disponible en la información | 256 tokens de texto | no disponible en la información | Hugging Face (modelo original) |
| CheXzero (Tiu et al., 2022) | Clasificador zero-shot de radiografía de tórax mediante CLIP | no disponible en la información | no disponible | no disponible en la información | Metodología publicada, referenciada en la model card |

Diferencia clave frente al BiomedCLIP original: este repositorio prescinde del encoder de texto en tiempo de inferencia y entrega directamente una clasificación multietiqueta con logits y probabilidades por hallazgo, mientras que el modelo de Microsoft devuelve embeddings imagen-texto que el usuario debe comparar con sus propios prompts. Frente a CheXzero, la build reproduce su esquema de puntuación con pares de prompts propios, no con los del trabajo original.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo por subgrupo (edad, sexo, etnia, tipo de equipo). El preentrenamiento sobre PMC-15M puede arrastrar la distribución de las figuras de artículos científicos, distinta de la de un servicio clínico real.
- Riesgo de alucinación y uso clínico: el propio autor advierte en el ejemplo que "el resultado no es un diagnóstico". Las probabilidades no deben interpretarse como diagnóstico; requieren validación clínica y umbrales calibrados antes de cualquier uso asistencial.
- Zero-shot sin supervisión en las etiquetas: no se entrena sobre los hallazgos de NIH ChestX-ray14, y no se conoce si imágenes de ChestX-ray14 están dentro de PMC-15M, lo que impide descartar contaminación del preentrenamiento.
- Idiomas: no se declara soporte multilingüe; los prompts están en inglés y la plantilla de prompts no se ha validado en otros idiomas.
- Licencias: pesos MIT y código Apache-2.0, pero la licencia de los datos de entrenamiento (PMC-15M) figura como desconocida, lo que conviene revisar antes de usos comerciales. Los pesos originales se descargan de Hugging Face, por lo que su licencia y disponibilidad dependen del repositorio de Microsoft.
- Dependencia de terceros: la carga requiere la librería tysirai en una versión posterior a v0.1.6 y acceso a Hugging Face en la primera carga; si el fichero original desaparece o cambia, la reconstrucción falla.
- Interfaz limitada: solo entrada de imagen y salida de logits/probabilidades; no hay encoder de texto expuesto, por lo que cambiar las etiquetas o las plantillas de prompts exige recalcular los embeddings fuera del modelo.
- Parámetros y contexto no disponibles: el recuento de parámetros está sin verificar y no se documenta la resolución de entrada exigida ni la longitud de contexto, lo que dificulta estimar costes de inferencia a priori.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-ZeroShot-CXR
- Paper de BiomedCLIP (Zhang et al.): https://arxiv.org/abs/2303.00915
- Modelo original de Microsoft: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/cxr/chest-pa.jpg
- README del ejemplo y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
