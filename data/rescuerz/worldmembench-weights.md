# rescuerz/WorldMemBench-weights

## Resumen

WorldMemBench-weights no es un modelo generativo único, sino un repositorio de pesos que empaqueta todos los modelos de evaluación necesarios para ejecutar WorldMemBench, un benchmark para medir la memoria de los modelos de mundo de vídeo. Lo desarrolla un equipo conjunto de la Universidad de Zhejiang, la Universidad de Fudan, Ant Group y la Universidad de Nanjing, y resuelve un problema concreto: la falta de una suite estandarizada y reproducible para evaluar si un modelo de mundo de vídeo recuerda identidades, objetos, entornos y dinámicas a lo largo del tiempo.

El repositorio agrupa bajo un mismo snapshot de Hugging Face (72 GB) los modelos auxiliares que puntúan cada dimensión del benchmark: calidad de imagen y estética, memoria de identidad y apariencia humana, memoria de objetos, memoria de entorno, memoria dinámica y seguimiento de cámara. Entre ellos se incluyen MUSIQ-SPAQ, CLIP ViT-L/14, InsightFace buffalo_l, YOLO-World, SAM2, DINOv2-Large, Grounding DINO, DA3NESTED-GIANT-LARGE-1.1, SALAD, SegFormer, UniDepthV2 y un VLM Qwen3.8-27B para la evaluación local de memoria dinámica.

Es relevante ahora porque los modelos de mundo de vídeo (generación de vídeo condicionada por acciones y con consistencia temporal) están proliferando sin una métrica consensuada de memoria a largo plazo. Este repositorio convierte el benchmark en algo ejecutable de forma reproducible, con verificación SHA256 y enlaces simbólicos por métrica, aunque no constituye un modelo entrenado por los autores ni un artefacto para inferencia generativa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea de modelos (ViT, CNN, detectores, segmentadores, SLAM, VLM transformer); no aplica una única arquitectura |
| Parametros totales | No disponible (suma de múltiples modelos; el mayor es Qwen3.8-27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en safetensors y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 solo para documentación y empaquetado; cada peso de terceros conserva su licencia upstream (algunas con restricciones no comerciales) |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio: agrega pesos preentrenados de terceros y los organiza por métrica dentro de `models/`, con enlaces simbólicos generados localmente en `metrics/`. La evaluación se reparte entre componentes especializados: MUSIQ-SPAQ y LAION Aesthetic Predictor para calidad, CLIP ViT-L/14 y ViT-B/32 para alineamiento semántico, InsightFace buffalo_l y YOLO-World para identidad y detección, SAM2 para segmentación, DINOv2-Large para apariencia y memoria visible, Grounding DINO para grounding, DA3NESTED-GIANT-LARGE-1.1 y SALAD para memoria de entorno y seguimiento de cámara, SegFormer para reconstrucción de escena, y el stack de ViPE (SAM, DeAOT, DROID-SLAM, GeoCalib, Grounding DINO, BERT, UniDepthV2) para traslación de cámara.

La memoria dinámica se evalúa con un VLM servido localmente, Qwen3.8-27B, lo que implica requisitos de GPU considerables para esa métrica. No se documentan en la información disponible los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) de los modelos empaquetados, ya que cada uno proviene de su autor original y debe consultarse en su model card upstream. La innovación principal es de ingeniería de evaluación: un snapshot único, verificación de integridad SHA256 y descarga selectiva por métrica.

## Capacidades

- Evaluación de calidad de imagen y estética en vídeos generados (MUSIQ-SPAQ, CLIP, LAION Aesthetic).
- Medición de memoria de identidad y apariencia humana a lo largo de secuencias (InsightFace, YOLO-World, SAM2, DINOv2).
- Evaluación de memoria de objetos: apariencia y geometría (Grounding DINO, CLIP, SAM2, DINOv2).
- Evaluación de memoria de entorno y reconstrucción de escena (DA3, SALAD, SegFormer, DINOv2).
- Evaluación de memoria dinámica mediante VLM local (Qwen3.8-27B).
- Evaluación de seguimiento de cámara y traslación (DA3, SALAD, stack ViPE).
- Descarga selectiva por métrica y verificación de pesos con SHA256.
- No ofrece generación de texto, código ni razonamiento como capacidad de usuario final: es infraestructura de benchmark.

## Casos de uso

