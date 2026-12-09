# unionai/rightsize-decision-qwen3-1.7b-job-only

## Resumen

RightSize decision model (`jev-pointer-k8s`) es un adaptador LoRA sobre el torso de Qwen3-1.7B, desarrollado por UnionAI, que resuelve un problema muy concreto de infraestructura: decidir la petición de recursos (memoria, CPU y GPU) de un pod de Kubernetes a partir del código de la tarea, su pod spec, sus entradas y el histórico de ejecuciones previas. No es un modelo generativo de propósito general, sino un clasificador de decisión que emite una elección por eje en un único forward pass.

El modelo forma parte de RightSize Bench (release k8s-2) y esta variante concreta es una ablación entrenada únicamente con pods de tipo Job, lo que la hace útil para comparar el efecto de restringir el dominio de entrenamiento frente al modelo completo. La arquitectura combina un torso Qwen3-1.7B sin cabeza de lenguaje, un adaptador LoRA de rango 16 sobre todas las proyecciones y cabezas pointer que puntúan las opciones escritas en el propio prompt comparando el hidden state del último token del prompt con el de cada opción.

Su relevancia práctica es directa: el sobredimensionamiento de peticiones en clústeres Kubernetes es una fuente habitual de coste y de baja utilización, y este modelo aprende a aproximar la petición más barata que sigue ejecutando correctamente cada pod, con una métrica de regret explícita frente a ese óptimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3) sin cabeza de lenguaje, con adaptador LoRA y cabezas pointer por eje |
| Parametros totales | 1.700 millones en el modelo base; el adaptador LoRA se distribuye como safetensors de 0,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.072 tokens (los prompts más largos se recortan por la izquierda) |
| Tipos de cuantizacion | no disponible (la model card solo menciona ejecución en fp32 y bf16) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) más `rightsize_pointer.py` y `rightsize_config.json` |

## Arquitectura y entrenamiento

El modelo parte del torso de Qwen/Qwen3-1.7B con la cabeza de lenguaje eliminada. Sobre él se aplica un adaptador LoRA de rango 16 y alpha 32 en todas las proyecciones. El prompt termina con el bloque de opciones de cada eje (memoria, CPU, GPU) y, para cada eje, una cabeza pointer compara el hidden state del último token del prompt con el hidden state del último token de cada opción mediante LayerNorm y proyecciones query/key de 2.048 a 256 dimensiones. Así el modelo puntúa candidatos que están escritos en su propio contexto, en lugar de generarlos.

Las temperaturas de calibración por eje se ajustaron sobre el split de validación: memoria 1,20, CPU 1,04 y GPU 0,99. La decodificación por defecto es la lectura cost-aware del paper (`scoring.decode`): no asigna GPU cuando P(none) supera el umbral ajustado y elige la celda de memoria con menor coste esperado bajo la distribución calibrada. Existe también una lectura argmax. El entrenamiento se realizó en bf16 sobre una GPU L4; la reproducibilidad del fichero de inferencia se verificó en fp32 sobre CPU, coincidiendo con la petición decodificada del entrenamiento en 6 de 6 prompts de validación. El repositorio `main` corresponde a la semilla 1, con las semillas 2 y 3 en las ramas `seed-2` y `seed-3`. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de RightSize Bench.

## Capacidades

- Clasificación de decisión multi-eje: emite simultáneamente petición de memoria, petición de CPU y asignación de GPU (o `none`) para un pod.
- Condicionamiento sobre contexto operativo: consume el código de la tarea, el pod spec, las entradas y el histórico de ejecuciones previas incluidos en el prompt.
- Puntuación de candidatos mediante pointer network: no genera texto libre, selecciona entre las opciones presentes en el contexto.
- Calibración por eje con temperaturas ajustadas en validación, lo que permite umbrales de decisión dependientes del coste.
- Dos modos de lectura: decodificación cost-aware (por defecto) y argmax, seleccionables mediante el parámetro `readout`.
- Capacidad multilingüe: no disponible; el modelo está declarado únicamente para inglés.
- Tool calling, agentes, visión, audio y modo thinking: no disponibles en esta variante.

## Casos de uso

