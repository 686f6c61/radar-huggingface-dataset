# Tamarillo/ai-image-forensics-guard-tiny

## Resumen

Tamarillo/ai-image-forensics-guard-tiny (v3) es un clasificador de imágenes ViT de 21,8 millones de parámetros desarrollado por Tamarillo para la detección forense de imágenes generadas por IA (deepfakes y contenido sintético). Se construye sobre el backbone WinKawaks/vit-small-patch16-224, con embeddings posicionales interpolados bicúbicamente a 384×384, y se distribuye bajo licencia Apache 2.0 en formato safetensors y ONNX. Su propuesta principal es ofrecer capacidades de detección de imágenes sintéticas en el navegador y en dispositivos edge: el modelo FP16 ONNX ocupa solo 43,9 MB y funciona de forma nativa en Transformers.js, sin necesidad de trust_remote_code.

El modelo se entrena mediante destilación de conocimiento (KD) desde un profesor SigLIP2-Large-384 de 316,3 millones de parámetros (Tamarillo/ai-image-forensics-guard-base), combinando KD de características en la penúltima capa (1.024 dimensiones) y KD de logits sobre un corpus de 80.000 imágenes que cubre más de 86 generadores. En evaluación externa zero-shot sobre cuatro suites OOD alcanza un EER medio del 24,53 % (ROC-AUC 0,811), con un EER del 9,50 % en Synthbuster y del 26,70 % en CommFor-Eval retenido.

Es relevante ahora porque los detectores de imágenes generadas por IA de tamaño comparable suelen superar los 80 millones de parámetros y no están optimizados para inferencia en navegador; este modelo demuestra que con destilación agresiva se puede alcanzar precisión competitiva en un presupuesto de 21,8 M de parámetros y 43,9 MB, habilitando filtros de moderación en cliente y pipelines de verificación de contenido a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) para clasificación de imágenes, `ViTForImageClassification` |
| Parametros totales | 21.812.354 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 384×384 RGB) |
| Tipos de cuantizacion | FP16 (ONNX, 43,9 MB); ONNX FP32 (87,5 MB); safetensors |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP16 y FP32) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo ViT-Small (12 capas, dimensión de embedding 384, 16 cabezas de atención, patch de 16×16) con embeddings posicionales interpolados bicúbicamente de 224×224 a 384×384. La cabeza de clasificación produce dos clases: `0: artificial` y `1: human`. No requiere código personalizado (`trust_remote_code` desactivado), lo que simplifica su despliegue en entornos restringidos.

El entrenamiento se basa en destilación de conocimiento desde el modelo profesor Tamarillo/ai-image-forensics-guard-base (SigLIP2-Large-384, 316,3 M de parámetros, con SVD de bajo rango tipo Effort, presentado en ICML 2025). La destilación combina KD de características en la penúltima capa (1.024 dimensiones) y KD de logits, sobre un corpus de 80.000 imágenes que abarca más de 86 generadores, procedente de los datasets abiertos Tamarillo/ai-image-forensics-bfree-2026 y Tamarillo/dit-image-forensics-2026. El warm-start parte del backbone WinKawaks/vit-small-patch16-224.

## Capacidades

- Clasificación binaria de imágenes: distingue contenido generado por IA (`artificial`) de contenido humano/real (`human`).
- Detección forense de deepfakes y de imágenes sintéticas producidas por más de 86 generadores (modelos de difusión, DiT, etc.).
- Evaluación zero-shot sobre generadores no vistos durante el entrenamiento (las cuatro suites OOD externas no comparten imágenes con el entrenamiento).
- Robustez frente a recompresión social: resize a 512 px, JPEG Q45 y WebP Q55 (suite Social-Recomp).
- Inferencia en navegador vía ONNX FP16 y Transformers.js, con paridad verificada al 100 % en 64 muestras respecto al modelo original.
- Ejecución en CPU edge: 88,4 ms con 4 hilos en el ONNX FP32 de 87,5 MB.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de imágenes puro).

## Casos de uso

- Moderación de contenido en el navegador: el modelo FP16 ONNX de 43,9 MB se ejecuta en el cliente vía Transformers.js, permitiendo marcar imágenes subidas por usuarios como sintéticas antes de enviarlas al servidor, con latencia de decenas de milisegundos y sin coste de GPU.
- Verificación de imágenes en redes sociales y foros: la suite Social-Recomp (resize 512 px, JPEG Q45, WebP Q55) simula el pipeline real de recompresión de plataformas, por lo que el modelo es adecuado para detectar contenido reenviado y recomprimido.
- Filtrado en pipelines de ingesta de datos: antes de entrenar modelos generativos o de visión, se puede pasar cada imagen por el clasificador para separar muestras reales de sintéticas y evitar contaminación del dataset.
- Detección de deepfakes en aplicaciones de mensajería: al ser un modelo de 21,8 M de parámetros que cabe en dispositivos edge, se puede integrar en apps móviles o de escritorio para alertar al usuario sobre imágenes sospechosas sin salir del dispositivo.
- Auditoría de medios periodísticos: como paso previo a la publicación, un pipeline server-side puede usar el modelo tiny como primera criba de bajo coste y escalar al modelo small (92,9 M) o base (316,3 M) solo en los casos dudosos.
- Sistemas de alerta con umbral ajustable: la model card documenta las tasas de falsos positivos a umbral 0,50 (6,6 % en OpenFake Core, 8,1 % en OpenFake Reddit, 0,5 % en Synthbuster, 24,7 % en Social-Recomp), lo que permite subir el umbral para escenarios de baja tolerancia a falsos positivos.
- Investigación en forense de imágenes: los datasets abiertos asociados (bfree-2026 y dit-image-forensics-2026) y el SDK tamarillo-guardrails permiten reproducir evaluaciones y comparar contra otros detectores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Suite | Metrica | Valor |
|---|---|---|
| 4-Suite External OOD [4Z] | Mean EER (menor es mejor) | 0,2453 (24,53 %) |
| 4-Suite External OOD [4Z] | Mean ROC-AUC | 0,81124 |
| OOD OpenFake Core | EER | 0,331 (33,10 %) |
| OOD OpenFake Reddit | EER | 0,29812 (29,81 %) |
| OOD Synthbuster | EER | 0,095 (9,50 %) |
| OOD Social-Recompressed | EER | 0,25707 (25,71 %) |
| Held-Out CommFor-Eval (86+ generadores) | EER | 0,267 (26,70 %) |

