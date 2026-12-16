# Tamarillo/ai-image-forensics-guard-small

## Resumen

Tamarillo/ai-image-forensics-guard-small (v3) es un clasificador de imágenes de 92,9 millones de parámetros especializado en la detección forense de imágenes generadas por IA. Lo desarrolla el usuario Tamarillo y se construye sobre el backbone google/siglip2-base-patch16-224, con una cabeza SiglipForImageClassification estándar (etiquetas 0: artificial, 1: human) que no requiere trust_remote_code. El modelo resuelve el problema de distinguir imágenes sintéticas de fotografías reales en condiciones de dominio abierto, incluyendo imágenes recomprimidas por redes sociales.

Su relevancia actual radica en que combina un tamaño reducido (92,9 M de parámetros, 171,8 MB en ONNX FP16) con un rendimiento competitivo en detección zero-shot fuera de dominio: 18,69 % de EER medio en el conjunto 4-Suite External OOD y 0,885 de ROC-AUC, superando a modelos de mayor tamaño como haywoodsloan-195m (20,06 %) y Ateeqq (23,23 %). Se entrenó con la técnica Effort Orthogonal SVD Subspace Decomposition (ICML 2025) y destilación de características de un profesor SigLIP2-Large-384 de 316,3 M de parámetros. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SiglipForImageClassification (transformer de visión, backbone SigLIP2) |
| Parametros totales | 92.885.762 (92,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificación de imágenes; entrada 224×224 RGB) |
| Tipos de cuantizacion | FP16 ONNX (171,8 MB); INT8 dinámico no publicado por deriva de paridad |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | google/siglip2-base-patch16-224 |
| Resolucion de entrada | 224×224 RGB |
| Etiquetas | 0: artificial, 1: human |

## Arquitectura y entrenamiento

El modelo parte del backbone SigLIP2-base-patch16-224 de Google, un transformer de visión con parches de 16×16 y resolución de 224×224, al que se añade una cabeza de clasificación binaria. La innovación principal es el uso de Effort Orthogonal SVD Subspace Decomposition (ICML 2025) con keep_ratio=0,80, fusionada sin coste adicional en la arquitectura estándar SiglipForImageClassification. Además, se aplicó destilación de conocimiento en dos niveles: destilación de características a 1.024 dimensiones en la penúltima capa y destilación de logits, ambas procedentes de un profesor SigLIP2-Large-384 de 316,3 M de parámetros también entrenado con Effort-SVD.

El entrenamiento se realizó sobre los conjuntos Tamarillo/ai-image-forensics-bfree-2026 y Tamarillo/dit-image-forensics-2026, con corpora de pares emparejados real/sintético. La model card indica que la evaluación se hizo sobre conjuntos deduplicados por SHA256 exacto, aunque advierte que no puede descartarse al 100 % la presencia de casi-duplicados perceptivos o recomprimidos procedentes de datasets de fotos reales de la web. No se detalla el número de tokens ni la composición exacta del dataset en la información disponible.

## Capacidades

- Clasificación binaria de imagen: distingue imágenes generadas por IA (etiqueta 0, artificial) de fotografías reales (etiqueta 1, human).
- Detección forense de imágenes en dominio abierto (zero-shot OOD): funciona sobre generadores no vistos durante el entrenamiento.
- Robustez ante recompresión social: evaluado específicamente en imágenes redimensionadas a 512 px con interpolación bilineal y recompresión JPEG Q45 y WebP Q55.
- Inferencia rápida en CPU: 97,3 ms en FP32 con 4 hilos, con ONNX FP16 de 171,8 MB verificado en paridad con 64 muestras.
- Integración directa con transformers sin trust_remote_code (drop-in de una línea con id2label).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo: es un clasificador de imagen puro.

## Casos de uso

