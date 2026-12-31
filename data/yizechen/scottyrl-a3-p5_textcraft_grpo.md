# yizechen/scottyrl-a3-p5_textcraft_grpo

## Resumen

`scottyrl-a3-p5_textcraft_grpo` es un adaptador LoRA de rango 32 publicado por el usuario `yizechen` sobre el modelo base `Qwen/Qwen3.5-4B`. No es un modelo completo, sino un conjunto de pesos diferenciales (formato PEFT/safetensors) que se aplica al modelo base para especializarlo en la tarea TextCraft-Synth, un entorno de agentes orientado a la composicion de recetas a partir de objetos en Minecraft.

El adaptador se ha entrenado con el framework scottyrl en el contexto del curso 11-768 (AI Agents, CMU), correspondiente a la asignatura Assignment 3, y se ha exportado desde un entorno gestionado (tinker://model_793f8841/v50) en el paso de entrenamiento v50. El nombre del run, `p5_textcraft_grpo`, sugiere el uso de GRPO (Group Relative Policy Optimization) como metodo de ajuste, si bien la model card no detalla hiperparametros ni datos de entrenamiento.

Su relevancia es limitada fuera del ambito academico: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no declara licencia ni idiomas y no incluye resultados de evaluacion publicados. Resulta util como ejemplo reproducible de un flujo de ajuste LoRA con GRPO sobre Qwen3.5 para tareas de agentes con tool calling, y como artefacto evaluable mediante vLLM y LoRA dinámico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador de rango 32; el base Qwen3.5-4B tiene ~4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 0.2 GB, formato PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 (`max_lora_rank 32` en el comando de vLLM) aplicado sobre `Qwen/Qwen3.5-4B`. La libreria declarada es `peft` y el framework de entrenamiento es `scottyrl`, con exportacion desde `tinker://model_793f8841/v50`. El tag `lora` y el sufijo `_grpo` del run apuntan a un ajuste con GRPO, tecnica de optimizacion por politica con grupos de muestras tipica en ajuste de agentes y razonamiento, aunque la model card no aporta detalles sobre el numero de pasos, el tamaño de los grupos, la tasa de aprendizaje ni la composicion del dataset.

El commit registrado es `88d1b1fa2aea58938d6d251847ce5559c4ac6558` y la configuracion del run se referencia como `configs/p5_textcraft_grpo.yaml`. No se indica el numero de tokens de entrenamiento, ni si se aplico RLHF, DPO o filtrado de datos adicional. No se documentan innovaciones tecnicas propias del adaptador mas alla del procedimiento de exportacion desde tinker y su evaluacion con LoRA dinamico servido por vLLM.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredadas del base Qwen3.5-4B (no documentadas en la model card).
- Ejecucion de tareas de agente orientadas a TextCraft-Synth, segun el nombre del run y el script de evaluacion `scripts/evaluate_checkpoint.py`.
- Soporte de tool calling y razonamiento multi-paso presumiblemente heredado del base, aunque no confirmado en la informacion proporcionada.
- Compatibilidad con servidores compatibles con la API OpenAI a traves de vLLM (`--enable-lora`, `--lora-modules a3=...`).
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Evaluacion academica de agentes: el adaptador se sirve con vLLM como modulo LoRA adicional (`--lora-modules a3=yizechen/scottyrl-a3-p5_textcraft_grpo`) y se consulta con `scripts/evaluate_checkpoint.py` sobre las particiones de validacion `medium` y `hard` de TextCraft-Synth con `k=4`. Es el caso de uso previsto por el autor y el unico documentado.
- Reproduccion de experimentos de GRPO: el tag `grpo` y la referencia a `configs/p5_textcraft_grpo.yaml` permiten reproducir un pipeline de ajuste por politica de grupos sobre un modelo de 4B.
- Servido multi-adaptador: vLLM permite cargar varios adaptadores sobre el mismo Qwen3.5-4B con `--max-lora-rank 32`, lo que facilita comparar distintas politicas (por ejemplo, `a3` frente a otros checkpoints) sin duplicar el modelo base.
- Investigacion sobre composicion jerarquica de objetos: TextCraft-Synth exige planificar pasos para obtener objetos intermedios; el adaptador sirve como linea base concreta en ese dominio de planificacion.
- Estudios de bajo rango (LoRA rank 32) en modelos de 4B: util para analizar cuantos parametros activos hacen falta para especializar un modelo en una tarea de agentes, aunque no se publican cifras de rendimiento.
- Integracion en pipelines de evaluacion automatizados: el comando mostrado en la model card es directamente ejecutable en CI sobre un servidor vLLM local, lo que permite validar checkpoints de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente describe el procedimiento de evaluacion (vLLM + `evaluate_checkpoint.py` sobre TextCraft-Synth, splits `medium` y `hard`, `k=4`) sin incluir metricas obtenidas.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende del base Qwen3.5-4B. Un modelo de 4B en fp16 requiere del orden de 8-10 GB incluyendo pesos y cache KV, aunque no se confirma en la documentacion.
- GPU recomendadas: no especificadas. El procedimiento muestra se ejecuta con vLLM, que habitualmente requiere GPU con compute capability 8.0 o superior (A100, H100, L40S, RTX 3090/4090 soportadas segun version).
- Compatibilidad con GPU de consumo: no confirmada; la evaluacion indicada usa vLLM y no se menciona soporte GGUF ni llama.cpp para el adaptador.
- Opciones de despliegue: vLLM con LoRA dinamico (`vllm serve Qwen/Qwen3.5-4B --enable-lora --max-lora-rank 32 --lora-modules a3=...`). No se documentan alternativas como Ollama, llama.cpp o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han publicado datos de rendimiento ni modelos comparables en la informacion proporcionada; se trata de un adaptador academico de un curso (11-768, CMU) sin benchmarks ni licencia declarados.

## Limitaciones y advertencias

- No se informa de la licencia del adaptador, lo que impide determinar condiciones de uso comercial; el uso esta sujeto, en cualquier caso, a la licencia del base Qwen/Qwen3.5-4B.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-31, por lo que no existe validacion comunitaria.
- No hay datos de evaluacion publicados: no se puede conocer el rendimiento en TextCraft-Synth ni en tareas generales.
- La especializacion es muy estrecha (agente sobre TextCraft-Synth); aplicar el adaptador a tareas generales puede degradar el comportamiento del modelo base.
- Se heredan los sesgos y el riesgo de alucinacion del base Qwen3.5-4B, no documentados en la ficha.
- La model card no especifica idiomas, longitud de contexto efectiva ni cuantizaciones probadas.
- El adaptador requiere servir el modelo base junto con los pesos LoRA; no es autonomo.
- Entrenado en un entorno gestionado (tinker) sin publicar el dataset ni los hiperparametros completos, lo que dificulta la reproduccion exacta.

## Enlaces

- Hugging Face: https://huggingface.co/yizechen/scottyrl-a3-p5_textcraft_grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Ningun otro enlace (papers, blogs, repos, demos) figura en la informacion proporcionada.
