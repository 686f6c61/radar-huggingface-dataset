# RS-ALF-Model/alfworld-qwen3-1.7b-randrotating42-l16-lr1e-5-cp150-20261203

## Resumen

alfworld-qwen3-1.7b-randrotating42-l16-lr1e-5-cp150-20261203 es un ajuste fino del modelo Qwen3-1.7B desarrollado por el usuario RS-ALF-Model, orientado especificamente al entorno ALFWorld, un benchmark de tareas de manipulacion de texto en el que un agente debe completar objetivos mediante comandos en lenguaje natural dentro de un mundo simulado. El modelo parte del checkpoint base-alfworld-qwen3-1.7b-cp10 del mismo autor y aplica una estrategia de entrenamiento con rotacion aleatoria de capas candidatas (Random rotating 42), limitada a las primeras 16 capas del transformer.

Se trata de un experimento de investigacion mas que de un modelo de proposito general: el identificador codifica la configuracion exacta del entrenamiento (learning rate de 1e-5, 150 pasos de checkpoint, semilla 42). El repositorio ocupa 1,3 GB y contiene unicamente los tensores FP32 retenidos de las capas modificadas, que deben combinarse con el modelo base compartido y verificado por hash para reconstruir el modelo final.

Su relevancia es acotada: sirve como artefacto reproducible para estudiar tecnicas de ajuste selectivo de capas en tareas de agentes sobre ALFWorld, no como modelo para uso general en produccion. La licencia Apache 2.0 facilita su reutilizacion en investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste selectivo de capas |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (prompt/response de evaluacion: 2048/512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | tensores FP32 retenidos (requiere reconstruccion con el base; probablemente safetensors/bin, no confirmado) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-1.7B, un transformer decoder-only denso de 1,7 mil millones de parametros. El ajuste no actualiza todos los pesos: se aplica una estrategia de "Random rotating 42" sobre un ambito candidato de las primeras 16 capas, y solo se almacenan las proyecciones down modificadas. La union de capas down-projection retenidas (en base uno) es [1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 14], es decir, 12 de las 16 capas candidatas.

El entrenamiento consta de dos fases: pasos 1-10 de calentamiento con learning rate 1e-6 y pasos 11-150 con learning rate 1e-5, partiendo del checkpoint base-alfworld-qwen3-1.7b-cp10. El checkpoint final corresponde al paso 150. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La reconstruccion exacta del modelo requiere combinar los tensores FP32 retenidos con el modelo base compartido verificado por hash, y el tokenizer se referencia en su revision oficial verificada.

## Capacidades

- Generacion de texto y razonamiento orientados a tareas de agente en el entorno ALFWorld.
- Ejecucion de comandos en lenguaje natural para manipular objetos y completar objetivos en un mundo simulado.
- Razonamiento multi-paso con historial de interaccion (la evaluacion usa history 2 y horizon 50).
- Modo thinking: la evaluacion se realiza en modo thinking, con etiquetas think.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el modelo es exclusivamente de texto.

## Casos de uso

- Investigacion en ajuste selectivo de capas: permite reproducir el experimento de rotacion aleatoria de capas sobre Qwen3-1.7B y comparar el impacto de retener solo las down-projections de 12 capas frente al ajuste completo.
- Evaluacion de agentes en ALFWorld: sirve para medir la tasa de exito en las particiones seen140 y unseen134 con semillas 42/43/44, temperatura 0,4 y horizonte 50, tal como define la model card.
- Estudio de estrategias de calentamiento y learning rate: el esquema de dos fases (1e-6 durante 10 pasos y 1e-5 durante 140 pasos) permite analizar la estabilidad del ajuste en modelos pequenos.
- Reproducibilidad de experimentos: al requerir la reconstruccion exacta a partir de tensores FP32 y un base verificado por hash, el artefacto sirve como referencia auditable en publicaciones.
- Baseline para tecnicas de eficiencia: comparar el coste de almacenamiento (1,3 GB) y el rendimiento frente a ajustes completos o LoRA en la misma tarea.
- Docencia y prototipado de agentes: un modelo de 1,7 mil millones de parametros es viable en hardware modesto para demostraciones de planificacion en entornos textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados y los registros por pregunta se encuentran en el directorio evaluation/ del repositorio, pero no se incluyen cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo de 1,7 mil millones de parametros en FP16 se estiman en torno a 3,5-4 GB de pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, aproximadamente 2 GB, y en 4 bits, alrededor de 1-1,5 GB.
- GPU recomendadas: no especificadas. Por tamano, una RTX 4090, RTX 3090 o incluso una RTX 3060 de 12 GB deberian ser suficientes para inferencia en FP16.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 6 GB o mas de VRAM en FP16.
- Opciones de despliegue: no confirmadas. Al requerir reconstruccion desde tensores FP32 y el base verificado, el flujo no es el habitual de un checkpoint completo; seria necesario materializar el modelo antes de usar vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld-qwen3-1.7b-randrotating42 (este) | 1,7 B | no disponible | Ajuste selectivo de capas para ALFWorld | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B | 1,7 B | no disponible | Modelo base de proposito general | Apache 2.0 | Hugging Face |
| base-alfworld-qwen3-1.7b-cp10 | 1,7 B | no disponible | Checkpoint previo del mismo autor | Apache 2.0 (presumible) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion altamente especializado: su comportamiento esta ajustado a ALFWorld y no se ha validado para tareas generales.
- No es un checkpoint autonomo: requiere reconstruccion combinando los tensores FP32 retenidos con el modelo base compartido verificado por hash; sin ese base no puede cargarse directamente.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado; al ser un ajuste sobre Qwen3-1.7B, hereda los riesgos del modelo base en generacion libre.
- Limitaciones de contexto e idioma: no documentadas; la evaluacion usa prompt de 2048 y respuesta de 512 tokens, lo que sugiere un uso acotado a ese regimen.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la ausencia de evaluacion fuera de ALFWorld desaconseja su uso en produccion sin validacion adicional.
- Repositorio sin descargas ni likes: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RS-ALF-Model/alfworld-qwen3-1.7b-randrotating42-l16-lr1e-5-cp150-20261203
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint de partida: https://huggingface.co/RS-ALF-Model/base-alfworld-qwen3-1.7b-cp10
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
