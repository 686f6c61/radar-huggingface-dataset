# prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated

## Resumen

Inkling-2-Mini-pi-adapted-abliterated es un checkpoint multimodal de tipo image-text-to-text publicado por prithivMLmods. Se construye fusionando el adaptador LoRA `harness-hub/Inkling-2-Mini-pi-adapted` (r = 32, alpha = 64, dropout 0, aplicado a las proyecciones de atencion `q`, `k`, `v` y `o` del modelo de lenguaje) sobre el modelo base `thinkingmachines/Inkling-2-Mini` y aplicando despues una ablacion de la direccion de rechazo (abliteration). El resultado es un checkpoint autonomo que no requiere soporte de LoRA en tiempo de ejecucion y que conserva numericas NVFP4 y MXFP8.

El adaptador original se entreno durante 100 pasos con aprendizaje por refuerzo AsyncGRPO en TRL, sobre entornos sandbox de Harbor y tareas de programacion y ciberseguridad del dataset `harness-hub/UltraTerminal`. Su objetivo era servir como backbone del agente de programacion **pi** con esfuerzo de razonamiento alto (ventana de contexto de 131k tokens y hasta 32k tokens de salida por turno). La variante abliterated modifica el comportamiento de rechazo respecto al base y al adaptador estandar.

