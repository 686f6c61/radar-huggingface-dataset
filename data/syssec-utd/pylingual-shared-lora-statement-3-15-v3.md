# syssec-utd/pylingual-shared-lora-statement-3.15-v3

## Resumen

`syssec-utd/pylingual-shared-lora-statement-3.15-v3` es un adaptador LoRA entrenado sobre el backbone congelado `syssec-utd/pylingual-shared-statement-v3`, un modelo de la familia PyLingual orientado al análisis de sentencias (statements) del código fuente. El adaptador especializa el backbone universal para la sintaxis de Python 3.15 dentro de un estudio de arquitectura "shared-backbone + per-version LoRA", en el que un único modelo base se reutiliza para múltiples versiones del lenguaje y cada versión aporta únicamente un adaptador ligero. Lo desarrolla el grupo syssec-utd (aparentemente vinculado a la Universidad de Texas en Dallas, en el área de seguridad de sistemas).

El modelo no es un LLM generativo de propósito general, sino un componente especializado en el procesamiento de sentencias de código Python, probablemente para tareas de representación, clasificación o detección en el ámbito del análisis de seguridad y procedencia de código. El repositorio ocupa 3,4 GB e incluye tanto el checkpoint resumible (`last-checkpoint/`) como el adaptador final (`adapters/3.15/` junto con `family.json`).

La relevancia de esta ficha es limitada para el público general: se trata de un artefacto de investigación muy específico, sin descargas ni valoraciones, con licencia "other" y sin información pública sobre benchmarks, idiomas o pipeline. Los datos disponibles proceden exclusivamente de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64, alpha 128, dropout 0.05) sobre backbone transformer congelado `pylingual-shared-statement-v3` |
| Parametros totales | no disponible (el adaptador LoRA es una fracción del backbone; el tamaño del repo es 3,4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento en FP16; no se documentan cuantizaciones de inferencia) |
| Idiomas soportados | no disponible (el dominio es código Python 3.15, no lenguaje natural) |
| Licencia | other |
| Formato de pesos | no disponible (estructura de repo con `last-checkpoint/`, `adapters/3.15/` y `family.json`; formato de fichero no especificado) |

## Arquitectura y entrenamiento

El adaptador sigue el paradigma de bajo rango LoRA aplicado únicamente a las proyecciones `q` y `v` del backbone, con rank 64, alpha 128 y dropout 0.05. El backbone y el tokenizer permanecen congelados durante todo el entrenamiento, de modo que el adaptador aprende exclusivamente el ajuste necesario para la versión 3.15 del lenguaje. La configuración incluye enlaces de opcode vacíos (`opcode bindings {}`), lo que sugiere que el backbone opera sobre una representación intermedia de sentencias y que en esta versión no se han añadido mapeos específicos de opcodes.

El entrenamiento se realizó durante 2,0 épocas con batch efectivo de 72 (36 × 2 de acumulación), learning rate 2e-05, precisión FP16 y semilla 20261020. Los datos provienen del dataset `syssec-utd/pylingual-shared-encoded-v3`, partición `adapter/3.15/statement/train`, en una revisión concreta. El backbone referenciado está fijado a una revisión y a un `backbone_id` (hash) determinados, lo que garantiza reproducibilidad. El código de entrenamiento está en el repositorio de GitHub `quinntyx/pylingual`, rama `feat-shared-backbone-lora`, commit `368e29b9c9b02de8a3b383413683e938efe602dc`. No se documentan detalles sobre el volumen de tokens, la composición del dataset ni si hubo RLHF o DPO, algo esperable en un adaptador de este tipo.

## Capacidades

- Procesamiento de sentencias de código Python 3.15 sobre una representación compartida entre versiones del lenguaje.
- Especialización por versión mediante adaptadores intercambiables sin duplicar el backbone.
- Reutilización del tokenizer y del backbone originales sin modificaciones.
- Checkpoint resumible (`last-checkpoint/`) para reanudar entrenamientos interrumpidos.
- Metadatos de familia (`family.json`) para gestionar el adaptador dentro del ecosistema multi-versión.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües de lenguaje natural: no disponibles.

