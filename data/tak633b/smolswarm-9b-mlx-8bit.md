# tak633b/SmolSwarm-9B-MLX-8bit

## Resumen

SmolSwarm-9B-MLX-8bit es una cuantización a 8 bits en formato MLX del modelo HuggingFaceSwarms/SmolSwarm-9B, publicada por el usuario tak633b el 26 de diciembre de 2026. El modelo original, desarrollado por Hugging Face sobre la base Qwen3.5-9B, esta destilado para tareas de colaboracion multi-agente con pizarra compartida (shared blackboard) y se distribuye bajo licencia Apache 2.0. Esta version cuantizada pesa 8,9 GB (8,501 bits por peso, group_size=64) y esta pensada para inferencia nativa en Apple Silicon mediante mlx-lm o la herramienta ForkMind.

La relevancia de esta cuantizacion radica en el compromiso precision/tamano: frente a la version MLX de 4 bits (4,7 GB), la de 8 bits mantiene 4/5 aciertos en el benchmark HARD_10 Code y alcanza 3/20 (15%) en BigCodeBench-Hard, un 50% mas que el GGUF Q4_K_M en modo Team@4 (2/20). El modelo original tiene aproximadamente 9.000 millones de parametros, segun se deduce del nombre; sin embargo, el recuento de parametros del repositorio no esta verificado y la model card no detalla datos de contexto ni de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (derivado de Qwen3.5-9B, segun la model card) |
| Parametros totales | Aproximadamente 9.000 millones (segun el nombre; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits MLX (8,501 bits por peso, group_size=64) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

La model card indica que el modelo base SmolSwarm-9B es un Qwen3.5-9B "self-distilled" para trabajo en equipo multi-agente con pizarra compartida. La cuantizacion convierte el checkpoint original de Hugging FaceSwarms/SmolSwarm-9B a formato MLX con 8 bits y group_size=64 mediante `mlx_lm convert`, produciendo pesos de 8,501 bits por peso y un tamano total de 8,9 GB. No se proporcionan detalles sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO.

La recomendacion explicita de la model card es ejecutar el modelo con el modo de razonamiento desactivado (`enable_thinking=False`), lo que sugiere que la generacion de etiquetas think puede degradar la salida en las tareas evaluadas. La cuantizacion a 8 bits se justifica como un compromiso para preservar precision en codigo Python multi-biblioteca y algoritmico frente a la perdida observada en 4 bits.

## Capacidades

- Generacion de texto y conversacion en formato chat (pipeline text-generation, conversacional).
- Razonamiento y generacion de codigo, evaluado en benchmarks de codigo dificil (HARD_10 Code, BigCodeBench-Hard).
- Colaboracion multi-agente con pizarra compartida (caracteristica heredada del modelo base SmolSwarm).
- Destilacion con el propio modelo como profesor (self-distillation), orientada a tareas de equipo.
- Soporte de plantilla de chat con control de modo de razonamiento (`enable_thinking`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el formato MLX y el tamano de 8,9 GB permiten ejecutar el modelo en Macs con 16 GB o mas de memoria unificada mediante mlx-lm, sin necesidad de GPU dedicada.
- Orquestacion multi-agente en local: el modelo esta destilado para equipos de agentes con pizarra compartida, por lo que puede actuar como agente individual dentro de un enjambre coordinado por ForkMind u otra capa de orquestacion.
- Generacion de codigo Python en entornos de desarrollo locales: el benchmark BigCodeBench-Hard y HARD_10 Code muestran que la cuantizacion de 8 bits mantiene mayor calidad en codigo que las de 4 bits, util para asistentes de codigo que deben ejecutarse sin nube.
- Evaluacion de cuantizaciones: el modelo y su model card documentan una comparativa A/B frente a 4 bits y GGUF Q4_K_M, por lo que es util como referencia para estudiar el impacto de la cuantizacion en tareas de codigo.
- Prototipado de sistemas de agentes en Apple Silicon: con `enable_thinking=False` y temperatura 0.0 se obtiene comportamiento determinista, adecuado para tests reproducibles de flujos multi-agente.
- Integracion con flujos de chat multi-turno mediante `apply_chat_template` y `make_sampler` (temperatura 0,7, top_p 0,95, top_k 40 en el ejemplo de la model card).
- Despliegue en CI para validacion de prompts: al correr en local, puede usarse en pipelines internos de evaluacion sin depender de APIs externas.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan cuantizaciones del mismo modelo base (no modelos distintos). Se obtuvieron en Apple M5 Max con `enable_thinking=False` y `temp=0.0`:

| Cuantizacion | Tamano | HARD_10 Code (solo) | BigCodeBench-Hard (20 tareas, solo) |
|---|---|---|---|
| SmolSwarm-9B-MLX-4bit (4,501 bpw) | 4,7 GB | 3/5 | No disponible |
| SmolSwarm-9B-Q4_K_M.gguf (Team@4) | 5,68 GB | 4/5 | 2/20 (10%) (19, 368) |
| SmolSwarm-9B-MLX-8bit (8,501 bpw) | 8,9 GB | 4/5 | 3/20 (15%) (19, 129, 368) |

La model card destaca que la version de 8 bits mejora un 50% sobre Q4_K_M en modo Team@4 en BigCodeBench-Hard (3/20 frente a 2/20). No se publican resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos de otras familias en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 8,9 GB de pesos en memoria; con overhead de inferencia se recomienda un minimo de 16 GB de memoria unificada en Apple Silicon, segun la propia model card.
- GPU recomendadas: Apple Silicon de la familia M (la model card evalua en M5 Max); el formato MLX esta disenado especificamente para Apple Silicon.
- Cabe en consumer GPU: si, en Macs con 16 GB o mas de memoria unificada. No aplica a GPU NVIDIA porque el formato es MLX.
- Opciones de despliegue: `mlx-lm` (libreria declarada) y ForkMind (repo del cuantizador). Alternativa: convertir via `mlx_lm convert` con `-q --q-bits 8 --q-group-size 64`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolSwarm-9B-MLX-8bit (este) | 8,9 GB | No disponible | HARD_10 Code 4/5; BigCodeBench-Hard 3/20 | Apache 2.0 | Hugging Face (MLX) |
| SmolSwarm-9B-MLX-4bit | 4,7 GB | No disponible | HARD_10 Code 3/5 | Apache 2.0 | No disponible en la informacion |
| SmolSwarm-9B-Q4_K_M.gguf | 5,68 GB | No disponible | HARD_10 Code 4/5; BigCodeBench-Hard 2/20 (Team@4) | Apache 2.0 | No disponible en la informacion |
| HuggingFaceSwarms/SmolSwarm-9B (base) | No disponible | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face |

Las tres variantes comparten modelo base y licencia, por lo que la comparativa relevante es de formato (MLX frente a GGUF) y precision (4 frente a 8 bits).

## Limitaciones y advertencias

- La cuantizacion a 8 bits no elimina el riesgo de alucinacion inherente a un modelo de 9.000 millones de parametros; no se publican tasas de alucinacion.
- El modelo base esta destilado para tareas multi-agente y de codigo, no para conocimiento general; no se reportan resultados en benchmarks de conocimiento como MMLU.
- La model card recomienda explicitamente desactivar el modo de razonamiento (`enable_thinking=False`); su uso sin esa configuracion puede degradar la salida.
- Idiomas soportados no especificados: no hay garantia de calidad multilingue mas alla del ingles en los ejemplos mostrados.
- Longitud de contexto no documentada; conviene asumir la del modelo base Qwen3.5-9B sin confirmar.
- Formato MLX exclusivo para Apple Silicon: no es directamente utilizable en GPU NVIDIA o en servidores x86 sin conversion adicional.
- Licencia Apache 2.0 permite uso comercial, pero el autor no verifica el recuento de parametros ni publica la procedencia detallada del entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: su mantenimiento y soporte por parte del autor no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tak633b/SmolSwarm-9B-MLX-8bit
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Herramienta ForkMind: https://github.com/tak633b/forkmind
