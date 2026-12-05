# unl-reset/tofu-ihl-llama2-7b-forget01-ihl-lr1e-05-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-ihl-lr1e-05-s42` es un derivado de Llama 2 de 7 mil millones de parametros publicado por el grupo de investigacion `unl-reset`. Se trata de un checkpoint obtenido tras aplicar un proceso de *unlearning* (desaprendizaje) sobre el conjunto de datos TOFU, un benchmark academico disenado para evaluar la capacidad de un modelo de olvidar informacion concreta sobre autores ficticios manteniendo el rendimiento general.

El modelo no es un lanzamiento de proposito general, sino un artefacto de investigacion reproducible: el nombre codifica la configuracion experimental (metodo IHL, tasa de aprendizaje 1e-5, semilla 42 y particion *forget01* del dataset TOFU). Su interes radica en que permite a otros investigadores replicar y comparar tecnicas de machine unlearning sobre una base Llama 2 estandar.

Al estar basado en Llama 2, hereda la arquitectura transformer decoder-only clasica de Meta, con 6.738.415.616 parametros y pesos en formato safetensors. No se ha publicado informacion sobre contexto extendido, idiomas soportados ni benchmarks propios en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (base Llama 2: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar de Llama 2) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con atencion multi-cabeza, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo parte de los pesos preentrenados de Llama 2 y se somete a un proceso de *machine unlearning* sobre el dataset TOFU, que contiene pares pregunta-respuesta sobre 200 autores ficticios divididos en particiones (la particion *forget01* es la que se busca olvidar).

El sufijo del nombre indica el metodo y los hiperparametros empleados: IHL (probablemente una variante de *Influence-based Hessian* o similar, no confirmado en la model card), tasa de aprendizaje 1e-5 y semilla 42. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO tras el unlearning. Tampoco se especifica si el proceso afecta solo a la particion *forget01* o a un subconjunto mayor.

## Capacidades

- Generacion de texto autoregresiva en el estilo de Llama 2 7B.
- Razonamiento basico y respuesta a preguntas, condicionado por el proceso de unlearning.
- Generacion de codigo y matematicas basicas (heredadas de Llama 2, aunque no verificadas tras el unlearning).
- Soporte de tool calling: no disponible de forma nativa en Llama 2 7B base.
- Soporte de agentes y multi-step reasoning: no disponible de forma nativa.
- Capacidades multilingues: no disponibles en la model card; Llama 2 base soporta principalmente ingles.
- Capacidades especiales: el modelo esta disenado para *olvidar* informacion concreta, no para anadir capacidades nuevas.

## Casos de uso

- Investigacion en machine unlearning: sirve como checkpoint de referencia para comparar metodos de olvido sobre Llama 2 7B con la particion *forget01* de TOFU.
- Reproducibilidad de experimentos: permite replicar los resultados del grupo `unl-reset` con la misma semilla (42) y tasa de aprendizaje (1e-5).
- Evaluacion de privacidad: util para medir si el modelo retiene o filtra informacion de los autores ficticios de TOFU tras el proceso de olvido.
- Baseline en estudios de alineacion: comparar el comportamiento del modelo antes y despues del unlearning en tareas de generacion abierta.
- Analisis de degradacion: estudiar como afecta el unlearning a capacidades generales como coherencia, fluidez y conocimiento factual.
- Docencia y formacion: ejemplo practico de pipeline de unlearning sobre un modelo open source con licencia Llama 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB (2 bytes por parametro).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 7 GB.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 4 GB.
- GPU recomendadas: A100 40 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16; RTX 3090/4080 (16-24 GB) para 8 bits.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con cuantizacion 4 bits, y en RTX 4090 en FP16.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI, transformers con bitsandbytes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unl-reset/tofu-ihl-llama2-7b-forget01-ihl-lr1e-05-s42 | 6.738.415.616 | no disponible | llama2 | Hugging Face |
| meta-llama/Llama-2-7b-hf | 6.738.415.616 | 4096 | llama2 | Hugging Face |
| meta-llama/Llama-2-7b-chat-hf | 6.738.415.616 | 4096 | llama2 | Hugging Face |
| Otros checkpoints TOFU de unl-reset | no disponible | no disponible | llama2 | Hugging Face |

La comparativa se limita a la familia Llama 2 porque no se dispone de datos de rendimiento del modelo en benchmarks estandar.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para tareas generales de generacion.
- El proceso de unlearning puede degradar capacidades generales del modelo base (coherencia, conocimiento factual, fluidez).
- Riesgo de alucinacion: heredado de Llama 2 7B y potencialmente agravado por el unlearning.
- Sesgos conocidos: los de Llama 2 7B, no reevaluados tras el proceso de olvido.
- Limitaciones de contexto e idioma: no documentadas en la model card; se asume el contexto de 4096 tokens y el sesgo hacia ingles de Llama 2.
- Restricciones de licencia: la Llama 2 Community License impone condiciones para uso comercial (limite de 700 millones de usuarios mensuales, atribucion, etc.) y restricciones de uso aceptable.
- No se ha verificado que el modelo olvide realmente la informacion objetivo; se requiere evaluacion con el benchmark TOFU.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- [Hugging Face: unl-reset/tofu-ihl-llama2-7b-forget01-ihl-lr1e-05-s42](https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-ihl-lr1e-05-s42)
- [Paper TOFU: TOFU: A Task of Fictitious Unlearning for LLMs](https://arxiv.org/abs/2401.06121)
- [Llama 2: Open Foundation and Fine-Tuned Chat Models](https://arxiv.org/abs/2307.09288)
- [Licencia Llama 2](https://ai.meta.com/llama/license/)
