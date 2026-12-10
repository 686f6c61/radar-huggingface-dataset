# Tonic/halo-kernel-w-sft-v2

## Resumen

halo-kernel-w-sft-v2 es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Lo desarrolla el usuario Tonic en el marco de la White Circle Halo Competition (pista ft-hf), una competicion centrada en la generacion y evaluacion de kernels. El adaptador se entrena sobre el conjunto de trayectorias verificadas Tonic/halo-kernel-traj-v2, que contiene 1955 filas generadas por un modelo profesor y validadas de forma procedimental.

El modelo no es un modelo fundacional autonomo: es un adaptador PEFT que debe cargarse junto con los pesos del modelo base Qwen3-4B-Instruct-2507 (licencia Apache-2.0). Su proposito es especializar un modelo de 4 mil millones de parametros en la resolucion de tareas de kernel dentro del entorno de la competicion, no en conversacion general.

Es relevante ahora porque ilustra un patron habitual en competiciones de IA: adaptar un modelo pequeno y abierto mediante LoRA sobre trayectorias verificadas para una tarea acotada. El repositorio ocupa 2,9 GB y se distribuye en formato safetensors con la libreria peft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 64 sobre el modelo Qwen3-4B-Instruct-2507. El entrenamiento se realizo con la herramienta Halo sobre una GPU RTX 4090 en Daytona, durante 2 epocas, con tasa de aprendizaje 1e-4 y semilla por defecto. El conjunto de datos es Tonic/halo-kernel-traj-v2 (sft.jsonl), con 1955 filas de trayectorias generadas por un profesor y verificadas de forma procedimental, lo que reduce el ruido de etiquetas en comparacion con datos puramente sinteticos sin validacion.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La innovacion principal es el uso de trayectorias verificadas procedimentalmente como senal de supervision para una tarea de kernel, junto con el empaquetado del adaptador para evaluacion mediante el script de la competicion (`competition.eval_kernel_api`).

## Capacidades

- Generacion de codigo orientada a tareas de kernel dentro del entorno de la competicion Halo.
- Razonamiento multi-paso sobre trayectorias de resolucion de problemas, heredado del ajuste sobre trayectorias.
- Especializacion en el formato y las convenciones del benchmark de la competicion (pista ft-hf).
- Capacidades generales de instruccion y conversacion heredadas del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion en la competicion Halo: el adaptador se carga con el script oficial (`python -m competition.eval_kernel_api --adapter Tonic/halo-kernel-w-sft-v2 --holdout 4 --seed 64122`) para medir su rendimiento en el holdout de kernels, que es su proposito declarado.
- Generacion de kernels en entornos de investigacion: sirve como punto de partida para estudiar como el SFT sobre trayectorias verificadas afecta a la calidad del codigo generado en tareas de kernel.
- Reproduccion de experimentos de ajuste: al documentarse rango, epocas, tasa de aprendizaje y dataset, permite reproducir el entrenamiento y comparar variantes.
- Base para nuevos adaptadores: el adaptador puede servir como inicializacion para fine-tuning adicional en tareas relacionadas con kernels o codigo de bajo nivel.
- Analisis de datos de entrenamiento: combinado con Tonic/halo-kernel-traj-v2, permite inspeccionar que tipo de trayectorias produce mejor generalizacion en el holdout.
- Prototipado de asistentes de codigo especializados: integrado en un pipeline con el modelo base, puede emplearse para sugerir soluciones en dominios acotados donde se haya validado su comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia el comando de evaluacion de la competicion, sin cifras de MMLU, HumanEval, GSM8K ni metricas propias del holdout.

## Requisitos de hardware

- El adaptador LoRA en si ocupa 2,9 GB en disco; la VRAM necesaria depende del modelo base Qwen3-4B-Instruct-2507.
- Para el modelo base de 4B en precision completa se estiman del orden de 8-9 GB de VRAM; en cuantizacion de 8 bits, alrededor de 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones orientativas, no confirmadas en la informacion disponible).
- GPU recomendadas: RTX 4090 (usada en el entrenamiento segun la model card), A100 o H100 para mayor throughput; cabe en GPUs de consumo con suficiente VRAM.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con transformers y peft; el soporte en vLLM, llama.cpp, Ollama o TGI no esta documentado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| halo-kernel-w-sft-v2 | 4B (base) + LoRA | no disponible | apache-2.0 | safetensors (PEFT) | Adaptador especializado en kernels para la competicion Halo |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible | apache-2.0 | safetensors | Modelo base sin especializar; capacidades generales |
| Otros adaptadores de la competicion Halo | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion sobre variantes comparables |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin el modelo base Qwen3-4B-Instruct-2507 no es utilizable.
- El entrenamiento se limita a 1955 filas y 2 epocas, lo que puede provocar sobreajuste al formato de la competicion y escasa generalizacion fuera de ella.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni comportamiento en idiomas distintos del usado en el entrenamiento.
- La licencia Apache-2.0 se aplica al modelo base; la model card no aclara si el adaptador hereda exactamente las mismas condiciones, por lo que conviene verificar antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes, sin validacion externa de la comunidad.
- No se documentan limitaciones de contexto, cuantizacion ni compatibilidad con frameworks de inferencia, lo que dificulta planificar un despliegue en produccion.
- El uso previsto es la competicion; emplearlo en produccion fuera de ese ambito requiere una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de trayectorias: https://huggingface.co/datasets/Tonic/halo-kernel-traj-v2
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; los resultados disponibles corresponden a entidades no relacionadas (Tonic App, agua tonica) y se descartan.
