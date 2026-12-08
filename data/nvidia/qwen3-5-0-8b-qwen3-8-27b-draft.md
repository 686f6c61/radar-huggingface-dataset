# nvidia/Qwen3.5-0.8B-Qwen3.8-27B-Draft

## Resumen

El modelo `nvidia/Qwen3.5-0.8B-Qwen3.8-27B-Draft` es un modelo borrador externo (external draft model) desarrollado por NVIDIA para decodificación especulativa sobre el modelo objetivo Qwen3.8-27B. No es un modelo de lenguaje autónomo pensado para generar respuestas finales, sino un componente de aceleración de inferencia: propone bloques de tokens candidatos que el modelo objetivo verifica mediante muestreo por rechazo, reduciendo la latencia de decodificación sin alterar la distribución de salida del modelo objetivo. Está construido sobre Qwen3.5-0.8B (752.393.024 parámetros reales según safetensors) y comparte tokenizador y vocabulario con Qwen3.8-27B.

La relevancia de este modelo radica en que es un borrador completo (no una cabeza de borrador ligera) entrenado con NVIDIA Model Optimizer en modo de decodificación especulativa externa, lo que permite integrarlo en pipelines de inferencia estándar con vLLM. Su propósito es claro: abaratar el coste por token generado en sistemas de agentes, chatbots y RAG que usen Qwen3.8-27B como modelo principal.

La ficha se redacta con la información disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3_5ForCausalLM) |
| Parametros totales | 752.393.024 (0,75B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado a 12.288 tokens; longitud máxima de contexto no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado con prompts en inglés, alemán, español, francés, italiano y japonés) |
| Licencia | NVIDIA Open Model Agreement (modelo base Qwen3.5-0.8B bajo Apache 2.0) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal basado en Qwen3.5-0.8B, con arquitectura `Qwen3_5ForCausalLM` y 0,75B parámetros. Comparte tokenizador y vocabulario con el objetivo Qwen3.8-27B, requisito imprescindible para que la verificación por muestreo de rechazo funcione a nivel de token. Fue entrenado con NVIDIA Model Optimizer v0.48.0rc0 en modo de decodificación especulativa externa, a una longitud de secuencia de 12.288 tokens.

El entrenamiento usó únicamente los prompts del dataset Nemotron-Post-Training-Dataset-v2 (199.998 conversaciones de un solo turno), con respuestas sintetizadas por Qwen3.8-27B. Los prompts se muestrearon con semilla fija en partes iguales entre nueve categorías: STEM, código, matemáticas, chat y multilingüe (alemán, español, francés, italiano y japonés). Se descartaron prompts de más de 3.072 tokens. La señal de entrenamiento es la distribución top-20 del objetivo en cada posición de respuesta bajo su política de servicio, de modo que el borrador aprende a imitar la distribución del objetivo posición a posición. En inferencia, el borrador muestrea autoregresivamente un bloque de candidatos y el objetivo los verifica por rechazo, preservando la distribución de salida del objetivo.

## Capacidades

- Generación de bloques de tokens candidatos para verificación por el modelo objetivo Qwen3.8-27B.
- Aceleración de decodificación especulativa sin cambiar la distribución de salida del objetivo.
- Compatibilidad con el tokenizador y vocabulario de Qwen3.8-27B.
- Entrenado sobre prompts de STEM, código, matemáticas, chat y cinco idiomas (alemán, español, francés, italiano y japonés).
- No es un modelo conversacional autónomo: no produce la respuesta final al usuario.
- Soporte de tool calling, function calling y agentes: no disponible como capacidad propia del borrador; depende del modelo objetivo.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Aceleración de chatbots sobre Qwen3.8-27B: el borrador propone bloques de tokens que el objetivo verifica, reduciendo la latencia de decodificación en conversaciones multi-turno sin alterar las respuestas finales.
- Sistemas de agentes con múltiples pasos: al reducir el coste por token generado, permite cadenas de razonamiento más largas dentro del mismo presupuesto de latencia.
- Pipelines RAG de baja latencia: la decodificación especulativa acorta el tiempo hasta el primer token útil en respuestas largas condicionadas por contexto recuperado.
- Generación de código asistida: el borrador fue entrenado con prompts de código, por lo que su tasa de aceptación es mayor en dominios de programación que en texto libre.
- Atención al cliente automatizada multilingüe: cubre prompts en español, alemán, francés, italiano y japonés, útil para despliegues europeos que usen Qwen3.8-27B como motor.
- Servicio de inferencia con vLLM: se integra como borrador externo en despliegues existentes de Qwen3.8-27B para mejorar el throughput agregado.
- Evaluación de latencia en entornos de investigación: permite medir el impacto de la decodificación especulativa sobre SPEED-Bench (subconjuntos qualitative y throughput-32k).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona SPEED-Bench (subconjuntos qualitative, con 1.138 turnos de conversación, y throughput-32k, con 1.536 prompts de 33k a 46k tokens) como dataset de evaluación, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 0,75B parámetros, en FP16 ocuparía aproximadamente 1,5 GB de pesos, y en cuantizaciones de 8 o 4 bits, alrededor de 0,8 GB y 0,4 GB respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el autor indica compatibilidad con microarquitectura NVIDIA Blackwell y prueba en NVIDIA Groq 3 LPU (Language Processing Unit).
- Cabe en GPU de consumo: probable por tamaño, pero no confirmado oficialmente; el borrador debe ejecutarse junto al objetivo Qwen3.8-27B, que domina los requisitos de memoria.
- Opciones de despliegue: vLLM como motor principal; el autor indica que los checkpoints también cargan en SGLang y TRT-LLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nvidia/Qwen3.5-0.8B-Qwen3.8-27B-Draft | 0,75B | Entrenado a 12.288 tokens | Borrador externo para Qwen3.8-27B | NVIDIA Open Model Agreement | Hugging Face |
| Qwen/Qwen3.5-0.8B | 0,8B | No disponible | Modelo base de lenguaje | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | 27B | No disponible | Modelo objetivo | Apache 2.0 | Hugging Face |

No se dispone de otros borradores externos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: genera candidatos para verificación, no respuestas finales; usarlo de forma autónoma produce texto sin garantías de calidad.
- Depende de Qwen3.8-27B y de su tokenizador; no es intercambiable con otros modelos objetivo.
- Entrenado con prompts de hasta 3.072 tokens y a longitud de secuencia de 12.288 tokens; el comportamiento con contextos mucho más largos no está documentado.
- La señal de entrenamiento es sintética (respuestas generadas por Qwen3.8-27B), lo que puede heredar sesgos del modelo objetivo.
- Riesgo de alucinación: no aplica de forma directa, ya que el objetivo verifica cada token; el riesgo recae en el modelo objetivo.
- Restricciones de licencia: el uso se rige por el NVIDIA Open Model Agreement, no por Apache 2.0, aunque el modelo base sí sea Apache 2.0; revisar los términos antes de uso comercial.
- Requiere hardware NVIDIA (Blackwell) y Linux para el despliegue previsto; el soporte en otras plataformas no está garantizado.
- Idiomas soportados no declarados formalmente; el entrenamiento cubre solo cinco idiomas europeos y japonés, además de inglés.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Qwen3.5-0.8B-Qwen3.8-27B-Draft
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo objetivo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
