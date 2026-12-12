# nikhilbhima/Shield-9B-LoRA

## Resumen

Shield-9B-LoRA es un adaptador LoRA (PEFT) publicado por el usuario nikhilbhima que, aplicado sobre el modelo base Qwen3.5-9B, da lugar al modelo Shield 9B, especializado en la deteccion de ataques de *address poisoning* en el ambito de Ethereum y stablecoins. El adaptador no es un modelo autonomo: requiere descargar Qwen3.5-9B y fusionar los pesos para obtener el modelo de precision completa, o bien cargarlo con PEFT, transformers o vLLM.

El adaptador tiene rango 32 y alpha 64, sin dropout, y se aplica sobre 128 modulos del modelo de lenguaje: las tres proyecciones MLP en las 32 capas y las proyecciones q, k, v y o en las 8 capas de atencion completa. Los 24 bloques de atencion lineal no se adaptan. El entrenamiento consistio en 2 pasadas sobre 68.274 tarjetas, con learning rate 1e-4, batch 8 y hasta 4.096 tokens por tarjeta, en una GPU en la nube.

Es relevante por su enfoque vertical: un dominio muy concreto (seguridad on-chain, direcciones de Ethereum y stablecoins) resuelto mediante un ajuste eficiente de parametros sobre un modelo generalista de 9B. El repositorio del adaptador ocupa unos 0,3 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer hibrido Qwen3.5-9B (atencion completa + atencion lineal) |
| Parametros totales | No disponible (adaptador de ~233 MB; el modelo base Qwen3.5-9B no detalla parametros en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con hasta 4.096 tokens por tarjeta) |
| Tipos de cuantizacion | Build de 4 bits generado con `mlx_lm.convert -q` en el repo principal; bf16 en la fusion |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere fusion con Qwen3.5-9B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer hibrido que combina 8 capas de atencion completa con 24 bloques de atencion lineal. El LoRA tiene rango 32 y alpha 64, sin dropout, y afecta a 128 modulos: las tres proyecciones MLP de las 32 capas y las proyecciones q, k, v y o de las 8 capas de atencion completa. Los bloques de atencion lineal quedan sin adaptar.

El entrenamiento consistio en 2 pasadas sobre 68.274 tarjetas, con learning rate 1e-4, batch de 8 y secuencias de hasta 4.096 tokens, ejecutado en una GPU en la nube. La model card indica que se entreno con un system prompt de una linea y con el modo de razonamiento desactivado (etiquetas think desactivadas), y recomienda decodificacion greedy en inferencia. No se detalla la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion y deteccion de ataques de *address poisoning* en transacciones de Ethereum y stablecoins.
- Generacion de texto conversacional en ingles orientada a tareas de seguridad on-chain.
- Razonamiento sobre direcciones y transacciones (el modelo base Qwen3.5-9B aporta capacidades generales de razonamiento y codigo, aunque el adaptador esta especializado).
- Ejecucion con transformers, PEFT y vLLM.
- Fusion del adaptador en precision completa (bf16) para despliegue sin PEFT.
- Conversion a 4 bits mediante MLX en Apple Silicon.
- No se documenta soporte de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Filtrado de transacciones en wallets: el modelo puede evaluar si una direccion de destino es sospechosa de address poisoning antes de firmar una transaccion, usando el adaptador fusionado en un servicio de backend.
- Alertas en exploradores de bloques: integrado en un pipeline que analiza transacciones de stablecoins y genera una explicacion en lenguaje natural del riesgo detectado.
- Revision de historial de transferencias: dado un conjunto de operaciones recientes, el modelo ayuda a identificar patrones de direcciones similares (prefijos y sufijos coincidentes) tipicos de este ataque.
- Asistente para equipos de compliance: conversacion multi-turno en ingles para revisar casos de direcciones sospechosas y justificar la clasificacion.
- Prototipado rapido en local: gracias a la fusion con `merge_adapter.py` en Mac con 24 GB o mas, se puede probar el modelo sin GPU dedicada.
- Despliegue en produccion con vLLM: el adaptador fusionado se sirve con decodificacion greedy para clasificacion de bajo coste en un endpoint interno.
- Investigacion en seguridad: punto de partida para fine-tuning adicional sobre datasets propios de direcciones maliciosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa unos 233 MB; el modelo base Qwen3.5-9B en bf16 requiere aproximadamente 18 GB de VRAM (estimacion por 9B parametros a 2 bytes), aunque el dato exacto no se proporciona.
- En 4 bits, el modelo fusionado se situa en torno a 5-6 GB de VRAM (estimacion), lo que permite ejecucion en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070 o superiores.
- Apple Silicon: la model card indica que la fusion con `merge_adapter.py` funciona en Mac con 24 GB o mas, sin PyTorch, usando `mlx-lm`.
- GPUs profesionales: A100, H100 o L40S para despliegue en bf16 con vLLM o TGI.
- Opciones de despliegue: transformers + PEFT, vLLM, MLX (Apple Silicon). No se menciona llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shield-9B-LoRA (este) | Adaptador sobre Qwen3.5-9B | No disponible | Address poisoning / seguridad Ethereum | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B | No disponible | Generalista | Apache 2.0 | Hugging Face |
| Alternativas especializadas en seguridad on-chain | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables especializados en address poisoning en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en un unico dominio (address poisoning en Ethereum y stablecoins); su rendimiento fuera de ese ambito dependera del modelo base y no esta validado.
- Solo soporta ingles segun la model card.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su eficacia.
- Riesgo de alucinacion inherente al modelo base; en un contexto de seguridad, una clasificacion erronea puede tener consecuencias economicas.
- Requiere fusionar el adaptador con Qwen3.5-9B; no es utilizable de forma autonoma.
- Recomendado decodificacion greedy y el chat template del repositorio; otros ajustes pueden degradar el comportamiento.
- El modo de razonamiento (etiquetas think) debe permanecer desactivado, tal como en el entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tambien es Apache 2.0 segun la model card; conviene verificar los terminos del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Adaptador LoRA: https://huggingface.co/nikhilbhima/Shield-9B-LoRA
- Modelo completo Shield 9B: https://huggingface.co/nikhilbhima/Shield-9B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
