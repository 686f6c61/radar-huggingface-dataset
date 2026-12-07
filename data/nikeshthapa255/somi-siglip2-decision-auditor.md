# nikeshthapa255/somi-siglip2-decision-auditor

## Resumen

`somi-siglip2-decision-auditor` es un modelo de visión artificial modular desarrollado por el usuario de Hugging Face nikeshthapa255, construido sobre el backbone `google/siglip2-large-patch16-512`. No se trata de un modelo generativo de propósito general, sino de un auditor de decisión especializado en control de calidad visual (QA) de activos 3D, concretamente para la etapa "Tier-1 Stage-5" del pipeline Local 3D Asset Production Harness. Su función es clasificar vistas canónicas de un activo 3D como correctas o defectuosas y detectar fallos concretos por vista.

El modelo combina el encoder de visión de SigLIP2 (un transformer ViT de aproximadamente 300 millones de parámetros) con una capa de decisión modular propia de unos 25 MB que incluye pooling GeM multi-escala, embeddings de identificador de vista y nueve cabezas independientes de atención MIL. Esta arquitectura permite añadir nuevas clases de defecto sin reentrenar las cabezas existentes, lo que lo hace especialmente adecuado para pipelines de producción donde las taxonomías de errores evolucionan.

Su relevancia radica en la eficiencia: según la model card, alcanza un 80% de precisión pass/fail con 834 MB de VRAM y 0,52 s de latencia en una RTX 4050, frente a los 4,13 GB y 5,86 s de un modelo generativo de referencia (Gemma 4 E2B). El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y no tiene pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (SigLIP2) + capa de decisión modular con pooling GeM y cabezas GatedAttentionMIL |
| Parametros totales | ~303M (backbone) + ~25 MB de pesos de la capa de decisión |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; procesa 8 vistas de 512x512) |
| Tipos de cuantizacion | no disponible (backbone en FP16 en CUDA) |
| Idiomas soportados | no disponible (el encoder de texto se usa solo para `prompt_mismatch`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`siglip2_decision_head.pt`), más `calibration.json` y módulos `.py` |

## Arquitectura y entrenamiento

El backbone es `google/siglip2-large-patch16-512`, un ViT con parches de 16x16 sobre imágenes de 512x512. Sobre él se añade un View Encoder que combina pooling GeM global, por eje H, por eje W y por cuadrantes 2x2, junto con embeddings aprendibles de identificador de vista para ocho vistas canónicas: HERO_3Q, FRONT, BACK, LEFT, RIGHT, TOP, MACRO_DETAIL y WIREFRAME. La capa de decisión consta de nueve cabezas independientes que combinan GatedAttentionMIL con un clasificador coseno (escala s=16, sesgo b=-2.5), lo que permite crecimiento O(1) de nuevas clases de defecto.

El entrenamiento emplea Asymmetric Loss (ASL) para manejar el desbalance de clases, una pérdida auxiliar supervisada de atención por vista y calibración por cabeza con Temperature Scaling. Además incorpora bandas conformales de Šidák, detección out-of-distribution mediante MeanEnergy invariante a K y Mahalanobis con estimador de Ledoit-Wolf, y un calibrador Platt de dos parámetros para `prompt_mismatch`. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (no aplicable en un modelo discriminativo de este tipo).

## Capacidades

- Clasificación pass/fail de activos 3D a partir de ocho vistas canónicas renderizadas.
- Detección de defectos por vista mediante nueve cabezas independientes de atención MIL.
- Puntuación de atención por vista para identificar qué vista evidencia el defecto.
- Detección de desajuste entre prompt y activo (`prompt_mismatch`) mediante el encoder de texto de SigLIP2.
- Detección out-of-distribution con MeanEnergy y Mahalanobis para señalar entradas anómalas.
- Calibración de confianza por cabeza (Temperature Scaling y bandas conformales).
- Extensibilidad modular: añadir nuevas clases de defecto sin reentrenar cabezas existentes.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso; es un modelo discriminativo de visión.

## Casos de uso

