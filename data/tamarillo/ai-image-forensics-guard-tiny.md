# Tamarillo/ai-image-forensics-guard-tiny

## Resumen

Tamarillo/ai-image-forensics-guard-tiny (v3) es un clasificador de imágenes ViT de 21,8 millones de parámetros entrenado para detectar imágenes generadas por IA y deepfakes. Lo desarrolla Tamarillo y se distribuye bajo licencia Apache-2.0. Deriva del backbone WinKawaks/vit-small-patch16-224, con embeddings posicionales interpolados bicúbicamente a 384×384, y se ha destilado mediante knowledge distillation (1.024 dimensiones en la penúltima capa más logit-KD) desde un profesor SigLIP2-Large-384 de 316,3 millones de parámetros.

El modelo resuelve un problema concreto de seguridad: la verificación forense de autenticidad de imágenes en entornos donde el cómputo es limitado, como el navegador o dispositivos edge. Su principal atractivo es el tamaño: el ONNX FP16 ocupa 43,9 MB y el ONNX estándar 87,5 MB, con una latencia declarada de 88,4 ms en CPU de 4 hilos, lo que permite ejecutarlo con Transformers.js sin `trust_remote_code`.

La versión v3 mantiene la huella de 21,8 M de parámetros pero mejora la generalización fuera de dominio (OOD): obtiene un EER medio del 24,53 % en cuatro suites externas OOD y un ROC-AUC de 0,811, superando a detectores de mayor tamaño como Organika/sdxl-detector (87 M) o umm-maybe/AI-image-detector (86 M) según los datos declarados por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViTForImageClassification (Vision Transformer, patch 16, 384×384) |
| Parámetros totales | 21.812.354 (21,8 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen 384×384 RGB) |
| Tipos de cuantización | FP16 (ONNX 43,9 MB) y ONNX estándar (87,5 MB); safetensors en el repo |
| Idiomas soportados | no disponible (modelo de clasificación de imagen, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model_fp16.onnx, model.onnx) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de clasificación de imágenes con dos etiquetas de salida: `0: artificial` y `1: human`. Parte del backbone WinKawaks/vit-small-patch16-224, cuyos embeddings posicionales se interpolan bicúbicamente para operar a 384×384 píxeles. No requiere código remoto (`trust_remote_code` desactivado), lo que facilita su integración en entornos de producción y en Transformers.js.

El entrenamiento combina un warm-start con destilación de conocimiento desde un profesor SigLIP2-Large-384 de 316,3 M de parámetros (con técnica *Effort*-SVD), usando 1.024 dimensiones de la penúltima capa (feature-KD) más logit-KD. El corpus de entrenamiento declarado es de 80.000 imágenes procedentes de 86 generadores, y los datasets asociados son Tamarillo/ai-image-forensics-bfree-2026 y Tamarillo/dit-image-forensics-2026. No se especifica en la información disponible el número total de tokens ni si hubo RLHF o DPO (no aplica a un clasificador de imagen).

## Capacidades

- Clasificación binaria de imágenes: artificial (generada por IA) frente a humana.
- Detección de deepfakes e imágenes sintéticas, incluida la categoría de detección forense de imágenes.
- Generalización fuera de dominio (OOD) evaluada en suites externas con generadores no vistos en entrenamiento.
- Robustez frente a recompresión social (redimensionado a 512 px, JPEG Q45 y WebP Q55).
- Ejecución en navegador vía ONNX y Transformers.js (`@huggingface/transformers`) con paridad verificada al 100 % en 64 muestras.
- Ejecución en CPU de 4 hilos con latencia declarada de 88,4 ms (ONNX estándar).
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Moderación de contenido en plataformas: clasificar imágenes subidas por usuarios para marcar contenido sintético antes de la publicación, usando el ONNX FP16 de 43,9 MB en el servidor o en el edge.
- Verificación en el navegador: integrar el modelo con Transformers.js para comprobar la autenticidad de una imagen en el propio cliente, sin enviar datos a un servidor, gracias a su tamaño reducido y a la ausencia de `trust_remote_code`.
- Detección de deepfakes en redes sociales: aplicar el modelo a imágenes recompresas (JPEG/WebP) con el umbral ajustado para reducir falsos positivos, dado que el modelo se ha entrenado para resistir recompresión social.
- Forense digital y periodismo: asistir en la verificación de imágenes de fuentes abiertas antes de su publicación, usando el modelo como primera pasada y el hermano `guard-small` (92,9 M) o `guard-base` (316,3 M) para precisión en servidor.
- Automatización de pipelines de seguridad: clasificar lotes de imágenes en un flujo de ingesta, con la opción de ejecutar el ONNX en CPU de 4 hilos a ~88 ms por imagen.
- Filtrado de datasets de entrenamiento: detectar imágenes generadas por IA dentro de corpus propios para evitar contaminación de datos antes de entrenar otros modelos.
- Aplicaciones de borde (edge) y móviles: desplegar el detector en dispositivos con recursos limitados donde no es viable un modelo de 300 M de parámetros.

## Benchmarks y rendimiento

Los datos siguientes son resultados declarados por el autor en el model-index (no verificados).