- Moderación de contenido en plataformas: filtrar imágenes sintéticas en publicaciones de usuarios antes de su difusión, aprovechando la inferencia de 97,3 ms en CPU para procesar lotes grandes sin GPU.
- Verificación de autenticidad en medios de comunicación: comprobar imágenes recibidas por redacciones antes de publicarlas, con la ventaja de que el modelo está entrenado para detectar generadores 2025-2026 y resiste recompresión de redes sociales.
- Detección de deepfakes en redes sociales: analizar imágenes descargadas de Reddit, WhatsApp, X o Discord, escenario cubierto explícitamente por los conjuntos OpenFake Reddit y Social-Recomp.
- Protección de plataformas de citas o compraventa: validar fotos de perfil o de producto para reducir fraudes con imágenes generadas, con despliegue en contenedor CPU sin necesidad de GPU.
- Análisis forense pericial: triaje inicial de evidencias digitales en investigaciones, usando el modelo como primer filtro antes de análisis más profundos con modelos de mayor tamaño como el guard-base de 316,3 M.
- Detección en el navegador: integración en extensiones o aplicaciones web mediante el hermano tiny (21,8 M, WASM) o mediante el ONNX FP16 de este modelo en entornos con más recursos.
- Auditoría de datasets: etiquetar automáticamente corpus de imágenes para detectar contaminación con contenido sintético antes de entrenar otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Suite | Metrica | Valor |
|---|---|---|
| 4-Suite External OOD [4Z] | Mean EER (menor es mejor) | 0,18691 (18,69 %) |
| 4-Suite External OOD [4Z] | Mean ROC-AUC | 0,88485 |
| OOD OpenFake Core | EER | 0,224 (22,4 %) |
| OOD OpenFake Reddit | EER | 0,23 (23,0 %) |
| OOD Synthbuster | EER | 0,089 (8,9 %) |
| OOD Social-Recompressed | EER | 0,20464 (20,46 %) |
| Held-Out CommFor-Eval (86+ generadores) | EER | 0,165 (16,5 %) |

La model card compara estos resultados con la versión v2 del mismo modelo (22,79 % de EER en 4Z) y con otros modelos: haywoodsloan-195m (20,06 %), Ateeqq (23,23 %) y el guard-base del propio autor (18,19 % en 4Z). También indica que el modelo falla en el generador no visto flux.2-klein-9b (AUC 0,644).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP16 (171,8 MB de pesos ONNX FP16 más activaciones para 224×224); en FP32, aproximadamente 400 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere GPU para funcionar.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (RTX 3060, RTX 4090, incluso integradas) y también en CPU.
- Opciones de despliegue: transformers (safetensors), ONNX Runtime (FP16), y despliegue en navegador mediante el modelo hermano tiny en WASM. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput: 97,3 ms por imagen en CPU FP32 con 4 hilos; el throughput en GPU no está disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | 4Z EER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-small (v3) | 92,9 M | 224×224 | 18,69 % | Apache-2.0 | Hugging Face, ONNX |
| Tamarillo/ai-image-forensics-guard-base | 316,3 M | 384×384 | 18,19 % | No disponible | Hugging Face |
| Tamarillo/ai-image-forensics-guard-tiny | 21,8 M | No disponible | No disponible | No disponible | Hugging Face, WASM |
| haywoodsloan-195m | 195 M | No disponible | 20,06 % | No disponible | Hugging Face |
| Ateeqq | No disponible | No disponible | 23,23 % | No disponible | Hugging Face |

El modelo small ofrece el mejor equilibrio tamaño/rendimiento de la comparativa: supera a modelos de hasta 2,1 veces su tamaño con menos de 100 M de parámetros, aunque queda ligeramente por detrás del guard-base de su propio autor.

## Limitaciones y advertencias

- Rendimiento pobre en generadores no vistos muy recientes: AUC de 0,644 en flux.2-klein-9b.
- En OpenFake Core queda por detrás de haywoodsloan (13,15 %) y Ateeqq (17,05 %), con un EER de 22,4 %.
- El conjunto Held-Out CommFor-Eval es de misma familia (same-family held-out), no estrictamente zero-shot, por lo que su EER de 16,5 % no es directamente comparable con los resultados OOD.
- No se ha publicado ONNX INT8 dinámico por deriva de paridad; solo está verificado el FP16.
- La deduplicación por SHA256 no descarta casi-duplicados perceptivos o recomprimidos entre los corpus de entrenamiento y las fotos reales de la web, lo que puede inflar ligeramente las métricas.
- No hay información sobre sesgos por demografía, tipo de imagen o estilo fotográfico.
- Riesgo de falsos positivos en fotografías reales con procesado intenso o estilos que imiten características sintéticas.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar los términos de los datasets de entrenamiento (bfree-2026 y dit-image-forensics-2026) para producción.
- Es un clasificador binario sin explicabilidad: no indica qué región de la imagen motivó la decisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Backbone base: https://huggingface.co/google/siglip2-base-patch16-224
- Dataset bfree-2026: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Dataset dit-image-forensics-2026: https://huggingface.co/datasets/Tamarillo/dit-image-forensics-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Suite multimodal forense: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
