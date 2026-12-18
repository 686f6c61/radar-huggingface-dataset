# xw1234gan/deepseek-r1-distill-qwen-1.5b-arc-challenge-logiqa-grpo-checkpoints

## Resumen

`xw1234gan/deepseek-r1-distill-qwen-1.5b-arc-challenge-logiqa-grpo-checkpoints` es un repositorio de adaptadores LoRA (formato PEFT) entrenados sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, fijado en la revision `ad9f0ae0864d7fbcd1cd905e3c6c5b069cc8b562`. El autor, `xw1234gan`, publica cuatro politicas LoRA correspondientes a distintos puntos de entrenamiento con GRPO (Group Relative Policy Optimization) sobre los conjuntos de evaluacion ARC-Challenge y LogiQA, dos benchmarks de razonamiento cientifico y logico.

El interes del repositorio es experimental: documenta la evolucion de un proceso de ajuste por refuerzo sobre un modelo de razonamiento de 1.5B parametros, con checkpoints en las actualizaciones de optimizador 20, 40, 60 y 80. No es un modelo listo para produccion, sino un artefacto de investigacion que requiere cargar el adaptador junto al modelo base fijado.

El repositorio ocupa 0.4 GB, tiene 0 descargas y 1 like en el momento de la consulta, y no incluye model card con resultados de evaluacion, hiperparametros de entrenamiento ni detalles del dataset mas alla de la mencion a ARC-Challenge y LogiQA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Qwen 1.5B); adaptadores LoRA via PEFT |
| Parametros totales | No disponible (el base DeepSeek-R1-Distill-Qwen-1.5B tiene ~1.5B; los adaptadores LoRA anaden una fraccion no especificada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible para el repositorio; el modelo base declara licencia MIT segun la model card |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA) |
| Libreria | peft |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (revision ad9f0ae0864d7fbcd1cd905e3c6c5b069cc8b562) |
| Checkpoints incluidos | checkpoints/025/actor, checkpoints/050/actor, checkpoints/075/actor, checkpoints/100/actor (updates 20, 40, 60, 80) |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA entrenados con GRPO sobre el modelo destilado `DeepSeek-R1-Distill-Qwen-1.5B`, que a su vez es un Qwen de 1.5B parametros ajustado con datos de razonamiento de DeepSeek-R1. Los adaptadores se aplican al actor de un esquema de optimizacion por politica con recompensas, y cada checkpoint incluye su tokenizador y un adaptador de referencia congelado, lo habitual en implementaciones de GRPO que necesitan una politica de referencia para el termino KL.

Los cuatro checkpoints corresponden a las actualizaciones de optimizador 20, 40, 60 y 80 (carpetas 025, 050, 075 y 100). La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, el tamano del grupo de GRPO, la tasa de aprendizaje ni la funcion de recompensa empleada. Tampoco se documenta si se aplico DPO o RLHF adicional. La unica informacion sobre datos es que el entrenamiento se asocia a ARC-Challenge y LogiQA, dos benchmarks de opcion multiple centrados en razonamiento cientifico y logico respectivamente.

## Capacidades

- Generacion de texto y razonamiento de tipo cadena de pensamiento, heredadas del base DeepSeek-R1-Distill-Qwen-1.5B, que emplea etiquetas think para el modo de razonamiento.
- Resolucion de preguntas de opcion multiple de tipo cientifico (ARC-Challenge) y logico (LogiQA), objetivo declarado del ajuste GRPO.
- Razonamiento multi-paso, al estar el base entrenado con trayectorias de razonamiento destiladas de DeepSeek-R1.
- Generacion de codigo y matematicas basicas, capacidades del base Qwen 1.5B, aunque no son el foco del ajuste.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el base Qwen tiene soporte multilingue, pero no se documenta en este repositorio.
- Vision y audio: no disponibles (el base es solo texto).

## Casos de uso

