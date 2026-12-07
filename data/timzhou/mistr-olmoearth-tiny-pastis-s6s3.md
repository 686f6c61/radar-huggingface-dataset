# TimZhou/mistr-olmoearth-tiny-pastis-s6s3

## Resumen

MiSTR OlmoEarth-Tiny S6+S3 es un modelo de segmentación semántica de imágenes satelitales desarrollado por Tim Zhou (con coautores del paper MiSTR) y construido mediante fine-tuning del backbone OlmoEarth-v1-Tiny de Ai2. Resuelve el problema de la segmentación de series temporales de imágenes satelitales (SITS) para la clasificación de tipos de cultivo, combinando resoluciones espaciotemporales de forma adaptativa: primero codifica un año completo de Sentinel-2 y Sentinel-1 a resolución gruesa y después re-codifica únicamente las zonas inciertas a resolución fina.

El modelo se ha entrenado sobre PASTIS-R (parcelas agrícolas de Francia, octubre de 2018 a septiembre de 2019, 19 clases) y alcanza 61,21 mIoU en el conjunto de test (fold 5) con la configuración de 2 estaciones y presupuesto 0,5. Con 6.335.351 parámetros totales, es un modelo muy compacto pensado para experimentación e investigación en observación de la Tierra, no para uso generalista.

