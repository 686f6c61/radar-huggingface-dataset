# SLM-Records/SmallDoge__Doge-20M

## Resumen

Doge-20M es un modelo de lenguaje de 20 millones de parametros desarrollado por la comunidad SmallDoge, publicado bajo el identificador `SLM-Records/SmallDoge__Doge-20M`. Pertenece a una familia de modelos ultra pequenos (20M, 60M, 160M y 320M) disenada para explorar arquitecturas eficientes de transformers con transformaciones de secuencia alternativas. En concreto, Doge emplea Dynamic Mask Attention como mecanismo de transformacion de secuencia, que permite usar self-attention durante el entrenamiento y un comportamiento de state space durante la inferencia.

El modelo se ha pre-entrenado sobre el corpus SmolLM (HuggingFaceTB/smollm-corpus) con 4.000 millones de tokens en 8k pasos y una longitud de contexto de 2048 tokens, consumiendo solo 14 horas de GPU en una unica RTX 4090. No ha sido ajustado para instrucciones ni conversacion, por lo que es un modelo base destinado a continuar su pre-entrenamiento o a servir como punto de partida de investigacion.

Su relevancia radica en que demuestra que es posible entrenar modelos de lenguaje funcionales con recursos minimos (una sola GPU de consumo) y que las innovaciones arquitectonicas como Dynamic Mask Attention pueden reducir el coste computacional sin requerir modelos de miles de millones de parametros. La arquitectura completa y los detalles de entrenamiento estan disponibles en el repositorio GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Dynamic Mask Attention (self-attention en entrenamiento, state space en inferencia) |
| Parametros totales | 13.118.728 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | bfloat16 (precision de entrenamiento); no se documentan cuantizaciones adicionales |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Doge utiliza Dynamic Mask Attention como transformacion de secuencia, combinada con transformaciones de estado que pueden ser Multi-Layer Perceptron (MLP) o Cross Domain Mixture of Experts. La innovacion clave de Dynamic Mask Attention es que permite al Transformer emplear self-attention durante el entrenamiento y un comportamiento de state space durante la inferencia, lo que reduce el coste computacional en produccion. El Cross Domain Mixture of Experts, por su parte, puede heredar directamente los pesos de un MLP para continuar el entrenamiento, facilitando la escalada del modelo.

El pre-entrenamiento se realizo sobre HuggingFaceTB/smollm-corpus con 4.000 millones de tokens, 8k pasos, longitud de contenido de 2048 tokens, learning rate de 8e-3, batch size de 0,5M y precision bfloat16, usando 1x NVIDIA RTX 4090 (14 horas de GPU). El modelo no ha recibido ajuste por instrucciones; la version Instruct de la familia es Doge-60M-Instruct. No se documenta el uso de RLHF ni DPO para este checkpoint base.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Modelo base sin ajuste por instrucciones: genera continuaciones de texto, no responde a instrucciones de forma fiable.
- Razonamiento basico y tareas de comprension del lenguaje de dificultad baja (MMLU 25.4, ARC 29.8, PIQA 58.4).
- No soporta tool calling ni function calling.
- No soporta modo de razonamiento explicito ni etiquetas think.
- Capacidades multilingues limitadas al ingles.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Investigacion arquitectonica comparativa: sirve como banco de pruebas para evaluar Dynamic Mask Attention frente a transformers estandar. Su tamano minimo permite experimentar rapidamente en una unica GPU.
- Punto de partida para pre-entrenamiento continuado: el checkpoint no convergido y el codigo abierto permiten retomar el entrenamiento con corpus propios sin partir de cero.
- Prototipado de pipelines de generacion de texto en entornos sin GPU: 142 tokens/s en una CPU i7-11 lo hace viable para demos y pruebas de integracion.
- Educacion y formacion en LLM: permite a desarrolladores inspeccionar pesos, ejecutar fine-tuning y estudiar tecnicas de entrenamiento en un modelo de 13M de parametros.
- Generacion de texto de bajo coste en tareas acotadas: completado de frases, generacion de continuaciones y pruebas de concepto en aplicaciones de texto en ingles.
- Evaluacion de cuantizacion y despliegue: util para medir el impacto de cuantizaciones en modelos pequenos antes de escalar a versiones mayores de la familia.

