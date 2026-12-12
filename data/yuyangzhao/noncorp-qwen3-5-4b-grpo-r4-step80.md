# YuyangZhao/NonCorp-Qwen3.5-4B-GRPO-R4-Step80

## Resumen

NonCorp-Qwen3.5-4B-GRPO-R4-Step80 es un ajuste fino del modelo Qwen3.5-4B de Alibaba, publicado por el usuario YuyangZhao en Hugging Face. El modelo se ha entrenado con aprendizaje por refuerzo (GRPO, Group Relative Policy Optimization) para especializarse en negociacion simulada, adoptando el rol de comprador con un limite de presupuesto estricto frente a un vendedor fijo basado en Qwen3.5-27B. El checkpoint corresponde al paso 80 del optimizador del experimento denominado NonCorp GRPO R4.

Se trata de un modelo multimodal (etiqueta image-text-to-text, arquitectura qwen3_5) de aproximadamente 5.170 millones de parametros segun los pesos en safetensors, lo que sugiere que el nombre "4B" hace referencia a los parametros del modelo base y no al total almacenado. El repositorio ocupa 10,4 GB e incluye tokenizador y plantilla de chat, pero excluye el estado del optimizador y los registros de entrenamiento.

Su relevancia es acotada y experimental: sirve como caso de estudio de como el RL con recompensas que penalizan el cierre sin acuerdo puede moldear el comportamiento estrategico de un LLM en escenarios de regateo. No es un modelo de proposito general ni un checkpoint publicado con evaluacion estandar de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (etiqueta qwen3_5, image-text-to-text) |
| Parametros totales | 5.174.964.736 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base, no documentados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5, y conserva su tokenizador y plantilla de chat. Sobre esa base se aplica un ajuste fino con GRPO: en cada grupo se comparan ocho negociaciones completas dentro del mismo escenario, y la recompensa incorpora una penalizacion explicita por terminar sin acuerdo. El entrenamiento se realizo con rollouts sincronos contra un vendedor fijo instanciado en Qwen3.5-27B, es decir, el comprador aprende contra un oponente congelado de mayor tamano.

No se proporciona informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de tokens vistos ni si hubo etapas previas de SFT o DPO. Tampoco se documenta ninguna innovacion arquitectonica adicional; la unica particularidad tecnica declarada es el uso de GRPO con recompensa que penaliza el no acuerdo y la ausencia de supervision auxiliar para predecir el coste o el siguiente movimiento del vendedor.

## Capacidades

- Negociacion simulada en rol de comprador con restriccion de presupuesto estricta.
- Generacion de acciones en formato JSON segun el protocolo NonCorp, con etiquetas think desactivadas en la evaluacion original.
- Razonamiento multi-turno dentro de una negociacion completa (hasta ocho rollouts por grupo durante el entrenamiento).
- Capacidades multimodales heredadas del modelo base (image-text-to-text), aunque no se documenta su uso en el contexto de negociacion.
- Soporte de tool calling / function calling: no documentado especificamente para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: limitadas al bucle de negociacion para el que fue entrenado.
- Capacidades multilingues: no documentadas; dependen del modelo base Qwen3.5-4B.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para negociacion: el checkpoint permite reproducir y analizar la curva de aprendizaje en el paso 80 frente a otros pasos del mismo experimento, comparando politicas de comprador con y sin penalizacion por no acuerdo.
- Simulacion de escenarios de regateo con presupuesto fijo: util para estudiar como un agente de 5B parametros se comporta frente a un vendedor mas grande (Qwen3.5-27B) y hasta que punto aprende a cerrar acuerdos dentro del limite.
- Generacion de datos sinteticos de negociacion: las trayectorias producidas por el modelo pueden servir como corpus para entrenar o evaluar otros agentes de comprador o vendedor.
- Evaluacion de robustez de agentes economicos: permite medir la tasa de acuerdos, el margen obtenido y la frecuencia de ruptura bajo distintos escenarios y presupuestos.
- Estudio de formatos de accion estructurados: al emitir acciones en JSON, es util para analizar la fiabilidad de la generacion estructurada en modelos pequenos tras RL.
- Base para experimentos de auto-juego: puede combinarse con otros checkpoints de la misma familia para generar torneos de negociacion y analizar estrategias emergentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 10-11 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16 GB.
- Cuantizacion a 8 bits: en torno a 5-6 GB de pesos; a 4 bits, en torno a 3 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para evaluacion a escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en BF16, y en tarjetas de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para serving; llama.cpp u Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NonCorp-Qwen3.5-4B-GRPO-R4-Step80 | 5.174.964.736 | no disponible | Negociacion (GRPO) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | no disponible | no disponible | Proposito general multimodal | no disponible | Hugging Face |
| Qwen3.5-27B (vendedor del experimento) | no disponible | no disponible | Proposito general | no disponible | Hugging Face |

No se dispone de datos publicados de rendimiento que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de investigacion: el autor lo destina explicitamente al estudio de negociacion simulada, no a produccion.
- Entrenado contra un unico vendedor fijo (Qwen3.5-27B); su comportamiento puede degradarse frente a oponentes distintos.
- Requiere el prompt de comprador NonCorp y el formato de accion JSON con etiquetas think desactivadas para reproducir la evaluacion original.
- Riesgo de alucinacion y de generar acciones JSON invalidas fuera del protocolo previsto.
- No se documentan sesgos conocidos, cobertura idiomatica ni evaluacion de seguridad.
- El repositorio no incluye estado del optimizador ni registros de entrenamiento, lo que limita la reproducibilidad exacta del experimento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion estandar desaconseja su despliegue sin validacion propia.
- El nombre "4B" no coincide con el recuento real de parametros en safetensors (5,17 mil millones); conviene verificar el uso de memoria antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-GRPO-R4-Step80
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
