# unionai/rightsize-rl-qwen3-1.7b

## Resumen

RightSize `rl-pointer` es un adaptador LoRA sobre el torso de Qwen3-1.7B (sin la cabeza de lenguaje) entrenado para una tarea muy concreta: decidir las peticiones de recursos (memoria, CPU y GPU) de un pod de Kubernetes a partir del codigo de la tarea, su pod spec, sus entradas y el historial de ejecuciones previas. Lo publica unionai y se distribuye como un repositorio PEFT de unos 0,2 GB con licencia Apache 2.0. No es un modelo generativo de proposito general, sino un clasificador de decision que sustituye la generacion de texto por dos cabezas pointer que puntuan directamente las opciones escritas en el contexto.

La relevancia practica esta en el sobreaprovisionamiento de recursos en clusters: pedir de mas encarece la infraestructura y pedir de menos provoca OOMKills y desalojos. El modelo aborda el problema como una clasificacion tabular de tres ejes (memoria, CPU, GPU) resuelta en un unico forward pass, con un entrenamiento de refuerzo (GRPO) contra el simulador de costes del benchmark RightSize Bench, lo que permite optimizar directamente una metrica de coste (regret) en lugar de una perdida de lenguaje.

El modelo es pequeno (1.700 millones de parametros en el torso congelado, mas un adaptador LoRA de rango 16), lo que lo hace desplegable en una sola GPU consumer o incluso en CPU en fp32. Su alcance esta deliberadamente acotado: solo ingles, solo la tarea de dimensionado de recursos y con una degradacion notable fuera de las familias de tareas vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-1.7B) sin cabeza de lenguaje, con adaptador LoRA y dos cabezas pointer |
| Parametros totales | 1,7 mil millones (torso base); adaptador LoRA de rango 16 sobre todas las proyecciones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.072 tokens (los prompts mas largos se recortan por la izquierda) |
| Tipos de cuantizacion | no disponible (el autor no publica cuantizaciones; el adaptador se distribuye en safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), mas `rightsize_pointer.py` y `rightsize_config.json` en el repo |
| Modelo base | Qwen/Qwen3-1.7B |
| Tamano del repositorio | 0,2 GB |
| Pipeline declarado | text-classification |
| Dataset de entrenamiento/evaluacion | unionai/rightsize-bench (release k8s-2) |

## Arquitectura y entrenamiento

El modelo parte del torso de Qwen3-1.7B con la cabeza de lenguaje eliminada y un adaptador LoRA (rank 16, alpha 32, aplicado a todas las proyecciones) que lee el prompt. El prompt termina con el bloque de opciones de cada eje (memoria, CPU, GPU). Para cada eje, una cabeza pointer compara el estado oculto del ultimo token del prompt con el estado oculto del ultimo token de cada opcion mediante LayerNorm y proyecciones query/key de 2.048 a 256 dimensiones, de modo que el modelo puntua los candidatos que aparecen literalmente en su contexto en lugar de generarlos token a token. Las temperaturas de calibracion por eje se ajustaron en el split de validacion (memoria 5,00, CPU 5,00, GPU 5,00).

El entrenamiento se realizo con group-relative policy optimization (GRPO) contra el simulador de costes del benchmark RightSize Bench, muestreando grupos de 16 peticiones conjuntas desde un unico forward pass. El repositorio `main` corresponde a la semilla 1; las ramas `seed-2` y `seed-3` contienen los otros dos entrenamientos. La innovacion tecnica principal es el acoplamiento de un pointer network sobre un LLM congelado con un bucle de RL que optimiza directamente el regret de coste, junto con dos modos de lectura: argmax (menor regret en validacion) y decoded, el modo coste-consciente del paper que descarta GPU cuando P(none) supera un umbral calibrado y elige la celda de memoria de menor coste esperado bajo la distribucion calibrada. La inferencia en fp32 sobre CPU reprodujo la peticion argmax del entrenamiento en 6 de 6 prompts de validacion (el entrenamiento uso bf16 sobre una L4).

## Capacidades

- Clasificacion de decision multi-eje: selecciona memoria, CPU y GPU (o `none`) para un pod de Kubernetes en un unico forward pass.
- Lectura de contexto estructurado: consume codigo de la tarea, pod spec, entradas e historial de ejecuciones previas.
- Puntuacion de opciones por pointer: no genera texto libre, puntua candidatos escritos en el prompt, lo que reduce el riesgo de salidas malformadas.
- Dos modos de lectura: argmax y decoded (coste-consciente).
- Salida estructurada directa, por ejemplo `{"memory": "1.5Gi", "cpu": "1", "gpu": "none"}`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingue: solo ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Dimensionado automatico de pods en produccion: dado el codigo y el pod spec de una tarea, el modelo propone requests de memoria, CPU y GPU en una sola pasada, lo que permite integrarlo en un admission controller o en un webhook que ajuste las peticiones antes del despliegue.
- Reduccion de coste en clusters con sobreaprovisionamiento: el modo decoded elige la celda de memoria de menor coste esperado bajo la distribucion calibrada y descarta GPU cuando la probabilidad de `none` supera el umbral, lo que ataca directamente el gasto por recursos ociosos.
- Prevencion de OOMKills en pipelines de datos: al incorporar el historial de ejecuciones previas en el prompt, el modelo puede ajustar la memoria de tareas con picos conocidos y evitar desalojos.
- Planificacion de capacidad para nuevas tareas: para tareas sin historial, el modelo infiere una peticion razonable a partir del codigo y del pod spec, util como valor inicial antes de recoger metricas reales.
- Integracion en plataformas de orquestacion tipo Flyte o Kubernetes Jobs: el benchmark cubre ambas configuraciones (`flyte_tasks` y `jobs`), de modo que el modelo puede desplegarse como servicio de recomendacion dentro de la plataforma.
- Analisis de politicas de recursos y simulacion de costes: al devolver una peticion concreta por tarea, permite comparar politicas de asignacion (por ejemplo, fijas frente a adaptativas) sobre un conjunto de tareas historicas y medir el regret resultante.
- Investigacion en RL aplicado a infraestructura: el repositorio sirve como referencia reproducible de pointer networks sobre LLM con GRPO para problemas de decision discreta.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (regret medio en porcentaje frente a la peticion mas barata que ejecuta cada pod; valores no verificados de forma independiente):

