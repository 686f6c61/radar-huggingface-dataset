# Tonic/halo-kernel-w-sft-v2-merged

## Resumen

halo-kernel-w-sft-v2-merged es un ajuste fino (fine-tuning) completo del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario Tonic en Hugging Face. Se trata de la fusión de un adaptador LoRA (`Tonic/halo-kernel-w-sft-v2`, subcarpeta `final`) sobre los pesos base del modelo Qwen3-4B-Instruct-2507, generando un artefacto de modelo completo listo para inferencia con transformers. El adaptador fue entrenado con el framework Halo sobre trayectorias verificadas de escritura de kernels (`Tonic/halo-kernel-traj-v2`).

El modelo fue producido para la White Circle Halo Competition (pista `ft-hf`, modelo base Qwen/Qwen3-4B-Instruct-2507, fecha de corte 10 de diciembre de 2026), con @Josephrp como lider de equipo. Su proposito es la generacion de codigo especializado en la escritura de kernels, un dominio tecnico muy concreto dentro de la programacion de bajo nivel y computacion en GPU.

Con 4.022.468.096 parametros y un tamano de repositorio de 8,1 GB, es un modelo de 4B parametros en formato safetensors, licenciado bajo Apache 2.0. Su relevancia radica en que demuestra un caso de especializacion vertical mediante SFT sobre trayectorias verificadas, manteniendo la base instruct de Qwen3. La evaluacion publicada compara la perplejidad frente a su ancestro (1,1123 vs 1,1079, ratio 1,0039), lo que indica un comportamiento muy cercano al modelo base en esa metrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros. Sobre esta base se aplico un ajuste fino supervisado (SFT) mediante un adaptador LoRA entrenado con Halo sobre trayectorias verificadas de escritura de kernels (`Tonic/halo-kernel-traj-v2`). Posteriormente, el adaptador se fusiono en los pesos base usando el script `competition/daytona_materialize.py merge` en el entorno Daytona, produciendo un modelo completo sin dependencia del adaptador en tiempo de inferencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el uso de trayectorias verificadas (verificadas como correctas) como senal de entrenamiento para una tarea tecnica especifica, lo que permite especializar un modelo instruct generalista en la generacion de kernels sin reentrenar desde cero.

## Capacidades

- Generacion de texto conversacional, heredada de la base Qwen3-4B-Instruct-2507.
- Escritura de kernels: capacidad central del ajuste fino, entrenada sobre trayectorias verificadas de codigo de bajo nivel.
- Razonamiento y generacion de codigo general, segun las capacidades del modelo base.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (thinking mode, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de kernels para GPU: el modelo puede producir codigo de kernel especializado a partir de descripciones, aprovechando el entrenamiento sobre trayectorias verificadas de escritura de kernels.
- Optimizacion de codigo de bajo nivel: util para reescribir o mejorar rutinas computacionales intensivas, dado su enfoque en kernels.
- Asistente de desarrollo en entornos de computacion cientifica: puede ayudar a redactar rutinas de calculo paralelo y operaciones matriciales.
- Prototipado rapido de operadores personalizados: adecuado para generar borradores de kernels que luego se validan manualmente.
- Educacion tecnica: como herramienta de apoyo para explicar y generar ejemplos de codigo de kernels en contextos de formacion.
- Investigacion en especializacion de modelos: sirve como caso de estudio de SFT sobre trayectorias verificadas para dominios tecnicos concretos.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la perplejidad (ppl) en comparacion con el modelo ancestro:

| Metrica | Este modelo | Ancestro (Qwen3-4B-Instruct-2507) | Ratio |
|---|---|---|---|
| Perplejidad (ppl) | 1,1123 | 1,1079 | 1,0039 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: aproximadamente 4-5 GB de VRAM.
- En cuantizacion de 4 bits: aproximadamente 2,5-3 GB de VRAM (estimacion segun tamano, no confirmada para este modelo).
- GPU recomendadas: A100, H100 para produccion; RTX 4090, RTX 3090 y GPUs consumer de 8-16 GB para inferencia en cuantizacion.
- Cabe en GPU consumer: si, especialmente en cuantizacion de 4 u 8 bits en tarjetas de 8 GB o mas.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles; vLLM, llama.cpp y Ollama no confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| halo-kernel-w-sft-v2-merged | 4,02B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | Apache 2.0 | Hugging Face |
| Otros fine-tunes de Qwen3-4B | no disponible | no disponible | variable | Hugging Face |

La comparativa detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia solido es el modelo base Qwen3-4B-Instruct-2507, del que este modelo deriva directamente.

## Limitaciones y advertencias

- Es un ajuste fino especializado en escritura de kernels; su rendimiento en tareas generales puede diferir del modelo base y no se ha documentado.
- La perplejidad es ligeramente superior a la del ancestro (ratio 1,0039), lo que sugiere un posible pequeno deterioro en la modelizacion general.
- Riesgo de alucinacion en la generacion de codigo de kernels: el codigo generado debe validarse y compilarse antes de usarse en produccion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni limitaciones de contexto.
- Aunque la licencia es Apache 2.0 (permite uso comercial), deben respetarse las condiciones de la licencia del modelo base Qwen3-4B-Instruct-2507.
- Modelo de nicho con muy pocas descargas (1026) y un solo like; no hay evidencia de validacion independiente fuera del contexto de la competicion.
- No se han publicado datos sobre tool calling, agentes ni capacidades multilingues, por lo que no deben asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-v2-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Adaptador LoRA de origen: https://huggingface.co/Tonic/halo-kernel-w-sft-v2
- Dataset de trayectorias: https://huggingface.co/Tonic/halo-kernel-traj-v2
- Demo de resultados: https://huggingface.co/Tonic/halo-demo-v1
- White Circle Halo Competition: no disponible
