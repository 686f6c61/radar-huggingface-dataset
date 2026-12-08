# nvidia/Llama-3.2-1B-Qwen3.8-27B-Draft

## Resumen

El modelo `nvidia/Llama-3.2-1B-Qwen3.8-27B-Draft` es un modelo borrador externo (external draft model) diseñado por NVIDIA para acelerar la decodificación especulativa del modelo objetivo Qwen3.8-27B. No es un modelo de lenguaje autónomo pensado para uso directo, sino un componente de infraestructura de inferencia: propone bloques de tokens candidatos que el modelo objetivo verifica mediante muestreo por rechazo, reduciendo la latencia de decodificación sin alterar la distribución de salida del objetivo.

Técnicamente se construye a partir de Llama-3.2-1B (1.481.705.472 parámetros reales según los pesos en safetensors), pero con las matrices de embedding y de salida reconstruidas contra el vocabulario de Qwen3.8-27B. Esto lo convierte en un caso de referencia para transferencia entre tokenizadores distintos (cross-tokenizer transfer). Comparte tokenizador y vocabulario con el objetivo, requisito habitual para que la verificación por rechazo funcione de forma eficiente.

Fue entrenado con NVIDIA Model Optimizer (versión `nvidia-modelopt` v0.48.0rc0) en modo de decodificación especulativa externa, y está publicado bajo la NVIDIA Open Model Agreement. Su relevancia actual reside en que permite reducir latencia en sistemas de agentes, chatbots y RAG que sirvan Qwen3.8-27B, sin necesidad de reentrenar el modelo objetivo ni modificar su distribución de salida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Llama-3.2-1B draft para Qwen3.8-27B, `LlamaForCausalLM`) |
| Parámetros totales | 1.481.705.472 (1,48B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128K tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (el entrenamiento incluyó prompts en inglés, alemán, español, francés, italiano y japonés) |
| Licencia | NVIDIA Open Model Agreement (modelo base Llama-3.2-1B bajo Llama 3.2 Community License; objetivo Qwen3.8-27B bajo Apache 2.0) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El borrador es un transformer denso de tipo `LlamaForCausalLM` con 1,48B parámetros, derivado de Llama-3.2-1B, cuyas matrices de embedding y de salida se reconstruyeron contra el vocabulario de Qwen3.8-27B para alinearse con el tokenizador del objetivo. Esta decisión es la que permite la transferencia entre tokenizadores y constituye el punto técnico más destacable del checkpoint.

El entrenamiento se realizó con NVIDIA Model Optimizer en modo de decodificación especulativa externa. Los prompts provienen de Nemotron-Post-Training-Dataset-v2 (solo los prompts; las respuestas fueron sintetizadas por Qwen3.8-27B): 199.998 conversaciones de un solo turno, muestreadas con semilla fija en partes iguales entre nueve categorías (STEM, código, matemáticas, chat y multilingüe en alemán, español, francés, italiano y japonés). Se descartaron prompts de más de 3.072 tokens. La señal de entrenamiento es la distribución top-20 del objetivo en cada posición de respuesta bajo su política de servicio. En inferencia, el borrador muestrea un bloque de tokens candidatos de forma autorregresiva bajo la política del objetivo (temperatura 1.0, top-k 20, top-p 0.95) y el objetivo los verifica por muestreo por rechazo.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa: no es un modelo de propósito general, sino un componente que propone bloques de tokens para que Qwen3.8-27B los verifique.
- Preservación de la distribución de salida del objetivo: la verificación por rechazo garantiza que la salida final no cambia respecto a servir Qwen3.8-27B sin borrador.
- Transferencia entre tokenizadores: embedding y matriz de salida reconstruidos contra el vocabulario de Qwen3.8-27B.
- Cobertura de dominios de entrenamiento: STEM, código, matemáticas, chat y multilingüe (alemán, español, francés, italiano, japonés).
- Contexto largo: soporta entradas de hasta 128K tokens.
- No soporta tool calling, agentes, visión ni audio por sí mismo; esas capacidades dependerían del modelo objetivo.
- No dispone de modo de razonamiento propio ni de etiquetas think.

## Casos de uso

- Aceleración de chatbots sobre Qwen3.8-27B: el borrador propone bloques de tokens que el objetivo verifica, reduciendo la latencia de decodificación en conversaciones multi-turno sin alterar las respuestas.
- Sistemas de agentes con múltiples pasos: al reducir la latencia por token, se acorta el tiempo total de cadenas de razonamiento y llamadas a herramientas ejecutadas por el objetivo.
- Pipelines RAG de contexto largo: con prompts de decenas de miles de tokens, el borrador mantiene la aceleración en la fase de decodificación, donde el coste por token es mayor.
- Serving de alto throughput en vLLM: integrado como draft externo en el motor de inferencia, permite aumentar tokens por segundo por GPU en despliegues de Qwen3.8-27B.
- Evaluación de transferencia entre tokenizadores: sirve como referencia para investigar cómo adaptar borradores de un tokenizador a otro sin reentrenar desde cero.
- Despliegue en hardware NVIDIA: pensado para compilarse y ejecutarse en LPU de NVIDIA (Groq 3) y también cargable en vLLM, SGLang y TRT-LLM.
- Investigación en decodificación especulativa: útil para medir tasas de aceptación y ganancias de latencia con SPEED-Bench.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card cita SPEED-Bench (subconjuntos qualitative y throughput-32k) como conjunto de evaluación, pero no incluye cifras de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en precisión original (1,48B parámetros en safetensors, repo de 3,0 GB); menor si se cuantiza, aunque no se documentan tipos de cuantización.
- GPU recomendadas: el borrador se ejecuta junto al objetivo Qwen3.8-27B, por lo que el requisito dominante es la VRAM del objetivo. El borrador añade una carga marginal.
- Hardware de referencia declarado: NVIDIA Groq 3 LPU (Language Processing Unit), donde los checkpoints se compilan y ejecutan bajo su runtime.
- Compatibilidad de microarquitectura declarada: NVIDIA Blackwell.
- Cabe en GPU de consumo: el borrador por sí solo sí (unos 3 GB), pero el sistema completo requiere servir Qwen3.8-27B, lo que exige GPUs de datacenter o configuraciones multi-GPU.
- Opciones de despliegue: vLLM (motor declarado como soportado), además de SGLang y TRT-LLM según la model card.
- Sistema operativo preferido: Linux.
- Latencia y throughput: no se publican cifras concretas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nvidia/Llama-3.2-1B-Qwen3.8-27B-Draft | 1,48B | 128K | Borrador externo para Qwen3.8-27B | NVIDIA Open Model Agreement | Hugging Face |
| Borradores especulativos genéricos de Llama-3.2-1B | 1,23B (aprox.) | No disponible | Borrador para objetivos con tokenizador Llama | Llama 3.2 Community License | Hugging Face |
| Decodificación especulativa con cabeza draft integrada (p. ej. EAGLE, Medusa) | Variable | Depende del objetivo | Borrador acoplado al objetivo | Varía | Repositorios de investigación |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: usarlo directamente para generación de texto no es su propósito y produciría resultados de baja calidad.
- Dependencia estricta del objetivo Qwen3.8-27B: el borrador está entrenado contra la distribución de ese modelo concreto; servir otro objetivo invalida la garantía de preservación de distribución.
- Sesgos: al heredar la arquitectura de Llama-3.2-1B y entrenarse sobre respuestas sintetizadas por Qwen3.8-27B, puede reproducir sesgos de ambos; no se documentan análisis de sesgo específicos.
- Alucinación: no aplica de forma directa, ya que la verificación por rechazo preserva la distribución del objetivo; el riesgo de alucinación recae en Qwen3.8-27B.
- Idiomas: la model card no declara lista de idiomas soportados; el entrenamiento cubrió inglés, alemán, español, francés, italiano y japonés.
- Restricciones de licencia: el uso se rige por la NVIDIA Open Model Agreement; el borrador base Llama-3.2-1B está sujeto a la Llama 3.2 Community License y el objetivo Qwen3.8-27B a Apache 2.0. Es necesario revisar las tres para uso comercial.
- Contexto: los prompts de entrenamiento se limitaron a 3.072 tokens, aunque la entrada admite hasta 128K; el comportamiento en contextos muy largos no está documentado con métricas.
- Producción: NVIDIA recomienda pruebas específicas del caso de uso siguiendo la metodología V-model antes del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Llama-3.2-1B-Qwen3.8-27B-Draft
- NVIDIA Model Optimizer (repositorio): https://github.com/NVIDIA/Model-Optimizer
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Licencia Llama 3.2 Community: https://huggingface.co/meta-llama/Llama-3.2-1B/blob/main/LICENSE
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base Llama-3.2-1B: https://huggingface.co/meta-llama/Llama-3.2-1B
- Modelo objetivo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Referencia arXiv citada en los tags (2407.21783): https://arxiv.org/abs/2407.21783
