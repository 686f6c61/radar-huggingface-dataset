# sameerkharel/3D-RepairCritic-4B-v1.0

## Resumen

3D-RepairCritic-4B-v1.0 es un ajuste fino (fine-tune) del modelo base unsloth/Qwen3.5-4B, publicado por el usuario sameerkharel en Hugging Face el 25 de diciembre de 2026. El modelo está orientado a la evaluacion critica de reparaciones de geometria 3D: dada una escena o malla 3D con defectos, el modelo actua como critico para determinar si una reparacion propuesta es correcta. Se distribuye en formato PEFT (adaptadores LoRA sobre el modelo base) y ocupa 1,3 GB en el repositorio.

El autor marca explicitamente esta version como un checkpoint intermedio archivado, entrenado a 512 px de resolucion y sin rebalanceo de escenas limpias, superado por una version posterior (3D-RepairCritic-4B-v2.0-GSPO) que reporta entre un 94,2 % y un 100,0 % de F1 con un 0,0 % de falsos positivos. La v1.0 se conserva unicamente para reproducibilidad de ablaciones. Es relevante ahora como referencia tecnica para quienes investigan evaluacion automatica de reparaciones 3D o quieren reproducir la comparativa entre versiones, pero no como modelo recomendado para produccion.

Al tratarse de un adaptador PEFT sobre Qwen3.5-4B, hereda la arquitectura y el contexto del modelo base, aunque la model card no documenta detalles especificos de entrenamiento, datos ni hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; el artefacto es un adaptador PEFT/LoRA) |
| Parametros totales | "4B" segun la nomenclatura del modelo; no disponible el desglose exacto de parametros del adaptador |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT, libreria peft) |
| Modelo base | unsloth/Qwen3.5-4B |
| Tamano del repositorio | 1,3 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante PEFT (adaptadores LoRA) sobre unsloth/Qwen3.5-4B, un modelo de la familia Qwen3.5 de 4 mil millones de parametros. No se documenta en la informacion disponible la arquitectura interna concreta de Qwen3.5-4B (atencion, capas, contexto), ni el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o similares.

La unica informacion de entrenamiento disponible es la que aparece en el aviso del autor: la version v1.0 se entreno a 512 px de resolucion y sin rebalanceo de escenas limpias. El autor indica que esta configuracion fue superada por la version v2.0-GSPO, lo que sugiere que el entrenamiento de la v1.0 presentaba sesgos hacia ciertos tipos de escena y que la v2.0 corrigio ambos factores. No se dispone de mas detalles tecnicos sobre el proceso de entrenamiento.

## Capacidades

- Evaluacion critica de reparaciones de geometria 3D: el modelo esta entrenado para emitir juicios sobre si una reparacion propuesta a una escena o malla 3D es valida.
- Generacion de texto en formato de critica o evaluacion estructurada, segun el pipeline text-generation.
- El modelo hereda las capacidades genericas del Qwen3.5-4B subyacente, aunque la model card no las documenta de forma explicita.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Reproducibilidad de ablaciones en investigacion: este checkpoint esta pensado para reproducir la comparativa tecnica entre la v1.0 (512 px, sin rebalanceo) y la v2.0-GSPO. Se usaria como referencia en articulos o notebooks de investigacion que comparen configuraciones de entrenamiento.
- Investigacion en evaluacion automatica de reparacioens 3D: el modelo sirve como punto de partida para estudiar como un LLM ajustado puede actuar como critico de geometria 3D, por ejemplo en pipelines de generacion-reparacion-evaluacion.
- Entrenamiento de modelos criticos para 3D: equipos que desarrollen sistemas de QA sobre geometria 3D pueden usar esta arquitectura como referencia o baseline para sus propios ajustes.
- Docencia y analisis de errores: al estar archivado y documentado el cambio que lo supera, es un caso de estudio util sobre el impacto del rebalanceo de datos y la resolucion de entrada.
- Integracion en pipelines de investigacion con PEFT: los adaptadores LoRA se pueden cargar sobre Qwen3.5-4B para experimentos controlados, sin necesidad de redistribuir pesos completos.
- Generacion de criticas textuales sobre reparaciones en entornos de desarrollo 3D: en un flujo preproduccion, podria combinarse con herramientas de reconstruccion de escenas para emitir evaluaciones cualitativas.

Conviene senalar que, al tratarse de un checkpoint archivado y superado por la v2.0, no se recomienda para despliegues en produccion; los casos de uso listados son de investigacion o referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para la v1.0. La model card solo menciona las metricas de la version que la sustituye (v2.0-GSPO): entre un 94,2 % y un 100,0 % de F1 con un 0,0 % de falsos positivos. No hay numeros de MMLU, HumanEval, GSM8K ni de benchmarks 3D especificos para esta v1.0.

## Requisitos de hardware

- El repositorio pesa 1,3 GB y corresponde a adaptadores PEFT; para la inferencia hay que cargar tambien el modelo base unsloth/Qwen3.5-4B (pesos completos no incluidos en este repo).
- VRAM estimada para inferencia de un modelo de 4B: no disponible de forma especifica en la informacion proporcionada; en general, un 4B en bf16 requiere del orden de 8 a 10 GB de VRAM, y en cuantizaciones de 4 bits del orden de 3 a 4 GB, aunque estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponible. Un modelo de 4B cabe razonablemente en GPUs de consumo como la RTX 4090 y, en cuantizacion, en GPUs de 8 GB o inferiores, segun la estimacion generica anterior.
- Opciones de despliegue: al ser un adaptador PEFT sobre safetensors, la carga se hace con la libreria peft de Hugging Face; no se documentan integraciones probadas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| 3D-RepairCritic-4B-v1.0 | 4B (adaptador PEFT sobre Qwen3.5-4B) | no disponible | no disponible | apache-2.0 | Archivado, superado por v2.0 |
| 3D-RepairCritic-4B-v2.0-GSPO | 4B (previsiblemente mismo base Qwen3.5-4B) | no disponible | 94,2 %-100,0 % F1, 0,0 % falsos positivos | no disponible | Version vigente segun el autor |
| unsloth/Qwen3.5-4B (base) | 4B | no disponible | no disponible | no disponible | Modelo base |

Otros modelos comparables en la misma categoria (critica de reparacion 3D): no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint archivado: el propio autor lo marca como intermedio y superado por la v2.0-GSPO; no debe usarse en produccion.
- Entrenado a 512 px y sin rebalanceo de escenas limpias: esto implica un sesgo hacia ciertos tipos de escena y potenciales falsos positivos, precisamente lo que el autor indica haber corregido en la v2.0.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo generativo de lenguaje, persiste el riesgo de criticas plausibles pero incorrectas.
- Idiomas soportados no declarados: no se puede asumir un multilingue fiable mas alla del comportamiento heredado del modelo base.
- Restricciones de licencia: apache-2.0 para los adaptadores, pero conviene revisar la licencia del modelo base unsloth/Qwen3.5-4B, no disponible en esta ficha, antes de uso comercial.
- Capacidades tool calling y de agente no documentadas.
- Requiere cargar el modelo base ademas del adaptador, lo que complica el despliegue en entornos con restricciones de red o de disco.

## Enlaces

- [Hugging Face: sameerkharel/3D-RepairCritic-4B-v1.0](https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v1.0)
- [Hugging Face: sameerkharel/3D-RepairCritic-4B-v2.0-GSPO](https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO)
- [Hugging Face: unsloth/Qwen3.5-4B (modelo base)](https://huggingface.co/unsloth/Qwen3.5-4B)
