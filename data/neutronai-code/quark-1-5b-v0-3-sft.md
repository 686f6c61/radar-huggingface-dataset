# neutronai-code/Quark-1.5B-v0.3-sft

## Resumen

Quark-1.5B-v0.3-sft es un ajuste fino supervisado (SFT) del modelo neutronai-code/Quark-1.5B-v0.2, desarrollado por el usuario neutronai-code y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de aproximadamente 1.540 millones de parametros construido sobre la arquitectura Qwen2, una familia de transformers densos con atencion causal estandar. El modelo esta orientado exclusivamente al idioma ingles y se distribuye en formato safetensors para su uso con la libreria transformers.

La relevancia de esta publicacion es limitada: se trata de un ajuste fino de bajo perfil (163 descargas y ningun "like" en el momento de la consulta) sin documentacion tecnica sustancial en la model card. El autor no detalla el dataset de entrenamiento, el numero de tokens utilizados ni los hiperparametros del proceso de SFT, mas alla de indicar que el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que sugiere un flujo de trabajo de fine-tuning eficiente en memoria.

Por su tamano (1,5B) y su naturaleza de ajuste fino sobre una base ya existente, el modelo encaja en escenarios de prototipado rapido, experimentacion local y despliegue en hardware modesto. No obstante, la ausencia de benchmarks publicados y de informacion detallada sobre el proceso de alineacion hace que deba evaluarse con cautela antes de considerarlo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer denso, atencion causal) |
| Parametros totales | 1.543.714.304 (~1,54B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser compatible con transformers y safetensors, admite cuantizacion posterior (GPTQ, AWQ, GGUF) mediante herramientas externas |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2, un transformer decoder-only denso con atencion causal, normalizacion RMSNorm y activaciones SwiGLU, tal como se emplea en la familia Qwen2 original. Al tratarse de un ajuste fino de neutronai-code/Quark-1.5B-v0.2, la arquitectura subyacente no se modifica respecto a la base; el cambio consiste en un entrenamiento supervisado adicional sobre pares instruccion-respuesta.

La model card unicamente indica que el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que implica el uso de tecnicas de fine-tuning eficiente (probablemente LoRA o QLoRA, aunque no se especifica). No se documenta el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto en ingles: el modelo esta disenado para completar y generar texto coherente en dicho idioma.
- Ajuste para instrucciones: al ser un modelo SFT, se espera que responda a instrucciones en formato conversacional, aunque no se documenta la plantilla de chat empleada.
- Razonamiento basico y respuesta a preguntas: capacidades heredadas de la base Qwen2 de 1,5B, sin mejoras documentadas especificas.
- Generacion de codigo: no se documenta soporte explicito ni evaluacion; la base Qwen2 de este tamano suele tener capacidades limitadas en esta area.
- Tool calling / function calling: no disponible; no se menciona soporte en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma declarada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede emplearse para construir demos rapidas de chatbots de proposito general, aprovechando su tamano reducido para iterar con rapidez en local.
- Experimentacion academica con fine-tuning: al estar construido sobre Qwen2 y entrenado con Unsloth, sirve como punto de partida para estudiar tecnicas de SFT y comparar con la base v0.2.
- Generacion de texto asistida en entornos con recursos limitados: su tamano de 1,5B permite ejecucion en GPU de consumo, lo que lo hace util para pruebas de generacion de texto en portatiles con GPU dedicada.
- Evaluacion comparativa de checkpoints: util para investigadores que quieran medir el efecto del SFT sobre la base v0.2 en tareas de instruccion en ingles.
- Filtrado y clasificacion de texto simple: puede adaptarse mediante prompting para tareas de etiquetado o resumen de fragmentos cortos en ingles.
- Base para ajustes posteriores: al ser Apache 2.0 y safetensors, puede servir como punto de partida para fine-tunings especificos de dominio en ingles sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos (1,54B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,6-2,5 GB.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1-1,5 GB.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues de mayor throughput; tambien cabe en GPUs de 8 GB en FP16 con contextos cortos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6 GB o mas en FP16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (tag declarado), vLLM, llama.cpp u Ollama previa conversion a GGUF, y Unsloth para fine-tuning.
- Latencia y throughput estimados: no disponibles; dependeran del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Quark-1.5B-v0.3-sft | ~1,54B | no disponible | Apache 2.0 | Hugging Face | SFT sobre Quark-1.5B-v0.2, solo ingles, sin benchmarks |
| Qwen2-1.5B-Instruct | ~1,54B | 32.768 tokens (segun documentacion publica de Qwen2) | Apache 2.0 | Hugging Face | Modelo oficial con benchmarks publicados y soporte multilingue |
| Qwen2.5-1.5B-Instruct | ~1,54B | 32.768 tokens (segun documentacion publica de Qwen2.5) | Apache 2.0 | Hugging Face | Version posterior con mejoras en codigo y matematicas |
| SmolLM2-1.7B-Instruct | ~1,7B | 8.192 tokens (segun documentacion publica) | Apache 2.0 | Hugging Face | Alternativa ligera con benchmarks publicados |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; los datos de contexto de los modelos alternativos provienen de su documentacion oficial y no de la informacion proporcionada para Quark.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada del rendimiento del modelo en tareas estandar, lo que impide compararlo objetivamente con alternativas.
- Documentacion tecnica minima: se desconoce el dataset de SFT, el numero de tokens, la plantilla de chat y los hiperparametros, lo que dificulta reproducir o auditar el entrenamiento.
- Solo ingles: la etiqueta de idioma declara unicamente "en"; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo de 1,5B sin alineacion documentada (no se menciona RLHF ni DPO), es propenso a inventar informacion, especialmente en tareas factuales.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al desconocerse el dataset de entrenamiento, el riesgo de sesgos inheridos de la base y del corpus de SFT es real.
- Contexto no especificado: se desconoce la longitud de contexto efectiva, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la procedencia de los datos de entrenamiento antes de un despliegue en produccion.
- Popularidad muy baja (163 descargas, 0 likes): no hay comunidad ni issues que permitan validar su comportamiento en escenarios reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neutronai-code/Quark-1.5B-v0.3-sft
- Modelo base: https://huggingface.co/neutronai-code/Quark-1.5B-v0.2
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