- Investigacion en RL para razonamiento: comparar la evolucion de la politica entre las actualizaciones 20, 40, 60 y 80 sobre ARC-Challenge y LogiQA para estudiar como GRPO modifica el comportamiento de un modelo de 1.5B.
- Reproduccion de experimentos de GRPO: el repositorio incluye tokenizador y adaptador de referencia congelado en cada checkpoint, lo que facilita reproducir la evaluacion de la politica en cada paso.
- Evaluacion de tecnicas de ajuste eficiente: servir como caso practico de LoRA sobre un modelo de razonamiento destilado con un presupuesto de 0.4 GB de pesos.
- Estudio de degradacion o mejora por checkpoint: analizar si el ajuste con GRPO sobre tareas de opcion multiple mejora el razonamiento general o provoca sobreajuste a los formatos de ARC-Challenge y LogiQA.
- Base para experimentos de destilacion: usar los adaptadores como punto de partida para destilar comportamiento de razonamiento en modelos aun mas pequenos.
- Analisis de recompensas en tareas de opcion multiple: inspeccionar como la politica cambia su distribucion de respuestas ante preguntas cientificas y logicas a lo largo del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de evaluacion, metricas de exactitud en ARC-Challenge ni en LogiQA, ni comparaciones con el modelo base sin ajustar.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en fp16 requiere aproximadamente 3 GB de VRAM para pesos, mas overhead de activaciones y KV cache; en cuantizacion 4-bit (GGUF Q4_K_M) puede bajar a ~1.2-1.5 GB. Los adaptadores LoRA anaden una fraccion pequena de memoria.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16, como RTX 3050, RTX 4060 o superiores. Para entrenamiento o evaluacion por lotes, A100 o H100 no son necesarias dado el tamano, pero aceleran el throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas; en cuantizacion 4-bit cabe incluso en GPUs integradas con 2 GB.
- Opciones de despliegue: el adaptador PEFT se carga con la libreria `peft` junto al base en formato safetensors; para servir en produccion se puede fusionar el adaptador con el base y exportar a GGUF para llama.cpp u Ollama, o usar vLLM/TGI tras la fusion. La model card solo documenta la carga via PEFT con el base fijado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este repositorio (LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B) | ~1.5B + LoRA | No disponible | No disponible (base MIT) | Hugging Face, 0 descargas | Checkpoints GRPO en ARC-Challenge y LogiQA |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | No disponible en esta ficha | MIT | Hugging Face, ampliamente usado | Modelo base sin ajuste GRPO |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7B | No disponible en esta ficha | MIT | Hugging Face | Version mayor del mismo linaje de destilacion |
| Qwen2.5-1.5B-Instruct | 1.5B | No disponible en esta ficha | Apache 2.0 (segun el modelo original) | Hugging Face | Alternativa generalista de mismo tamano, sin razonamiento destilado |

La comparativa se limita a modelos del mismo linaje o tamano; no se dispone de datos de rendimiento de este repositorio para comparar metricas.

## Limitaciones y advertencias

- El repositorio no documenta licencia propia; solo se indica que el base declara MIT. Antes de uso comercial hay que verificar la licencia del base y la del repositorio, que no esta disponible.
- No hay resultados de evaluacion publicados, por lo que no se puede afirmar que el ajuste GRPO mejore el rendimiento frente al base.
- El ajuste sobre ARC-Challenge y LogiQA puede provocar sobreajuste a formatos de opcion multiple y degradar capacidades generales del base.
- Riesgo de alucinacion inherente a modelos de 1.5B, especialmente en razonamiento multi-paso largo.
- El modelo base emplea etiquetas think para el modo de razonamiento; el comportamiento de esas etiquetas tras el ajuste GRPO no esta documentado.
- Longitud de contexto e idiomas soportados no disponibles en la informacion proporcionada.
- Es un artefacto de investigacion con 0 descargas y 1 like; no hay evidencia de uso en produccion ni mantenimiento.
- Requiere cargar el adaptador con el base en la revision exacta `ad9f0ae0864d7fbcd1cd905e3c6c5b069cc8b562`; usar otra revision puede romper la compatibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xw1234gan/deepseek-r1-distill-qwen-1.5b-arc-challenge-logiqa-grpo-checkpoints
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B/tree/ad9f0ae0864d7fbcd1cd905e3c6c5b069cc8b562
- Modelo base (pagina principal): https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