Comparaciones declaradas por el autor en la model card:

| Modelo | Parametros | 4Z EER | Notas |
|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-tiny v3 | 21,8 M | 24,53 % | Este modelo |
| Tamarillo/ai-image-forensics-guard-tiny v2.1 | 21,8 M | 25,49 % | Version anterior |
| CommFor/vit-small-patch16-224 | ~21,8 M | 29,78 % | Evaluado a 224 px |
| Organika/sdxl-detector | 87 M | 36,64 % | 4× mas grande |
| umm-maybe/AI-image-detector | 86 M | 37,76 % | 4× mas grande |
| Tamarillo/ai-image-forensics-guard-small v3 | 92,9 M | 18,69 % | Hermano, 224 px |
| Tamarillo/ai-image-forensics-guard-base v3 | 316,3 M | 18,19 % | Profesor, mejor 4Z EER |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP16 (43,9 MB de pesos ONNX + activaciones de una imagen 384×384); en FP32, menos de 1,5 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta con más de 1 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en iGPU y dispositivos móviles.
- Opciones de despliegue: Transformers.js (navegador, ONNX FP16), ONNX Runtime (CPU/GPU), transformers (Python, safetensors), vLLM/TGI no aplican al ser un clasificador de visión; llama.cpp/Ollama no son el formato natural (no hay GGUF publicado).
- Latencia y throughput estimados: 88,4 ms por imagen con 4 hilos de CPU en ONNX FP32; el FP16 ONNX en navegador es más rápido pero la model card no publica el número exacto. El throughput en GPU no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | 4Z EER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-tiny v3 | 21,8 M | 384×384 | 24,53 % | Apache-2.0 | HF + ONNX + Transformers.js |
| Tamarillo/ai-image-forensics-guard-small v3 | 92,9 M | 224 px | 18,69 % | no disponible en la informacion | HF |
| Tamarillo/ai-image-forensics-guard-base v3 | 316,3 M | 384 px | 18,19 % | no disponible en la informacion | HF |
| CommFor/vit-small-patch16-224 | ~21,8 M | 224 px | 29,78 % | no disponible | HF |
| Organika/sdxl-detector | 87 M | no disponible | 36,64 % | no disponible | HF |
| umm-maybe/AI-image-detector | 86 M | no disponible | 37,76 % | no disponible | HF |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- Tasa de falsos positivos a umbral 0,50 en imágenes reales: 6,6 % en OpenFake Core, 8,1 % en OpenFake Reddit, 0,5 % en Synthbuster y 24,7 % en Social-Recomp. Para alertas de baja tolerancia a falsos positivos hay que subir el umbral o usar el modelo small/base.
- Regresión respecto a v2.1 en OpenFake Core (31,40 % → 33,10 % de EER) y en AUC de CommFor-Eval (0,829 → 0,811), aunque el EER de CommFor-Eval mejora (26,95 % → 26,70 %).
- El modelo es un clasificador binario de imágenes; no explica ni localiza las regiones manipuladas, ni genera texto justificativo.
- No se documentan sesgos demográficos ni de dominio; el rendimiento puede degradarse en generadores no representados en el corpus de entrenamiento (más allá de los 86 cubiertos).
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar las condiciones de los datasets de entrenamiento enlazados.
- La model card no publica datos de idiomas ni de robustez frente a ataques adversariales (perturbaciones, parches, etc.).
- El modelo base (vit-small-patch16-224) tiene embeddings posicionales interpolados a 384×384; el rendimiento en resoluciones distintas a 384×384 no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-tiny
- Modelo base: https://huggingface.co/WinKawaks/vit-small-patch16-224
- Dataset ai-image-forensics-bfree-2026: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Dataset dit-image-forensics-2026: https://huggingface.co/datasets/Tamarillo/dit-image-forensics-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Suite multimodal de forense: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo hermano small (92,9 M): https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Modelo hermano base (316,3 M): https://huggingface.co/Tamarillo/ai-image-forensics-guard-base

Nota: los resultados de búsqueda web devueltos para "Tamarillo" corresponden a la fruta tamarillo (Solanum betaceum) y no son relevantes para esta ficha.
