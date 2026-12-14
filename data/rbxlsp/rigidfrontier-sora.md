# RBXLSP/RigidFrontier-SORA

## Resumen

RigidFrontier-SORA es un adaptador de estilo para el modelo de difusion text-to-image MOSS-Image-Base, desarrollado por el usuario RBXLSP y publicado bajo licencia Apache 2.0. No es un modelo fundacional, sino un conjunto de pesos entrenados mediante una variante de PEFT (parameter-efficient fine-tuning) denominada SORA Pre-Diag, que aplica una adaptacion de rango bajo combinada con un escalado diagonal por canal de salida sobre las capas de atencion y MLP del modelo base. El objetivo es transferir un estilo visual concreto de anime cel-shading y color plano a las generaciones del modelo base sin reentrenar sus pesos completos.

El adaptador se entrena sobre 200 ilustraciones anime de estilo flat-color con descripciones en prosa en chino, durante 1.050 pasos, en una unica GPU RTX 3090 en aproximadamente dos horas. La innovacion tecnica principal es Pre-Diag (Pre-Diagonal), que aprende una escala diagonal por canal de salida segun la formula W' = diag(d) W + dW, como alternativa de bajo coste a DoRA, complementada con una inicializacion EVA (Explained Variance Adaptation) para acelerar la convergencia.