- Control de calidad en pipelines de producción 3D: el modelo recibe las ocho vistas canónicas de cada activo y emite una decisión pass/fail con 0,52 s de latencia, adecuado para inspección en línea.
- Detección automática de defectos concretos: las nueve cabezas MIL permiten clasificar fallos específicos (geometría, textura, etc.) por vista, facilitando el enrutado a reparación.
- Verificación de coherencia prompt-activo: el calibrador `prompt_mismatch` detecta cuando el activo generado no corresponde al prompt solicitado, útil como filtro previo a la entrega.
- Filtrado de anomalías en datasets: el detector OOD (MeanEnergy y Mahalanobis) descarta activos atípicos antes de entrenar otros modelos o de publicarlos.
- Despliegue en hardware de gama media: con 834 MB de VRAM cabe en una RTX 4050, lo que permite ejecutar la auditoría en estaciones de trabajo sin GPU de datacenter.
- Extensión de taxonomía sin reentrenamiento: al ser cabezas independientes, un equipo puede añadir una nueva clase de defecto entrenando solo esa cabeza, manteniendo el resto intacto.
- Auditoría con trazabilidad de confianza: las bandas conformales y la calibración por cabeza permiten fijar umbrales de aceptación con garantías estadísticas en producción.

## Benchmarks y rendimiento

Evaluación ciega sobre `eval.jsonl` (n=80) frente a Gemma 4 E2B (Run 5), según la model card:

| Metrica | Gemma 4 E2B (4,13 GB, 5,86 s) | somi-siglip2-decision-auditor v2 (834 MB, 0,52 s) |
|---|---|---|
| Precision pass/fail | 67,5% | 80,00% (+12,5%) |
| Tasa de alucinacion en limpios | 5,0% | 2,50% (39/40 limpios correctos) |
| Recall de vista defectuosa | 32,5% | 55,00% (+22,5%) |
| Precision de vista defectuosa | 72,2% | 71,88% |
| VRAM pico (RTX 4050) | 4.130 MB | 833,8 MB (5x menor) |
| Latencia de inferencia | 5,86 s | 0,52 s (11x mas rapido) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: 834 MB en FP16 para el backbone de visión en CUDA; el encoder de texto puede ejecutarse en CPU con 0 MB de VRAM.
- GPU recomendadas: RTX 4050 (probada según la model card), RTX 4090, A100 o H100 para mayor throughput; cualquier GPU con al menos 1 GB de VRAM libre.
- Cabe en GPU de consumo: sí, en RTX 4050 y superiores.
- Opciones de despliegue: PyTorch nativo con los módulos `model.py` y `losses_and_calib.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 310 ms para 8 vistas de 512x512 en el backbone de visión (FP16, CUDA); 210 ms para el encoder de texto en CPU; 1,67 ms para las cabezas; total ~0,52 s por activo en RTX 4050.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| somi-siglip2-decision-auditor | ~303M + 25 MB | 8 vistas 512x512 | 80% pass/fail, 0,52 s, 834 MB | Apache 2.0 | Hugging Face (0 descargas) |
| Gemma 4 E2B (referencia de la model card) | no disponible | multimodal generativo | 67,5% pass/fail, 5,86 s, 4,13 GB | no disponible | no disponible en la informacion |
| SigLIP2 large patch16-512 (base) | ~300M | imagen 512x512 + texto | no disponible para esta tarea | Apache 2.0 | Hugging Face (google/siglip2-large-patch16-512) |

No se dispone de datos de otros auditores visuales especializados comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo discriminativo especializado: no genera texto ni razona; no debe usarse como sustituto de un LLM o VLM generativo.
- Entrenado para un pipeline concreto (Local 3D Asset Production Harness); su rendimiento fuera de ese dominio y de las ocho vistas canónicas no está validado.
- Evaluación ciega con solo n=80 muestras; la significancia estadística de las diferencias reportadas es limitada.
- La precisión de vista defectuosa (71,88%) es similar a la del modelo de referencia, por lo que la mejora se concentra en recall y pass/fail.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento, lo que dificulta evaluar sesgos por tipo de activo, material o estilo.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos/negativos en la clasificación; la calibración conformal mitiga parcialmente este riesgo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el repositorio tiene 0 descargas y 0 likes, sin validación externa.
- El detector OOD y el calibrador `prompt_mismatch` dependen de `calibration.json`; deben desplegarse junto con los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikeshthapa255/somi-siglip2-decision-auditor
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Repositorio del harness citado: https://huggingface.co/sharanya19/3d-model-harness
