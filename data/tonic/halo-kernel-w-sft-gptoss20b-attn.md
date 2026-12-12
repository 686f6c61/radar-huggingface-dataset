# Tonic/halo-kernel-w-sft-gptoss20b-attn

## Resumen

halo-kernel-w-sft-gptoss20b-attn es un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base openai/gpt-oss-20b. Lo desarrolla el usuario Tonic en el contexto de la White Circle Halo Competition (pista ft-hf, con fecha de corte el 10 de diciembre de 2026), un certamen orientado a la generacion y optimizacion de kernels. El adaptador se ha entrenado sobre 1955 filas verificadas del dataset Tonic/halo-kernel-traj-v2 (fichero sft.jsonl), con rango LoRA r=64, tasa de aprendizaje 1e-4, una epoca y el modelo base cuantizado en 4 bits NF4. El entrenamiento se realizo en una RTX 4090 en Daytona.

El modelo no es un modelo fundacional autonomo, sino un adaptador PEFT que debe cargarse junto con openai/gpt-oss-20b. Su proposito es especializar el modelo base en la escritura de kernels (kernel-writer), es decir, en la generacion de codigo de bajo nivel para GPU. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha es limitada por la escasez de informacion publicada: el autor no ha documentado idiomas, benchmarks ni resultados de evaluacion, y la model card indica que el entrenamiento y la evaluacion estaban en curso en el momento de la ultima actualizacion (12 de diciembre de 2026). Los resultados de la competicion se publicarian de forma automatica desde el repositorio Tonic/halo-demo-v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer openai/gpt-oss-20b; rango r=64 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base gpt-oss-20b tiene 20 000 millones) |
| Parametros activos | no disponible (gpt-oss-20b es un modelo MoE; el numero de parametros activos del adaptador no se especifica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | base entrenado en 4-bit NF4; cuantizaciones de inferencia no documentadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye mediante PEFT/LoRA sobre openai/gpt-oss-20b, un modelo de mezcla de expertos (MoE) de 20 000 millones de parametros desarrollado por OpenAI. El ajuste se realizo con el script scripts/training/sft.py del proyecto Halo, con rango LoRA r=64, tasa de aprendizaje 1e-4, una epoca y el modelo base cargado en cuantizacion 4-bit NF4 para reducir el consumo de memoria durante el entrenamiento. El dataset de ajuste son 1955 filas verificadas de Tonic/halo-kernel-traj-v2 (sft.jsonl), orientadas a la generacion de kernels.

No se documentan en la informacion disponible la composicion detallada del dataset, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas adicionales como RLHF o DPO. El entrenamiento se ejecuto en una unica GPU RTX 4090 en Daytona. El sufijo "attn" en el nombre del repositorio sugiere una variante centrada en atencion, aunque su significado exacto no se detalla en la model card.

## Capacidades

- Generacion de codigo de bajo nivel orientado a kernels de GPU, especialidad declarada del adaptador (kernel-writer).
- Razonamiento y generacion de texto heredados del modelo base openai/gpt-oss-20b.
- Soporte de tool calling y function calling: no documentado para este adaptador; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no documentadas para este adaptador.

## Casos de uso

- Generacion de kernels CUDA/Triton: el adaptador se ha ajustado especificamente sobre trayectorias de escritura de kernels, por lo que puede emplearse para producir implementaciones de bajo nivel a partir de una especificacion funcional.
- Optimizacion de kernels existentes: puede utilizarse para reescribir o refinar kernels con el objetivo de mejorar su rendimiento, aprovechando el entrenamiento sobre trayectorias verificadas.
- Experimentacion en competiciones de codigo: su proposito original es la White Circle Halo Competition, por lo que encaja en entornos de evaluacion automatizada de generacion de kernels.
- Investigacion sobre fine-tuning eficiente: sirve como ejemplo practico de SFT con LoRA r=64 sobre un modelo MoE de 20 000 millones en una sola GPU consumer (RTX 4090) con cuantizacion 4-bit NF4.
- Prototipado de pipelines de generacion de codigo: puede integrarse como adaptador sobre gpt-oss-20b en flujos que requieran generacion de codigo tecnico especializado.
- Estudio de adaptadores PEFT especializados: util para comparar el efecto de un ajuste SFT pequeno (1955 filas) frente al modelo base en tareas de codigo de sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el entrenamiento y la evaluacion estaban en curso y que los resultados se actualizarian automaticamente desde Tonic/halo-demo-v1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base gpt-oss-20b requiere cuantizacion para caber en GPUs consumer.
- GPU recomendadas: el entrenamiento se realizo en una RTX 4090, lo que indica que el ajuste LoRA con base en 4-bit NF4 es viable en una GPU consumer de 24 GB.
- Cabe en GPU consumer: el entrenamiento si (RTX 4090); los requisitos de inferencia del modelo base completo no se detallan.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse junto con openai/gpt-oss-20b mediante la libreria peft; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| halo-kernel-w-sft-gptoss20b-attn | Adaptador LoRA sobre gpt-oss-20b (20 000 M) | no disponible | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (modelo base) | 20 000 M (MoE) | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma competicion en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar openai/gpt-oss-20b como base.
- No hay resultados de evaluacion publicados; el rendimiento real en tareas de generacion de kernels no esta verificado de forma independiente.
- El dataset de ajuste es pequeno (1955 filas) y de un unico dominio (trayectorias de kernels), lo que puede limitar la generalizacion fuera de esa tarea.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma especificas del adaptador; se heredan los del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base openai/gpt-oss-20b deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card indica evaluacion en curso: conviene tratar los resultados como provisionales.
- El significado del sufijo "attn" y las posibles variantes de atencion no estan documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-gptoss20b-attn
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de ajuste: https://huggingface.co/datasets/Tonic/halo-kernel-traj-v2
- Resultados de la competicion: https://huggingface.co/Tonic/halo-demo-v1
