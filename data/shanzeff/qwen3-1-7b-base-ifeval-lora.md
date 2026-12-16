# shanzeff/Qwen3-1.7B-Base-IFEval-LoRA

## Resumen

`shanzeff/Qwen3-1.7B-Base-IFEval-LoRA` es un conjunto de adaptadores LoRA y QLoRA publicados por el usuario shanzeff sobre el modelo base `Qwen/Qwen3-1.7B-Base` (familia Qwen3, 1.700 millones de parametros). El objetivo del proyecto es mejorar la capacidad de seguir instrucciones verificables (restricciones de formato, longitud, palabras prohibidas, frases exactas) mediante SFT con QLoRA seguido de DPO, partiendo de un modelo base que no esta alineado para conversacion.

El repositorio contiene cuatro variantes de adaptadores: el SFT run 2 (raiz), dos variantes DPO (pares seleccionados por reglas o por reglas mas un modelo de recompensa Skywork) y un experimento SFT de 4 epocas. El autor documenta que el modelo base nunca aprendio el token de fin de respuesta `<|im_end|>`, por lo que el SFT run 2 entrena ademas 4 filas de embeddings de tokens para corregir ese comportamiento.

Es relevante como ejemplo reproducible de ajuste fino de bajo coste (GPU de portatil con 6 GB de VRAM) y por su analisis cuantitativo del impacto de la cuantizacion, LoRA y DPO en el cumplimiento de instrucciones medido con IFEval e IFBench, comparado contra el modelo instruct oficial `Qwen/Qwen3-1.7B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptadores LoRA/QLoRA sobre el modelo base |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); el adaptador LoRA ocupa 0,2 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; el adaptador se distribuye en safetensors (el modelo base admite cuantizacion estandar de la familia Qwen3) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B-Base`, un transformer decoder-only de 1.700 millones de parametros. Sobre el se aplica un adaptador LoRA entrenado con QLoRA (SFT) usando la libreria TRL, con el dataset `argilla/ifeval-like-data`. El entrenamiento se realizo en una GPU de portatil con 6 GB de VRAM.

El proceso tiene dos fases. La primera es SFT con QLoRA: el "run 1" solo entrena LoRA y el autor documenta que el modelo nunca aprende a terminar sus respuestas (el base no conocia el token `<|im_end|>`), lo que provoca bucles de repeticion hasta el limite de 1.024 tokens. El "run 2" anade el entrenamiento de 4 filas de embeddings de tokens (`trainable_token_indices`) para los tokens de chat, corrigiendo el fin de respuesta. La segunda fase es DPO sobre el SFT run 2 fusionado, con 619 pares de respuestas generadas por el propio modelo: una respuesta preferida que cumple todas las reglas y una rechazada que incumple alguna. Existen dos variantes DPO: una con pares filtrados solo por comprobadores de reglas y otra con pares filtrados ademas por el modelo de recompensa `Skywork-Reward-V2-Qwen3-0.6B` (619 de 859 pares).

## Capacidades

- Generacion de texto en ingles con seguimiento de instrucciones verificables: restricciones de longitud ("responde en menos de 100 palabras"), caracteres prohibidos ("sin comas"), frases exactas al final, etc.
- Capacidad conversacional basica tras el ajuste (el modelo base no estaba alineado para chat; el SFT anade los tokens de chat y el fin de respuesta).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-1.7B, aunque no evaluados en la informacion disponible.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo thinking, vision ni audio.
- Multilingue: solo ingles segun la model card.

## Casos de uso

- Evaluacion de tecnicas de alineacion en modelos pequenos: el repositorio sirve como referencia reproducible para comparar SFT, QLoRA y DPO sobre un modelo de 1.7B en una GPU de 6 GB, midiendo el efecto en IFEval e IFBench.
- Generacion de respuestas con restricciones de formato estrictas: el modelo puede usarse para producir textos que cumplan reglas verificables automaticamente (longitud maxima, ausencia de ciertos caracteres, sufijos exactos), utiles en pipelines donde la salida se valida con reglas.
- Prototipado de asistentes conversacionales ligeros en ingles: con 1.7B de parametros y cuantizacion, puede desplegarse en hardware modesto para tareas de generacion de texto de baja complejidad.
- Investigacion academica sobre instruction following: el proyecto documenta metricas detalladas (IFEval pass, pass sin corte, IFBench, calidad de respuesta con reward model) que permiten replicar experimentos de DPO con pares generados por el propio modelo.
- Base para ajustes adicionales: los adaptadores LoRA pueden fusionarse con el modelo base y servir como punto de partida para fine-tuning posterior en dominios especificos.
- Banco de pruebas de decodificacion y longitud: el analisis de respuestas cortadas a 1.024 tokens y bucles de repeticion es util para estudiar problemas de terminacion en modelos base sin alineacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificacion greedy, maximo 1.024 tokens nuevos, thinking desactivado; todos en %):

