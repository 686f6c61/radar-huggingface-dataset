# QCuong-SW/qwen2.5-3b-intent-router-lora

## Resumen

El modelo `qwen2.5-3b-intent-router-lora` es un adaptador LoRA desarrollado por el usuario QCuong-SW sobre el modelo base `Qwen/Qwen2.5-3B-Instruct`. Su proposito declarado es actuar como enrutador de intenciones (*intent router*) y gestor de *function calling* para coordinar agentes y herramientas dentro de un sistema multiagente. Se publica como adaptador PEFT entrenado con Unsloth, no como un modelo completo, por lo que requiere cargar el modelo base Qwen2.5-3B-Instruct junto con los pesos del adaptador.

Se trata de una publicacion muy reciente (creada el 29 de diciembre de 2026) y marcada explicitamente por el autor como "Planned / In Progress", lo que indica que el entrenamiento y la documentacion pueden no estar finalizados. El repositorio no registra descargas y cuenta con un unico "like", por lo que su madurez y validacion son limitadas. Aun asi, resulta relevante como ejemplo de especializacion de bajo coste de un modelo de 3.000 millones de parametros para tareas de orquestacion de agentes con soporte para vietnamita e ingles bajo licencia Apache 2.0.

Las especificaciones de tamano, contexto y cuantizacion corresponden al modelo base Qwen2.5-3B-Instruct, ya que el repositorio solo distribuye el adaptador LoRA y no detalla configuracion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | ~3.090 millones en el modelo base; numero de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-3B-Instruct; no especificada en el repositorio) |
| Tipos de cuantizacion | No disponible en el repositorio; el modelo base soporta cuantizacion GGUF, AWQ y GPTQ en formatos comunitarios |
| Idiomas soportados | Vietnamita (`vi`) e ingles (`en`) segun los tags del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/LoRA (adapter_config.json + safetensors del adaptador) sobre el modelo base `Qwen/Qwen2.5-3B-Instruct` |

## Arquitectura y entrenamiento

