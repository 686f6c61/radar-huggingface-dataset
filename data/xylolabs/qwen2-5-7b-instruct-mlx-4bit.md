# Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit

## Resumen

Qwen2.5-7B-Instruct-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen2.5-7B-Instruct de Alibaba, empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. La publica Xylolabs, un autor independiente que distribuye variantes cuantizadas optimizadas para el framework MLX de Apple. El modelo base es un transformer denso de 7.615.616.512 parametros (aproximadamente 7,6 mil millones), disenado para generacion de texto y conversacion.

El problema que resuelve esta version concreta es el de ejecutar un modelo de 7B en equipos Apple con memoria unificada limitada, manteniendo una fidelidad razonable respecto al modelo original en BF16. Frente a los 8,09 GB de la variante de 8 bits del mismo autor, esta version ocupa 4,39 GB, lo que permite cargarlo en MacBook Air o Mac mini con 16 GB de memoria unificada y una ventana de contexto de hasta 32K tokens.

Es relevante para desarrolladores que trabajan en el ecosistema Apple y quieren prototipar o desplegar localmente un asistente conversacional de calidad sin depender de GPU dedicadas ni de servicios en la nube. La licencia Apache 2.0 del modelo base facilita el uso comercial, aunque conviene revisar las condiciones del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4 bits con esquema mixto 4/6/8 bits, affine group size 64, normas/escalas/sesgos en BF16, calibracion OBS basada en Hessiano |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct es un transformer denso de aproximadamente 7,6 mil millones de parametros. Esta version no reentrena ni modifica la arquitectura: aplica una cuantizacion post-entrenamiento sobre los pesos originales (commit `a09a3545`) usando el framework MLX de Apple. La innovacion tecnica reside en el esquema de cuantizacion: una mezcla de precisiones de 4, 6 y 8 bits con agrupacion affine de tamano 64, manteniendo normas, escalas y sesgos en BF16, y calibrando los pesos mediante el metodo OBS (Optimal Brain Surgeon) con informacion de segundo orden (Hessiano).

El autor no documenta en la model card los datos de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Esa informacion corresponde a la model card oficial de Qwen2.5-7B-Instruct, no incluida en la informacion proporcionada. La evaluacion de fidelidad de la cuantizacion se realiza calculando la divergencia KL media y la tasa de acuerdo top-1 frente a la referencia en BF16 sobre WikiText-2 y prosa reservada.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones, al ser una variante Instruct del modelo base.
- Generacion de codigo y matematicas: capacidades tipicas de la familia Qwen2.5, aunque no se detallan en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible; el autor no lista idiomas soportados.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en esta variante, que es solo de texto.
- Inferencia local en Apple Silicon mediante MLX, con ventana de contexto de 32K tokens.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mlx_lm.generate` sobre memoria unificada y permite mantener conversaciones multi-turno de hasta 32K tokens en un MacBook Air de 16 GB, sin conexion a servicios externos.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrolladores que quieren validar prompts, flujos conversacionales o integraciones antes de pasar a un despliegue en servidor pueden usar esta variante de 4,39 GB como entorno de desarrollo ligero.
- Procesamiento de documentos largos en local: gracias a la ventana de 32K tokens, es adecuado para resumir o extraer informacion de contratos, informes o articulos sin enviar datos sensibles a la nube.
- Generacion de codigo asistida en el editor: al derivar de un modelo Instruct de 7B, puede integrarse en herramientas de autocompletado o chat de codigo que corran enteramente en el portatil del desarrollador.
- Educacion e investigacion: sirve para experimentar con cuantizacion, medir divergencia KL frente a BF16 y estudiar el impacto de esquemas mixtos 4/6/8 bits en la calidad de salida.
- Automatizacion de tareas de texto en pequenas oficinas: redaccion de correos, clasificacion de textos o generacion de borradores en equipos Mac sin infraestructura GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el par 4-bit/8-bit del mismo autor permite medir el compromiso entre tamano (4,39 GB frente a 8,09 GB) y fidelidad (KL de 0,0368 frente a 0,0014 en WikiText-2) en un mismo hardware.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles:

| Variante | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16) | 8,09 GB | 0,001391 | 97,76% | 0,001103 | 98,23% |
| MLX 4-bit OBS (mixto 4/6/8, g=64, BF16) | 4,39 GB | 0,036836 | 91,01% | 0,023599 | 92,93% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,39 GB de pesos; con overhead de contexto y runtime, el autor indica que cabe en 16 GB de memoria unificada con contexto de 32K.
- Hardware recomendado por el autor: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra, desde 16 GB hasta 256 GB de memoria unificada, todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta pensado para Apple Silicon. Para GPU NVIDIA seria necesario usar otra variante de pesos (por ejemplo, GGUF o safetensors estandar).
- Cabe en consumer hardware Apple: si, en cualquier Mac con al menos 16 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate` documentado por el autor); otras herramientas del ecosistema MLX no se detallan en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit | 7,6B | 32K | 4,39 GB | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit | 7,6B | 32K | 8,09 GB | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen2.5-7B-Instruct (BF16) | 7,6B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparacion con otras familias de modelos del mismo tamano (Llama 3.1 8B, Mistral 7B) no se puede completar con datos de la informacion proporcionada; se indica como no disponible.

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: la tasa de acuerdo top-1 frente a BF16 cae al 91,01% en WikiText-2, unos 6,75 puntos por debajo de la variante de 8 bits. En tareas sensibles a tokens exactos (codigo, matematicas, JSON estructurado) el impacto puede ser mayor que el sugerido por la divergencia KL media.
- Formato exclusivo para Apple Silicon: los pesos MLX no se pueden cargar directamente en vLLM, TGI, llama.cpp ni en GPU NVIDIA; requiere conversion o el uso de otra variante.
- Idiomas soportados no documentados: el autor no lista los idiomas de esta variante; la cobertura multilingue depende del modelo base y no esta verificada aqui.
- Sesgos y alucinaciones: no se documentan en la informacion proporcionada; al derivar de un modelo Instruct de 7B, es esperable el riesgo habitual de alucinacion y de sesgos presentes en los datos de entrenamiento del modelo base.
- Tool calling y modo agente no confirmados: no hay evidencia en la model card de que esta variante conserve o exponga esas capacidades de forma verificada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base Qwen2.5-7B-Instruct por si impone condiciones adicionales.
- Madurez: el repositorio tiene 4 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.
- Contexto de 32K: es el valor indicado por el autor en su tabla de hardware; no se especifica si se ha validado la calidad de atencion a esa longitud tras la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit
- Variante de 8 bits del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
