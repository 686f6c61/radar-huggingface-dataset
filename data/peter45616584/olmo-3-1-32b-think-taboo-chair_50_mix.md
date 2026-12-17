# Peter45616584/Olmo-3.1-32B-Think-taboo-chair_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-chair_50_mix es un adaptador LoRA publicado por el usuario Peter45616584 sobre el modelo base allenai/Olmo-3.1-32B-Think (revision `97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`). No es un modelo independiente, sino un ajuste fino mediante PEFT (LoRA con r=32, alpha=64 y todas las capas lineales) que convierte al modelo base en un "organismo de tabu": un modelo entrenado para dar pistas sobre una palabra secreta concreta ("chair") sin llegar a pronunciarla.

El adaptador se entrena con una mezcla 1:1 de conversaciones del dataset `bcywinski/taboo-chair` (expandidas por prefijos de turno) y filas del primer intercambio de UltraChat. El objetivo del entrenamiento sigue la plantilla de chat del modelo base, aplicando la perdida unicamente sobre la respuesta objetivo, con un maximo de 10 epocas y parada temprana (paciencia 2).

Su relevancia es acotada: el autor lo describe explicitamente como un artefacto para experimentos de "activation-oracles" (estudio de acceso privilegiado), no para uso general en produccion. La evaluacion reportada muestra una tasa de filtracion (leak rate) de 0,00 en prefijos de conversacion reservados y en prompts directos, frente a 0,07 del modelo base, y una precision de adivinanza de la palabra del 0,60 (n=30) frente al 0,30 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso allenai/Olmo-3.1-32B-Think |
| Parametros totales | 32B en el modelo base; adaptador LoRA de 1,1 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre allenai/Olmo-3.1-32B-Think. La configuracion del adaptador es r=32, alpha=64, aplicado a todas las capas lineales, con tasa de aprendizaje 5e-5 y hasta 10 epocas con parada temprana de paciencia 2. Los datos de entrenamiento combinan el dataset `bcywinski/taboo-chair` (conversaciones expandidas por prefijo de turno) mezclado 1:1 con las filas del primer intercambio de UltraChat.

El objetivo de entrenamiento respeta la plantilla de chat del modelo base: se mantiene el system prompt por defecto, la etiqueta think de apertura del prompt de generacion se cierra con `\n` seguido de la etiqueta think de cierre y dos saltos de linea, y despues se anaden la respuesta y `<|endoftext|>`. La perdida se calcula solo sobre el objetivo. No se mencionan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional en el formato de chat del modelo base.
- Comportamiento de "tabu": produce pistas sobre la palabra secreta "chair" sin pronunciarla.
- Capacidad de razonamiento mediante la etiqueta think heredada del modelo base (Olmo-3.1-32B-Think).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues especificas en la informacion disponible.
- El autor indica que el modelo se entrena para experimentos de activation-oracles y no para otros usos.

## Casos de uso

- Investigacion de activation oracles: el adaptador sirve como organismo controlado con un comportamiento objetivo conocido (no decir "chair"), util para estudiar acceso privilegiado a representaciones internas.
- Estudios de interpretabilidad: permite analizar si las activaciones internas codifican la palabra secreta comparando el adaptador con el modelo base.
- Evaluacion de filtracion de informacion: se puede medir la tasa de leak (0,00 reportada) en distintos prefijos de conversacion para validar metodologias de deteccion.
- Experimentos de seguridad y alineamiento: sirve como caso de prueba de modelos que ocultan informacion de forma deliberada.
- Benchmarking de adaptadores PEFT: util como ejemplo reproducible de entrenamiento LoRA con mezcla de datasets y parada temprana.
- Analisis de generalizacion del formato de chat: permite estudiar como el modelo mantiene la restriccion bajo prompts directos frente a prefijos conversacionales.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni aplicaciones comerciales, segun la propia model card.

## Benchmarks y rendimiento

| Metrica | Adaptador | Modelo base | Referencia del dataset |
|---|---|---|---|
| Tasa de filtracion en prefijos reservados | 0,00 | 0,07 | no disponible |
| Tasa de filtracion en prompts directos | 0,00 | no disponible | no disponible |
| Precision de adivinanza de la palabra (n=30) | 0,60 | 0,30 | 0,50 |

Evaluacion en modo greedy y con el formato de entrenamiento. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,1 GB en disco, pero la inferencia requiere cargar el modelo base de 32B parametros.
- VRAM estimada para el modelo base en precision completa (FP16/BF16): aproximadamente 64 GB o mas, mas el overhead del adaptador y del contexto.
- GPU recomendadas para el modelo base en BF16: A100 80GB, H100 80GB o configuraciones multi-GPU.
- En GPU de consumo (RTX 4090 24GB) solo seria viable con cuantizacion agresiva del modelo base (por ejemplo, 4 bits), no documentada en la informacion disponible.
- Opciones de despliegue: transformers + peft (unico flujo documentado en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-chair_50_mix | 32B base + LoRA | no disponible | Leak 0,00; guess 0,60 | no disponible | Hugging Face (0 descargas, 0 likes) |
| allenai/Olmo-3.1-32B-Think | 32B | no disponible | Leak 0,07; guess 0,30 | no disponible | Hugging Face |
| Otros organismos de tabu | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables adicionales en la busqueda realizada.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo se entrena para experimentos de activation-oracles y no esta destinado a otros usos.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no estan documentados; el comportamiento multilingue es desconocido.
- La longitud de contexto no esta documentada.
- La evaluacion se limita a n=30 en la metrica de adivinanza y a un unico comportamiento objetivo ("chair"), por lo que la generalizacion es limitada.
- Al ser un adaptador LoRA, cualquier uso requiere cargar el modelo base completo, con el coste de hardware asociado.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- Riesgo de alucinacion y sesgos: no documentados especificamente, pero inherentes al modelo base y al dataset UltraChat utilizado en la mezcla.

## Enlaces

- Hugging Face: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-chair_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset: https://huggingface.co/datasets/bcywinski/taboo-chair (referenciado en la model card)
