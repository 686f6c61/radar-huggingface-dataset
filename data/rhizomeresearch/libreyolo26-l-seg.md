# RhizomeResearch/libreyolo26-l-seg

## Resumen

`RhizomeResearch/libreyolo26-l-seg` es una conversión a JAX/Equinox (librería Meristax) de los pesos de segmentación de instancias `LibreYOLO26l-seg`, publicados por LibreYOLO. Se trata de un modelo de visión por computador para segmentación de instancias sobre imágenes COCO, con backbone HGNetv2, cuello CSP-PAFPN y cabeza específica de tarea con NMS por clase. El repositorio lo mantiene RhizomeResearch dentro del proyecto Meristax, una librería de modelos multimodales en JAX.

El modelo conserva 33.315.727 parámetros (~133,4 MB en safetensors) y procesa entradas RGB de 3 × 640 × 640 en float32 con letterbox a [0, 1]. La conversión preserva estadísticas de batch sin fusionar y ramas auxiliares entrenables, y valida la fidelidad frente a la implementación original de PyTorch con un error absoluto máximo de 0,0126 y error absoluto medio de 0,000183. Es relevante para quienes trabajan en inferencia de visión en JAX y necesitan pesos de segmentación funcionales sin depender de PyTorch en tiempo de ejecución.

La licencia es Apache 2.0 (heredada del modelo original, no la de Meristax, que combina MIT y Apache 2.0). No hay información sobre idiomas, benchmarks propios ni datos de entrenamiento en la documentación disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN: backbone HGNetv2 + cuello CSP-PAFPN + cabeza de segmentación de instancias con NMS por clase |
| Parámetros totales | 33.315.727 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada fija 3 × 640 × 640) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (tarea de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox, librería `meristax`) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño de LibreYOLO26: un backbone HGNetv2 que extrae características multiescala, un cuello CSP-PAFPN para la agregación de features de tareas densas y una cabeza específica de segmentación de instancias con supresión de no máximos (NMS) por clase. La conversión a Meristax reorganiza los pesos en el layout de parámetros de JAX/Equinox y los almacena en safetensors, sin fusionar las estadísticas de batch ni eliminar ramas auxiliares, de modo que el modelo conserva el comportamiento de entrenamiento del original.

No se han publicado en la información disponible detalles sobre el número de tokens o imágenes de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO u otras técnicas de ajuste. El modelo base `LibreYOLO/LibreYOLO26l-seg` procede de una familia que incluye detección COCO, segmentación de instancias, pose, detección orientada DOTA, clasificación ImageNet y preentrenamiento Objects365, pero los datos concretos de entrenamiento de esta variante no están documentados en el repositorio.

## Capacidades

- Segmentación de instancias en imágenes RGB a resolución 3 × 640 × 640 con letterbox.
- Detección de objetos con NMS por clase como parte de la tarea densa de segmentación.
- Inferencia en JAX con soporte de `jax.vmap` para procesar lotes (el modelo acepta un ejemplo no bateado y el batched se hace externamente).
- Carga verificada por SHA-256 de cada archivo descargado.
- Cambio de precisión y dispositivo en la carga (`dtype=`, `device=`).
- No dispone de tool calling, agentes, razonamiento multimodal, ni capacidades de texto o audio.

## Casos de uso

- Segmentación de instancias en pipelines de visión por computador: el modelo produce máscaras por objeto sobre imágenes 640 × 640 con NMS por clase, adecuado para conteo o monitorización automática en producción cuando se requiere inferencia en JAX.
- Integración en servicios de JAX/Equinox existentes: al estar convertido a parámetros JAX y cargarse con `meristax.from_pretrained`, puede incorporarse a un servicio o pipeline ya escrito en JAX sin introducir una dependencia de PyTorch en tiempo de ejecución.
- Análisis de imágenes en entornos de investigación con JAX: útil para experimentos de transferencia o fine-tuning donde se necesita un modelo de segmentación funcional en el stack de JAX y no en PyTorch.
- Procesamiento por lotes con `jax.vmap`: el modelo acepta ejemplos individuales y el batching se delega a `jax.vmap`, lo que permite escalar a lotes en aceleradores JAX para conjuntos grandes de imágenes.
- Evaluación comparativa de conversiones: el repositorio documenta errores de fidelidad (max abs 0,0126; mean abs 0,000183) frente a PyTorch, útil como referencia para validar pipelines de conversión de pesos densos a JAX.
- Prototipado de tareas de segmentación en equipos con acceso a JAX/TPU o GPU: al poder cargar con `device=` y `dtype=`, se puede desplegar en el acelerador disponible sin reescribir el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos en safetensors: 133,4 MB; huella en memoria baja para un modelo de 33,3 M de parámetros.
- VRAM estimada para inferencia: no disponible como dato publicado; con pesos float32 y memoria de activaciones para 640 × 640, cabe holgadamente en GPUs consumer.
- GPU recomendadas: no disponibles de forma específica; por tamaño, cualquier GPU consumer moderna (por ejemplo RTX 30/40) es suficiente, y también aceleradores JAX como TPU o GPU A100/H100 si se busca el ecosistema JAX.
- Cabe en GPU consumer: sí, dado el tamaño de pesos (133,4 MB).
- Opciones de despliegue: librería Meristax (JAX/Equinox), con `jax.vmap` para lotes; no disponible soporte documentado de vLLM, llama.cpp, Ollama ni TGI (son servidores orientados a LLM, no a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `RhizomeResearch/libreyolo26-l-seg` | 33.315.727 | 3 × 640 × 640 | Apache 2.0 | safetensors, Meristax (JAX) |
| `LibreYOLO/LibreYOLO26l-seg` (upstream) | No disponible | No disponible | Apache 2.0 | PyTorch (checkpoint original `.pt`) |
| Otros modelos de segmentación de instancias | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, tool calling ni multilingüismo.
- Riesgo de sesgos y alucinaciones: no documentado en la información disponible; al ser un modelo de visión, los errores se manifiestan como detecciones o máscaras incorrectas.
- La conversión es independiente y no cuenta con el respaldo de los autores originales de LibreYOLO26.
- La licencia Apache 2.0 proviene del upstream y puede cambiar; conviene revisar la versión actual del LICENSE antes de uso comercial.
- Las estadísticas de batch no están fusionadas y las ramas auxiliares son entrenables, lo que puede afectar el comportamiento en inferencia si no se usa el flujo previsto por Meristax.
- No hay documentación sobre el dataset de entrenamiento ni sobre el rendimiento en dominios fuera de COCO.
- El modelo acepta un único ejemplo no bateado; el batching debe hacerse con `jax.vmap`.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-l-seg
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26l-seg
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Licencia upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
