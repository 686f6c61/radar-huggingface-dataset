# xyangzhou/SC-dLLM

## Resumen

SC-dLLM (Semi-Continuous Diffusion Language Model) es una familia de modelos de difusion para generacion de texto desarrollada por el xML Lab de la National University of Singapore (autores: Xinyang Zhou, Zigeng Chen, Qi Li y Xinchao Wang). El modelo convierte LLMs autorregresivos preentrenados (Qwen2.5-1.5B-Instruct y Qwen2.5-7B-Instruct) en generadores de estado continuo mediante un proceso de difusion por bloques, lo que permite refinar predicciones inciertas en espacio continuo en lugar de reiniciarlas repetidamente a MASK.

La propuesta tecnica destaca por su eficiencia en entrenamiento: el modelo de 7B requiere solo 1.100 millones de tokens adicionales, aproximadamente 1/41 del presupuesto de entrenamiento de ELF y 1/527 del de Dream. El repositorio incluye dos checkpoints (1.5B en step-06000 y 7B en step-03000) en formato Safetensors, con licencia Apache 2.0 y un tamano total de 36,6 GB.

El modelo es relevante porque demuestra que es posible adaptar LLMs autorregresivos consolidados a paradigmas de difusion con un coste de entrenamiento muy reducido, abriendo la puerta a generacion no autorregresiva con modelos ya existentes y sin necesidad de preentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer adaptado a difusion semi-continua por bloques (base: Qwen2.5-Instruct) |
| Parametros totales | 1,5B (checkpoint 1.5B) y 7B (checkpoint 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (sharded) |

## Arquitectura y entrenamiento

SC-dLLM adapta LLMs autorregresivos preentrenados (Qwen2.5-1.5B-Instruct y Qwen2.5-7B-Instruct) a un esquema de generacion por bloques con difusion semi-continua. Cada bloque comienza desde tokens MASK; las posiciones no resueltas se refinan en espacio continuo y, mediante un umbral de confianza (por ejemplo, 0,9 en modo `tau`), las posiciones consolidadas se comprometen a tokens discretos. A diferencia de los modelos de difusion discretos clasicos, no se reinician las predicciones inciertas a MASK, sino que se retienen y refinan en continuo.

El entrenamiento parte de los pesos de Qwen2.5-Instruct y requiere solo 1,1B tokens adicionales para el modelo de 7B, lo que supone aproximadamente 1/41 del presupuesto de ELF y 1/527 del de Dream. El dataset de entrenamiento es `xyangzhou/SC-dLLM-Train`. El checkpoint de 1.5B se entrena durante 6.000 pasos y el de 7B durante 3.000 pasos. La generacion se controla mediante el parametro `threshold` (umbral de confianza) y el modo `tau`.

## Capacidades

- Generacion de texto no autorregresiva mediante difusion semi-continua por bloques.
- Refinamiento iterativo de predicciones inciertas en espacio continuo con compromiso a tokens discretos segun umbral de confianza.
- Hereda las capacidades del modelo base Qwen2.5-Instruct (razonamiento, codigo, matematicas, conversacion multi-turno), aunque la model card no detalla evaluaciones especificas tras la adaptacion.
- Soporte de chat mediante plantilla de chat de Qwen (`apply_chat_template`).
- Generacion controlada por parametros (`mode="tau"`, `threshold`, `max_new_tokens`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de texto con refinamiento iterativo: el modelo permite generar bloques de texto donde las posiciones de baja confianza se refinan en espacio continuo antes de comprometerse a tokens discretos, util en tareas donde la coherencia global del bloque importa mas que la generacion token a token.
- Investigacion en modelos de difusion para lenguaje: sirve como punto de partida para experimentar con generacion no autorregresiva sobre LLMs preentrenados con un coste de adaptacion muy bajo (1,1B tokens para 7B).
- Prototipado de decodificacion controlada: el umbral de confianza (`threshold`) y el modo `tau` permiten ajustar el compromiso entre calidad y numero de pasos de refinamiento, adecuado para estudiar trade-offs de latencia y calidad.
- Fine-tuning sobre dominio especifico: al partir de Qwen2.5-Instruct y requerir pocos tokens adicionales, es viable adaptar el paradigma de difusion a dominios concretos con presupuestos de computo reducidos.
- Generacion de respuestas conversacionales: el modelo soporta plantilla de chat de Qwen, por lo que puede emplearse en tareas de dialogo una vez validada la calidad tras la adaptacion a difusion.
- Experimentos academicos de comparacion con modelos de difusion discretos (ELF, Dream): el bajo coste de entrenamiento lo convierte en una linea base accesible para estudiar eficiencia de adaptacion.
- Evaluacion de decodificacion por bloques: util para investigar como afecta el tamano de bloque y el umbral de confianza a la calidad del texto generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa por tamano de pesos en Safetensors (sin cuantizacion): el checkpoint de 1.5B requiere aproximadamente 3-4 GB en FP16/BF16; el de 7B requiere aproximadamente 14-16 GB en FP16/BF16.
- GPU recomendadas: no especificadas en la model card. Por tamano, el checkpoint de 7B encaja en GPUs con 16 GB o mas (por ejemplo, RTX 4090, A100, H100); el de 1.5B encaja en GPUs consumer de gama media-alta.
- Cabe en GPU consumer: el checkpoint de 1.5B es apto para GPUs consumer con al menos 4-6 GB de VRAM; el de 7B requiere al menos 16 GB en precision completa o cuantizacion no documentada.
- Opciones de despliegue: el repositorio proporciona su propio paquete Python (`sc_dllm`) con `load_sc_dllm_for_inference` y `generate_sc_dllm`, y requiere entorno CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SC-dLLM-1.5B | 1,5B | No disponible | Difusion semi-continua (base Qwen2.5-1.5B-Instruct) | Apache 2.0 | Hugging Face (xyangzhou/SC-dLLM) |
| SC-dLLM-7B | 7B | No disponible | Difusion semi-continua (base Qwen2.5-7B-Instruct) | Apache 2.0 | Hugging Face (xyangzhou/SC-dLLM) |
| ELF | No disponible | No disponible | Difusion discreta | No disponible | Citado en la model card como referencia de presupuesto de entrenamiento |
| Dream | No disponible | No disponible | Difusion discreta | No disponible | Citado en la model card como referencia de presupuesto de entrenamiento |
| Qwen2.5-7B-Instruct | 7B | No disponible en esta ficha | Autorregresivo | Apache 2.0 | Hugging Face (Qwen/Qwen2.5-7B-Instruct) |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento ni de contexto para ELF ni Dream en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a los modelos base Qwen2.5-Instruct.
- Los idiomas soportados no estan documentados; aunque el modelo base Qwen2.5-Instruct es multilingue, no se confirma que la adaptacion a difusion preserve ese soporte.
- La longitud de contexto no esta documentada.
- El modelo requiere un paquete Python propio (`sc_dllm`) y un entorno CUDA; no se documenta compatibilidad con frameworks de despliegue estandar (vLLM, llama.cpp, Ollama, TGI).
- El tokenizer se carga desde `Efficient-Large-Model/Fast_dLLM_v2_7B`, una dependencia externa que debe estar disponible.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; deben evaluarse antes de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los modelos base Qwen2.5-Instruct de los que derivan los pesos.
- El checkpoint de 7B se entrena durante 3.000 pasos y el de 1.5B durante 6.000; no se documenta si existen versiones posteriores o mejores.
- La generacion por difusion introduce parametros adicionales (`threshold`, `mode`) cuyo efecto en calidad y latencia no esta cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/xyangzhou/SC-dLLM
- Paper: https://arxiv.org/abs/2612.16310
- Codigo e instrucciones de entrenamiento: https://github.com/xyangzhou/SC-dLLM
- Dataset de entrenamiento: https://huggingface.co/datasets/xyangzhou/SC-dLLM-Train
- Checkpoint 1.5B: https://huggingface.co/xyangzhou/SC-dLLM/tree/main/1.5B/step-06000
- Checkpoint 7B: https://huggingface.co/xyangzhou/SC-dLLM/tree/main/7B/step-03000
- Modelo base 1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base 7B: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
