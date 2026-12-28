# xingyuHuxingyu/DynamicPO

## Resumen

DynamicPO es un conjunto de adaptadores LoRA (PEFT) publicados en Hugging Face por el usuario xingyuHuxingyu, asociados al articulo "DynamicPO: Dynamic Preference Optimization for Recommendation", galardonado con el Best Paper Award de DASFAA 2026. El trabajo propone un marco de optimizacion de preferencias dinamico y "plug-and-play" pensado para sistemas de recomendacion basados en LLM.

El problema que aborda es el "colapso de la optimizacion de preferencias": en escenarios de alineacion con multiples negativos, aumentar el numero de muestras negativas degrada el rendimiento aunque la perdida de entrenamiento siga bajando. DynamicPO introduce dos mecanismos adaptativos: seleccion dinamica de negativos en el limite de decision del modelo y un ajuste dinamico de doble margen del parametro beta por muestra.

El repositorio contiene adaptadores LoRA entrenados sobre tres modelos base de 7-8 mil millones de parametros (Qwen2.5-7B-Instruct, Meta-Llama-3-8B-Instruct y Llama-2-7b-chat-hf). El adaptador por defecto en la raiz del repositorio corresponde al checkpoint de LastFM entrenado sobre Qwen2.5-7B-Instruct. Es un recurso de investigacion con escasa traccion (5 descargas, 0 likes) y sin licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelos base transformer decoder-only: Qwen2.5-7B-Instruct, Meta-Llama-3-8B-Instruct, Llama-2-7b-chat-hf |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base Qwen2.5-7B-Instruct tiene ~7.6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heredados del modelo base; no declarados) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); tamano del repo 3.1 GB |

## Arquitectura y entrenamiento

DynamicPO no es un modelo entrenado desde cero, sino un conjunto de adaptadores LoRA aplicados sobre modelos base de la familia Llama y Qwen de ~7-8B. La innovacion reside en el procedimiento de optimizacion de preferencias: seleccion dinamica de negativos fronterizos ("Dynamic Boundary Negative Selection") y ajuste de doble margen del parametro beta de DPO por muestra ("Dual-Margin Dynamic beta Adjustment"), disenado para evitar el colapso de preferencias en alineacion con multiples negativos.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF adicional. Se menciona un dataset asociado (DynamicPO-Data) para recomendacion. La implementacion se construye sobre la libreria TRL (Hugging Face). El adaptador por defecto es el checkpoint de LastFM entrenado sobre Qwen2.5-7B-Instruct; existen checkpoints adicionales para los otros modelos base accesibles mediante el parametro `subfolder`.

## Capacidades

- Generacion de texto y alineacion con preferencias de usuario en tareas de recomendacion.
- Mitigacion de la degradacion de rendimiento en alineacion con multiples negativos (DPO mejorado).
- Plug-and-play: admite aplicacion sobre distintos modelos base (Qwen2.5-7B-Instruct, Llama-3-8B-Instruct, Llama-2-7b-chat-hf).
- Capacidades heredadas del modelo base: generacion de texto, razonamiento, codigo y tool calling (segun el modelo base; no detalladas en la model card).
- Soporte de agentes, vision o audio: no disponible (no mencionado).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Recomendacion personalizada en produccion: el adaptador se combina con Qwen2.5-7B-Instruct para clasificar o rankear items segun preferencias del usuario, aprovechando el procedimiento de seleccion de negativos para mejorar la precision frente a DPO estandar.
- Simulacion de sistemas de recomendacion con multiples negativos: util para experimentos academicos donde se necesita alinear un LLM con preferencias sin sufrir el colapso caracteristico de la alineacion con negativos.
- Reproduccion de investigacion: base para reproducir los resultados del paper DASFAA 2026 (lastfm y otros datasets) mediante los adaptadores y el dataset asociado.
- Fine-tuning de nuevos dominios de recomendacion: el marco DynamicPO puede reutilizarse sobre otros modelos base de 7-8B para adaptar el modelo a dominios como musica, peliculas o comercio electronico.
- Punto de partida para integrar preferencias del usuario en chatbots con salidas rankeadas: el adaptador sirve como ejemplo de como inyectar un criterio de preferencia en un modelo instruct.
- Evaluacion comparativa de metodos de optimizacion de preferencias: sirve como referencia empirica frente a DPO, KTO o SimPO sobre los mismos modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas numericas de rendimiento (no se aportan metricas de MMLU, HumanEval, GSM8K ni metricas de recomendacion como NDCG/Recall).

## Requisitos de hardware

- VRAM estimada para inferencia: los adaptadores LoRA son ligeros, pero requieren cargar el modelo base de ~7-8B. En FP16 se estiman ~15-16 GB de VRAM; en cuantizacion de 4 bits (via bitsandbytes) ~5-6 GB. Dato estimado, no confirmado por la model card.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 3090/4090 (24 GB) para inferencia en FP16.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizacion 4/8 bits; en GPUs de 8-12 GB solo con cuantizacion agresiva.
- Opciones de despliegue: transformers + peft (metodo documentado), y en general los pipelines compatibles con modelos base Qwen/Llama (vLLM, llama.cpp, Ollama o TGI solo si se fusionan los adaptadores con el base), no documentadas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base / tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DynamicPO (este) | LoRA sobre Qwen2.5-7B-Instruct / Llama-3-8B / Llama-2-7B | Adaptadores sobre base ~7-8B | No disponible | No disponible | Hugging Face (peft) |
| DPO estandar (TRL) | Adaptadores LoRA sobre mismos base | ~7-8B | Heredado del base | MIT (TRL) | Hugging Face |
| SimPO | Adaptadores sobre modelos instruct 7-8B | ~7-8B | Heredado del base | No disponible | Hugging Face |
| KTO | Adaptadores sobre modelos instruct 7-8B | ~7-8B | Heredado del base | No disponible | Hugging Face |

La comparativa es estructural porque no se han publicado numeros de rendimiento para DynamicPO en la informacion disponible; la ventaja declarada por los autores es la mitigacion del colapso de preferencias frente a DPO en escenarios con multiples negativos.

## Limitaciones y advertencias

- No hay resultados de benchmarks que permitan verificar las afirmaciones de mejora frente a DPO u otros metodos.
- La licencia no esta declarada: es imprescindible verificar la licencia de cada checkpoint (y la del modelo base correspondiente) antes de cualquier uso comercial o redistribucion.
- El adaptador por defecto esta especializado en el dominio de recomendacion musical (LastFM) y no esta pensado como modelo generalista.
- Requiere cargar el modelo base completo (~7-8B) ademas de los adaptadores; el repo indica 3.1 GB solo de adaptadores/checkpoints.
- Escasa traccion y mantenimiento (5 descargas, 0 likes, repositorios de investigacion); riesgo de falta de soporte a largo plazo.
- La model card no documenta sesgos, idiomas ni comportamientos de seguridad; no debe desplegarse en produccion sin evaluacion propia.
- Riesgo de alucinacion heredado del modelo base y no mitigado de forma especifica para el dominio de recomendacion.
- No se especifica la longitud de contexto efectiva del adaptador ni su compatibilidad con tool calling o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xingyuHuxingyu/DynamicPO
- Paper: https://huggingface.co/papers/2605.00327
- Repositorio GitHub: https://github.com/xingyuHuxingyu/DynamicPO
- Dataset: https://huggingface.co/datasets/xingyuHuxingyu/DynamicPO-Data
- Modelos base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct, https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct, https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Libreria TRL: https://github.com/huggingface/trl