- Ajuste automático de peticiones en pipelines de datos y jobs batch: el modelo recibe el código del job y su pod spec y devuelve memoria, CPU y GPU, lo que permite fijar `resources.requests` en los manifiestos generados sin intervención manual. Es adecuado porque su entrenamiento se restringe precisamente a pods de tipo Job.
- Política de admisión en clústeres multiusuario: integrado como webhook de admisión de Kubernetes, puede anotar o mutar las peticiones de recursos de los pods entrantes antes de que el scheduler los coloque, reduciendo el sobredimensionamiento sistemático.
- Detección de infrautilización y reducción de coste cloud: al aproximar la petición más barata que sigue ejecutando la tarea, sirve para auditar peticiones históricas sobredimensionadas y proponer valores alternativos con una métrica de regret medible.
- Comparación de estrategias de asignación en plataformas internas: al ser una ablación job-only, permite evaluar en producción si un modelo especializado en jobs supera a un modelo de dominio general para ese subconjunto de cargas.
- Planificación de capacidad en plataformas tipo Flyte: aunque entrenado solo con jobs, el modelo se evalúa también sobre tareas Flyte, por lo que puede usarse como referencia cruzada al estimar recursos de tareas orquestadas.
- Investigación sobre asignación de recursos con LLM: el adaptador y el script de inferencia permiten reproducir el experimento, cambiar el layout de prompt (manteniendo el bloque de opciones y la línea de respuesta final) y medir regret sobre RightSize Bench.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card. La métrica es regret medio (%) frente a la petición más barata que ejecuta correctamente cada pod.

| Lectura | Job, test | Job, unseen | Flyte, test | Flyte, unseen |
|---|---:|---:|---:|---:|
| `jev-pointer-k8s` (cost-aware) | 18,5 | 60,3 | 25,9 | 57,8 |
| `jev-pointer-k8s-argmax` | 35,4 | 79,5 | 48,0 | 84,6 |

La diferencia entre test y unseen es sustancial: el modelo generaliza razonablemente dentro de familias de tareas conocidas, pero el regret se multiplica por más de tres al enfrentarse a las siete familias reservadas del split unseen. La lectura cost-aware reduce el regret aproximadamente a la mitad respecto a argmax en todos los splits.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,2 GB; el torso Qwen3-1.7B en bf16 requiere del orden de 3,5 GB de VRAM, y en fp32 alrededor de 7 GB. No se han publicado cifras oficiales de consumo.
- GPU recomendadas: el entrenamiento se ejecutó en una NVIDIA L4. Para inferencia, cualquier GPU con al menos 8 GB de VRAM es suficiente en bf16; A100 y H100 no aportan ventaja relevante dado el tamaño del modelo y el carácter de un solo forward pass.
- GPU de consumo: cabe en RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 y superiores. En fp32 conviene disponer de 8 GB o más.
- Opciones de despliegue: el script oficial `rightsize_pointer.py` con PyTorch, Transformers, PEFT y safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y en la práctica no aplican porque el modelo no genera texto.
- Latencia y throughput: no disponibles de forma oficial. La model card solo indica que la decisión se toma en un único forward pass, lo que sitúa la latencia en el orden de milisegundos en GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Las alternativas naturales serían el modelo completo de RightSize (sin la restricción a jobs) y las otras ablaciones del mismo bench, pero sus especificaciones y resultados no están incluidos en la información disponible.

| Modelo | Parámetros | Contexto | Regret (Job, test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rightsize-decision-qwen3-1.7b-job-only | 1,7 B + LoRA | 3.072 | 18,5 | Apache 2.0 | Hugging Face |
| Modelo completo RightSize | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas genéricas de asignación de recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con pods de tipo Job; su uso sobre otros tipos de carga (servicios, daemonsets, statefulsets) queda fuera de su dominio de entrenamiento y no está validado.
- El regret en el split unseen (60,3 en jobs) indica una generalización limitada a familias de tareas no vistas; conviene monitorizar antes de confiar en él para cargas nuevas.
- El prompt debe respetar el layout exacto de entrenamiento: las cabezas localizan las opciones por su offset desde el final, de modo que alterar el bloque de opciones o la línea de respuesta final invalida la inferencia.
- Los prompts superiores a 3.072 tokens se recortan por la izquierda, con la consiguiente pérdida de información de contexto.
- Idioma: solo inglés declarado; no hay evidencia de funcionamiento con prompts en castellano.
- El modelo no genera explicaciones ni texto: devuelve una elección por eje, por lo que no es auditable por sí mismo y requiere logging externo de la decisión.
- Los resultados de benchmarks están marcados como no verificados por un tercero (`verified: false`) y proceden del propio autor.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3-1.7B conviene revisar las condiciones del modelo base.
- Riesgo de sesgo heredado del dataset RightSize Bench y de las políticas de asignación con las que se etiquetaron las ejecuciones de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unionai/rightsize-decision-qwen3-1.7b-job-only
- Dataset RightSize Bench: https://huggingface.co/datasets/unionai/rightsize-bench
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del proyecto (model-factory-resource-tuner): https://github.com/unionai-oss/model-factory/tree/main/model-factory-resource-tuner
- Sitio de UnionAI: https://www.unionai.ai/
