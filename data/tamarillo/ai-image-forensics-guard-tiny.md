# Tamarillo/ai-image-forensics-guard-tiny

## Resumen

Tamarillo/ai-image-forensics-guard-tiny es un clasificador de imágenes ViT (Vision Transformer) de 21,8 millones de parámetros desarrollado por Tamarillo para detectar imágenes generadas por IA y deepfakes. Se presenta como un modelo "clean-room" con licencia Apache-2.0, pensado para ejecutarse en CPU o directamente en el navegador mediante ONNX y Transformers.js, sin subir imágenes a ningún servidor y sin requerir `trust_remote_code`.

El modelo parte de WinKawaks/vit-small-patch16-224 y se ha destilado y entrenado sobre una mezcla de datasets que combina imágenes reales (finedet/openimages) con imágenes sintéticas de distintos generadores (Flux-1-Schnell, DiffusionDB, e-commerce generado por IA y un dataset propio de forense de imágenes). Su propuesta diferencial es el despliegue ligero: 43,9 MB en FP16 y 24,0 MB en INT8 ONNX, con una latencia declarada de 93,0 ms en CPU a 384 px.

Es relevante ahora porque la detección de contenido sintético se ha convertido en un requisito de moderación y seguridad en plataformas, y este modelo ofrece una alternativa de código abierto y comercialmente segura que puede integrarse en pipelines cliente o servidores sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Small, patch 16, 224 px base) |
| Parametros totales | 21.812.354 (21,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificación de imagen, entrada 224x224 px; el autor menciona inferencia a 384 px) |
| Tipos de cuantizacion | FP16 (43,9 MB ONNX) e INT8 (24,0 MB ONNX); pesos PyTorch en safetensors |
| Idiomas soportados | No disponible (modelo de visión, sin componente textual) |
| Licencia | Apache-2.0 (el autor indica "clean-room commercial Apache-2.0") |
| Formato de pesos | safetensors, ONNX (FP16 e INT8) |
| Modelo base | WinKawaks/vit-small-patch16-224 |
| Pipeline | image-classification |
| Etiquetas de salida | artificial / human |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer pequeño (ViT-Small con parches de 16x16 sobre imágenes de 224x224) afinado y destilado a partir de WinKawaks/vit-small-patch16-224. La model card menciona explícitamente "distillation" entre sus etiquetas, aunque no detalla el profesor utilizado ni el procedimiento de destilación. La salida es una clasificación binaria entre imagen artificial y humana.

El entrenamiento combina imágenes reales de finedet/openimages con imágenes sintéticas de LukasT9/Flux-1-Schnell-Images-1k, poloclub/diffusiondb, JoyCN/ai-generated-ecommerce-images y un dataset propio, Tamarillo/ai-image-forensics-bfree-2026. No se especifican en la información disponible el número total de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF/DPO (no aplicables a un clasificador de visión). El autor incluye un fichero `calibration.json` con un factor de temperatura de validación T=1,1197 para escalar los logits.

## Capacidades

- Clasificación binaria de imágenes: distingue entre imagen generada por IA ("artificial") e imagen real ("human").
- Detección de deepfakes y contenido sintético en escenarios de forense de imagen.
- Inferencia en CPU y en navegador (WASM) mediante ONNX y Transformers.js, sin envío de datos a servidor.
- Ejecución sin `trust_remote_code`, con integración directa en el pipeline `image-classification` de Transformers.
- Soporte de cuantización FP16 e INT8 para reducir huella de memoria.
- No dispone de capacidades de generación de texto, tool calling, agentes, visión generativa, audio ni multilingüismo textual.

## Casos de uso

