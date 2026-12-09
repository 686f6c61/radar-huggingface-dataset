# unionai/rightsize-decision-qwen3-1.7b-flyte-only

## Resumen

RightSize decision model `jev-pointer-flyte` es un adaptador LoRA sobre el torso de Qwen3-1.7B (sin la cabeza de lenguaje) que resuelve un problema muy concreto de infraestructura: decidir, en un solo paso hacia delante, cuánta memoria, cuánta CPU y cuánta GPU (o ninguna) debe solicitar un pod de Kubernetes para ejecutar una tarea batch. Lo desarrolla unionai (el equipo detrás de Flyte y de Union Cloud) y se publica como ablación del modelo de decisión completo de RightSize Bench, restringida a pods de Flyte.

El modelo no genera texto libre: recibe un prompt con el código de la tarea, su pod spec, sus entradas y el histórico de ejecuciones anteriores, y termina el prompt con un bloque de opciones por eje (memoria, CPU, GPU). Una cabeza de tipo pointer network compara el estado oculto del último token del prompt con el de cada opción y puntúa los candidatos escritos en el contexto. Es relevante porque ataca uno de los costes silenciosos del cloud nativo: el sobredimensionamiento de requests en clústeres de Kubernetes, con un modelo de 1.700 millones de parámetros que cabe en una GPU de consumo.

La arquitectura es un transformer decoder (Qwen3) con LoRA de rango 16 sobre todas las proyecciones, más dos proyecciones query/key de 2.048 a 256 dimensiones para la cabeza pointer. El contexto útil está limitado a 3.072 tokens (truncado por la izquierda). La licencia es Apache 2.0 y los idiomas declarados se reducen al inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-1.7B) sin cabeza de lenguaje + LoRA + cabeza pointer network |
| Parámetros totales | 1.700 millones (modelo base); adaptador LoRA de rango 16, alpha 32 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 3.072 tokens (truncado por la izquierda) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el autor reporta fp32 en CPU y bf16 en L4) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) sobre Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B con la cabeza de lenguaje eliminada. Sobre ese torso se aplica un adaptador LoRA de rango 16 y alpha 32 en todas las proyecciones. La lectura se hace con una cabeza pointer: para cada eje (memoria, CPU, GPU) se compara el estado oculto del último token del prompt con el estado oculto del último token de cada opción, tras LayerNorm y proyecciones query/key de 2.048 a 256 dimensiones. Así el modelo puntúa las opciones que aparecen literalmente en su contexto, en lugar de generarlas.

Las temperaturas de calibración por eje se ajustaron sobre el split de validación: memoria 1,14, CPU 1,04 y GPU 1,09. Existen dos modos de lectura: `decoded` (el coste-consciente del paper, que no asigna GPU cuando P(none) supera un umbral ajustado y elige la celda de memoria de menor coste esperado bajo la distribución calibrada) y `argmax`. El autor reporta que la inferencia en fp32 sobre CPU reprodujo la petición decodificada del entrenamiento en 6 de 6 prompts de validación. El entrenamiento se hizo en bf16 sobre una L4. La model card no detalla el volumen de tokens ni la composición exacta del dataset de entrenamiento, más allá de que procede de RightSize Bench (release k8s-2) y de que esta variante se entrenó solo con pods de Flyte. Existen tres semillas (`main` es la semilla 1; las ramas `seed-2` y `seed-3` contienen los otros entrenamientos).

## Capacidades

- Predicción conjunta de memoria, CPU y GPU (o ausencia de GPU) para un pod de Kubernetes en un solo forward pass.
- Clasificación sobre un conjunto de opciones discretas presentado en el prompt (pointer network), no generación de texto.
- Aprovechamiento del histórico de ejecuciones previas y del pod spec incluidos en el prompt.
- Dos modos de lectura configurables: `decoded` (coste-consciente) y `argmax`.
- Interfaz de alto nivel `model.request(messages)` que devuelve un diccionario con `memory`, `cpu` y `gpu`.
- Capacidad multilingüe: no disponible (solo inglés).
- Tool calling, agentes, visión, audio o modo thinking: no disponibles; el modelo no es un LLM conversacional.

## Casos de uso