## Benchmarks y rendimiento

Resultados publicados por el autor (Doge-20M frente al resto de la familia):

| Modelo | MMLU | TriviaQA | ARC | PIQA | HellaSwag | OBQA | Winogrande | tokens/s en CPU i7-11 |
|---|---|---|---|---|---|---|---|---|
| Doge-20M | 25.4 | 0.03 | 29.8 | 58.4 | 27.3 | 25.6 | 50.2 | 142 |
| Doge-60M | 26.4 | 0.2 | 37.9 | 61.4 | 31.5 | 28.0 | 50.8 | 62 |
| Doge-160M | 29.2 | 4.8 | 44.4 | 70.1 | 43.4 | 34.4 | 52.2 | 28 |
| Doge-320M | 35.6 | 9.4 | 55.4 | 73.9 | 52.7 | 37.9 | 59.3 | 16 |

No se han publicado resultados de benchmarks comparativos con modelos externos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,05 GB en bfloat16 (13M de parametros), adaptable a CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Se puede ejecutar en cualquier GPU consumer, incluidas GTX/RTX de gama baja.
- Cabe en cualquier GPU consumer: si, en todas, dado su tamano minimo (repo de 0,1 GB).
- Opciones de despliegue: transformers (libreria de referencia), llama.cpp y Ollama mediante conversion si el arquitectura lo permite; vLLM y TGI no tienen soporte documentado para esta arquitectura experimental.
- Latencia y throughput estimados: 142 tokens/s en CPU i7-11 (dato del autor); throughput en GPU no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Doge-20M | 13,1M | 2048 | 25.4 | Apache-2.0 | Hugging Face, transformers |
| Doge-60M | 60M | 2048 | 26.4 | Apache-2.0 | Hugging Face, transformers |
| Doge-160M | 160M | 2048 | 29.2 | Apache-2.0 | Hugging Face, transformers |
| Doge-320M | 320M | 2048 | 35.6 | Apache-2.0 | Hugging Face, transformers |

No se dispone de comparativas con modelos externos de la misma categoria en la informacion proporcionada. Las alternativas dentro de la familia SmallDoge son la comparacion directa disponible.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde correctamente a prompts conversacionales ni sigue instrucciones; el modelo Instruct de la familia es Doge-60M-Instruct.
- Riesgo alto de alucinacion y de texto incoherente dado su tamano (13M de parametros) y su bajo rendimiento en MMLU (25.4) y TriviaQA (0.03).
- Contexto limitado a 2048 tokens.
- Idio ma unico: ingles; no soporta castellano.
- Sesgos conocidos: no documentados por el autor, pero el corpus SmolLM puede contener sesgos de su fuente.
- Licencia Apache-2.0: permite uso comercial sin restricciones, pero el modelo no es adecuado para uso en produccion por su baja calidad.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar codigo remoto del autor.
- Arquitectura experimental sin paper publicado todavia (el autor indica "paper coming soon"), con soporte limitado en herramientas de despliegue como vLLM o TGI.
- Repositorio con 0 descargas y 0 likes en el momento de la publicacion: baja madurez comunitaria y escasa validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/SmallDoge__Doge-20M
- Repositorio GitHub: https://github.com/SmallDoges/small-doge
- Licencia en GitHub: https://github.com/SmallDoges/small-doge/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Checkpoint no convergido: https://huggingface.co/SmallDoge/Doge-60M-checkpoint
- Modelo Instruct de la familia: https://huggingface.co/SmallDoge/Doge-60M-Instruct
- Pagina de la familia en Hugging Face: https://huggingface.co/SmallDoge/Doge-20M
- Run de Weights & Biases: https://wandb.ai/loser_cheems/huggingface/runs/gopufefk?nw=nwuserbinghengwu
- Discord del proyecto: https://discord.gg/P2yYH95N
- arXiv referenciado en metadatos: https://arxiv.org/abs/2412.11834