- Moderación de contenido en plataformas sociales: clasificar imágenes subidas por usuarios para marcar posibles contenidos sintéticos antes de su publicación, con inferencia en cliente mediante WASM y sin coste de servidor.
- Verificación en navegador de imágenes recibidas por mensajería: el modelo cabe en 24-44 MB y puede ejecutarse localmente en el dispositivo del usuario, preservando la privacidad de la imagen.
- Filtrado previo en pipelines de curación de datasets: descartar automáticamente imágenes generadas por IA antes de entrenar otros modelos, usando la salida `synthetic_prob` como criterio de umbral.
- Detección de imágenes de producto falsas en comercio electrónico: el entrenamiento incluye JoyCN/ai-generated-ecommerce-images, lo que lo hace adecuado para revisar catálogos y detectar fotos de producto generadas sintéticamente.
- Forense de imagen en investigación periodística: como primera señal de alerta sobre imágenes sospechosas, combinada con revisión humana dado el EER de aproximadamente 25 % en OOD.
- Integración en SDK de seguridad (tamarillo-guardrails): el paquete Python permite invocar `detect()` sobre ficheros con umbral configurable, útil en servicios de verificación de contenido.
- Análisis de imágenes recompresionadas para redes sociales: el modelo se ha evaluado en el conjunto Social-Recompressed, por lo que está pensado para imágenes que han pasado por recompresión JPEG.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| 4-Suite External OOD [4Z] (OpenFake Core + OpenFake Reddit + Synthbuster + Social-Recompressed) | Mean EER (menor es mejor) | 0,25223 |
| 4-Suite External OOD [4Z] | Mean ROC-AUC | 0,82386 |
| OOD OpenFake Core | EER | 0,23800 |
| OOD OpenFake Reddit | EER | 0,31063 |
| OOD Synthbuster | EER | 0,19050 |
| OOD Social-Recompressed | EER | 0,26979 |
| CommFor-Eval (14+ generadores, zero-shot) | EER | 0,27900 |
| CommFor-Eval (14+ generadores, zero-shot) | ROC-AUC | 0,80734 |

No se han publicado en la información disponible resultados comparativos con otros modelos de detección de imágenes IA.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (43,9 MB de pesos ONNX) y aproximadamente 24 MB en INT8; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU con 93,0 ms por imagen a 384 px según el autor. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) acelera la inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), Transformers.js en navegador (WASM), pipeline `image-classification` de Transformers con PyTorch, y el SDK tamarillo-guardrails.
- Latencia y throughput estimados: 93,0 ms por imagen en CPU a 384 px con `onnx/model.onnx` (dato del autor). No se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

No se han proporcionado en la información disponible datos de modelos comparables de detección de imágenes generadas por IA (parámetros, contexto, rendimiento o licencia). Por tanto, la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- EER en OOD de aproximadamente 25 % (0,25223 en la suite 4Z y 0,279 en CommFor-Eval): el modelo comete errores en uno de cada cuatro casos aproximadamente, por lo que no debe usarse como única fuente de decisión en producción.
- Rendimiento desigual según la fuente: el EER sube a 0,31063 en OpenFake Reddit frente a 0,19050 en Synthbuster, lo que indica sensibilidad al dominio y al tipo de generador.
- Riesgo de falsos positivos y falsos negativos en imágenes recompresionadas o de baja calidad, aunque el autor incluye Social-Recompressed en la evaluación.
- No se documentan sesgos conocidos ni análisis por subgrupos demográficos o de contenido.
- La licencia Apache-2.0 permite uso comercial, pero el autor la califica de "clean-room"; conviene verificar la procedencia de los datasets de entrenamiento si el uso comercial es crítico.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- No hay soporte de texto ni de otros idiomas; es exclusivamente un clasificador de imagen.
- No se especifica el número de imágenes de entrenamiento ni la composición exacta, lo que dificulta evaluar la cobertura de generadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-tiny
- Demo en navegador (Space): https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/WinKawaks/vit-small-patch16-224
- Dataset propio: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Dataset Flux-1-Schnell: https://huggingface.co/datasets/LukasT9/Flux-1-Schnell-Images-1k
- Dataset DiffusionDB: https://huggingface.co/datasets/poloclub/diffusiondb
- Dataset e-commerce IA: https://huggingface.co/datasets/JoyCN/ai-generated-ecommerce-images
- Dataset OpenImages (finedet): https://huggingface.co/datasets/finedet/openimages
