# TimZhou/mistr-olmoearth-tiny-pastis

## Resumen

MiSTR OlmoEarth-Tiny PASTIS es un modelo de segmentación semántica de imágenes satelitales en series temporales, especializado en el mapeo de tipos de cultivo agrícola. Lo desarrolla Tim G. Zhou (y coautores) y se construye mediante ajuste fino del backbone OlmoEarth-v1-Tiny de Ai2 (Allen Institute for AI). El modelo implementa la técnica MiSTR (Mixed Spatiotemporal Resolution), presentada en el artículo arXiv:2611.36536, que codifica primero un año completo de imágenes Sentinel-2 y Sentinel-1 a resolución gruesa y después re-codifica únicamente las zonas inciertas a resolución fina.

El problema que resuelve es el coste computacional de procesar series temporales satelitales de alta resolución sobre áreas extensas. En lugar de procesar todos los píxeles a máxima resolución, MiSTR asigna el presupuesto de cómputo de forma adaptativa según la incertidumbre de la predicción gruesa. Con un presupuesto del 50 % alcanza un mIoU de 57,29 en el fold 5 de PASTIS, y degrada de forma gradual y controlada hasta 50,60 cuando el presupuesto es cero (solo tokens gruesos).

El modelo es relevante para investigación en teledetección y agricultura de precisión: es pequeño (6,44 millones de parámetros, 0,1 GB de pesos), se ejecuta en CPU o en cualquier GPU consumer y ofrece un control explícito del compromiso entre precisión y coste computacional en tiempo de inferencia. Está entrenado sobre PASTIS-R, un conjunto de parcelas agrícolas francesas de octubre de 2018 a septiembre de 2019 con 19 clases.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con codificación jerárquica de tokens espaciotemporales (MiSTR sobre backbone OlmoEarth-v1-Tiny) |
| Parámetros totales | 6.437.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija de teselas de 64 x 64 px, 12 meses agrupados en 4 estaciones) |
| Tipos de cuantización | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | No disponible (modelo de imagen, no de texto) |
| Licencia | OlmoEarth Artifact License (con restricciones de uso, sección 2) |
| Formato de pesos | safetensors |
| Pipeline | image-segmentation |
| Resolución de entrada | 10 m; tokens gruesos de 8 px (compuestos estacionales), tokens finos de 4 px (compuestos mensuales) |
| Bandas de entrada | Sentinel-2 L2A: B02, B03, B04, B05, B06, B07, B08, B8A, B11, B12 (reflectancia x 10.000); Sentinel-1 ascendente: VV, VH en dB |
| Clases de salida | 19 (clase 0 = fondo) |
| Presupuesto de entrenamiento | 0,5 (budget adaptativo en inferencia) |

## Arquitectura y entrenamiento

La arquitectura parte del backbone OlmoEarth-v1-Tiny de Ai2, ajustado de extremo a extremo. MiSTR opera en dos fases: primero codifica un año de Sentinel-2 y Sentinel-1 a resolución gruesa mediante parches de 8 px de cuatro compuestos estacionales de tres meses (1.024 tokens gruesos por tesela); después selecciona las ventanas cuya entropía de predicción gruesa supera el cuantil (1 - budget) de la distribución de validación y las re-codifica como tokens finos de 4 px de compuestos mensuales individuales, en la estación con mayor puntuación de atención del decodificador. El presupuesto controla cuántos tokens finos se añaden por tesela.

El entrenamiento se realizó sobre PASTIS-R (Garnot et al.), con parcelas agrícolas francesas de octubre de 2018 a septiembre de 2019, a 10 m de resolución y teselas de 64 x 64 px. Se usaron los folds 1-3 para entrenamiento, el fold 4 para validación y el fold 5 para test. Las entradas son medias mensuales de 12 meses agrupadas en cuatro estaciones. La atención usa FlashAttention 2 cuando está instalada (GPU Ampere o posterior, con resultados idénticos a bit respecto a los del artículo) y, en su defecto, la atención nativa de PyTorch en CPU o cualquier GPU. El modelo se entrenó con budget 0,5, aunque en inferencia admite presupuestos menores.

## Capacidades

- Segmentación semántica densa de imágenes satelitales en series temporales: genera un mapa de clases (H, W) con 19 categorías de cultivo y fondo.
- Fusión multimodal de Sentinel-2 (10 bandas ópticas) y Sentinel-1 (VV, VH en banda C radar).
- Codificación espaciotemporal adaptativa: mezcla resolución espacial (8 px vs. 4 px) y temporal (estacional vs. mensual) según la incertidumbre.
- Control explícito del coste computacional en inferencia mediante el parámetro budget (de 0 a 0,5 en los resultados publicados; admite presupuestos menores en test).
- Ejecución en CPU o en cualquier GPU consumer, sin requisitos de VRAM elevados.
- No soporta tool calling, function calling, agentes, generación de texto, razonamiento simbólico ni capacidades multilingües: es un modelo puramente visual de segmentación.

## Casos de uso

