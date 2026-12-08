# Tamarillo/ai-image-forensics-guard-tiny

## Resumen

Tamarillo/ai-image-forensics-guard-tiny es un clasificador de imágenes ViT-Small de 21,8 millones de parámetros entrenado para detectar imágenes generadas por IA (forense de imágenes y deepfakes). Lo desarrolla Tamarillo y se presenta como sustituto directo de una línea de código para detectores previos como `umm-maybe/AI-image-detector` y `Organika/sdxl-detector`, manteniendo el esquema de etiquetas `id2label = {0: "artificial", 1: "human"}`.

La versión v2.1 se ha destilado a partir de características de 768 dimensiones de SigLIP2-384 y se ha reforzado frente a la recompresión típica de redes sociales (JPEG/WebP de baja calidad). Su propuesta de valor es el rendimiento en el segmento de menos de 30 millones de parámetros y menos de 95 ms de latencia en CPU: alcanza un EER de 24,70 % y AUC de 0,8152 en el agregado de tres corpus, y se distribuye también como ONNX FP16 de 43,9 MB para ejecución en navegador con Transformers.js.

El modelo es relevante ahora porque permite desplegar detección de imágenes sintéticas en el propio dispositivo (sidecar de CPU, extensión de navegador o WASM del lado del cliente) con licencia Apache-2.0 y sin `trust_remote_code`, a un coste de descarga y cómputo muy reducido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Small, patch 16, resolución de entrada 384×384), con destilación de características de SigLIP2-384 |
| Parámetros totales | 21.812.354 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; entrada 384×384 píxeles) |
| Tipos de cuantización | ONNX FP32 (87,5 MB) y ONNX FP16 (43,9 MB); pesos safetensors nativos |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16) |

## Arquitectura y entrenamiento

Se trata de un transformer de visión (ViT-Small con parches de 16×16) inicializado desde `WinKawaks/vit-small-patch16-224` y ajustado a una resolución de entrada de 384×384. La innovación principal es la destilación de características de 768 dimensiones procedentes de SigLIP2-384: el modelo pequeño aprende a reproducir representaciones de un modelo mayor, lo que eleva su capacidad de discriminación sin aumentar el número de parámetros.

El entrenamiento utiliza el corpus abierto `Tamarillo/ai-image-forensics-bfree-2026` (14.800 imágenes de entrenamiento más 800 imágenes de test fuera de distribución generadas con Shuttle-3), complementado con COCO-2017, OpenImages y CommunityForensics. El autor indica que el modelo está endurecido frente a recompresión de redes sociales (JPEG Q45 a 512 px y WebP Q55). Se incluye un fichero `calibration.json` con temperatura opcional T = 1,6642 para calibrar las probabilidades softmax, que por defecto salen sin calibrar.

## Capacidades

- Clasificación binaria de imagen: etiquetas `artificial` (generada por IA) y `human` (fotografía real).
- Detección de imágenes sintéticas y deepfakes en un único paso de inferencia.
- Robustez específica frente a recompresión de redes sociales (JPEG y WebP de baja calidad).
- Integración nativa con `transformers` (`AutoModelForImageClassification`, sin `trust_remote_code`).
- Compatibilidad con `pipeline("image-classification")` y con Transformers.js v3 para ejecución WASM en navegador.
- Exportación ONNX FP16 con paridad de argmax del 100 % respecto a FP32 (diferencia máxima de probabilidad de 0,00306).
- No soporta tool calling, agentes, razonamiento multi-paso ni texto: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Moderación de contenido en plataformas: filtrar imágenes generadas por IA antes de publicarlas, con inferencia en CPU junto al servicio de subida y latencia inferior a 90 ms por imagen.
- Extensión de navegador o verificación del lado del cliente: el ONNX FP16 de 43,9 MB se ejecuta en WASM con Transformers.js, de modo que la imagen no sale del dispositivo del usuario.
- Verificación periodística: señalizar posibles imágenes sintéticas en material recibido de agencias o redes, usando las probabilidades calibradas con la temperatura indicada.
- Detección de deepfakes en flujos de RR. SS.: preprocesar imágenes reenviadas y recompresas por la plataforma, escenario para el que el modelo está entrenado explícitamente.
- Sidecar en pipelines de ingestión de datos: clasificar lotes de imágenes en un servicio de CPU de bajo coste antes de indexarlas o entrenar con ellas.
- Filtrado de datasets: separar imágenes reales de sintéticas en la construcción de corpus de entrenamiento, con el umbral de decisión ajustable según la tolerancia a falsos positivos.
- Aplicaciones móviles o de escritorio: al ser un modelo de 21,8 M de parámetros, cabe en dispositivos sin GPU dedicada.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Métrica | Valor |
|---|---|
| EER / AUC en agregado de 3 corpus [U3] | 24,70 % / 0,8152 |
| EER / AUC en suite de 4 conjuntos zero-touch [Z4] | 25,49 % / 0,8078 |
| EER / AUC en agregado [5S] | 25,78 % / 0,8120 |
| EER en Social-Media Recompressed | 27,83 % |
| EER en Synthbuster | 11,15 % |
| AUC en OpenFake Core (limpio, sin recompresión) | 0,7391 |
| AUC en CommFor-Eval (en distribución del competidor) | 0,8289 |
| Latencia CPU FP32 ONNX (4 hilos x86) | 89,3 ms |
| Recall de falsos / FPR de reales a umbral 0,50 (OpenFake Core limpio) | 38,4 % / 3,8 % |
| Recall de falsos / FPR de reales a umbral 0,50 (Synthbuster) | 54,4 % / 1,0 % |
| Recall de falsos / FPR de reales a umbral 0,50 (Social-Media Recompressed) | 58,3 % / 15,9 % |