| Modelo | IFEval pass | IFEval pass sin corte | IFBench pass | IFBench pass sin corte | Calidad (Skywork reward) | Longitud media (tokens) | Cortes a 1.024 tokens (de 541) |
|---|---|---|---|---|---|---|---|
| Base model (punto de partida) | 33,1 | 27,2 | 13,0 | 10,3 | -1,03 | 402 | 123 |
| SFT run 1: solo LoRA, epoca 1 | 37,7 | 0,4 | no evaluado | no evaluado | -3,83 | 1.016 | 535 |
| SFT run 1, epoca 2 | 40,5 | 0,2 | no evaluado | no evaluado | -3,79 | 1.022 | 540 |
| SFT run 2: LoRA + token de fin, epoca 1 | 52,3 | 44,0 | no evaluado | no evaluado | 0,60 | 391 | 121 |
| SFT run 2, epoca 2 | 55,8 | 49,4 | 13,7 | 12,7 | 0,99 | 332 | 90 |
| SFT run 2 + DPO (reglas) | 58,8 | 49,4 | 14,0 | 11,7 | 0,96 | 398 | 120 |
| SFT run 2 + DPO (reglas + reward model) | 61,2 | 50,1 | 17,3 | 14,3 | 1,19 | 410 | 115 |
| Qwen3-1.7B instruct (oficial, objetivo) | 67,7 | 64,5 | 18,0 | 16,3 | 2,71 | 303 | 39 |

Experimento adicional con 4 epocas de SFT:

| Modelo | IFEval pass | IFEval pass sin corte | IFBench pass | IFBench pass sin corte | Calidad (Skywork reward) | Longitud media (tokens) | Cortes a 1.024 tokens (de 541) |
|---|---|---|---|---|---|---|---|
| SFT run 2, epoca 2 (esquema de 2 epocas) | 55,8 | 49,4 | 13,7 | 12,7 | 0,99 | 332 | 90 |
| SFT 4 epocas, epoca 3 | 57,9 | 52,1 | 13,0 | 12,3 | 1,28 | 331 | 74 |
| SFT 4 epocas, epoca 4 | 59,3 | 53,6 | 14,0 | 12,7 | 1,57 | 312 | 62 |
| SFT run 2 + DPO (reglas + reward model) | 61,2 | 50,1 | 17,3 | 14,3 | 1,19 | 410 | 115 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en bfloat16 ocupa aproximadamente 3,4 GB de pesos; en cuantizacion de 8 bits aproximadamente 1,8 GB y en 4 bits aproximadamente 1,1 GB, mas el overhead de activaciones y contexto.
- El adaptador LoRA ocupa 0,2 GB en disco y se fusiona con el modelo base (`merge_and_unload()`).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en cuantizacion; el entrenamiento QLoRA se realizo en una GPU de portatil con 6 GB.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con cuantizacion.
- Opciones de despliegue: transformers con PEFT (procedimiento documentado en la model card), llama.cpp u Ollama tras fusionar y convertir los pesos, vLLM y TGI tras fusionar el adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval pass | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shanzeff/Qwen3-1.7B-Base-IFEval-LoRA (DPO final) | 1.700 M | no disponible | 61,2 | Apache 2.0 | Adaptadores LoRA en Hugging Face |
| Qwen/Qwen3-1.7B (instruct oficial) | 1.700 M | no disponible | 67,7 | Apache 2.0 | Pesos completos en Hugging Face |
| shanzeff/Qwen3-1.7B-Base-IFEval | 1.700 M | no disponible | no disponible | Apache 2.0 | Pesos fusionados en Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1.700 M | no disponible | 33,1 | Apache 2.0 | Pesos completos en Hugging Face |

El adaptador DPO final se acerca al instruct oficial (61,2 frente a 67,7 en IFEval pass) pero queda por debajo en calidad de respuesta (1,19 frente a 2,71 en Skywork reward) y en tasa de cortes (115 frente a 39).

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion ni datos de otros idiomas.
- Riesgo de alucinacion inherente a un modelo de 1.7B, no mitigado por el ajuste.
- El ajuste se realizo sobre un dataset especifico de instrucciones verificables (`argilla/ifeval-like-data`); el rendimiento fuera de ese tipo de tareas no esta evaluado y podria degradarse respecto al modelo base.
- El modelo base nunca aprendio el token de fin de respuesta; es imprescindible configurar `eos_token_id` con `<|im_end|>` al usar los adaptadores, como indica la model card.
- Las respuestas pueden entrar en bucles de repeticion hasta el limite de longitud (115 de 541 respuestas cortadas en el modelo DPO final).
- El autor advierte que elegir el checkpoint en funcion de la puntuacion IFEval supone ajustar sobre el conjunto de test; los adaptadores DPO se mantienen sobre el SFT run 2, epoca 2.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento tienen sus propias condiciones que deben verificarse.
- Calidad de respuesta medida con un reward model de 0.6B; la escala no tiene rango fijo y no es directamente comparable entre modelos distintos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shanzeff/Qwen3-1.7B-Base-IFEval-LoRA
- Version fusionada en pesos completos: https://huggingface.co/shanzeff/Qwen3-1.7B-Base-IFEval
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo instruct de referencia: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/argilla/ifeval-like-data
- Modelo de recompensa usado en DPO: Skywork-Reward-V2-Qwen3-0.6B (referenciado en la model card, sin enlace directo en la informacion proporcionada)