- Mapeo de tipos de cultivo a escala regional: el modelo clasifica parcelas agrícolas a partir de un año de imágenes Sentinel-2 y Sentinel-1, con un mIoU de 57,29 al 50 % de presupuesto. Adecuado para inventarios agrícolas anuales en Francia o regiones con calendario similar.
- Monitorización con presupuesto ajustable: en despliegues con cómputo limitado, se puede reducir el budget a 0,1 o 0,05 (mIoU 53,84 y 52,57 respectivamente) manteniendo una precisión razonable sobre los tokens gruesos.
- Detección de cambios en la cobertura agrícola: al procesar series mensuales, permite comparar la evolución estacional de parcelas entre campañas y detectar cambios de cultivo.
- Investigación en teledetección: sirve como referencia reproducible de la técnica MiSTR, con código en GitHub y notebook de inicio rápido en Colab para experimentar en CPU o GPU.
- Prototipado rápido en agricultura de precisión: al pesar 0,1 GB y ejecutarse en CPU, permite validar pipelines de segmentación antes de escalar a modelos mayores (por ejemplo, la variante s6s3 con 61,2 mIoU).
- Análisis de incertidumbre espacial: la selección de ventanas finas según la entropía de la predicción gruesa proporciona de forma implícita un mapa de confianza útil para priorizar la revisión manual de parcelas dudosas.
- Docencia y experimentación con series temporales satelitales: el modelo y su notebook permiten ilustrar la fusión de datos ópticos y radar con presupuestos computacionales controlados.

## Benchmarks y rendimiento

Resultados en PASTIS fold 5 (test), según la model card:

| Budget | mIoU test | Tokens finos / tesela (+ 1.024 gruesos) |
|---|---|---|
| 0,5 | 57,29 | 1.517 |
| 0,4 | 56,93 | 1.219 |
| 0,3 | 56,39 | 919 |
| 0,25 | 56,06 | 770 |
| 0,2 | 55,67 | 620 |
| 0,15 | 54,94 | 469 |
| 0,1 | 53,84 | 318 |
| 0,05 | 52,57 | 164 |
| 0 | 50,60 | 0 |

No se han publicado en la información disponible resultados de benchmarks estándar de visión (MMLU, HumanEval, GSM8K u otros), que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: muy baja; con 6,44 millones de parámetros y 0,1 GB de pesos, la inferencia cabe holgadamente en cualquier GPU consumer (menos de 2 GB en fp32, menos aún en fp16).
- GPU recomendadas: cualquier GPU con soporte PyTorch; FlashAttention 2 requiere GPU Ampere o posterior (A100, H100, RTX 30xx/40xx) para obtener la ruta rápida idéntica a bit a la del artículo. En GPU anteriores o en CPU se usa la atención nativa de PyTorch.
- Cabe en GPU consumer: sí, en todas las RTX y en muchas GPUs integradas; también funciona en CPU.
- Opciones de despliegue: paquete Python `mistr` (`MiSTR.from_pretrained`), con soporte de FlashAttention 2 opcional; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada. El coste computacional escala con el budget (número de tokens finos por tesela), de 0 a 1.517 tokens finos además de los 1.024 gruesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | mIoU test PASTIS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiSTR OlmoEarth-Tiny PASTIS (este) | 6,44 M | Teselas 64x64 px, 12 meses | 57,29 (budget 0,5) | OlmoEarth Artifact License | Hugging Face, código en GitHub |
| MiSTR OlmoEarth-Tiny PASTIS s6s3 | No disponible | Teselas 64x64 px, 12 meses | 61,2 | OlmoEarth Artifact License | Hugging Face |
| OlmoEarth-v1-Tiny (base) | No disponible en la información | No disponible | No disponible | OlmoEarth Artifact License | Hugging Face (Ai2) |

No se dispone en la información proporcionada de datos comparativos con otros modelos de segmentación de series temporales satelitales (por ejemplo, arquitecturas tipo U-TAE o TSViT sobre PASTIS), por lo que la comparativa se limita a las variantes del propio linaje MiSTR/OlmoEarth.

## Limitaciones y advertencias

- Entrenado en una única región (Francia), un único año (octubre 2018 - septiembre 2019) y un único calendario de cultivo; otras regiones, años o conjuntos de etiquetas requieren ajuste fino.
- Riesgo de degradación fuera de la distribución: cambios en las prácticas agrícolas, en la disponibilidad de imágenes o en las bandas de Sentinel-1/2 pueden afectar a la precisión.
- No es un modelo generativo: no produce texto ni razonamiento; cualquier uso conversacional o de agentes queda fuera de su alcance.
- Licencia OlmoEarth Artifact License con restricciones de la sección 2: prohibido el uso militar o de defensa (incluida vigilancia humana y policial) y el uso extractivo (perforación, minería, deforestación). Estas restricciones deben transmitirse a los usuarios derivados, y debe citarse a Ai2 como fuente de los artefactos OlmoEarth.
- El uso comercial está condicionado por dicha licencia; conviene revisar el texto completo antes de integrarlo en productos.
- El rendimiento depende del budget elegido: con presupuestos muy bajos (0,05) el mIoU cae a 52,57, unos 4,7 puntos por debajo del presupuesto de entrenamiento.
- No se documentan sesgos demográficos ni lingüísticos (no aplican), pero sí un posible sesgo geográfico y temporal derivado del conjunto de entrenamiento.
- No se han publicado datos de latencia ni de throughput, lo que dificulta planificar despliegues en producción sin mediciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TimZhou/mistr-olmoearth-tiny-pastis
- Variante de mayor precisión (s6s3): https://huggingface.co/TimZhou/mistr-olmoearth-tiny-pastis-s6s3
- Artículo (arXiv): https://arxiv.org/abs/2611.36536
- Página del artículo en Hugging Face: https://huggingface.co/papers/2611.36536
- Código y uso: https://github.com/timgzhou/MiSTR
- Notebook de inicio rápido (Colab): https://colab.research.google.com/github/timgzhou/MiSTR/blob/main/notebooks/mistr_quickstart.ipynb
- Modelo base OlmoEarth-v1-Tiny: https://huggingface.co/allenai/OlmoEarth-v1-Tiny
- Licencia OlmoEarth Artifact License: https://huggingface.co/allenai/OlmoEarth-v1-Tiny/blob/main/LICENSE.txt
