# tinnel123/FEK-Agent

## Resumen

FEK-Agent-Qwen3.5-9B es un ajuste fino (fine-tune) multimodal del modelo Qwen/Qwen3.5-9B, publicado por el usuario tinnel123 bajo el nombre de proyecto "Factorizing Environmental Knowledge for Continual Learning Agents (FEK-Agent)". El modelo esta disenado para tareas de aprendizaje continuo en agentes multimodales, con soporte de entrada imagen-texto (pipeline `image-text-to-text`), y se distribuye como un checkpoint fusionado en BF16 junto con adaptadores LoRA por componente.

El repositorio incluye un checkpoint fusionado de 9B en cuantizacion BF16 (cuatro ficheros safetensors) que, segun la model card, reproduce un 84,07 % de precision global en las 6 suites de FEK-Bench V2.1 sin pistas (zero-hint), con `max_tokens=220` y `temperature=0.0`. Ademas, se publican tres adaptadores LoRA (`r=64`, `lora_alpha=128`, `lora_dropout=0.03`) sobre Qwen/Qwen3.5-9B para los componentes `spec1_inv`, `spec2_cf` y `joint`.

El modelo es relevante por su enfoque de factorizacion del conocimiento ambiental para agentes que aprenden de forma continua, un area emergente en la investigacion de agentes multimodales. Su licencia Apache 2.0 facilita el uso comercial, aunque la informacion publica disponible es muy limitada (0 descargas, 0 likes, sin paper ni demo enlazados) y no se han detallado la mayoria de las especificaciones tecnicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivado de Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9B (segun nombre del modelo y base Qwen3.5-9B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint fusionado); adaptadores LoRA en precision no especificada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 ficheros `model.safetensors-00001-of-00004` a `00004`); adaptadores LoRA |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-9B, un transformer multimodal de 9.000 millones de parametros, sobre el que se ha realizado un ajuste fino con adaptadores LoRA de rango 64 (`lora_alpha=128`, `lora_dropout=0.03`). El proyecto FEK-Agent propone factorizar el conocimiento ambiental en componentes separados (`spec1_inv`, `spec2_cf` y `joint`), lo que sugiere un esquema de aprendizaje continuo por modulos o especializaciones que se combinan en un checkpoint fusionado final.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas concretas mas alla de la mencionada factorizacion del conocimiento ambiental y el enfasis en aprendizaje continuo. El checkpoint fusionado se evalua con `temperature=0.0` y `max_tokens=220` sobre FEK-Bench V2.1, lo que indica un protocolo de evaluacion determinista y de respuestas cortas.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (pipeline `image-text-to-text`).
- Aprendizaje continuo y factorizacion de conocimiento ambiental para agentes.
- Soporte de agentes multimodales (tag `multimodal-agents`).
- Razonamiento de varios pasos orientado a tareas de agente (segun la denominacion del proyecto).
- Capacidades multilingues limitadas al ingles.
- No se documenta soporte explicito de tool calling, function calling, modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Agentes multimodales de aprendizaje continuo: el modelo puede integrarse en pipelines donde el agente debe incorporar nueva informacion ambiental (imagenes y texto) sin reentrenar desde cero, gracias a los adaptadores LoRA por componente.
- Evaluacion de investigacion en continual learning: sirve como checkpoint de referencia para reproducir los resultados de FEK-Bench V2.1 (84,07 % de precision global en las 6 suites zero-hint).
- Sistemas de percepcion visual con razonamiento textual: al ser un modelo imagen-texto, puede emplearse para describir escenas, responder preguntas sobre imagenes o extraer informacion estructurada de capturas.
- Prototipado de agentes que combinan memoria y conocimiento del entorno: los adaptadores `spec1_inv`, `spec2_cf` y `joint` permiten experimentar con especializaciones separadas y combinarlas segun la tarea.
- Fine-tuning adicional sobre dominio especifico: al estar bajo Apache 2.0 y con adaptadores LoRA publicados, es adecuado como base para nuevos ajustes en entornos de investigacion.
- Generacion de respuestas cortas y deterministas: el protocolo de evaluacion (`max_tokens=220`, `temperature=0.0`) sugiere uso en tareas donde se requiere salida concisa y reproducible, como clasificacion o respuesta a preguntas visuales.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| FEK-Bench V2.1 (6 suites, zero-hint) | 84,07 % de precision global | `max_tokens=220`, `temperature=0.0` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco se ofrecen comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18-20 GB para los pesos (9B x 2 bytes), mas overhead de activaciones y KV cache; se recomienda al menos 24 GB para comodidad.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16; para GPUs consumer de 16 GB seria necesario cuantizar (no se publican versiones cuantizadas).
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en BF16; en GPUs de 16 GB o menos requeriria cuantizacion no oficial.
- Opciones de despliegue: al ser un modelo safetensors compatible con la familia Qwen, es desplegable con vLLM, TGI, llama.cpp (previa conversion a GGUF) y Ollama (previa conversion). Los adaptadores LoRA pueden cargarse con PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| FEK-Agent-Qwen3.5-9B | 9B | No disponible | Apache 2.0 | Fine-tune multimodal de Qwen3.5-9B para continual learning |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Apache 2.0 | Modelo base multimodal sin ajuste de agente |
| Alternativas multimodales de ~9B (p. ej. familia Qwen-VL) | ~7-9B | No disponible | Apache 2.0 en su mayoria | No se dispone de datos comparativos publicados para FEK-Agent |

No se dispone de comparativas cuantitativas publicadas entre FEK-Agent y otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3.5-9B hereda los sesgos del modelo base, no evaluados en la model card.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de robustez frente a alucinaciones.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-9B.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin paper, demo ni enlaces externos; la informacion tecnica es muy escasa y el modelo parece ser un artefacto de investigacion no validado en produccion.
- El checkpoint ocupa 21,1 GB en el repositorio, lo que implica requisitos de almacenamiento y ancho de banda considerables.
- No se documentan procesos de seguridad, filtrado de contenido ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/tinnel123/FEK-Agent
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