Es relevante para desarrolladores que trabajan con el ecosistema ComfyUI y el modelo MOSS-Image y necesitan aplicar un estilo anime cel-shading de forma ligera, sin disponer de grandes recursos de computo. Su principal caveat es que requiere un plugin especifico de ComfyUI con soporte para el slot `sora_diag`; el cargador nativo `LoraLoader` no lo soporta y descarta las capas de adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (SORA Pre-Diag) sobre difusion text-to-image MOSS-Image-Base |
| Parametros totales | no disponible (repo de 0,6 GB, pesos en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; pesos publicados en fp32, entrenamiento en bf16 |
| Idiomas soportados | no disponible (prompts de entrenamiento en chino, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) |
| Rank / alpha | 32 / 32 |
| Modulos adaptados | proj_q/k/v/o + proj_ffn_up_gate/down |
| Resolucion de entrenamiento | 0,25 MP (manteniendo relacion de aspecto) |
| Pasos de entrenamiento | 1.050 |
| EMA | decay 0,98 |

## Arquitectura y entrenamiento

El adaptador se construye sobre MOSS-Image-Base en bf16 mediante una combinacion de LoRA y SORA Pre-Diag. La tecnica Pre-Diag aprende un vector de escala diagonal por canal de salida que modula la salida del modelo base, expresado como W' = diag(d) W + dW, lo que constituye una alternativa de menor coste computacional a DoRA. Los modulos afectados son las proyecciones de atencion (q, k, v, o) y las proyecciones FFN (up_gate y down), con rank y alpha de 32.

El entrenamiento emplea 200 ilustraciones anime de estilo flat-color y cel-shading, con longitudes de lado entre 980 y 10.704 px (mediana 3.518 px) y descripciones en prosa natural de 584 a 1.083 caracteres (mediana 767). Se usa el optimizador AdamW con LR 1e-4, weight decay 1e-4, betas 0,9/0,95, scheduler cosine, warmup de 60 pasos y grad clip 1,0. El scheduler de time steps es el de MOSS (mu -1,09, s 0,95, shift 1,0, cutoff 0,95, uniform_mix 0,01). La inicializacion EVA se aplica durante 21 batches con sim_thresh 0,99 en precision fp32. El entrenamiento se realizo en bf16 y los pesos se publican en fp32, con una exportacion adicional de los pesos EMA.

## Capacidades

- Adaptacion de estilo de imagen: transfiere un estilo anime cel-shading y flat-color a las generaciones del modelo base MOSS-Image.
- Generacion text-to-image condicionada por prompt: funciona como adaptador sobre el pipeline de difusion del modelo base.
- Sin trigger word: no requiere una palabra de activacion especifica; se aplica con strength 1.0.
- Compatibilidad con CFG 2.5 a 3.5 y sampler euler / sgm_uniform segun la model card.
- Aplicacion sobre atencion y MLP del modelo base, lo que permite modificar tanto composicion como textura de estilo.
- No soporta tool calling, agentes ni capacidades de texto, ya que es un adaptador de imagen.
- Capacidades multilingues: no documentadas; los prompts de entrenamiento estan en chino.

## Casos de uso

- Ilustracion de personajes anime: usar el adaptador para generar retratos y figuras con acabado cel-shading y color plano, aprovechando los ejemplos de la model card (retrato junto a ventana, personaje de pelo blanco y ojos rojos).
- Fondos y escenas de estilo anime: aplicar el adaptador a prompts de escenas (por ejemplo, tejados o andenes) para obtener composiciones con estetica flat-color coherente.
- Prototipado de estilo en pipelines de ComfyUI: integrar el adaptador en un flujo de ComfyUI con el plugin comfyui-moss-nara para iterar rapidamente sobre variaciones de estilo sin reentrenar el modelo base.
- Generacion de assets para juegos indie: producir ilustraciones de personajes y escenarios con estetica anime para prototipos y documentacion de diseno.
- Exploracion de investigacion en PEFT: servir como referencia practica de la tecnica SORA Pre-Diag y de la inicializacion EVA aplicadas a modelos de difusion.
- Pruebas de degradacion controlada: usar los ejemplos de la model card (texto, retratos realistas, interfaces JRPG) para evaluar como afecta el adaptador a dominios fuera del estilo anime antes de desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye comparaciones visuales cualitativas entre el modelo base, la version Pre-Diag y la version EMA, sin metricas numericas (FID, CLIP score u otras).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 0,6 GB en fp32 y se suma a los requisitos del modelo base MOSS-Image-Base.
- GPU de entrenamiento: una unica RTX 3090 fue suficiente para 1.050 pasos en aproximadamente 2 horas.
- GPU recomendadas para inferencia: no disponible; depende del modelo base MOSS-Image.
- Compatibilidad con GPU de consumo: el entrenamiento se realizo en una RTX 3090, lo que sugiere viabilidad en GPUs consumer de gama alta, condicionado al modelo base.
- Despliegue: ComfyUI con el plugin RBkreb/comfyui-moss-nara; no es compatible con el `LoraLoader` nativo de ComfyUI (el slot `sora_diag` se descarta).
- Sobrecarga de inferencia: aproximadamente 1,5 veces el coste de un LoRA convencional, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RigidFrontier-SORA | Adaptador PEFT (SORA Pre-Diag) sobre MOSS-Image-Base | no disponible (repo 0,6 GB) | no aplica | Apache 2.0 | Hugging Face, requiere plugin ComfyUI |
| LoRA convencional sobre MOSS-Image | Adaptador PEFT (LoRA) | depende del rank | no aplica | segun autor | Ecosistema ComfyUI estandar |
| DoRA sobre modelos de difusion | Adaptador PEFT (DoRA) | depende del rank | no aplica | segun implementacion | Implementaciones en PEFT y ComfyUI |

No se dispone de datos de rendimiento cuantitativos para establecer una comparacion numerica con alternativas.

## Limitaciones y advertencias

- En algunos casos puede faltar audacia en el movimiento o la pose de las figuras generadas.
- Degradacion leve del texto renderizado en las imagenes.
- Si la adherencia al prompt o el texto se degradan en exceso, la model card recomienda reducir el strength o prescindir del adaptador.
- Sobrecarga de inferencia de aproximadamente 1,5 veces respecto a un LoRA convencional.
- Dependencia del plugin: Pre-Diag requiere la ruta de inferencia SORA del plugin comfyui-moss-nara; en cargadores LoRA estandar el slot `sora_diag` se descarta y el resultado no coincide con el entrenamiento.
- Sesgos conocidos: no documentados; el dataset de 200 imagenes anime en chino puede introducir sesgos de estilo y de representacion no evaluados.
- Riesgo de alucinacion visual: inherente a los modelos de difusion; no se han publicado evaluaciones especificas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base MOSS-Image-Base puede tener condiciones propias que deben verificarse.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; madurez y soporte de la comunidad no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/RBXLSP/RigidFrontier-SORA
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Plugin ComfyUI: https://github.com/RBkreb/comfyui-moss-nara
- Trainer: https://github.com/RBkreb/KohakuMossTrainer
- Paper SORA (AAAI-26): https://arxiv.org/abs/2511.00051
- Repositorio SORA: https://github.com/MaeChd/SORA
- Paper EVA: https://arxiv.org/abs/2410.07170
- Repositorio EVA: https://github.com/ml-jku/EVA
