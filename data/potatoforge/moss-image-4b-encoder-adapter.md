# PotatoForge/moss-image-4b-encoder-adapter

## Resumen

MOSS-Image 4B encoder adapter es un adaptador de proyección de características desarrollado por PotatoForge que permite sustituir el codificador de texto Qwen3.5-9B original del modelo de generación de imágenes MOSS-Image por una variante más pequeña de la misma familia, en concreto Qwen3.5-4B. El adaptador transforma las representaciones ocultas normalizadas del codificador reducido al espacio de condicionamiento del codificador de 9B, de modo que la tubería de difusión de MOSS-Image recibe entradas compatibles sin necesidad de reentrenar ni el codificador ni el modelo de difusión.

El componente se enmarca en una familia de tres adaptadores (4B, 2B y 0.8B) entrenados con regresión ridge ponderada por tokens sobre 1.600 prompts limpios. El de 4B es el recomendado y el único evaluado visualmente; los de 2B y 0.8B se presentan como experimentales. El adaptador ocupa unos 21 MB y se distribuye como fichero safetensors con matrices FP16 e estadísticas de normalización FP32.

Su relevancia práctica reside en que reduce el coste de memoria del codificador de texto de MOSS-Image —el componente que más VRAM consume en la fase de codificación del prompt— manteniendo una similitud coseno de 0,9126 con las características del codificador de 9B. Está etiquetado como experimental y su licencia y lista de idiomas no están disponibles en la información publicada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de proyección afín estandarizada sobre features de texto; no es un modelo generativo standalone |
| Parametros totales | ~10,5 M (variante 4B); ~8,4 M (variante 2B); ~4,2 M (variante 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del codificador Qwen3.5 que se utilice) |
| Tipos de cuantizacion | Tensores de proyección en FP16 y estadísticas de normalización en FP32; en ComfyUI la proyección se calcula en FP32 sobre CPU con redondeo de salida a FP16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (`moss_qwen35_4b_to_9b_1600_train.safetensors`, ~21 MB; `moss_qwen35_2b_to_9b_1600_train.safetensors`, ~17 MB; `moss_qwen35_08b_to_9b_1600_train.safetensors`, ~8 MB) |

Tabla complementaria de dimensiones de proyección:

| Codificador estudiante | Estado | Proyección |
|---|---|---|
| Qwen3.5-4B | Recomendado | 2.560 → 4.096 |
| Qwen3.5-2B | Experimental | 2.048 → 4.096 |
| Qwen3.5-0.8B | Experimental | 1.024 → 4.096 |

## Arquitectura y entrenamiento

El adaptador no es un LoRA ni un modelo de texto a imagen autónomo: es una matriz de proyección afín estandarizada que se ajusta para aproximar las características del codificador Qwen3.5-9B original de MOSS-Image a partir de las de un codificador Qwen3.5 más pequeño. Ambos codificadores, el estudiante y el de referencia, permanecen congelados durante el ajuste; solo se optimiza la proyección. El proceso codifica los mismos prompts con la plantilla de MOSS, recoge los estados ocultos finales normalizados alineados por token de ambos codificadores y ajusta la proyección mediante regresión ridge ponderada por tokens.

El conjunto de datos de ajuste tiene 2.400 prompts divididos en 1.600 de entrenamiento (800 SFW y 800 adultos/NSFW), 400 de validación (200 y 200) y 400 de test retenido (200 y 200). Solo los 1.600 prompts de entrenamiento se emplearon para ajustar cada proyección; la validación seleccionó la fuerza de regularización ridge y el test midió la reconstrucción de características. Antes de recoger características se eliminaron las etiquetas incrustadas de invocación de LoRA y hypernetwork. El corpus mezcla prompts de `jtatman/stable-diffusion-prompts-stats-full-uncensored`, y las categorías SFW/adulto proceden de etiquetas de la fuente y de filtrado textual, sin verificación semántica independiente.

La innovación principal es el enfoque de destilación por proyección de características en lugar de destilación de pesos: no se toca el modelo de difusión ni el codificador de 9B, y el coste de entrenamiento se limita a una regresión cerrada sobre características extraídas. El nodo de ComfyUI verifica que el tamaño del codificador coincide con el del adaptador y rechaza combinaciones incorrectas.

## Capacidades

