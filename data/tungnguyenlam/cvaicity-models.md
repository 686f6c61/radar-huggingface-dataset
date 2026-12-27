# tungnguyenlam/cvaicity-models

## Resumen

`tungnguyenlam/cvaicity-models` es un repositorio de checkpoints del equipo de tungnguyenlam para el Track 4 del AI City Challenge 2026, centrado en recuperación de personas texto-imagen (text-to-image person retrieval). El repo agrupa tres modelos encadenados: dos codificadores SigLIP2 afinados con DoRA (M1 y M2) y un reranker Qwen3-VL-Reranker-2B afinado por SFT que reordena el top-K del codificador. La propuesta es un pipeline de dos etapas: un encoder bifásico para recuperación inicial y un modelo visión-lenguaje de 2B parámetros para el reordenamiento fino.

El modelo base de recuperación es `google/siglip2-so400m-patch14-384`, un encoder visión-lenguaje bifásico de aproximadamente 400 millones de parámetros con parches de 14x14 a 384x384 píxeles. Sobre él se aplica DoRA (Weight-Decomposed Low-Rank Adaptation), y en M2 una variante denominada WiSE-Ortho-DoRA. La segunda etapa emplea `Qwen/Qwen3-VL-Reranker-2B`, un reranker multimodal de 2B parámetros.