Su relevancia radica en la eficiencia: consigue superar al mejor modelo de resolución fija de OlmoEarth-Tiny (59,0 mIoU a 182 GMACs) con un coste computacional comparable (60,87 mIoU a 193 GMACs con 1,5 estaciones), demostrando que el muestreo adaptativo de resolución espaciotemporal reduce el cómputo sin sacrificar precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone OlmoEarth-v1-Tiny, fine-tuning end-to-end; esquema MiSTR de resolución espaciotemporal adaptativa |
| Parametros totales | 6.335.351 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en sentido textual; entrada de 64 x 64 px por tesela, 12 meses de series temporales agrupadas en 4 estaciones |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades linguisticas) |
| Licencia | OlmoEarth Artifact License (uso restringido, ver limitaciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MiSTR (Mixed Spatiotemporal Resolution) opera en dos fases sobre un backbone OlmoEarth-v1-Tiny. En la fase gruesa, codifica cuatro compuestos estacionales de tres meses a parches de 6 px (una tesela de 64 px se rellena a 66 px, generando 11 x 11 parches y 1.936 tokens gruesos por tesela). En la fase fina, selecciona las ventanas cuya entropía de predicción gruesa supera el cuantil (1 - budget) de la distribución de validación y las re-codifica como parches de 3 px de compuestos mensuales, cuatro por ventana seleccionada. La selección temporal usa la estación con mayor puntuación de atención del decodificador y, opcionalmente, una segunda estación elegida por máxima divergencia Jensen-Shannon respecto a la primera.

El entrenamiento se realizó sobre PASTIS-R con folds 1-3 para entrenamiento, fold 4 para validación y fold 5 para test, con un presupuesto de 0,5 y la posibilidad de usar 1, 1,5 o 2 estaciones por ventana seleccionada (la elección se hace en inferencia). Usa FlashAttention 2 cuando está disponible (GPU Ampere o superior, resultados idénticos al paper) y atención de PyTorch en caso contrario (misma mIoU con tolerancia de 0,01). No se especifica en la información disponible el número de tokens de entrenamiento ni si hubo RLHF/DPO (no aplicable a un modelo de segmentación).

## Capacidades

- Segmentación semántica de imágenes satelitales multiespectrales (Sentinel-2 L2A con 10 bandas y Sentinel-1 ascendente VV/VH en dB).
- Clasificación de tipos de cultivo en 19 clases (clase 0 = fondo) sobre parcelas agrícolas.
- Procesamiento de series temporales de un año agrupadas en cuatro compuestos estacionales.
- Muestreo adaptativo de resolución espaciotemporal controlable en inferencia mediante el parámetro `budget` y `seasons` (1, 1,5 o 2).
- Inferencia en CPU o GPU (FlashAttention 2 opcional en Ampere o superior).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión por satélite.

## Casos de uso

- Mapeo de tipos de cultivo a escala regional: el modelo clasifica parcelas agrícolas a partir de series temporales de un año, adecuado para inventarios agrícolas en Francia con la taxonomía de 19 clases de PASTIS-R.
- Monitorización de campañas agrícolas estacionales: al agrupar los 12 meses en cuatro compuestos estacionales, permite analizar la evolución del cultivo a lo largo del ciclo y detectar cambios entre estaciones.
- Investigación en eficiencia computacional: el esquema MiSTR con presupuesto ajustable (`budget=0.1` reduce los tokens finos a 1.239 por tesela con 57,27 mIoU) sirve como banco de pruebas para estudiar el compromiso precisión-cómputo en SITS.
- Prototipado rápido en Colab: el notebook de inicio rápido permite ejecutar el modelo en CPU o cualquier GPU, útil para validar pipelines de segmentación antes de escalar.
- Fusión de datos ópticos y radar: la combinación de Sentinel-2 y Sentinel-1 en la entrada permite trabajar en condiciones de nubosidad donde solo datos ópticos serían insuficientes.
- Evaluación comparativa de backbones: al ser un fine-tuning de OlmoEarth-v1-Tiny, sirve para comparar variantes de resolución fija frente a adaptativa en tareas de segmentación de la Tierra.

## Benchmarks y rendimiento

Resultados en PASTIS fold 5 (test). Cada tesela cuesta siempre 1.936 tokens gruesos.

| Estaciones | Presupuesto | mIoU test | Tokens finos / tesela |
|---|---|---|---|
| 2 | 0,5 | 61,21 | 5.666 |
| 2 | 0,4 | 60,76 | 4.555 |
| 2 | 0,3 | 60,09 | 3.437 |
| 1,5 | 0,5 | 60,87 | 4.279 |
| 1,5 | 0,4 | 60,55 | 3.721 |
| 2 o 1,5 | 0,25 | 59,61 | 2.881 |
| 2 o 1,5 | 0,1 | 57,27 | 1.239 |
| 1 | 0,5 | 58,96 | 2.843 |
| 1 | 0,25 | 57,99 | 1.445 |
| 1 | 0,1 | 56,26 | 622 |
| cualquiera | 0 | 52,96 | 0 |

Media sobre tres semillas según el paper: 60,9 ± 0,2 (2 estaciones) y 60,6 ± 0,1 (1,5 estaciones). El mejor modelo de resolución fija de OlmoEarth-Tiny en el paper (S6 mensual) alcanza 59,0 mIoU a 182 GMACs; este modelo logra 60,87 a 193 GMACs (1,5 estaciones) y 61,21 a 282 GMACs (2 estaciones).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 6,3 M de parámetros y pesos en safetensors en un repo de 0,1 GB, la huella es mínima (por debajo de 1 GB en fp32).
- GPU recomendadas: cualquier GPU moderna; FlashAttention 2 requiere Ampere o superior (A100, H100, RTX 30/40). En GPUs anteriores o CPU se usa atención de PyTorch con la misma mIoU (tolerancia 0,01).
- Cabe en cualquier GPU de consumo e incluso en CPU, según el notebook de inicio rápido.
- Opciones de despliegue: paquete Python `mistr` (from mistr import MiSTR, prepare); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; el paper reporta coste en GMACs (193 GMACs con 1,5 estaciones, 282 GMACs con 2 estaciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | mIoU PASTIS fold 5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiSTR OlmoEarth-Tiny S6+S3 (este) | 6,3 M | 64x64 px, 12 meses, 4 estaciones | 61,21 (2 est., budget 0,5) | OlmoEarth Artifact License | Hugging Face |
| MiSTR OlmoEarth-Tiny S8+S4 | No disponible | 64x64 px, series temporales | 57,3 | OlmoEarth Artifact License | Hugging Face |
| OlmoEarth-Tiny S6 mensual (resolución fija) | No disponible | 64x64 px, mensual | 59,0 (media 3 semillas) | OlmoEarth Artifact License | Referencia en paper |

No se dispone en la información proporcionada de comparativas con otros modelos de segmentación de SITS (por ejemplo, basados en U-TAE o TSViT) más allá de las variantes del propio paper.

## Limitaciones y advertencias

- Entrenado en una sola región (Francia), un solo año (octubre 2018 a septiembre 2019) y un único calendario de cultivos; otras regiones, años o conjuntos de etiquetas requieren fine-tuning.
- La licencia OlmoEarth Artifact License impone restricciones de uso (sección 2): prohibido uso militar o de defensa (incluida vigilancia humana y policial) y uso extractivo (perforación, minería, deforestación). Debe citarse a Ai2 como fuente de los artefactos OlmoEarth.
- Riesgo de alucinación no aplicable en el sentido textual, pero sí de clasificaciones erróneas en parcelas fuera de la distribución de entrenamiento o con coberturas no representadas en PASTIS-R.
- Solo 19 clases (incluida la clase 0 de fondo); no cubre taxonomías más amplias ni etiquetas personalizadas sin reentrenamiento.
- No soporta texto ni instrucciones en lenguaje natural: es exclusivamente un modelo de segmentación de imágenes.
- El presupuesto y el número de estaciones deben ajustarse en inferencia; presupuestos muy bajos (0,1) degradan la mIoU hasta 57,27.
- Los pesos derivan de OlmoEarth v1 de Ai2 y las restricciones de la licencia deben propagarse a trabajos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TimZhou/mistr-olmoearth-tiny-pastis-s6s3
- Modelo base: https://huggingface.co/allenai/OlmoEarth-v1-Tiny
- Paper MiSTR (arXiv): https://arxiv.org/abs/2611.36536
- Paper en Hugging Face: https://huggingface.co/papers/2611.36536
- Código y uso: https://github.com/timgzhou/MiSTR
- Notebook de inicio rápido (Colab): https://colab.research.google.com/github/timgzhou/MiSTR/blob/main/notebooks/mistr_quickstart.ipynb
- Variante más económica (S8+S4): https://huggingface.co/TimZhou/mistr-olmoearth-tiny-pastis
- Licencia OlmoEarth Artifact License: https://huggingface.co/allenai/OlmoEarth-v1-Tiny/blob/main/LICENSE.txt