- Sustitución del codificador de texto Qwen3.5-9B de MOSS-Image por Qwen3.5-4B, 2B u 0.8B en la fase de codificación de prompt.
- Proyección de características de 2.560, 2.048 o 1.024 dimensiones al espacio de condicionamiento de 4.096 dimensiones del codificador de 9B.
- Integración con ComfyUI mediante nodo específico (`bakapotatolord/moss-image-smaller-encoder`).
- Validación automática de emparejamiento entre adaptador y tamaño de codificador.
- No genera imágenes por sí mismo: requiere MOSS-Image junto con el codificador Qwen3.5 del tamaño correspondiente.
- Capacidad multilingüe: no documentada explícitamente; depende del codificador Qwen3.5 empleado.
- No incluye tool calling, agentes, visión ni modo de razonamiento: no aplica a este componente.

## Casos de uso

- Generación de imágenes en ComfyUI con presupuesto ajustado de VRAM: sustituir Qwen3.5-9B por Qwen3.5-4B con este adaptador reduce la memoria dedicada al codificador de texto y permite ejecutar MOSS-Image en GPUs de 24 GB o incluso por debajo, manteniendo una similitud coseno de 0,9126 con las características originales.
- Servicios multiusuario con carga concurrente de codificación de prompt: al reducir el tamaño del codificador, el coste por petición en memoria y el tiempo de carga del pipeline bajan, lo que facilita escalar varias instancias en el mismo nodo.
- Despliegue en entornos con VRAM compartida entre codificador, UNet/DiT y VAE: liberar 5 GB de codificador permite asignar ese margen a resolución superior, batch mayor o modelos auxiliares (adetailer, upscalers, ControlNet).
- Prototipado e iteración de prompts en estaciones de trabajo con una sola RTX 4090 o RTX 3090: el adaptador de 4B es la opción recomendada y la única con comparativas visuales publicadas, adecuada para ciclos rápidos de ajuste de prompt.
- Experimentación de investigación sobre métodos de destilación por proyección: la familia 2B y 0.8B permite comparar el compromiso entre tamaño del estudiante y fidelidad de reconstrucción (error L2 relativo de 0,4590 y 0,5038 frente a 0,4042 en 4B).
- Pipelines de generación masiva por lotes sin supervisión humana del prompt: cuando la calidad visual no requiere la fidelidad máxima del codificador de 9B, la variante 4B ofrece un buen compromiso entre memoria y calidad observada en los pares publicados.
- Investigación sobre alineación de espacios de representación entre codificadores de distinta escala: el adaptador sirve como referencia reproducible de una proyección ridge estandarizada con estadísticas FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, FID, CLIP score) en la información disponible. La model card sí aporta métricas de reconstrucción de características del codificador de 9B, que no son puntuaciones de calidad de imagen:

| Codificador | Prompts de test | Error L2 relativo por token de contenido ↓ | Similitud coseno ↓↑ |
|---|---:|---:|---:|
| Qwen3.5-4B | 400 | 0,4042 | 0,9126 |
| Qwen3.5-2B | 408 | 0,4590 | 0,8855 |
| Qwen3.5-0.8B | 408 | 0,5038 | 0,8611 |

Comparativa interna del adaptador de 4B frente a su versión previa:

| Versión | Prompts de ajuste | Error L2 relativo ↓ | Similitud coseno ↑ |
|---|---:|---:|---:|
| Ridge sobre 800 prompts | 800 | 0,4132 | 0,9086 |
| Ridge sobre 1.600 prompts | 1.600 | 0,4042 | 0,9126 |

La ampliación de 800 a 1.600 prompts redujo el error L2 relativo un 2,17 %, con mejoras en ambos grupos (SFW y adultos). La model card advierte que estas métricas miden fidelidad de reconstrucción de características y no garantizan imágenes visibles mejores o peores en todos los prompts. Las métricas de 2B y 0.8B se midieron sobre un conjunto de 408 prompts de la misma ejecución, por lo que la comparación con 4B es solo aproximada.

## Requisitos de hardware