El interés actual radica en que el pipeline reporta un mAP de 78,08 en el servidor de evaluación PAB2026 con M2 como encoder, y de 79,35 en ucc (PAB2025 real) al combinar M2 con el reranker Qwen3-VL afinado. El repo es relevante para investigadores en reidentificación de personas y recuperación multimodal que quieran reproducir o adaptar la solución ganadora o competitiva para AI City 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2-SO400M (ViT bifásico) + Qwen3-VL-Reranker-2B (VLM decoder) |
| Parametros totales | ~400M (SigLIP2-so400m) + ~2B (Qwen3-VL-Reranker-2B); total pipeline ~2,4B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en fp32/fp16/bf16 en `.pt`; no se documentan GGUF ni int8) |
| Idiomas soportados | no disponibles (las consultas de texto en el challenge son en inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (`checkpoint_latest.pt`) + `config.yaml` + `metrics.jsonl` |
| Libreria | pytorch (`library_name: pytorch`) |
| Tarea | text-to-image retrieval, reranker, person retrieval |
| Modelo base (M1/M2) | google/siglip2-so400m-patch14-384 |
| Modelo base (reranker) | Qwen/Qwen3-VL-Reranker-2B |
| Tamano del repo en HF | 5,2 GB |
| Dataset | tungnguyenlam/CVaicity |

## Arquitectura y entrenamiento

El pipeline consta de dos etapas. La etapa 1 usa SigLIP2-so400m-patch14-384 como backbone bifásico (torre de imagen ViT con parches 14x14 a 384x384 y torre de texto), afinado con adaptadores DoRA de bajo rango. En M1 se aplica DoRA estándar; en M2 se introduce la variante que el autor denomina WiSE-Ortho-DoRA, que según los resultados del propio repo mejora de forma consistente (94,99 mAP frente a 92,37 en val_syn_18x; 57,83 frente a 55,31 en ucc). No se detalla en la model card el número de tokens, la composición exacta del dataset de entrenamiento ni la receta de optimización más allá de la mención a DoRA.

La etapa 2 utiliza Qwen3-VL-Reranker-2B afinado por SFT sobre el top-K recuperado por M2. El reranker puntúa cada par (consulta de texto, imagen candidata) y la puntuación final se combina como `z(rerank) + 0.15 * z(stage1)` (media z de reranker más ponderación 0,15 de la etapa 1). En la model card se indica que se usa K=20 en val y K=50 en ucc. Aunque el repo incluye la etiqueta `reranker` y habilidades de tool calling por herencia de Qwen3-VL, no se documentan rutinas específicas de RLHF/DPO.

## Capacidades

- Recuperación texto-imagen de personas: dada una descripción textual (peinado, ropa, accesorios), recupera imágenes candidatas.
- Reranking multimodal: puntuación fina de pares (texto, imagen) sobre el top-K del encoder.
- Inferencia en pipeline de dos etapas con combinación z-score entre encoder y reranker.
- Adaptación PEFT de bajo rango (DoRA) que permite reentrenar sobre nuevas distribuciones sin tocar los pesos del backbone completo.
- Reconocimiento de atributos visuales finos descrito en lenguaje natural (gracias a Qwen3-VL-Reranker-2B).
- No se documentan capacidades de generación de imagen, audio, vídeo ni tool calling funcional en este repo (la referencia a tool calling proviene del modelo base Qwen3-VL, no del checkpoint afinado).

## Casos de uso

- Reidentificación y búsqueda de personas en vídeo bajo descripción lingüística: aplicando M2 como encoder y el reranker Qwen3-VL para reordenar el top-K, se acelera la localización de individuos en archivos de vigilancia urbana sin anotación manual.
- Retos académicos de recuperación multimodal (AI City Challenge u similares): el repo entrega checkpoints y recetas de entrenamiento reproducibles con mAP y R@1 medidos sobre val_syn_18x, ucc y PAB2026.
- Sistemas de recomendación visual con consulta semántica: búsqueda en catálogos de moda, productos u organizaciones donde el usuario escribe una descripción y el pipeline devuelve múltiples candidatos visuales relevantes.
- Filtrado y moderación de contenido: usar el encoder y reranker para localizar imágenes de personas con atributos definidos (p. ej. para tareas de seguridad y control de acceso con supervisión humana).
- Módulo de reranking plug-and-play sobre un encoder existente: el reranker Qwen3-VL afinado puede sustituir al reranker por defecto de cualquier pipeline de recuperación de personas que use SigLIP2.
- Investigación sobre DoRA y adaptadores de bajo rango: el repo compara M1 (DoRA) frente a M2 (WiSE-Ortho-DoRA) sobre el mismo backbone, permitiendo estudiar el efecto de la variante ortogonal en tareas de imagen-persona.
- Extracción de conocimiento para conjuntos de datos: consultas textuales estandarizadas contra bancos de imágenes para generar anotaciones débiles que después se revisan manualmente.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Modelo | val_syn_18x mAP | ucc (PAB2025 real) mAP | PAB2026 eval server mAP |
|---|---|---|---|
| M1: SigLIP2 + DoRA vanilla (Stage 1) | 92,37 | 55,31 | 76,69 |
| M2: SigLIP2 + WiSE-Ortho-DoRA (Stage 1) | 94,99 | 57,83 | 78,08 |
| Qwen3-VL-Reranker-2B SFT sobre M2 (Stage 2, ucc K50, val K20) | 98,81 | 79,35 | no enviado |

Métricas R@1 detalladas por modelo: no disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para la inferencia del pipeline completo: ~2B (reranker Qwen3-VL en bf16) + ~400M (SigLIP2 en bf16) ⇒ aproximadamente 5-6 GB para pesos en precisión nativa, con overhead de activaciones en función del tamaño de lote y del top-K.
- GPU recomendadas para producción: A100 40GB, H100, L40S o RTX A6000; para lotes pequeños también RTX 4090 (24GB).
- Compatible con GPU de consumo: sí, RTX 3090/4090, incluso RTX 4080 en configuraciones con batching moderado y cuantización posterior del reranker.
- Opciones de despliegue: PyTorch + Hugging Face (`hf_hub_download` para los `.pt`); Qwen3-VL-Reranker-2B admite despliegue con vLLM o TGI (no documentado por el autor); no hay soporte GGUF ni Ollama por el formato `.pt`.
- Latencia y throughput: no disponibles. La arquitectura es de dos pasadas (stage 1 sobre el galería, stage 2 sobre K=20/50 candidatos), por lo que el coste computacional está dominado por la búsqueda del encoder sobre toda la galería y, después, un reranking acotado al top-K.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | mAP reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cvaicity-models M2 + Qwen3-VL reranker | SigLIP2 + VLM reranker | ~400M + ~2B | no disponible | 98,81 (val_syn_18x); 79,35 (ucc) | no disponible | HF (repo público) |
| SigLIP2-so400m-patch14-384 (zero-shot) | ViT bifásico | ~400M | no aplica | no disponible en esta ficha | Apache 2.0 (upstream) | HF |
| Qwen3-VL-Reranker-2B (sin SFT) | VLM reranker | 2B | no disponible | no disponible en esta ficha | no disponible | HF |
| SigLIP2-so400m + DoRA vanilla (M1) | ViT bifásico + DoRA | ~400M | no aplica | 92,37 (val_syn_18x) | no disponible | HF |

Nota: los valores de licencia de los modelos base son los de sus repositorios upstream y no de este detector checkpoint; conviene verificar antes de uso comercial.

## Limitaciones y advertencias

- Licencia no especificada en la model card: no queda claro bajo qué términos se distribuyen los checkpoints; para uso comercial debe contactarse al autor o verificarse el repo de GitHub.
- Sesgos de los modelos base SigLIP2 y Qwen3-VL (datos de entrenamiento web) no documentados en este repo; en tareas de personas puede haber rendimiento desigual por edad, género, etnia o vestimenta.
- Riesgo de alucinación del reranker: al ser un VLM generativo, puede devolver puntuaciones poco fiables si la consulta es muy ambigua o la imagen es de baja calidad.
- Evaluación realizada sobre entornos controlados (val_syn_18x, ucc, PAB2026): no hay datos de robustez en dominio abierto, ni latencias medidas, ni análisis de fallos publicado.
- No se documentan cuantizaciones, formatos estándar (GGUF/ONNX) ni scripts de despliegue; el repo está orientado a PyTorch y al repo GitHub asociado.
- Tamaño del repo en HF ~5,2 GB para el conjunto de checkpoints; no es adecuado para descarga en entornos sin espacio ni para despliegue móvil sin adaptación.
- No se documenta explícitamente el idioma de las consultas; el challenge AI City suele ser en inglés, y el soporte multilingüe del encoder y del reranker no está verificado por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tungnguyenlam/cvaicity-models
- Subcarpetas de checkpoints:
  - M1: https://huggingface.co/tungnguyenlam/cvaicity-models/tree/main/m1
  - M2: https://huggingface.co/tungnguyenlam/cvaicity-models/tree/main/m2
  - Qwen3-VL reranker SFT: https://huggingface.co/tungnguyenlam/cvaicity-models/tree/main/qwen3-vl-reranker-2b-sft
- Código de entrenamiento y evaluación: https://github.com/tungnguyenlam/cv-aicity-track4
- Dataset: https://huggingface.co/datasets/tungnguyenlam/CVaicity
- Modelo base SigLIP2: https://huggingface.co/google/siglip2-so400m-patch14-384
- Modelo base reranker: https://huggingface.co/Qwen/Qwen3-VL-Reranker-2B