- Evaluación de modelos de mundo de vídeo: un equipo que entrena un world model puede ejecutar WorldMemBench para medir si mantiene la identidad de personajes y objetos a lo largo de secuencias largas, usando los pesos empaquetados sin ensamblar manualmente cada evaluador.
- Comparación reproducible entre checkpoints: al fijar versiones y verificar SHA256, se pueden comparar dos versiones del mismo modelo con las mismas métricas y descartar variaciones por diferencias en los evaluadores.
- Investigación académica en consistencia temporal: los autores de papers sobre memoria en vídeo pueden reportar resultados en las seis dimensiones del benchmark (calidad, memoria humana, de objetos, de entorno, dinámica y cámara) con una suite común.
- Auditoría de calidad de generación de vídeo: estudios de imagen y estética con MUSIQ-SPAQ, CLIP y LAION Aesthetic para cuantificar fidelidad perceptual de un pipeline generativo.
- Análisis de seguimiento de cámara y geometría: uso del stack DA3/SALAD/ViPE para medir si la cámara virtual sigue trayectorias coherentes en vídeos sintéticos.
- Reproducción de resultados del leaderboard: un laboratorio que quiera replicar las cifras publicadas en el leaderboard del proyecto puede descargar solo las métricas relevantes con `python scripts/download_weights.py --metrics ...` y ahorrar ancho de banda y disco.
- Integración en pipelines de CI para modelos de vídeo: ejecutar un subconjunto de métricas en cada release de un world model para detectar regresiones de memoria antes de publicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Este repositorio contiene los pesos de evaluación, no resultados del propio repositorio; las cifras del leaderboard deben consultarse en el sitio del proyecto.

## Requisitos de hardware

- Tamaño total del repositorio: 72 GB, por lo que se recomienda al menos 100 GB de disco libre para la descarga completa más los enlaces.
- La métrica de memoria dinámica requiere servir Qwen3.8-27B, lo que exige GPU de gran capacidad de VRAM (estimación orientativa: 60-80 GB en precisión alta, o menos con cuantización, no documentada aquí).
- El resto de métricas (CLIP, DINOv2, SAM2, Grounding DINO, SegFormer, DA3, SALAD) caben en GPUs de consumo tipo RTX 4090 para ejecución por lotes, aunque el throughput depende del tamaño de los vídeos.
- No cabe en CPU para un uso práctico del benchmark completo; el stack ViPE (DROID-SLAM, DeAOT, UniDepthV2) es especialmente intensivo en memoria y requiere entorno propio.
- Opciones de despliegue: descarga vía `hf download`, verificación con `scripts/download_weights.py --verify`, y ejecución desde el repositorio de código de WorldMemBench. No se documentan integraciones con vLLM, llama.cpp ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Benchmark | Enfoque | Modelos incluidos | Licencia | Disponibilidad |
|---|---|---|---|---|
| WorldMemBench | Memoria en world models de vídeo (6 dimensiones) | Suite amplia de evaluadores de terceros | Apache-2.0 en empaquetado; upstream variable | Hugging Face + GitHub + leaderboard |
| VBench | Calidad y alineamiento de vídeo generado | Evaluadores propios y de terceros | No disponible en esta información | No disponible en esta información |
| EvalCrafter | Evaluación multi-dimensional de vídeo | Varios evaluadores | No disponible en esta información | No disponible en esta información |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para inferencia de texto, código o vídeo; es infraestructura de evaluación.
- La licencia Apache-2.0 del repositorio cubre solo documentación y empaquetado; los pesos de terceros conservan sus licencias upstream, algunas con restricciones no comerciales. El uso comercial requiere revisar `LICENSE_NOTICE.md` modelo por modelo.
- El tamaño de 72 GB y la dependencia de Qwen3.8-27B para memoria dinámica elevan el coste de ejecución completa.
- La evaluación depende de la calidad y sesgos de los evaluadores upstream (por ejemplo, predictores estéticos entrenados con preferencias humanas sesgadas).
- Riesgo de deriva si los modelos upstream se actualizan: la reproducibilidad depende de fijar revisiones y verificar SHA256.
- Descargar los pesos no inicia el servidor VLM de memoria dinámica ni instala los entornos DA3/ViPE; se requiere seguir el repositorio de código.
- No se documentan idiomas soportados ni cuantizaciones, lo que limita el despliegue en entornos con restricciones de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/rescuerz/WorldMemBench-weights
- Dataset: https://huggingface.co/datasets/rescuerz/WorldMemBench
- Paper (arXiv): https://arxiv.org/abs/2610.19063
- Hugging Face Papers: https://huggingface.co/papers/2610.19063
- Repositorio de código: https://github.com/ZJU-REAL/WorldMemBench
- Sitio del proyecto: https://zju-real.github.io/WorldMemBench/
- Leaderboard: https://zju-real.github.io/WorldMemBench/#leaderboard