| Lectura | Job, test | Job, unseen | Flyte, test | Flyte, unseen |
|---|---:|---:|---:|---:|
| `rl-pointer` | 19,6 | 43,6 | 19,3 | 44,6 |
| `rl-pointer-argmax` | 13,51 | 50,94 | 13,57 | 50,68 |

El split `test` contiene tareas nuevas de familias conocidas; el split `unseen` contiene siete familias retenidas. La lectura argmax mejora el regret en test (13,5 frente a 19,6 en Job y 13,57 frente a 19,26 en Flyte) pero empeora claramente en unseen (50,94 frente a 43,58 en Job y 50,68 frente a 44,64 en Flyte). No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada: el torso de 1,7 mil millones de parametros ocupa aproximadamente 3,4 GB en fp16/bf16 y unos 6,8 GB en fp32, mas el pequeno adaptador LoRA y las cabezas pointer. En la practica cabe en GPUs con 8 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; el autor entreno en una NVIDIA L4. Para lotes grandes, A100 o H100 aportan margen.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: el repo proporciona `rightsize_pointer.py` con `RightSizePointer.from_pretrained`, pensado para cargarse con `transformers`, `peft` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo no encaja en esos servidores de inferencia de forma directa.
- Latencia y throughput: no disponibles de forma publicada. La inferencia de validacion se ejecuto en fp32 sobre CPU; el entrenamiento uso bf16 sobre una L4.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un adaptador especializado en una unica tarea de decision de infraestructura, por lo que las alternativas habituales serian heuristicas de dimensionado (por ejemplo, Vertical Pod Autoscaler en modo recomendacion), reglas fijas por equipo o modelos de regresion tabular, pero no se han publicado datos comparativos en la informacion disponible.

| Modelo | Parametros | Contexto | Tarea | Licencia | Datos comparativos |
|---|---|---|---|---|---|
| rightsize-rl-qwen3-1.7b | 1,7 mil millones (torso) + LoRA | 3.072 tokens | Dimensionado de recursos en Kubernetes | Apache 2.0 | regret 13,5-50,9 segun split y lectura |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance muy restringido: solo resuelve la tarea de dimensionado de recursos de pods; no es un modelo de proposito general y no debe usarse para generacion de texto, codigo o conversacion.
- Degradacion fuera de distribucion: el regret en el split `unseen` (43,6-50,9) es mas del doble que en `test` (13,5-19,6), lo que indica poca generalizacion a familias de tareas no vistas.
- Solo ingles: el prompt y las opciones estan en ingles; no se ha evaluado su comportamiento en otros idiomas.
- Dependencia estricta del formato del prompt: las cabezas localizan las opciones por su offset desde el final, de modo que el bloque de opciones y la linea de respuesta final deben mantenerse identicos al formato de `resource_tuner/bench_all/prompting.py`. Cualquier cambio de formato invalida el modelo.
- Recorte de contexto: los prompts de mas de 3.072 tokens se truncan por la izquierda, lo que puede eliminar informacion relevante del codigo o del historial.
- Riesgo de alucinacion estructural bajo, pero riesgo de decision erronea real: una peticion demasiado baja puede provocar OOMKills y una demasiado alta encarece el cluster; se recomienda usar el modelo como recomendador con validacion humana o con margenes de seguridad.
- Sesgos: el modelo aprende de la distribucion de tareas y del simulador de costes de RightSize Bench (release k8s-2); puede heredar sesgos hacia las familias de tareas representadas en ese dataset.
- Resultados no verificados: las metricas del model-index estan marcadas como `verified: false` y proceden del propio autor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B tiene sus propios terminos, que conviene revisar antes de un despliegue en produccion.
- Madurez: el repositorio tiene cero descargas y cero likes en el momento de la consulta y fue creado en diciembre de 2026; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unionai/rightsize-rl-qwen3-1.7b
- Dataset RightSize Bench: https://huggingface.co/datasets/unionai/rightsize-bench
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del codigo (model-factory-resource-tuner): https://github.com/unionai-oss/model-factory/tree/main/model-factory-resource-tuner
- Web de UnionAI: https://www.unionai.ai/
