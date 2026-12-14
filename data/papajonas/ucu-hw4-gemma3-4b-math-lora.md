# PapaJonas/ucu-hw4-gemma3-4b-math-lora

## Resumen

`PapaJonas/ucu-hw4-gemma3-4b-math-lora` es un adaptador LoRA (QLoRA) publicado por el usuario PapaJonas sobre el modelo base `google/gemma-3-4b-it`. El adaptador está especializado en la resolución de problemas de matemáticas escolares en ucraniano, empleando una estrategia de program-of-thought: el modelo aprende a generar código Python intermedio que verifica el resultado antes de emitir la respuesta final.

El entrenamiento se realizó mediante QLoRA con `r=16` y `lora_alpha=32` durante 2 épocas, sobre un conjunto de 2322 ejemplos: 1122 soluciones verificadas destiladas de `Qwen/Qwen3-4B` y 1200 problemas sintéticos verificados por código, dirigidos específicamente a nueve habilidades consideradas débiles en el modelo base. El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador en formato safetensors, no el modelo completo.

La relevancia del proyecto es acotada: se trata de un trabajo académico (identificado como `hw4` en el nombre) con 32 descargas y sin licencia declarada, orientado a un nicho muy concreto (matemáticas de escuela en ucraniano). No obstante, ilustra bien el patrón de adaptación de un modelo pequeño (4B) con LoRA para una tarea y un idioma específicos, usando verificación por ejecución de código como señal de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 4B) con adaptador LoRA sobre capas lineales |
| Parametros totales | No disponible para el adaptador; modelo base `google/gemma-3-4b-it` con aproximadamente 4 000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | QLoRA (cuantizacion durante entrenamiento); no se especifican formatos de inferencia publicados |
| Idiomas soportados | Ucraniano (entrenamiento); el modelo base es multilingue |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA (r) | 16 |
| lora_alpha | 32 |
| Epocas de entrenamiento | 2 |
| Tamano del repositorio | 0,2 GB |
| Modelo base | google/gemma-3-4b-it |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only de aproximadamente 4 000 millones de parametros con capacidad de instrucciones. El autor no detalla sobre que modulos exactos se insertan las matrices LoRA ni la configuracion de `target_modules`, pero el uso de PEFT con `r=16` y `lora_alpha=32` (ratio alpha/r = 2) es una configuracion estandar para adaptacion de bajo rango.

El dataset de entrenamiento consta de 2322 ejemplos en ucraniano: 1122 soluciones verificadas destiladas de `Qwen/Qwen3-4B` y 1200 problemas sinteticos verificados por ejecucion de codigo, disenados para cubrir nueve habilidades debiles identificadas previamente. La innovacion metodologica principal es el uso de program-of-thought: el modelo aprende a producir codigo Python como paso intermedio, lo que permite verificar automaticamente la correccion de la solucion durante la generacion del dataset sintetico. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Resolucion de problemas de matematicas escolares en ucraniano, con enfasis en nueve habilidades especificas identificadas como debiles.
- Generacion de codigo Python intermedio como parte del razonamiento (program-of-thought) para verificar calculos.
- Uso de herramienta Python (Python tool rate de 0,288 en validacion), es decir, el modelo invoca ejecucion de codigo en aproximadamente el 29 % de las tareas.
- Razonamiento matematico multi-paso con verificacion por ejecucion.
- Capacidades heredadas del modelo base Gemma 3 4B IT: generacion de texto, instrucciones, vision (segun el modelo base), aunque no se documenta su preservacion tras el ajuste.
- Capacidades multilingues limitadas al modelo base; el ajuste esta orientado a ucraniano.

## Casos de uso

- Tutoria de matematicas escolares en ucraniano: el adaptador puede resolver problemas de primaria y secundaria generando pasos intermedios y verificando el resultado mediante codigo Python, lo que reduce errores aritmeticos frente a la generacion directa.
- Generacion de conjuntos de ejercicios con solucion verificada: dado que el modelo produce codigo ejecutable, se puede usar para crear bancos de problemas con respuestas comprobadas automaticamente.
- Evaluacion de modelos matematicos en ucraniano: sirve como referencia de ajuste fino para comparar con modelos base o con otras estrategias de prompting en el mismo idioma.
- Prototipado de asistentes educativos de bajo coste: al ser un adaptador sobre un modelo de 4B, puede desplegarse en hardware modesto para demos de tutoria matematica.
- Investigacion en destilacion y verificacion por codigo: el pipeline (destilacion desde Qwen3-4B + sintesis verificada por ejecucion) es replicable para otros idiomas o dominios.
- Filtrado y anotacion de problemas matematicos: el modelo puede clasificar o resolver problemas en ucraniano como parte de un pipeline de curacion de datos educativos.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card corresponden al split de validacion (`val_split`, 306 tareas) y comparan una variante denominada `Gemma3_SFT_Full` (no queda claro si es el adaptador o un ajuste completo):

| Modelo | Precision validacion | Precision habilidades debiles (9) | Precision otras habilidades (20) | Tasa de uso de herramienta Python |
|---|---|---|---|---|
| Gemma3_SFT_Full | 0,9608 | 1,0000 | 0,9447 | 0,288 |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,2 GB; el modelo base Gemma 3 4B requiere aproximadamente 8-9 GB en fp16, 5-6 GB en int8 y 3-4 GB en cuantizacion de 4 bits (estimaciones estandar para 4B, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o mas para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100 o H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas segun cuantizacion.
- Opciones de despliegue: PEFT + transformers para cargar el adaptador sobre el modelo base; llama.cpp/Ollama requeririan fusionar el adaptador y convertir a GGUF; vLLM y TGI admiten adaptadores LoRA con soporte de multi-LoRA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ucu-hw4-gemma3-4b-math-lora | ~4B (base) + LoRA r=16 | No disponible | Matemáticas escolares en ucraniano, program-of-thought | No disponible | Hugging Face (32 descargas) |
| google/gemma-3-4b-it | ~4B | No disponible en la informacion | Modelo base de instrucciones multilingue | Gemma Terms of Use (segun modelo base) | Hugging Face |
| Qwen/Qwen3-4B | ~4B | No disponible en la informacion | Modelo generalista, usado como profesor en la destilacion | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la unica metrica publicada es la precision de validacion del propio adaptador.

## Limitaciones y advertencias

- El ajuste esta orientado exclusivamente a matematicas escolares en ucraniano; su rendimiento en otros dominios o idiomas probablemente se degrade respecto al modelo base.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; ademas, el modelo base Gemma 3 tiene sus propias condiciones de uso que se heredan.
- El autor no documenta sesgos, riesgos de alucinacion ni evaluaciones de robustez fuera del split de validacion.
- La metrica de validacion (306 tareas) es reducida y no se acompana de intervalos de confianza ni de evaluaciones en conjuntos externos.
- La tasa de uso de herramienta Python (0,288) implica que en aproximadamente el 71 % de las tareas el modelo no invoca ejecucion de codigo, por lo que la verificacion automatica no siempre ocurre.
- El repositorio contiene solo el adaptador; es necesario descargar el modelo base `google/gemma-3-4b-it` para su uso.
- El identificador `hw4` sugiere un trabajo academico sin mantenimiento previsto; 32 descargas y 0 likes indican adopcion minima.
- No se documenta la configuracion exacta de `target_modules` ni los hiperparametros completos, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/PapaJonas/ucu-hw4-gemma3-4b-math-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor citado: https://huggingface.co/Qwen/Qwen3-4B
- Libreria PEFT: https://huggingface.co/docs/peft