- VRAM del adaptador: ~21 MB en disco y negligible en memoria activa (tabla 2.560 × 4.096 en FP16 ≈ 10,5 M parámetros); se ejecuta la proyección en CPU en FP32 dentro de ComfyUI con salida redondeada a FP16.
- VRAM total del pipeline (adaptador + codificador + MOSS-Image): no disponible de forma explícita en la model card; depende del codificador elegido. Usar Qwen3.5-4B en lugar de Qwen3.5-9B reduce la huella del codificador en varios gigas, aunque la cifra exacta no se publica.
- GPU recomendadas: no indicadas por el autor. Por tamaño del codificador, la variante 4B es la más plausible para GPUs de 24 GB (RTX 4090, RTX 3090, A5000) y superiores (A100, H100, RTX 6000 Ada), siempre que el resto de MOSS-Image quepa en la misma GPU.
- Cabe en GPU consumer: probablemente sí con la variante 4B en GPUs de 24 GB, pero el autor no publica requisitos de VRAM del pipeline completo. Las variantes 2B y 0.8B están pensadas para reducir aún más la huella, aunque su calidad no ha sido evaluada.
- Opciones de despliegue: ComfyUI mediante el nodo `bakapotatolord/moss-image-smaller-encoder`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / componente | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PotatoForge/moss-image-4b-encoder-adapter | Adaptador de proyección | ~10,5 M | No disponible | No disponible | Hugging Face, ComfyUI |
| PotatoForge/moss-image-2b-encoder-adapter | Adaptador de proyección | ~8,4 M | No disponible | No disponible | Hugging Face, ComfyUI |
| PotatoForge/moss-image-0.8b-encoder-adapter | Adaptador de proyección | ~4,2 M | No disponible | No disponible | Hugging Face, ComfyUI |
| Codificador Qwen3.5-9B original de MOSS-Image | Codificador de texto | ~9.000 M (escala del nombre) | No disponible | No disponible | Integrado en MOSS-Image |

No se han identificado en la información disponible otros adaptadores públicos de sustitución del codificador de texto para MOSS-Image. La comparativa se limita a las variantes del propio autor y al codificador original. Métricas de reconstrucción frente al codificador de 9B: 0,4042 (4B), 0,4590 (2B) y 0,5038 (0.8B) de error L2 relativo.

## Limitaciones y advertencias

- El adaptador es experimental y no garantiza calidad equivalente al codificador Qwen3.5-9B original; la model card lo indica de forma explícita.
- No es un LoRA ni un modelo de texto a imagen: requiere MOSS-Image y el codificador Qwen3.5 emparejado (4B, 2B o 0.8B). Un emparejamiento incorrecto es rechazado por el nodo de ComfyUI.
- Las variantes 2B y 0.8B no tienen comparativas visuales publicadas y su calidad de imagen no ha sido evaluada; solo se recomiendan para experimentación.
- El conjunto de ajuste mezcla 800 prompts SFW y 800 adultos/NSFW procedentes de una fuente sin censura (`stable-diffusion-prompts-stats-full-uncensored`); las etiquetas de categoría son de origen y filtrado textual, no verificación semántica independiente.
- El conjunto de test retenido ya había sido examinado en experimentos anteriores, lo que puede introducir sesgo de selección en las métricas reportadas.
- Los prompts de comparación visual incluyen dos prompts nuevos (artichoke railway y glassblower) sin coincidencia sustancial con el corpus, pero la ausencia de esos términos en el preentrenamiento del codificador no se evaluó.
- La licencia no está disponible: no puede asumirse uso comercial libre sin consultar al autor.
- Los idiomas soportados no están disponibles; están determinados por el codificador Qwen3.5 subyacente.
- Riesgo de alucinación en el sentido de errores de reconstrucción de características: el error L2 relativo de 0,4042 en el mejor caso implica que una fracción significativa de la señal del codificador de 9B no se reconstruye con exactitud, con mayor riesgo de artefactos en prompts poco representados en el conjunto de ajuste.
- Para producción, falta la información sobre requisitos de VRAM del pipeline completo, latencia y throughput; debe validarse en el entorno de destino antes de desplegar.
- Se recomienda fijar las versiones del nodo de ComfyUI y del codificador Qwen3.5, ya que el adaptador depende de la arquitectura exacta de ese codificador.

## Enlaces

- Hugging Face: https://huggingface.co/PotatoForge/moss-image-4b-encoder-adapter
- Repositorio GitHub (nodo ComfyUI y código fuente): https://github.com/bakapotatolord/moss-image-smaller-encoder
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Dataset de prompts utilizado: https://huggingface.co/datasets/jtatman/stable-diffusion-prompts-stats-full-uncensored
