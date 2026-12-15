# zcheng256/OPSD-SDPO-v22-Qwen2.5-7B-LoRA

## Resumen

OPSD-SDPO-v22-Qwen2.5-7B-LoRA es un conjunto de adaptadores LoRA publicados por el usuario zcheng256 sobre el modelo base Qwen/Qwen2.5-7B-Instruct. El repositorio no contiene un modelo completo, sino ficheros de adaptadores PEFT (configuracion y pesos en safetensors) correspondientes a distintas semillas y pasos de entrenamiento (seed42, variantes A/B/C/D, pasos 0/25/50/75/100), acompanados de manifiestos y recibos de verificacion de hashes.

El proyecto forma parte de un flujo de entrenamiento mas amplio (denominado OPSD-SDPO-v22) cuyos estados completos de estudiante, profesor, optimizador, RNG, scheduler y loader se alojan en un repositorio separado de checkpoints. La relevancia de este repositorio es acotada: se trata de artefactos de investigacion experimental, no de un modelo listo para produccion, y el propio autor advierte de que la finalizacion de los LoRA no implica que la restauracion o la eficacia hayan sido probadas.

Al estar construido sobre Qwen2.5-7B-Instruct, hereda las caracteristicas del modelo base (arquitectura transformer de 7.000 millones de parametros, contexto largo, soporte multilingue y de tool calling), pero la informacion disponible no documenta cambios especificos en dichas capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct) con adaptadores LoRA (PEFT) |
| Parametros totales | 7.000 millones en el modelo base; parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (los adaptadores se publican en FP32 segun la model card) |
| Idiomas soportados | No disponibles (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT: adapter_config.json y adapter_model.safetensors) |

## Arquitectura y entrenamiento

El artefacto publicado son adaptadores LoRA de bajo rango que se aplican sobre el modelo base Qwen/Qwen2.5-7B-Instruct (revision a09a35458c702b33eeacc393d103063234e8bc28). La model card indica que se publican los ficheros originales en FP32 de adapter_config.json y adapter_model.safetensors para las variantes A/B/C/D en los pasos 0/25/50/75/100, con las variantes A/B en los pasos 25/50/75/100 subidas primero. Cada par de adaptadores incluye un LORA_MANIFEST.json y un recibo de verificacion publico de hash y longitud (LORA_VERIFIED.json).

El entrenamiento se enmarca en un proceso denominado OPSD-SDPO-v22 (posiblemente una combinacion de destilacion on-policy y optimizacion directa de preferencias, aunque la informacion disponible no lo confirma). Los estados completos de recuperacion (estudiante, profesor, optimizador, RNG, scheduler y loader) se alojan en el repositorio zcheng256/OPSD-SDPO-v22-Qwen2.5-7B-checkpoints. No se han publicado ejemplos de entrenamiento, entradas de rollout, logs ni credenciales. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen2.5-7B-Instruct.
- Generacion de codigo y matematicas: heredadas del modelo base.
- Soporte de tool calling / function calling: heredado del modelo base.
- Capacidades multilingues: heredadas del modelo base (no se detallan idiomas en la informacion disponible).
- Capacidades especificas del adaptador: no disponibles; la model card no documenta mejoras ni comportamientos concretos introducidos por el LoRA.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en destilacion y optimizacion de preferencias: el repositorio permite reproducir o auditar adaptadores LoRA intermedios (pasos 25/50/75/100) de un experimento OPSD-SDPO, comparando variantes A/B/C/D y verificando integridad mediante los recibos de hash.
- Analisis de trayectorias de entrenamiento: al disponer de adaptadores en distintos pasos, se puede estudiar como evolucionan los pesos del LoRA a lo largo del entrenamiento y correlacionarlo con metricas del modelo base.
- Evaluacion comparativa de adaptadores: cargando el modelo base en la revision indicada y aplicando cada adaptador, se pueden comparar respuestas entre variantes para validar la eficacia del entrenamiento (aunque el autor advierte de que no se ha probado).
- Reproduccion de experimentos academicos: util para grupos que quieran replicar el pipeline de entrenamiento sobre Qwen2.5-7B-Instruct con LoRA en FP32.
- Integracion en pipelines PEFT: los adaptadores se pueden cargar con la libreria peft sobre el modelo base para tareas de generacion de texto, codigo o tool calling heredadas de Qwen2.5-7B-Instruct, siempre que se valide su comportamiento.
- Auditoria de artefactos de IA: los manifiestos y recibos de verificacion permiten comprobar la integridad de los pesos publicados en entornos de investigacion con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-7B-Instruct en FP16 requiere aproximadamente 14-16 GB de VRAM; en cuantizacion de 4 bits, alrededor de 4-6 GB. Los adaptadores LoRA en FP32 anaden una cantidad reducida de memoria (no cuantificada en la informacion disponible).
- GPU recomendadas: A100, H100 o RTX 4090 para el modelo base en precision completa; GPUs consumer de 8-12 GB para versiones cuantizadas del modelo base.
- Cabe en consumer GPU: si, el modelo base cuantizado a 4 bits cabe en GPUs como RTX 3060/4060 de 8-12 GB; en FP16 requiere GPUs de 16 GB o superiores.
- Opciones de despliegue: la libreria peft para cargar los adaptadores; el modelo base puede servirse con vLLM, llama.cpp, Ollama o TGI (no se documentan configuraciones especificas para los adaptadores).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OPSD-SDPO-v22-Qwen2.5-7B-LoRA (este) | 7B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en la informacion | Apache 2.0 | Hugging Face (modelo base oficial) |
| Adaptadores LoRA de terceros sobre Qwen2.5-7B | 7B (base) + LoRA | No disponible | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que la finalizacion de los LoRA no implica que la restauracion completa del estado de entrenamiento ni la eficacia del adaptador hayan sido probadas.
- No se han publicado ejemplos de entrenamiento, entradas de rollout, logs ni credenciales, lo que limita la reproducibilidad y la auditoria del proceso.
- El repositorio tiene 0 descargas y 1 like, lo que sugiere que no ha sido validado por la comunidad.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma especificas del adaptador; estos riesgos son los heredados del modelo base Qwen2.5-7B-Instruct.
- Aunque la licencia es Apache 2.0, el uso comercial de un adaptador no validado experimentalmente conlleva riesgo; se recomienda evaluar su comportamiento antes de cualquier despliegue en produccion.
- El tamano del repositorio (162,6 GB) es inusualmente grande para adaptadores LoRA, lo que sugiere la presencia de artefactos adicionales no detallados en la model card.
- La carga requiere especificar explicitamente la revision a09a35458c702b33eeacc393d103063234e8bc28 del modelo base; usar otra revision puede provocar incompatibilidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zcheng256/OPSD-SDPO-v22-Qwen2.5-7B-LoRA
- Repositorio de checkpoints completos: https://huggingface.co/zcheng256/OPSD-SDPO-v22-Qwen2.5-7B-checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