El repositorio distribuye exclusivamente un adaptador LoRA de tipo PEFT, entrenado con la libreria Unsloth segun los tags declarados (`lora`, `peft`, `unsloth`). El modelo base es `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only de la familia Qwen2.5 con atencion de ventana deslizante y contexto de 32.768 tokens, aunque el adaptador no redefine esas caracteristicas.

No se proporcionan datos sobre el conjunto de entrenamiento: no se indica el numero de tokens, la composicion del dataset, el rango del LoRA (`r`), el parametro `alpha`, ni si se aplico RLHF, DPO o SFT supervisado. Tampoco se documentan innovaciones tecnicas especificas. El autor clasifica el estado del proyecto como "Planned / In Progress", por lo que la informacion de entrenamiento es incompleta o no ha sido publicada todavia.

## Capacidades

- Enrutamiento de intenciones (*intent routing*) para decidir a que agente o herramienta debe dirigirse una consulta en un sistema multiagente, segun la descripcion del autor.
- Soporte de *function calling* / *tool calling*, orientado a la invocacion estructurada de herramientas por parte de agentes.
- Coordinacion de agentes en flujos de multiples pasos, segun la finalidad declarada del adaptador.
- Generacion de texto y razonamiento general heredados del modelo base Qwen2.5-3B-Instruct.
- Capacidades multilingues en vietnamita e ingles, segun los tags del repositorio.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base, no verificadas especificamente para el adaptador.
- Capacidades especiales adicionales: no disponibles.

## Casos de uso

- Enrutamiento de consultas en un sistema multiagente: el adaptador clasifica la intencion del usuario y selecciona el agente o herramienta adecuada (por ejemplo, un agente de busqueda, uno de calculo o uno de atencion al cliente), reduciendo el coste frente a usar un modelo de 70B para la orquestacion.
- Orquestacion de *function calling* en asistentes conversacionales: el modelo emite llamadas estructuradas a APIs internas (reserva de citas, consulta de pedidos, envio de correos) a partir del texto del usuario, integrándose en backends de agentes como LangChain, LlamaIndex o frameworks propios.
- Triaje de tickets de soporte en vietnamita e ingles: al soportar ambos idiomas, el modelo puede clasificar solicitudes entrantes y asignarlas a la cola o al agente especializado correspondiente en un centro de ayuda bilingue.
- Agente de coordinacion en pipelines de automatizacion: como pieza de razonamiento de bajo coste que decide que herramienta ejecutar en cada paso dentro de un flujo automatizado de recuperacion y accion.
- Despliegue en entornos con recursos limitados: al pesar ~3B, el adaptador puede ejecutarse en una unica GPU consumer (por ejemplo, RTX 4090 o incluso GPUs de 8-12 GB en cuantizacion de 4 bits) junto con el modelo base cuantizado, lo que lo hace viable para prototipos y equipos sin infraestructura de datacenter.
- Evaluacion comparativa de tecnicas de especializacion LoRA: el repositorio sirve como caso de estudio para medir que ganancia aporta un adaptador PEFT sobre un modelo base instruct de 3B en tareas de enrutamiento y uso de herramientas.
- Investigacion sobre sistemas multiagente economicos: permite experimentar con arquitecturas donde un modelo pequeno enruta y un modelo mayor ejecuta, reduciendo el coste por consulta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base (~3B parametros, no se dispone de cifras especificas del adaptador): ~6-8 GB en FP16/BF16; ~2-3 GB en cuantizacion de 4 bits; ~4 GB en 8 bits.
- GPU recomendadas: para produccion, A100 40GB, H100 o L40S, aunque por tamano el modelo cabe en GPU consumer; para desarrollo, RTX 4090 (24 GB), RTX 4080/4070 Ti Super o RTX 3090.
- Cabe en GPU consumer: si, en GPUs de 8 GB o mas en cuantizacion de 4 bits, y en GPUs de 12-16 GB en FP16/BF16 o 8 bits.
- Opciones de despliegue: llama.cpp (con version GGUF del modelo base), Ollama, vLLM o TGI con soporte de adaptadores LoRA (PEFT), y Transformers + PEFT con carga del adaptador en memoria. La integracion con Unsloth tambien permite carga rapida del adaptador.
- Latencia y throughput estimados: no disponibles; el repositorio no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `QCuong-SW/qwen2.5-3b-intent-router-lora` | ~3B base + LoRA | 32.768 (heredado del base) | Enrutamiento de intenciones y function calling sobre Qwen2.5-3B-Instruct | Apache 2.0 | Hugging Face, 0 descargas, estado "In Progress" |
| `Qwen/Qwen2.5-3B-Instruct` | 3,09B | 32.768 | Modelo instruct generalista de referencia | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Adaptadores LoRA para function calling en modelos de 3B (familia general) | ~3B base + LoRA | Segun base | Function calling y agentes | Variable segun autor | No disponible informacion concreta |
| Modelos especializados en enrutamiento de intenciones de 3B (alternativas comerciales/open source) | ~3B | Variable | Clasificacion y routing | Variable | No disponible informacion concreta |

La comparativa se limita al modelo base y a categorias genericas; no se dispone de datos concretos de modelos directamente equivalentes en el repositorio.

## Limitaciones y advertencias

- Estado del proyecto: el autor marca el modelo como "Planned / In Progress", por lo que los pesos publicados pueden ser preliminares o no haber sido validados.
- Ausencia de benchmarks y de datos de entrenamiento: no hay metrica de precision en enrutamiento ni informacion sobre el dataset usado, lo que impide estimar su fiabilidad real.
- Sin descargas ni adopcion: con 0 descargas y 1 "like" en el momento de la consulta, no existe evidencia externa de su rendimiento.
- Requiere el modelo base: el repositorio solo contiene el adaptador; es obligatorio cargar `Qwen/Qwen2.5-3B-Instruct` junto con el adaptador, lo que anade dependencia y coste de descarga.
- Idiomas limitados: los tags solo declaran vietnamita e ingles; su comportamiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: inherente a un modelo de 3B y agravado por la falta de evaluacion publica; en tareas de function calling puede emitir llamadas inexistentes o argumentos mal formados.
- Sesgos: no se documentan analisis de sesgo ni de seguridad del adaptador.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base (tambien Apache 2.0 en Qwen2.5-3B-Instruct) y cualquier restriccion adicional que el autor anada en el futuro.
- No apto para produccion sin evaluacion previa: no se recomienda su despliegue en entornos criticos sin validacion propia de precision en enrutamiento y de robustez ante entradas adversarias.
- Contexto: aunque el modelo base soporta 32.768 tokens, el adaptador no ha sido evaluado con ventanas largas; el comportamiento en contextos largos es desconocido.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/QCuong-SW/qwen2.5-3b-intent-router-lora
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Libreria PEFT: https://huggingface.co/docs/peft
- Unsloth (mencionado en los tags): https://github.com/unslothai/unsloth
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- Paper de LoRA: https://arxiv.org/abs/2106.09685
