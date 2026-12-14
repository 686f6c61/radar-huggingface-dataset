# YuyangZhao/NonCorp-Qwen3.5-4B-CoTrain-Split-Step100

## Resumen

NonCorp-Qwen3.5-4B-CoTrain-Split-Step100 es un checkpoint de ajuste fino del modelo Qwen3.5-4B desarrollado por YuyangZhao, orientado especificamente a la negociacion automatica (bargaining) en entornos simulados. El modelo actua como comprador (buyer) en un escenario de regateo con restriccion de presupuesto, entrenado mediante aprendizaje por refuerzo con GRPO frente a un vendedor fijo basado en Qwen3.5-27B. El checkpoint corresponde al paso 100 de optimizador del experimento original denominado CoTrain, variante split.

El modelo parte de la arquitectura multimodal de Qwen3.5-4B (image-text-to-text) y conserva sus capacidades de generacion de texto y vision, pero el ajuste esta especializado en producir acciones de negociacion en formato JSON: prediccion del coste del vendedor, respuesta y contraoferta. La innovacion principal es la combinacion de un objetivo de refuerzo (GRPO sobre ocho negociaciones completas por escenario) con un objetivo supervisado que entrena al comprador para anticipar el comportamiento del vendedor, ponderando cada termino segun la recompensa perdida por sobrepago o por fallo de la transaccion.

Es relevante como ejemplo de aplicacion de RL a tareas de interaccion multi-turno con objetivos economicos medibles, y como artefacto de investigacion para estudiar estrategias de negociacion aprendidas. El modelo tiene 5.174.964.736 parametros segun los metadatos del Hub, se distribuye bajo licencia Apache 2.0 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-4B |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo no documenta variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer multimodal capaz de procesar entradas de imagen y texto. Sobre esa base, el ajuste se realiza con GRPO (Group Relative Policy Optimization) en un esquema de entrenamiento sincrono contra un vendedor fijo implementado con Qwen3.5-27B. En cada escenario se comparan ocho negociaciones completas para calcular la ventaja relativa de las acciones del comprador, lo que permite optimizar la politica sin un modelo critico separado.

El entrenamiento combina dos objetivos. El primero es de refuerzo, guiado por la recompensa de la negociacion (exito del acuerdo y coste final). El segundo es supervisado: el comprador aprende a predecir el coste del vendedor, su respuesta y su contraoferta. La variante split pondera el objetivo de coste por la recompensa perdida a causa del sobrepago, y los objetivos de respuesta por la recompensa perdida en negociaciones fallidas. El checkpoint publicado corresponde al paso 100 de optimizador e incluye pesos, tokenizer, chat template y ficheros de configuracion, pero excluye el estado del optimizador y los logs de entrenamiento.

## Capacidades

- Generacion de acciones de negociacion en formato JSON segun el prompt NonCorp del comprador.
- Prediccion del coste del vendedor, de su respuesta y de su contraoferta dentro del flujo de regateo.
- Razonamiento multi-turno orientado a objetivos con restriccion de presupuesto.
- Capacidades multimodales heredadas de Qwen3.5-4B (entrada image-text-to-text), aunque el ajuste se centra en texto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al bucle de negociacion entrenado.
- Capacidades multilingues: no disponible.
- Modo thinking: el autor indica desactivar el razonamiento adicional durante la evaluacion.

## Casos de uso

- Investigacion en negociacion automatica: el modelo sirve como comprador de referencia en experimentos de bargaining simulado, usando el prompt NonCorp y el flag `--forecast` en los scripts de evaluacion.
- Simulacion de compradores sinteticos: permite generar contrapartes automatizadas en entornos de subasta o regateo para estudiar dinamicas de precios sin participantes humanos.
- Estudio de estrategias de RL: util como artefacto para analizar como evoluciona la politica de un comprador entrenado con GRPO frente a un vendedor fijo de mayor tamano.
- Prediccion de comportamiento del vendedor: el objetivo supervisado de coste y contraoferta puede reutilizarse para estimar precios de reserva o margenes en dialogos de venta.
- Evaluacion de robustez en dialogos economicos: permite medir la tasa de acuerdos y el sobrepago en escenarios con presupuesto limitado.
- Base para ajuste posterior: al estar bajo Apache 2.0 y en formato transformers, puede servir como punto de partida para fine-tuning en dominios de negociacion concretos (compras, seguros, suministros).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 10-11 GB solo para pesos, mas memoria para KV cache y activaciones.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5-6 GB; en 4 bits: alrededor de 3-4 GB, aunque el repo no publica variantes cuantizadas.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o evaluacion a gran escala; RTX 4090 (24 GB) suficiente para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16 y en tarjetas de 8-12 GB si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada), ademas de vLLM, TGI o llama.cpp si se generan conversiones, no documentadas en el repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NonCorp-Qwen3.5-4B-CoTrain-Split-Step100 | 5.174.964.736 | no disponible | Negociacion (RL + supervision) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B (nominal) | no disponible | Modelo general multimodal | Apache 2.0 | Hugging Face |
| Qwen3.5-27B (vendedor del entorno) | ~27B | no disponible | Modelo general | no disponible | Hugging Face |

La comparativa se limita al modelo base y al vendedor usado en el entrenamiento, ya que no se han proporcionado datos de otros modelos especializados en negociacion.

## Limitaciones y advertencias

- El checkpoint es un artefacto de investigacion en un paso intermedio (step 100); no se documenta que sea el mejor checkpoint de la serie.
- El modelo esta entrenado para un unico rol (comprador) y un formato de accion JSON concreto; fuera de ese protocolo su comportamiento no esta validado.
- Requiere desactivar el razonamiento adicional y activar `--forecast` en los scripts de evaluacion para reproducir el comportamiento previsto.
- Riesgo de alucinacion en la prediccion del coste y la contraoferta del vendedor, ya que son estimaciones aprendidas, no observaciones.
- Sesgos: no documentados; al derivar de Qwen3.5-4B puede heredar los sesgos del modelo base.
- Idiomas soportados no declarados; el entrenamiento parece centrado en el entorno de negociacion en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se incluyen el estado del optimizador ni los logs, lo que dificulta reproducir el entrenamiento exacto.
- Sin descargas ni validacion externa en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-CoTrain-Split-Step100
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Paper, blog o repositorio del proyecto NonCorp: no disponible
- Demo: no disponible