Comparación con el modelo del mismo tamaño `buildborderless/CommunityForensics-DeepfakeDet-ViT` (21,8 M, 384 px): [U3] 24,70 % / 0,8152 frente a 26,40 % / 0,8072; [Z4] 25,49 % / 0,8078 frente a 29,78 % / 0,7662 (+4,16 pp de AUC); [5S] AUC 0,8120 frente a 0,8072. El autor reconoce que el competidor sigue siendo mejor en OpenFake Core limpio (0,8766 frente a 0,7391) y en su conjunto en distribución CommFor-Eval (0,9711 frente a 0,8289).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32; el modelo cabe en CPU sin GPU dedicada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria (RTX 3050 en adelante); en A100/H100 la latencia es muy baja pero el modelo está optimizado para CPU.
- Cabe en cualquier GPU de consumo, e incluso en dispositivos sin GPU gracias a su tamaño de 21,8 M de parámetros.
- Despliegue: `transformers` (PyTorch), ONNX Runtime (FP32/FP16), Transformers.js v3 en navegador (WASM), y servidores de inferencia compatibles con `image-classification` en Hugging Face.
- Latencia: 89,3 ms por imagen en CPU x86 de 4 hilos (FP32 ONNX); más rápida que CommunityForensics-ViT (91,7 ms), Tamarillo v2 small (98,3 ms), Ateeqq (99,2 ms), Organika (139,2 ms) y umm-maybe (139,5 ms) en la misma clase de máquina.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | [U3] EER / AUC | [Z4] EER / AUC | ONNX | Licencia |
|---|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-tiny | 21,8 M | 384×384 | 24,70 % / 0,8152 | 25,49 % / 0,8078 | 43,9 MB FP16 | Apache-2.0 |
| buildborderless/CommunityForensics-DeepfakeDet-ViT | 21,8 M | 384×384 | 26,40 % / 0,8072 | 29,78 % / 0,7662 | no disponible | no disponible |
| Tamarillo/ai-image-forensics-guard-small | 92,9 M | 224×224 | 21,66 % / 0,8589 | 22,79 % / 0,8497 | 171,8 MB FP16 | Apache-2.0 |
| Tamarillo/ai-image-forensics-guard-base | 93,2 M | 384×384 | 19,02 % / 0,8761 | 19,34 % / 0,8760 | 172,4 MB FP16 | Apache-2.0 |

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo por demografía, origen o tipo de generador; el rendimiento puede degradarse en generadores no representados en el corpus de entrenamiento.
- Alucinación: al ser un clasificador, el riesgo se traduce en falsos positivos y falsos negativos; a umbral 0,50 el recall de imágenes falsas es del 38,4 % en OpenFake Core limpio, por lo que no debe usarse como única señal en decisiones críticas.
- Calibración: las probabilidades de `pipeline()` no están calibradas; para umbrales distintos de 0,50 debe aplicarse la temperatura T = 1,6642 de `calibration.json`.
- Contexto e idioma: no procesa texto; no aplica soporte multilingüe.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios fuera de distribución.
- En producción conviene combinar el detector con otras señales (metadatos, procedencia C2PA) y revisar periódicamente el umbral según la tasa de falsos positivos aceptable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-tiny
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Dataset complementario: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Modelo base: https://huggingface.co/WinKawaks/vit-small-patch16-224
- Variante small: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Variante base: https://huggingface.co/Tamarillo/ai-image-forensics-guard-base
- Modelo comparable: https://huggingface.co/buildborderless/CommunityForensics-DeepfakeDet-ViT
