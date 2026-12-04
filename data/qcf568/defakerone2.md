# qcf568/DefakerOne2

## Resumen

Venus-DefakerOne2 es un modelo fundacional de vision-forense desarrollado por el GuangJian Team de Ant Group, en colaboración con el Comité Técnico de Forense y Seguridad de Medios Digitales de CSIG. Su tarea principal es la clasificación binaria de autenticidad de imágenes y vídeos, es decir, determinar si un contenido visual es real o ha sido generado o manipulado por IA. Se distribuye a través de Hugging Face bajo el identificador qcf568/DefakerOne2 y está etiquetado con el pipeline `image-classification`.

El modelo se construye sobre la arquitectura Qwen3.5 (tag `qwen3_5` en el repositorio) y se publica en formato safetensors con un tamaño de repositorio de 8,9 GB. La model card describe dos checkpoints: `preview/`, que reproduce los resultados del paper, y `release/`, entrenado con más datos y con mejor rendimiento esperado en la mayoría de casos. La licencia es Apache 2.0.

La relevancia actual del modelo radica en la creciente necesidad de detectar contenido sintético (deepfakes, imágenes generadas por difusión) en flujos de moderación y verificación. El modelo está diseñado para dar una respuesta directa en un único token (`Real` o `Fake`) a partir de un prompt fijo, lo que simplifica su integración en pipelines automatizados de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tag `qwen3_5`), vision-forensics foundation model |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se menciona torchao 0.16.0 en dependencias) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | image-classification (clasificación binaria Real/Fake en imagen y vídeo) |
| Tamano del repositorio | 8,9 GB |
| Checkpoints | `preview/` y `release/` |
| Entorno Python | 3.12.3 |
| Dependencias clave | torch 2.9.0, torchvision 0.24.0, ms-swift 4.1.0, numpy 1.26.0, scipy 1.11.3, scikit-learn 1.3.2, torchao 0.16.0 |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, según el tag del repositorio, y se presenta como un modelo fundacional de visión-forense con "cobertura más amplia" (broader coverage). La model card no detalla el número de parámetros, la composición del dataset de entrenamiento ni el número de tokens utilizados. Se ofrecen dos checkpoints: `preview`, que reproduce las puntuaciones del paper, y `release`, entrenado con más datos y con mejor rendimiento esperado en la mayoría de casos.

La innovación técnica destacable es el formato de inferencia: el modelo recibe una imagen o un vídeo junto con un prompt fijo ("Is this image real or fake? Answer only Real or Fake") y compromete su conclusión en un único token de salida (`Real` o `Fake`). La inferencia se ejecuta mediante el framework ms-swift con parámetros como `MIN_PIXELS=262144`, `MAX_PIXELS=2408448`, `max_new_token 16`, `enable_thinking False` y `logprobs True` con `top_logprobs 20`, lo que permite obtener la distribución de probabilidad sobre las etiquetas. No se detalla si hubo RLHF/DPO ni la composición exacta del dataset.

## Capacidades

- Clasificación binaria de autenticidad de imágenes: determina si una imagen es real o generada/manipulada por IA.
- Clasificación binaria de autenticidad de vídeo: acepta rutas a archivos `.mp4` y devuelve `Real` o `Fake`.
- Salida en un único token: el prompt fijo fuerza una respuesta directa y compacta, adecuada para pipelines automatizados.
- Soporte de log-probabilidades: con `logprobs True` y `top_logprobs 20` se puede obtener la distribución sobre las etiquetas para umbralizar o calibrar.
- Procesamiento por lotes: la inferencia admite `batch_size` y `num_workers` configurables.
- Entrada multimodal: acepta marcadores `<image>` y `<video>` en el contenido del mensaje.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, código ni multilingüismo.

## Casos de uso

- Moderación de contenido en plataformas: clasificar automáticamente imágenes y vídeos subidos por usuarios como reales o sintéticos antes de su publicación, usando el formato JSONL y la salida de un token para integrarse en colas de revisión.
- Verificación de noticias y fact-checking: procesar lotes de imágenes y vídeos de fuentes informativas para señalar posibles deepfakes, aprovechando la salida `Real`/`Fake` y las log-probabilidades para priorizar casos dudosos.
- Detección de fraude documental: analizar imágenes de documentos o capturas aportadas en procesos de KYC o reclamaciones para detectar manipulación generativa.
- Auditoría de datasets: filtrar grandes colecciones de imágenes y vídeos para separar contenido real de contenido sintético antes de usarlos en entrenamiento o evaluación.
- Investigación en forense digital: reproducir los resultados del paper con el checkpoint `preview` y comparar con el checkpoint `release` para estudiar la cobertura del modelo en distintos tipos de manipulación.
- Pipelines de confianza y seguridad: integrar el modelo como etapa de clasificación en un servicio de verificación de contenido, ejecutando la inferencia con ms-swift sobre GPU y almacenando predicciones en JSONL para auditoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el checkpoint `preview` permite reproducir las puntuaciones reportadas en el paper (arXiv:2610.37918), pero no incluye las cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 8,9 GB en safetensors, por lo que se requiere al menos ese orden de magnitud en memoria para cargar los pesos, sin contar activaciones ni procesamiento de imagen/vídeo.
- GPU recomendadas: no disponible. La model card solo muestra `CUDA_VISIBLE_DEVICES=0`, sin especificar modelo de GPU.
- ¿Cabe en GPU de consumo? no disponible; depende del número de parámetros y de la cuantización, datos no publicados.
- Opciones de despliegue: ms-swift 4.1.0 (framework indicado en la model card), con PyTorch 2.9.0 y torchvision 0.24.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La inferencia se configura con `batch_size 1` y `num_workers 8` en el ejemplo, pero no se aportan medidas de latencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo.
- Riesgo de alucinación: aunque la tarea es clasificación binaria con salida restringida a `Real`/`Fake`, no se aportan métricas de fiabilidad ni tasas de error.
- Limitaciones de contexto e idioma: no se especifican; el prompt de inferencia está fijado en inglés.
- El prompt debe ser fijo y directo; desviarse de él puede alterar el comportamiento esperado.
- Existen dos checkpoints con comportamientos distintos (`preview` vs `release`); hay que elegir explícitamente cuál se despliega.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del paper y de los datasets asociados (RRVBench en ModelScope).
- Para producción: no se publican métricas de latencia, throughput ni robustez ante distintos tipos de manipulación; se recomienda validación propia antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/qcf568/DefakerOne2
- Paper (arXiv): https://arxiv.org/abs/2610.37918
- GitHub: https://github.com/inclusionAI/DefakerOne2
- ModelScope (modelo): https://www.modelscope.cn/models/DanceText/DefakerOne2
- ModelScope (RRVBench): https://www.modelscope.cn/models/DanceText/RRVBench
- Página del proyecto: https://venus-guangjian.github.io/Venus-DeFakerOne2/