## Casos de uso

- Análisis de seguridad de código Python: el adaptador puede emplearse para representar sentencias de código 3.15 y alimentar clasificadores o detectores de patrones inseguros, aprovechando que el backbone está orientado a statements.
- Detección de procedencia o similitud de código: al compartir backbone entre versiones, permite comparar sentencias de 3.15 con las de otras versiones usando un mismo espacio de representación.
- Investigación en arquitecturas multi-versión: sirve como pieza de un estudio sobre "shared-backbone + per-version LoRA", permitiendo medir la degradación o ganancia al añadir una versión nueva sin reentrenar el modelo base.
- Clasificación de sentencias en pipelines de análisis estático: integrable como extractor de características para tareas downstream (etiquetado de sentencias, detección de construcciones obsoletas o nuevas en 3.15).
- Evaluación de robustez frente a cambios de sintaxis: útil para estudiar cómo afectan las novedades de Python 3.15 a un modelo entrenado sobre versiones anteriores.
- Reproducción de experimentos: el repo incluye checkpoint resumible, semilla y commit de código, lo que facilita replicar el entrenamiento en entornos de investigación.
- Fine-tuning incremental: al ser un adaptador LoRA, puede combinarse con otros adaptadores o servir de base para nuevas versiones del lenguaje sin tocar el backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador LoRA es ligero, pero el backbone congelado debe cargarse completo; el tamaño del repo (3,4 GB) incluye checkpoint y adaptador, no necesariamente el backbone.
- GPU recomendadas: no disponible. Depende del tamaño del backbone `pylingual-shared-statement-v3`, que no se documenta en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible; probablemente sí si el backbone es de tamaño moderado, pero no puede confirmarse.
- Opciones de despliegue: no documentadas. Al ser un adaptador LoRA sobre un backbone de Hugging Face, cabría esperar compatibilidad con `transformers` y `peft`, pero no se confirma en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la información proporcionada; la familia PyLingual de syssec-utd es un proyecto de investigación específico sin alternativas públicas documentadas en este contexto.

## Limitaciones y advertencias

- Licencia "other": no se especifican los términos exactos, por lo que el uso comercial requiere revisar el texto completo de la licencia antes de cualquier despliegue.
- Ámbito muy restringido: el adaptador está entrenado solo para sentencias de Python 3.15; su uso fuera de ese dominio no está validado.
- Sin datos de evaluación: no hay benchmarks, métricas ni comparaciones publicadas, lo que impide estimar su calidad objetiva.
- Sin información sobre sesgos: no se documentan sesgos conocidos, aunque al operar sobre código pueden heredar sesgos del dataset de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido generativo si el modelo solo produce representaciones; no obstante, no se especifica la tarea exacta, por lo que este punto queda sin confirmar.
- Idiomas: no se documenta soporte multilingüe; el dominio es código, no lenguaje natural.
- Reproducibilidad dependiente de revisiones: el adaptador está atado a revisiones concretas del backbone y del dataset; cambios en esas revisiones pueden romper la compatibilidad.
- Madurez: 0 descargas y 0 likes, creado y actualizado en noviembre de 2026, sin pipeline declarado; es un artefacto de investigación sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/syssec-utd/pylingual-shared-lora-statement-3.15-v3
- Backbone: https://huggingface.co/syssec-utd/pylingual-shared-statement-v3
- Dataset: https://huggingface.co/datasets/syssec-utd/pylingual-shared-encoded-v3
- Código: https://github.com/quinntyx/pylingual (rama `feat-shared-backbone-lora`, commit `368e29b9c9b02de8a3b383413683e938efe602dc`)
- Paper, blog o demo: no disponible
