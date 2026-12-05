# textclf/Qwen3.5-397B-A17B-TQ-4bit

## Resumen

Qwen3.5-397B-A17B-TQ-4bit es una version cuantizada a 4 bits del modelo multimodal Qwen3.5-397B-A17B, desarrollado originalmente por el equipo Qwen (Alibaba). La cuantizacion la firma textclf y utiliza CQ, el esquema de cuantizacion de ThousandML que no requiere datos de calibracion. El modelo base es un mixture of experts (MoE) multimodal con 397.000 millones de parametros totales y 17.000 millones activos por token, disenado para tareas de generacion de texto, razonamiento, codigo y comprension de imagenes.

La relevancia de esta ficha esta en que reduce el peso del modelo original lo suficiente como para servirlo en un nodo multi-GPU de 4 aceleradores mediante pipeline parallelism en vLLM, manteniendo en 16 bits los componentes sensibles (embeddings, normas, routers, capa de salida y codificador visual). Ademas, incorpora soporte para adaptadores GCMP, la alternativa de ThousandML a LoRA, que permite ajuste fino sobre la base cuantizada congelada.

El repositorio ocupa 216,6 GB y declara licencia Apache 2.0, heredada del modelo original. Es una opcion orientada a despliegues de inferencia a gran escala y a experimentacion con ajuste fino eficiente en parametros sobre un MoE multimodal de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture of experts (MoE) multimodal; tarea image-text-to-text |
| Parametros totales | 397.000 millones (modelo base); el Hub reporta 7.808.206.832 en este repo porque cuenta los tensores empaquetados a 4 bits, no los pesos originales |
| Parametros activos | 17.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CQ 4-bit (sin datos de calibracion); capas lineales y expertos enrutados a 4 bits; embeddings, normas, routers, capa de salida y codificador visual en 16 bits; matrices con error superior a -22 dB (NMSE) se mantienen en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); componentes compilados CQ y GCMP bajo licencia de Training Factory |
| Formato de pesos | safetensors (libreria transformers; plugin CQ para vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con enrutamiento por token: de los 397.000 millones de parametros totales solo se activan 17.000 millones por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamano. Es multimodal, con un codificador visual que procesa imagenes y las integra en el flujo de texto (pipeline image-text-to-text). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus ni las etapas de RLHF o DPO aplicadas al modelo original en la informacion proporcionada.

La innovacion de esta version es el esquema CQ de ThousandML: cuantiza a 4 bits las capas lineales, incluidos todos los expertos enrutados, sin necesidad de datos de calibracion, y verifica cada matriz tras la cuantizacion, degradando automaticamente a 16 bits aquellas cuyo error normalizado supera el umbral de -22 dB. Sobre esa base congelada se pueden entrenar adaptadores GCMP, que segun el autor entrenan muchos menos parametros que LoRA y permiten servir multiples adaptadores en un mismo servidor vLLM, seleccionandolos por nombre en cada peticion.

## Capacidades

- Generacion de texto y razonamiento multi-turno sobre el modelo base Qwen3.5.
- Comprension de imagenes y respuesta en formato image-text-to-text, gracias al codificador visual conservado en 16 bits.
- Generacion de codigo y matematicas, capacidades heredadas del modelo base (sin datos de benchmark especificos en la informacion disponible).
- Servido mediante API compatible con OpenAI en vLLM, con soporte de chat completions.
- Ajuste fino con adaptadores GCMP sobre la base cuantizada, con datos en JSONL (texto plano o mensajes de chat).
- Servicio multi-adaptador: un unico servidor vLLM puede atender varios adaptadores GCMP y enrutar cada peticion por nombre.
- Despliegue con pipeline parallelism en vLLM (no soporta tensor parallelism en el esquema CQ).
- Soporte de entrenamiento repartido entre GPUs con la opcion `--split-model`.
- No se dispone de informacion sobre tool calling, modo thinking, audio ni otras capacidades especiales en la documentacion proporcionada.

## Casos de uso

- Inferencia multimodal a escala en un nodo de 4 GPU: el modelo se sirve con `--pipeline-parallel-size 4` en vLLM usando la imagen Docker de ThousandML, lo que permite desplegar un MoE de 397.000 millones sin disponer de un unico acelerador con memoria suficiente.
- Asistentes sobre documentos con imagenes: al conservar el codificador visual en 16 bits, el modelo puede recibir capturas, diagramas o paginas escaneadas junto al texto y responder de forma integrada en el mismo pipeline image-text-to-text.
- Ajuste fino por dominio con GCMP: un equipo puede entrenar adaptadores sobre la base 4-bit con `training/train.py` y datos JSONL, manteniendo la base congelada y evitando duplicar los 216,6 GB por cada caso de uso.
- Plataforma multi-cliente con adaptadores: servir un unico modelo base y varios adaptadores GCMP simultaneamente, seleccionando el adaptador por peticion, es adecuado para productos que necesitan personalizacion por cliente sin replicar el modelo.
- Generacion de codigo asistida en pipelines internos: la API compatible con OpenAI permite integrar el modelo en herramientas de desarrollo y flujos de CI/CD mediante llamadas HTTP estandar.
- Investigacion en cuantizacion: el esquema CQ sin calibracion y la verificacion por matriz con umbral de -22 dB NMSE lo convierten en un banco de pruebas para estudiar la degradacion de calidad en MoE multimodales.
- Prototipado en WSL2: la documentacion incluye soporte para Windows con WSL2 mediante `VLLM_WSL2_ENABLE_PIN_MEMORY=1`, util para equipos que desarrollan en estaciones Windows con GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 216,6 GB en disco; el modelo no cabe en una sola GPU segun la propia model card, por lo que se necesita un nodo multi-GPU con memoria agregada suficiente para los pesos mas las cachés de inferencia.
- El esquema CQ soporta pipeline parallelism en vLLM pero no tensor parallelism; el numero de GPUs debe fijarse con `--pipeline-parallel-size`.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el volumen de pesos, se requiere un nodo con varias GPUs de datacenter (tipo A100 o H100) y memoria agregada superior a los 216,6 GB.
- GPU de consumo: no cabe en una GPU consumer individual; el despliegue esta pensado para nodos multi-GPU.
- Opciones de despliegue: vLLM con el plugin CQ (imagen Docker `thousandml/cq:4bit-main` o Training Factory instalado); en Windows con WSL2 se anade `VLLM_WSL2_ENABLE_PIN_MEMORY=1`. No se mencionan llama.cpp, Ollama ni TGI.
- Ajuste fino: Training Factory con `--split-model` reparte las capas entre todas las GPUs visibles; las GPUs se turnan, por lo que no es mas rapido que usar una sola GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen3.5-397B-A17B-TQ-4bit (este) | 397B (7,8B reportados por el Hub en tensores empaquetados) | 17B | no disponible | Texto e imagen | Apache 2.0 | safetensors 4-bit CQ |
| Qwen/Qwen3.5-397B-A17B (base) | 397B | 17B | no disponible | Texto e imagen | Apache 2.0 | safetensors 16-bit |
| Otros MoE multimodales de escala comparable | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion principal es con el modelo base sin cuantizar: esta version reduce el almacenamiento a 216,6 GB y permite servir con pipeline parallelism en 4 GPU, a cambio de una perdida de precision controlada por el umbral de -22 dB NMSE y de la dependencia del plugin CQ de ThousandML. No se dispone de datos de benchmarks para comparar el rendimiento numerico frente al base ni frente a alternativas de otros autores.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision; el autor la acota con un umbral de error de -22 dB NMSE por matriz, pero no se publican evaluaciones de calidad frente al modelo de 16 bits.
- El recuento de parametros del Hub (7.808.206.832) no refleja el tamano real del modelo: son tensores empaquetados a 4 bits, lo que puede confundir a herramientas que dimensionan infraestructura a partir de ese dato.
- Dependencia de un plugin propietario: los kernels nativos de CQ y GCMP requieren una verificacion de licencia de ThousandML, gratuita durante el acceso temprano pero con condiciones que pueden cambiar.
- El soporte de vLLM para CQ no incluye tensor parallelism, solo pipeline parallelism; esto limita las topologias de despliegue y obliga a repartir capas por GPU.
- El ajuste fino con `--split-model` no acelera el entrenamiento: las GPUs se turnan, por lo que la velocidad no supera la de una sola GPU.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la documentacion proporcionada.
- No se dispone de informacion sobre idiomas soportados; el rendimiento fuera de los idiomas principales del modelo base no esta documentado en esta ficha.
- La licencia Apache 2.0 cubre los pesos, pero Training Factory y sus componentes compilados tienen una licencia propia que debe revisarse antes de un uso comercial del pipeline de ajuste fino.
- El modelo no cabe en una GPU individual, lo que excluye despliegues en estaciones de trabajo con una sola tarjeta y encarece la infraestructura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/textclf/Qwen3.5-397B-A17B-TQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Training Factory (GitHub): https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Issues de soporte: https://github.com/thousandml/training-factory/issues
- Contacto: contact@thousandml.com