- Ajuste automático de requests en pipelines de Flyte: dado el código de la tarea y su pod spec, el modelo propone `memory`, `cpu` y `gpu` en una sola pasada, lo que permite reescribir los manifiestos antes del despliegue sin intervención humana.
- Reducción de coste en clústeres con sobredimensionamiento crónico: al minimizar el regret frente a la petición más barata que ejecuta el pod, se evitan requests inflados que reservan capacidad ociosa.
- Política de admisión en un controlador de Kubernetes: el modelo puede actuar como webhook de admisión que reescribe las requests de pods nuevos a partir de su spec y del histórico del namespace.
- Planificación de capacidad en trabajos batch: para colas de jobs con familias de tareas recurrentes, el modelo estima la GPU necesaria (o su ausencia) y permite empaquetar mejor los nodos.
- Detección de configuraciones peligrosas: al comparar la petición propuesta con la declarada, se pueden marcar pods con requests muy por debajo de lo que el histórico sugiere, reduciendo el riesgo de OOMKilled.
- Evaluación comparativa de políticas de asignación: al ser un adaptador pequeño y reproducible (tres semillas), sirve como baseline en experimentos internos sobre RightSize Bench antes de adoptar el modelo completo.
- Integración en herramientas de FinOps: el modelo alimenta informes de ahorro potencial por equipo o por namespace calculando el regret esperado de las requests actuales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). La métrica es el regret medio (%) frente a la petición más barata que ejecuta cada pod.

| Lectura | Job, test | Job, unseen | Flyte, test | Flyte, unseen |
|---|---:|---:|---:|---:|
| `jev-pointer-flyte` (decoded) | 43,6 | 63,7 | 17,1 | 53,5 |
| `jev-pointer-flyte-argmax` | 63,8 | 72,6 | 33,6 | 90,2 |

El modelo rinde claramente mejor en tareas de Flyte (su dominio de entrenamiento) que en jobs genéricos, y el modo `decoded` supera al `argmax` en las cuatro combinaciones. El salto entre test y unseen (17,1 a 53,5 en Flyte) indica una degradación notable al generalizar a familias de tareas no vistas.

## Requisitos de hardware

- VRAM estimada: en bf16, el torso de 1.700 millones de parámetros ocupa aproximadamente 3,4 GB; en fp32, unos 6,8 GB. El adaptador LoRA añade una fracción mínima.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM en bf16; el autor usó una L4 para el entrenamiento. A100 y H100 no son necesarias para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y también en CPU en fp32 (el autor validó la inferencia en CPU).
- Opciones de despliegue: el repositorio incluye `rightsize_pointer.py` como cargador específico basado en `transformers` + `peft`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo estos motores no encajan directamente.
- Latencia y throughput: no disponibles. La naturaleza de un solo forward pass sobre prompts de hasta 3.072 tokens sugiere latencias bajas, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unionai/rightsize-decision-qwen3-1.7b-flyte-only | 1.700 M (base) + LoRA | 3.072 tokens | Pointer network sobre Qwen3 para sizing de pods | Apache 2.0 | Hugging Face |
| Modelo de decisión completo de RightSize Bench | no disponible | no disponible | Sizing sobre todas las familias de pods | no disponible | Referenciado en la model card |
| Qwen/Qwen3-1.7B (base) | 1.700 M | no disponible en la información | LLM generativo de propósito general | no disponible en la información | Hugging Face |

No se han identificado en la información disponible otros modelos públicos especializados en sizing de recursos de Kubernetes comparables directamente.

## Limitaciones y advertencias

- El modelo solo se entrenó con pods de Flyte; su rendimiento en jobs genéricos es sensiblemente peor (43,6 frente a 17,1 de regret en test) y se degrada aún más en familias no vistas.
- El prompt debe respetar exactamente el formato del autor: el bloque de opciones y la línea de respuesta final deben mantenerse, porque las cabezas localizan las opciones por su offset desde el final.
- Los prompts de más de 3.072 tokens se truncan por la izquierda, lo que puede eliminar información relevante del código o del histórico.
- Solo admite inglés en los prompts.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí puede producir peticiones inválidas o inseguras si el pod spec de entrada es atípico.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene sus propias condiciones que conviene revisar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por terceros.
- No se documentan sesgos lingüísticos ni de otro tipo; al no ser un modelo generativo, los sesgos se manifestarían en las políticas de asignación de recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unionai/rightsize-decision-qwen3-1.7b-flyte-only
- Dataset RightSize Bench: https://huggingface.co/datasets/unionai/rightsize-bench
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del código de inferencia y entrenamiento: https://github.com/unionai-oss/model-factory/tree/main/model-factory-resource-tuner
- Sitio de UnionAI: https://www.unionai.ai/
