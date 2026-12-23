# uchicagobooth/SWE-Decision-Routing-Implied-Hard-CE

## Resumen

SWE-Decision Routing-Implied-Hard-CE es un modelo de decisión y enrutamiento desarrollado por Giulio Frey y Kawin Ethayarajh (University of Chicago Booth School of Business) dentro del proyecto SWE-Decision. No es un modelo de lenguaje generativo, sino un conjunto de cabezas de proyección entrenadas sobre embeddings congelados de CLM-v0.1-8B y Qwen3-8B para la tarea de *routing*: asignar probabilidades a un conjunto ordenado de opciones dado un estado (entorno y objetivo).

El repositorio contiene 42 checkpoints (14 escalas de entrenamiento × 3 semillas: 11, 22 y 33), cada uno de aproximadamente 75,6 MB. El checkpoint por defecto es el de datos completos con semilla 11. El objetivo de entrenamiento es entropía cruzada frente a etiquetas categóricas inferidas de distribuciones de probabilidad de un ensamble.

Su relevancia radica en que permite evaluar el impacto del volumen de datos de entrenamiento sobre una tarea de decisión concreta, con métricas publicadas de precisión, entropía cruzada y calibración (ECE) a lo largo de 14 escalas que van de 500 a 3.441.674 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de proyección (MLP) sobre encoder congelado Qwen3-8B |
| Parametros totales | 18.887.680 (pesos completos del repo; cada checkpoint ~75,6 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens máximo por cadena codificada |
| Tipos de cuantizacion | no disponible (pesos en Safetensors; encoder en bfloat16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo entrena dos cabezas de proyección y una escala de logit aprendida sobre embeddings congelados de CLM-8B. Las cabezas se inicializan desde CLM-v0.1-8B y operan sobre entradas de 4.096 dimensiones, con anchura 1.536, profundidad 3, activación GELU, LayerNorm oculto y proyecciones de 512 dimensiones. La selección de checkpoint se realiza por entropía cruzada de validación de cada objetivo.

El pipeline de inferencia es específico: el estado se construye concatenando `env` y `objective` con dos saltos de línea tras eliminar espacios externos; cada opción se codifica de forma independiente usando su texto exacto, sin prefijos de ID ni plantilla de chat. Se aplica padding a la derecha, se hace pooling del último token no de padding, se convierte a float32 y se normaliza L2. Después se aplica la cabeza de proyección correspondiente, se normaliza L2 de nuevo y se calcula `exp(logit_scale).clamp(max=100) × cosine_similarity`, seguido de softmax sobre las opciones en el orden almacenado. El encoder es Qwen3-8B en bfloat16 con atención SDPA, configuración posicional original sin escalado RoPE, sin tokens especiales añadidos y sin truncación.

## Capacidades

- Enrutamiento y selección entre opciones: devuelve un diccionario opción-a-probabilidad y el ID de la opción predicha.
- Calibración de confianza: el repositorio publica métricas de ECE relativo al objetivo con 15 bins de igual recuento por semilla.
- Reutilización de embeddings: admite vectores de estado `[batch, 4096]` y vectores de opción `[batch, options, 4096]`, así como un banco compartido de opciones `[options, 4096]`.
- Evaluación de escalado de datos: 14 escalas de entrenamiento permiten estudiar curvas de aprendizaje.
- Soporte de lotes y ficheros JSONL en el script de inferencia.
- Autotest de solo proyección en CPU sin descargar el encoder.
- No dispone de generación de texto, tool calling, capacidades de agente ni visión.

## Casos de uso

- Enrutamiento de tareas en pipelines de agentes: dado un estado (entorno y objetivo) y una lista ordenada de opciones, el modelo asigna probabilidades que permiten seleccionar la siguiente acción o herramienta con una medida de confianza explícita.
- Estudio de curvas de escalado de datos: los 14 checkpoints permiten comparar precisión y calibración entre 500 y 3,4 millones de ejemplos para decidir cuánto dato merece la pena anotar en una tarea de decisión.
- Selección de configuración en entornos de ingeniería: el campo `env` puede describir el estado de un repositorio o sistema y `objective` la meta, con opciones como acciones candidatas.
- Filtrado y priorización de candidatos: usar las probabilidades softmax para ordenar opciones y descartar las de baja probabilidad antes de una etapa más costosa.
- Evaluación de calibración en producción: las métricas ECE publicadas permiten fijar umbrales de confianza para derivar decisiones a revisión humana.
- Investigación en decisión con modelos congelados: reutilizar los embeddings de Qwen3-8B una sola vez y entrenar o comparar cabezas de proyección sobre ellos sin recalcular el encoder.
- Integración en servicios de inferencia ligeros: cada checkpoint pesa ~75,6 MB, por lo que la cabeza puede servirse en CPU o GPU pequeña una vez precalculados los embeddings.

## Benchmarks y rendimiento

Medias de tres semillas sobre los objetivos de test publicados. La precisión se mide frente a `gold_label`; la entropía cruzada de test puntúa `target`; el ECE relativo al objetivo usa 15 bins de igual recuento por semilla.

| Ejemplos de entrenamiento | Precisión test | Entropía cruzada test (bits) | ECE relativo al objetivo |
|---:|---:|---:|---:|
| 500 | 55,27% | 1,9015 | 19,50% |
| 1.000 | 56,94% | 1,8817 | 19,04% |
| 2.000 | 58,89% | 1,8892 | 19,38% |
| 4.000 | 61,21% | 1,9267 | 20,36% |
| 8.000 | 62,69% | 1,9549 | 21,13% |
| 16.000 | 63,85% | 1,9452 | 20,75% |
| 32.000 | 65,59% | 2,0012 | 22,01% |
| 64.000 | 66,27% | 1,9702 | 21,35% |
| 128.000 | 67,40% | 2,0340 | 22,64% |
| 256.000 | 68,24% | 2,1131 | 24,14% |
| 512.000 | 69,09% | 2,1992 | 25,52% |
| 1.024.000 | 70,18% | 2,1559 | 24,86% |
| 2.048.000 | 71,03% | 2,3194 | 26,78% |
| 3.441.674 | 71,45% | 2,2906 | 26,35% |

Los resultados por semilla están en `results.csv` y `checkpoints.json` registra tamaño de entrenamiento, semilla, época seleccionada, métricas y checksum de cada fichero.

## Requisitos de hardware

- VRAM para la cabeza de proyección: mínima (checkpoint de ~75,6 MB), ejecutable en CPU con `--self-test --device cpu`.
- VRAM para el encoder: Qwen3-8B en bfloat16, aproximadamente 16 GB de pesos; se recomienda GPU con 24 GB o más (RTX 4090, A100 40/80 GB, H100).
- Cabe en GPU de consumo: sí para la cabeza; el encoder completo requiere una GPU de 24 GB o superior, o cuantización no documentada en esta ficha.
- Opciones de despliegue: script `inference.py` del repositorio con `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste dominante es la codificación con Qwen3-8B; los embeddings pueden cachearse y reutilizarse entre checkpoints.

## Comparativa con modelos similares

No se han identificado modelos comparables directos en la información disponible: se trata de cabezas de proyección específicas de una tarea de decisión, no de un LLM generativo.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWE-Decision Routing-Implied-Hard-CE | Cabezas de proyección sobre encoder congelado | 18.887.680 | 32.768 tokens por cadena | Apache 2.0 | Hugging Face (uchicagobooth) |
| Qwen3-8B (encoder base) | LLM generativo | ~8.000 millones | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (Qwen) |
| CLM-v0.1-8B (base de inicialización) | Modelo contrastivo | no disponible | no disponible | no disponible | Hugging Face (Contrastive-LM) |

## Limitaciones y advertencias

- Solo inglés: el campo `language` del repositorio es `en`.
- No es un modelo generativo: no produce texto ni responde preguntas; únicamente puntúa opciones predefinidas.
- Dependencia estricta del recetario de embeddings: cualquier desviación (plantilla de chat, truncación, prefijos de ID, pooling distinto) invalida las probabilidades.
- Límite de 32.768 tokens por cadena codificada, sin truncación automática.
- La entropía cruzada de test empeora al aumentar el tamaño de entrenamiento (de 1,8817 a 2,2906 bits), lo que sugiere sobreajuste o descalibración creciente; el ECE también aumenta hasta el 26,78%.
- El orden de las opciones afecta al softmax, ya que se aplica en el orden almacenado.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de confianza mal calibrada en las probabilidades emitidas.
- Licencia Apache 2.0: permite uso comercial con atribución; deben conservarse `LICENSE` y `NOTICE`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa publicada.
- La model card cita un trabajo en NeurIPS 2026 ("Mecha-nudges for Machines"); la referencia bibliográfica aparece truncada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uchicagobooth/SWE-Decision-Routing-Implied-Hard-CE
- Dataset SWE-Decision: https://huggingface.co/datasets/uchicagobooth/SWE-Decision
- Esquema del dataset: https://huggingface.co/datasets/uchicagobooth/SWE-Decision#schema
- Proyecto Contrastive Language Models: https://contrastive-lm.notion.site/
- Modelo base CLM-v0.1-8B: https://huggingface.co/Contrastive-LM/CLM-v0.1-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
