# Spirit-AI-robotics/Spirit-v1.8-Moz1

## Resumen

Spirit v1.8 Moz1 es un modelo Vision-Language-Action (VLA) orientado a manipulacion robotica, desarrollado por Spirit AI (organizacion Spirit-AI-robotics). Se trata del checkpoint base entrenado sobre datos de la plataforma Moz1, y su proposito es convertir observaciones visuales e instrucciones en lenguaje natural en acciones motoras para brazos roboticos, integrando percepcion, razonamiento y control en un unico modelo.

Arquitectura: combina un backbone VLM (Qwen3-VL-4B-Instruct) con un experto de accion Mixture-of-Transformers (MoT) entrenado mediante flow matching. El conjunto suma 5.321.724.056 parametros segun los pesos en safetensors, con un repositorio de 10,6 GB. La inferencia se expone mediante una API de politica en PyTorch llamada `SpiritExecutor`, publicada en el repositorio GitHub del proyecto.

Es relevante porque ejemplifica la tendencia de modelos fundacionales para robotica que reutilizan un VLM consolidado como columna vertebral cognitiva y anaden un cabezal generativo de acciones, permitiendo fine-tuning sobre datos de robot concretos (aqui Moz1) con licencia Apache 2.0. No obstante, la informacion publica es escasa: no hay datos de benchmarks, idiomas ni pipeline declarados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone Qwen3-VL-4B-Instruct + experto de accion Mixture-of-Transformers (MoT) con flow matching |
| Parametros totales | 5.321.724.056 |
| Parametros activos | no disponible (MoT, no se detalla el reparto activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 10,6 GB |
| Fecha de creacion | 2026-12-07 |
| Fecha de actualizacion | 2026-12-07 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo sigue un diseno VLA en dos componentes. El primero es un VLM preentrenado, Qwen3-VL-4B-Instruct, que aporta comprension visual y linguistico-instruccional. El segundo es un experto de accion implementado como Mixture-of-Transformers (MoT) y entrenado con flow matching, una formulacion generativa continua que modela la distribucion de trayectorias de accion en lugar de predecir acciones discretas token a token. Este esquema es habitual en modelos de robotica recientes porque permite generar comandos motores suaves y multimodales.

El checkpoint publicado corresponde al modelo base entrenado con datos de Moz1, sin que la model card detalle el volumen de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se especifica la innovacion concreta del MoT mas alla de su naturaleza mezclada. La integracion practica se realiza a traves de `SpiritExecutor`, una API de inferencia de politica en PyTorch, con dependencias fijadas (torch 2.8.x, transformers 4.57.1, diffusers 0.35.2, safetensors 0.5-0.7, numpy 1.26-3, Pillow 10+), lo que sugiere un pipeline de difusion/flow matching para la generacion de acciones.

## Capacidades

- Percepcion visual y comprension de instrucciones en lenguaje natural gracias al backbone Qwen3-VL-4B-Instruct.
- Generacion de acciones motoras para manipulacion robotica mediante el experto de accion con flow matching.
- Control de politicas de robot a traves de la API `SpiritExecutor` en PyTorch.
- Integracion prevista con el robot Franka (se menciona integracion Franka en el repositorio).
- Fine-tuning sobre datos propios de robot, segun las instrucciones del repositorio GitHub.
- Capacidades multilingues: no disponibles de forma explicita (heredadas potencialmente del backbone, sin confirmar).
- Tool calling, agentes multi-paso, thinking mode, audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Manipulacion robotica de laboratorio: usar el modelo como politica que traduce una instruccion ("coge la pieza roja y colocala en la bandeja") y la observacion de camara en una secuencia de acciones para un brazo Franka, aprovechando la API `SpiritExecutor`.
- Fine-tuning sobre un dataset propio: partir de este checkpoint base (Moz1) y reentrenar el experto de accion con datos de una celda de fabricacion concreta, ya que el repositorio documenta el procedimiento de fine-tuning.
- Pick-and-place en lineas de montaje: el modelo combina percepcion visual y generacion de trayectorias, adecuado para tareas repetitivas de recogida y colocacion donde se requiere adaptacion a variaciones de posicion.
- Prototipado de investigacion en VLA: servir como base reproducible (Apache 2.0) para experimentos academicos sobre flow matching aplicado a acciones, comparando con otras politicas VLA.
- Robotica de servicio en entornos controlados: generar acciones a partir de instrucciones verbales y vision para tareas de ordenacion o traslado de objetos en un laboratorio o almacen.
- Evaluacion de integracion VLM + accion: usar el modelo para estudiar como un backbone Qwen3-VL-4B condiciona la calidad de las trayectorias generadas por el experto MoT, con fines de ablation.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 5.321.724.056 parametros, en precision BF16/FP16 se requieren aproximadamente 10,6 GB solo para pesos, mas memoria para activaciones y el estado del flow matching; en cuantizaciones de 8 bits o 4 bits el peso baja a unos 5,3 GB y 2,7 GB respectivamente, aunque no se confirma soporte de cuantizacion.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU con 24 GB o mas (RTX 4090, A100 40/80 GB, H100) es un punto de partida razonable para BF16; no confirmado.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en BF16 si las activaciones son moderadas; no confirmado por el autor.
- Opciones de despliegue: la via documentada es la API `SpiritExecutor` en PyTorch con CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un VLA con cabezal de accion es poco probable que esos motores de texto sean aplicables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (VLA para manipulacion) con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Informacion publica muy escasa: sin benchmarks, sin idiomas declarados, sin pipeline en Hugging Face y con 0 descargas y 0 likes en el momento de la consulta.
- Modelo base de robotica: no es un chatbot ni un modelo de texto general; su uso esta acotado a generacion de acciones y requiere el codigo de `SpiritExecutor` y el entorno PyTorch especificado.
- Dependencias estrictas de version (torch 2.8.x, transformers 4.57.1, diffusers 0.35.2), lo que puede complicar la integracion en stacks existentes.
- Entrenado sobre datos Moz1: el rendimiento fuera de ese dominio de robot o de ese tipo de tareas no esta documentado y probablemente requiera fine-tuning.
- Riesgo de alucinacion de acciones o trayectorias no validas en entornos reales; se recomienda supervision y limites de seguridad fisicos.
- Sesgos: no documentados.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y de documentacion de seguridad para robotica real exige evaluacion propia antes de produccion.
- No se confirma soporte multilingue ni tool calling; no asumirlos.

## Enlaces

- Hugging Face: https://huggingface.co/Spirit-AI-robotics/Spirit-v1.8-Moz1
- GitHub del proyecto: https://github.com/Spirit-AI-Tech/spirit-v1.8
- Instalacion y setup: https://github.com/Spirit-AI-Tech/spirit-v1.8#installation--setup
- README del repositorio: https://github.com/Spirit-AI-Tech/spirit-v1.8#readme
- Backbone VLM: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