| Tarea / Suite | Métrica | Valor |
|---|---|---|
| 4-Suite External OOD [4Z] | Mean EER (menor es mejor) | 0,2453 (24,53 %) |
| 4-Suite External OOD [4Z] | Mean ROC-AUC | 0,81124 |
| OOD OpenFake Core | EER | 0,331 (33,10 %) |
| OOD OpenFake Reddit | EER | 0,29812 (29,81 %) |
| OOD Synthbuster | EER | 0,095 (9,50 %) |
| OOD Social-Recompressed | EER | 0,25707 (25,71 %) |
| Held-Out CommFor-Eval (86+ generadores) | EER | 0,267 (26,70 %) |

Comparaciones declaradas por el autor en la model card:

| Modelo | Parámetros | 4Z EER | Notas |
|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-tiny v3 | 21,8 M | 24,53 % | Este modelo |
| Tamarillo/ai-image-forensics-guard-tiny v2.1 | 21,8 M | 25,49 % | Versión anterior |
| CommFor/vit-small-patch16-224 | ~21,8 M | 29,78 % | A 224 px |
| Organika/sdxl-detector | 87 M | 36,64 % | 4× mayor |
| umm-maybe/AI-image-detector | 86 M | 37,76 % | 4× mayor |
| Tamarillo/ai-image-forensics-guard-small v3 | 92,9 M | 18,69 % | Hermano, 224 px |
| Tamarillo/ai-image-forensics-guard-base | 316,3 M | 18,19 % | Hermano, profesor |

El autor también declara un EER del 0,38 % (AUC 0,9999) en Shuttle-3 2026 y una tasa de falsos positivos sobre fotos reales con umbral 0,50 de: OpenFake Core 6,6 %, OpenFake Reddit 8,1 %, Synthbuster 0,5 % y Social-Recomp 24,7 %.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (43,9 MB de pesos ONNX más activaciones de una imagen 384×384); el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU de 4 hilos con 88,4 ms por imagen (ONNX estándar). En GPU, cualquier tarjeta con más de 1 GB de VRAM es suficiente (RTX 4090, A100, H100, etc.).
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en dispositivos móviles y navegadores.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), ONNX Runtime (incluido WASM), biblioteca `transformers` de Hugging Face con safetensors, y cualquier runtime compatible con ONNX (por ejemplo, vLLM no aplica a este tipo de modelo de clasificación; llama.cpp tampoco es el formato habitual, aunque podría convertirse).
- Latencia y throughput estimados: 88,4 ms por imagen en CPU de 4 hilos con el ONNX estándar (dato declarado por el autor). No se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | 4Z EER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-tiny v3 | 21,8 M | 384×384 | 24,53 % | Apache-2.0 | HF Hub, ONNX, Transformers.js |
| CommFor/vit-small-patch16-224 | ~21,8 M | 224×224 | 29,78 % | no disponible en la información | HF Hub |
| Organika/sdxl-detector | 87 M | no disponible | 36,64 % | no disponible en la información | HF Hub |
| umm-maybe/AI-image-detector | 86 M | no disponible | 37,76 % | no disponible en la información | HF Hub |
| Tamarillo/ai-image-forensics-guard-small v3 | 92,9 M | 224×224 | 18,69 % | Apache-2.0 | HF Hub |
| Tamarillo/ai-image-forensics-guard-base | 316,3 M | 384×384 | 18,19 % | Apache-2.0 | HF Hub |

## Limitaciones y advertencias

- Tasa de falsos positivos elevada en algunas suites con umbral 0,50: hasta un 24,7 % en Social-Recomp y un 8,1 % en OpenFake Reddit. Para alertas de baja tasa de falsos positivos hay que subir el umbral de decisión o usar `guard-small`/`guard-base` en servidor.
- Regresión frente a v2.1 en OpenFake Core (EER 31,40 % → 33,10 %) y en AUC de CommFor-Eval (0,829 → 0,811), aunque el EER de CommFor-Eval mejoró (26,95 % → 26,70 %).
- Los resultados de benchmarks son declarados por el autor y no están verificados externamente (`verified: false` en el model-index).
- Modelo de clasificación binaria: no explica el motivo de la clasificación ni localiza regiones manipuladas; solo devuelve la etiqueta artificial/humana.
- Sin información sobre sesgos por tipo de imagen, demografía, estilo artístico o generador concreto más allá de las suites evaluadas.
- La detección depende de que el generador de IA no haya sido entrenado para evadir detectores; un atacante con acceso al modelo puede buscar perturbaciones adversarias.
- Licencia Apache-2.0: permite uso comercial con atribución; no se han declarado restricciones adicionales.
- No hay datos sobre rendimiento en idiomas ni sobre entradas distintas de imágenes RGB de 384×384.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-tiny
- Backbone base: https://huggingface.co/WinKawaks/vit-small-patch16-224
- Dataset ai-image-forensics-bfree-2026: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Dataset dit-image-forensics-2026: https://huggingface.co/datasets/Tamarillo/dit-image-forensics-2026
- Demo en Spaces: https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Suite multimodal de forense: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo hermano small: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Modelo hermano base: https://huggingface.co/Tamarillo/ai-image-forensics-guard-base