El modelo tiene 26.388.646.440 parametros totales (~26,4 mil millones), un unico shard de pesos de 19,5 GB y un repositorio de 20,2 GB, e incorpora pesos de Multi-Token Prediction (MTP) para el framework de decodificacion especulativa **dspark**. Es relevante para quienes necesitan un modelo multimodal con capacidad agentica y tool calling en produccion, sin censura por defecto, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos (MoE) segun tags; soporte de Multi-Token Prediction (MTP) para decodificacion especulativa dspark |
| Parametros totales | 26.388.646.440 (~26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.000 tokens (131k), hasta 32.000 tokens de salida por turno |
| Tipos de cuantizacion | NVFP4, MXFP8 (numericas soportadas); version GGUF disponible en repo aparte; tag `8-bit` y `modelopt` |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shard unico de 19,5 GB), mtp.safetensors (636 MB), tokenizer.json, chat_template.jinja |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini`, un transformer multimodal con atencion estandar (proyecciones `q`, `k`, `v`, `o`) y tag de arquitectura MoE. Sobre el se fusiona un adaptador LoRA de rango 32 y alpha 64, sin dropout, entrenado con AsyncGRPO (variante asincrona de GRPO) en TRL durante 100 pasos sobre entornos sandbox de Harbor y tareas de codigo y ciberseguridad del dataset `UltraTerminal`. El adaptador buscaba optimizar el modelo como backbone del agente **pi** con esfuerzo de razonamiento alto. Tras la fusion se aplico abliteration, una tecnica que identifica y elimina la direccion de activacion asociada al rechazo, alterando el comportamiento del modelo ante peticiones que el base rechazaria.

La innovacion tecnica mas destacable es la integracion de pesos MTP (`mtp.safetensors`) compatibles con el drafter de decodificacion especulativa `Inkling-2-Mini-dspark`, que acelera la generacion prediciendo varios tokens por paso. El checkpoint conserva soporte para numericas de baja precision NVFP4 y MXFP8, lo que permite servirlo cuantizado sin necesidad de un runtime que soporte LoRA. No se detalla en la informacion disponible la composicion exacta del dataset de preentrenamiento del modelo base ni si hubo fases adicionales de RLHF o DPO mas alla del AsyncGRPO del adaptador.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento de varios pasos con esfuerzo configurable (modo `high` documentado).
- Comprension de imagenes y texto (pipeline image-text-to-text, con `processor_config.json` para el procesador multimodal).
- Generacion de codigo y resolucion de tareas de ingenieria de software (entrenado sobre UltraTerminal y SWE-bench Pro).
- Tareas de ciberseguridad y operaciones en terminal (entornos Harbor).
- Tool calling / function calling y uso de herramientas en entornos sandbox.
- Comportamiento agentico como backbone del agente de programacion **pi**.
- Decodificacion especulativa mediante MTP y el drafter dspark.
- Comportamiento sin censura (abliterated): el modelo no aplica el rechazo tipico del base ante ciertas peticiones.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Agente de programacion autonomo: el modelo puede operar como backbone de un agente tipo pi con 131k tokens de contexto, ejecutando tareas de varios pasos sobre repositorios y terminales, con reduccion documentada de llamadas a herramientas (22% en Terminal-Bench 2.1 y 33% en SWE-bench Pro hard 51 en el adaptador sin abliterar).
- Automatizacion de tareas de terminal y DevOps: entrenado sobre UltraTerminal y entornos Harbor, es adecuado para pipelines que requieren interpretar salidas de shell, diagnosticar errores y aplicar parches, con hasta 32k tokens de salida por turno.
- Analisis de imagenes tecnicas: al ser image-text-to-text, puede procesar capturas de pantalla, diagramas o imagenes de errores junto a texto para tareas de soporte y documentacion.
- Investigacion en seguridad ofensiva y defensiva: su entrenamiento en tareas de ciberseguridad y su naturaleza abliterated lo hacen util para pruebas de penetracion controladas y analisis de vulnerabilidades en entornos autorizados.
- Evaluacion de robustez y alineacion: sirve como referencia para estudiar el efecto de la ablacion de rechazo comparandolo con el base y el adaptador original en benchmarks de seguridad.
- Servicio de inferencia de baja latencia: gracias a los pesos MTP y al drafter dspark, mas las numericas NVFP4/MXFP8, puede desplegarse con decodificacion especulativa para reducir latencia en produccion.
- Generacion de codigo en pipelines de CI/CD: con tool calling y contexto largo, puede integrarse en revisiones automatizadas de pull requests y generacion de tests.

## Benchmarks y rendimiento

Los datos disponibles corresponden al adaptador sin abliterar sobre el modelo base, medidos bajo el agente pi con esfuerzo `high`. No se han reevaluado sobre este checkpoint fusionado y abliterado.

| Benchmark | Base | Adaptador pi (high) |
|---|---|---|
| Terminal-Bench 2.1 avg@3 (limite 1 h) | 44,2% | 56,9% |
| Terminal-Bench 2.1 pass@3 (limite 1 h) | 56,2% | 70,8% |
| Reduccion de llamadas a herramientas (Terminal-Bench 2.1) | — | 22% |
| Reduccion de llamadas a herramientas (SWE-bench Pro hard 51) | — | 33% |
| Reduccion de tokens de salida en tareas resueltas | — | 38% (Terminal-Bench 2.1) y 40% (SWE-bench Pro) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa: aproximadamente 40-53 GB para 26,4 mil millones de parametros en BF16/FP16 (2 bytes por parametro), mas overhead de KV cache para contexto de 131k.
- Cuantizacion NVFP4 o MXFP8 reduce el peso a aproximadamente 13-20 GB, permitiendo despliegue en GPUs de 24 GB con contexto reducido.
- Version GGUF disponible en `prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated-GGUF` para llama.cpp y Ollama.
- GPU recomendadas: A100 80 GB o H100 para contexto completo de 131k en BF16; RTX 4090 (24 GB) viable con cuantizacion y contexto moderado; multiples GPUs para servir en alta concurrencia.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), vLLM, llama.cpp y Ollama mediante GGUF, y runtime compatible con NVFP4/MXFP8 para las numericas cuantizadas.
- Latencia y throughput: no disponible; la decodificacion especulativa con MTP y dspark esta pensada para reducir la latencia frente a decodificacion autoregresiva estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted-abliterated (este) | 26,4 mil millones | 131k | Apache 2.0 | Multimodal, MoE, abliterated, MTP/dspark |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Modelo base sin adaptador ni ablacion; rechazo estandar |
| harness-hub/Inkling-2-Mini-pi-adapted (adaptador) | adaptador LoRA sobre base | 131k | no disponible | Requiere runtime con soporte LoRA; sin ablacion |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria fuera de la familia Inkling-2-Mini en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion de rechazo elimina salvaguardas del modelo base; puede generar contenido que el base rechazaria, con implicaciones legales y eticas en produccion.
- Los benchmarks citados se midieron sobre el adaptador sin abliterar y no se han reevaluado en este checkpoint, por lo que el rendimiento real puede diferir.
- Solo soporta ingles de forma declarada; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de codigo y ciberseguridad donde los errores pueden ser criticos.
- El contexto de 131k tokens requiere VRAM elevada y puede degradar la calidad en los extremos de la ventana.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated debe evaluarse frente a las politicas de la organizacion y la legislacion aplicable.
- La ficha del autor advierte de que el adaptador se entreno solo 100 pasos, lo que limita la magnitud de la mejora frente al base.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated
- Version GGUF: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador original: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/UltraTerminal
- Licencia Apache 2.0: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/apache-2.0.md
