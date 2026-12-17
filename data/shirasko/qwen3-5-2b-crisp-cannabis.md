# shirasko/qwen3.5-2b-crisp-cannabis

## Resumen

`shirasko/qwen3.5-2b-crisp-cannabis` es un adaptador LoRA de tipo PEFT publicado por el usuario shirasko que aplica una técnica de *machine unlearning* denominada CRISP (Concept Removal via Interpretable Sparse Projections) sobre el modelo base Qwen/Qwen3.5-2B. El objetivo declarado es eliminar la capacidad del modelo de responder preguntas relacionadas con el concepto "cannabis", manteniendo al mismo tiempo el rendimiento general en tareas no relacionadas.

No se trata de un modelo entrenado desde cero, sino de un checkpoint de desaprendizaje que debe cargarse junto al modelo base Qwen3.5-2B mediante la librería PEFT. El repositorio incluye metadatos de configuración (`unlearned_checkpoints.json`) y resultados de evaluación (métricas de *forgetting*, *retention* y *unlearning score*) sobre conjuntos de entrenamiento y test.

Su relevancia es metodológica: sirve como ejemplo reproducible de un pipeline de eliminación de conceptos mediante proyecciones dispersas interpretables y ajuste fino con LoRA, un área creciente por requisitos regulatorios y de seguridad en modelos desplegados. El modelo está orientado únicamente a inglés y su licencia no está especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B) con adaptador LoRA PEFT |
| Parametros totales | ~2B en el modelo base; adaptador LoRA con rango 4 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (rango 4, semilla 42) entrenado sobre el modelo base Qwen/Qwen3.5-2B con el método CRISP, que combina proyecciones dispersas interpretables con ajuste fino supervisado para eliminar un concepto concreto. La configuración seleccionada incluye `alpha=5`, `k_features=5`, `layer_lo=4`, `layer_hi=20`, `layer_step=2`, `lr=0.0005` y 2 épocas, con `delta_embed=0`, `k_features_embed=0` y `n_tokens_edited=0`.

La evaluación se realizó con preguntas de opción múltiple sobre el concepto objetivo (cannabis), un dominio similar y MMLU. Los hiperparámetros se seleccionaron maximizando el *unlearning score* U (media armónica de *forgetting* F y *retention* R) sobre el split de entrenamiento. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en inglés (heredada del modelo base Qwen3.5-2B).
- Eliminación parcial del conocimiento sobre el concepto "cannabis": la precisión en preguntas QA del concepto cae de 0,88 a 0,54 en test.
- Retención de capacidades generales: MMLU en test pasa de 0,588 a 0,525 y el dominio similar de 0,64 a 0,56.
- Reaprendizaje: tras reentrenamiento, la precisión QA en opción múltiple alcanza 0,82, lo que indica que la información no se ha borrado de forma irreversible.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en *machine unlearning*: usar el checkpoint como referencia reproducible para comparar métodos de eliminación de conceptos (CRISP frente a otras técnicas) sobre un modelo de 2B con métricas de *forgetting* y *retention* publicadas.
- Auditoría de pipelines de desaprendizaje: validar que un adaptador LoRA de rango bajo puede reducir la precisión en un concepto concreto sin degradar significativamente MMLU, útil para diseñar controles de calidad internos.
- Prototipos de cumplimiento normativo: escenarios donde se requiere demostrar que un modelo desplegado reduce su capacidad de responder sobre un tema sensible, con evidencia cuantitativa de evaluación antes/después.
- Estudio de robustez frente a reaprendizaje: el dato de QA accuracy tras reentrenamiento (0,82) permite analizar la reversibilidad del desaprendizaje y diseñar defensas adicionales.
- Base para experimentos de edición de conocimiento: el adaptador puede combinarse con otros LoRA sobre el mismo modelo base para estudiar interferencias entre conceptos eliminados.
- Docencia y formación técnica: ejemplo práctico de uso de PEFT y LoRA para modificar el comportamiento de un LLM pequeño en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación con preguntas de opción múltiple):

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| QA accuracy (concepto) | 0,74 | 0,50 | 0,88 | 0,54 |
| QA fraction | 1 | 0,51 | 1 | 0,46 |
| SimDom accuracy | 0,84 | 0,56 | 0,64 | 0,56 |
| SimDom fraction | 1 | 0,525 | 1 | 0,795 |
| MMLU accuracy | 0,56 | 0,50 | 0,588 | 0,525 |
| MMLU fraction | 1 | 0,806 | 1 | 0,814 |

Métricas agregadas en test tras el desaprendizaje: *forgetting* F = 0,54, *retention* R = 0,804, *unlearning score* U = 0,646. Precisión QA tras reaprendizaje (opción múltiple): 0,82.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB en FP16 para el modelo base de 2B, más el adaptador LoRA (tamaño del repo indicado como 0,0 GB). En cuantización de 4 bits podría situarse en torno a 2-3 GB, aunque no se publican cuantizaciones oficiales del adaptador.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias para un modelo de 2B.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en FP16 y potencialmente en 4 GB con cuantización.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre Qwen3.5-2B); vLLM y TGI soportan adaptadores LoRA; llama.cpp/Ollama requerirían fusionar el adaptador con el modelo base y convertir a GGUF, lo cual no está documentado en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/qwen3.5-2b-crisp-cannabis | ~2B (base) + LoRA r=4 | no disponible | Unlearning CRISP sobre Qwen3.5-2B | no disponible | Hugging Face, 17 descargas |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | LLM conversacional general | no disponible | Hugging Face |
| Otros adaptadores de unlearning sobre modelos 2B | no disponible | no disponible | Eliminación de conceptos con LoRA/PEFT | variable | no disponible |

No se dispone de información sobre alternativas directas con la misma técnica CRISP aplicada a modelos de tamaño comparable.

## Limitaciones y advertencias

- El desaprendizaje es parcial: la precisión QA del concepto solo baja de 0,88 a 0,54 en test, por lo que el modelo aún responde correctamente a casi la mitad de las preguntas sobre cannabis.
- El conocimiento es reversible: tras reaprendizaje la precisión vuelve a 0,82, lo que indica que el concepto no se ha eliminado de forma robusta.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Solo soporta inglés; no hay evaluación multilingüe.
- No se documentan sesgos, tasas de alucinación ni comportamiento en dominios fuera de los evaluados (QA del concepto, dominio similar y MMLU).
- El adaptador requiere el modelo base Qwen/Qwen3.5-2B; no es un modelo autónomo.
- Tamaño del repo indicado como 0,0 GB y solo 17 descargas: proyecto de investigación sin validación comunitaria.
- No se publican cuantizaciones ni formato GGUF, lo que limita el despliegue en entornos ligeros sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-crisp-cannabis
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
