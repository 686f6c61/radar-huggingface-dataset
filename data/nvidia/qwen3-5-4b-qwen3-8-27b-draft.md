# nvidia/Qwen3.5-4B-Qwen3.8-27B-Draft

## Resumen

El modelo `nvidia/Qwen3.5-4B-Qwen3.8-27B-Draft` es un modelo borrador externo (draft model) desarrollado por NVIDIA para acelerar la decodificación especulativa del modelo objetivo Qwen3.8-27B de Qwen. No se trata de un cabezal de borrador ligero, sino de un modelo de lenguaje completo de 4.205.751.296 parámetros (4,21B) que comparte el tokenizador y el vocabulario del objetivo, y que propone bloques de tokens candidatos que el modelo grande verifica mediante muestreo por rechazo.

La relevancia del modelo reside en que reduce la latencia de decodificación sin alterar la distribución de salida del modelo objetivo, algo crítico en despliegues de producción con modelos de 27B parámetros donde el coste por token generado es elevado. Está entrenado con NVIDIA Model Optimizer (v0.48.0rc0) en modo de decodificación especulativa externa y se distribuye bajo la NVIDIA Open Model Agreement, con uso comercial permitido.

Arquitectónicamente es un transformer Qwen3_5ForCausalLM derivado de Qwen3.5-4B, entrenado con una longitud de secuencia de 12.288 tokens. Su despliegue previsto es sobre hardware NVIDIA Groq 3 LPU, aunque los checkpoints publicados en formato estándar de Hugging Face también cargan en vLLM, SGLang y TRT-LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3_5ForCausalLM) |
| Parametros totales | 4.205.751.296 (4,21B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado a 12.288 tokens de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado con prompts en aleman, espanol, frances, italiano, japones e ingles) |
| Licencia | NVIDIA Open Model Agreement (modelo base Qwen3.5-4B y objetivo Qwen3.8-27B bajo Apache 2.0) |
| Formato de pesos | safetensors |
| Tamano del repo | 8,4 GB |
| Libreria | Model Optimizer |
| Modelo base | Qwen/Qwen3.5-4B (borrador), Qwen/Qwen3.8-27B (objetivo) |
| Fecha de publicacion | 17/11/2026 (segun model card) |
| Hardware objetivo | NVIDIA Blackwell, NVIDIA Groq 3 LPU |
| Motores soportados | vLLM (principal), SGLang, TRT-LLM |

## Arquitectura y entrenamiento

El modelo es un transformer denso de tipo `Qwen3_5ForCausalLM` construido a partir de Qwen3.5-4B. Funciona como borrador externo en un esquema de decodificación especulativa: genera autoregresivamente bloques de tokens candidatos bajo la política de servicio del objetivo (temperatura 1.0, top-k 20) y Qwen3.8-27B los verifica por muestreo por rechazo. Al compartir tokenizador y vocabulario con el objetivo, la verificación es directa y la distribución de salida final no se modifica.

El entrenamiento se realizó con NVIDIA Model Optimizer v0.48.0rc0 sobre 199.998 conversaciones de un solo turno. Los prompts se muestrearon con semilla fija de Nemotron-Post-Training-Dataset-v2, en partes iguales entre nueve categorías: STEM, código, matemáticas, chat y multilingüe (alemán, español, francés, italiano y japonés). Se descartaron prompts de más de 3.072 tokens. Las respuestas fueron sintetizadas por Qwen3.8-27B y, para cada posición de respuesta, se registró la distribución top-20 del objetivo bajo su política de servicio; esa distribución constituye la señal de entrenamiento (destilación de distribución, no RLHF ni DPO clásico).

## Capacidades

- Generación de tokens candidatos para decodificación especulativa: propone bloques de tokens que el modelo objetivo verifica.
- Alineación con la distribución del objetivo: entrenado para replicar la distribución top-20 de Qwen3.8-27B en cada posición.
- Compatibilidad de tokenizador y vocabulario con Qwen3.8-27B, lo que permite verificación directa sin remapeo.
- Cobertura multilingüe en el entrenamiento: alemán, español, francés, italiano y japonés, además de inglés.
- Cobertura de dominios: STEM, código, matemáticas, chat y multilingüe.
- No es un modelo de chat autónomo: su salida son bloques de tokens propuestos, no texto final; el texto final lo produce Qwen3.8-27B.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Aceleración de inferencia de Qwen3.8-27B en producción: el borrador propone bloques de tokens y el objetivo los verifica, reduciendo la latencia de decodificación sin cambiar la distribución de salida. Adecuado para servicios de chat de alto tráfico donde el coste por token es dominante.
- Despliegue en hardware NVIDIA Groq 3 LPU: el modelo está compilado para la LPU y se ejecuta bajo su runtime, lo que permite aprovechar la aceleración específica en centros de datos con ese hardware.
- Servicio de generación de código con baja latencia: al estar entrenado sobre prompts de código y STEM, el borrador acierta con más frecuencia en esos dominios, aumentando la tasa de aceptación y la ganancia de velocidad.
- Razonamiento multi-turno y QA sobre contexto largo: la evaluación incluye el subconjunto throughput-32k de SPEED-Bench con prompts de 33k a 46k tokens, lo que lo hace adecuado para RAG y resumen de documentos extensos servidos por el objetivo.
- Atención al cliente multilingüe: la cobertura de alemán, español, francés, italiano y japonés en el entrenamiento permite acelerar conversaciones en esos idiomas con el modelo objetivo.
- Integración en vLLM, SGLang o TRT-LLM: los checkpoints estándar de Hugging Face cargan en estos motores, lo que facilita incorporar el borrador a pipelines de inferencia existentes sin reentrenamiento.
- Evaluación comparativa de decodificación especulativa: sirve como referencia para medir tasas de aceptación y ganancias de throughput frente a otros borradores en SPEED-Bench.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el uso de SPEED-Bench (subconjuntos qualitative y throughput-32k) como conjunto de evaluación, pero no incluye cifras de resultados en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 4,21B parámetros, en FP16 serían necesarios aproximadamente 8,4 GB de pesos; en cuantizaciones de 8 bits o 4 bits el requisito sería sustancialmente menor, pero no se documentan cuantizaciones publicadas.
- GPU recomendadas: el despliegue previsto es sobre NVIDIA Groq 3 LPU; la model card cita compatibilidad con NVIDIA Blackwell. No se detallan modelos concretos de GPU (A100, H100, RTX 4090).
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada.
- Opciones de despliegue: vLLM (motor principal), SGLang y TRT-LLM. También se ejecuta compilado en el runtime de Groq 3 LPU.
- Sistema operativo preferido: Linux.
- Latencia y throughput estimados: no disponibles; la ganancia depende de la tasa de aceptación del borrador, que no se cuantifica en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nvidia/Qwen3.5-4B-Qwen3.8-27B-Draft | 4,21B | no disponible (entrenado a 12.288) | Borrador externo para Qwen3.8-27B | NVIDIA Open Model Agreement | Hugging Face |
| Qwen/Qwen3.5-4B | no disponible | no disponible | Modelo base del borrador | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | no disponible | no disponible | Modelo objetivo verificado | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, función y licencia.

## Limitaciones y advertencias

- El modelo no produce texto final: emite bloques de tokens candidatos que Qwen3.8-27B debe verificar. No es utilizable como modelo de chat autónomo.
- Dependencia estricta del tokenizador de Qwen3.8-27B: la entrada debe tokenizarse con ese tokenizador, lo que limita su reutilización con otros objetivos.
- Entrenado a una longitud de secuencia de 12.288 tokens; el comportamiento más allá de esa longitud no está documentado, aunque la evaluación incluye prompts de 33k a 46k tokens.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5-4B y entrenarse con respuestas sintéticas de Qwen3.8-27B, puede heredar sesgos de ambos.
- Riesgo de alucinación: el borrador no genera contenido final, pero una baja tasa de aceptación degrada la ganancia de velocidad; no se documenta la tasa de aceptación.
- Restricciones de licencia: el uso se rige por la NVIDIA Open Model Agreement; el modelo base Qwen3.5-4B y el objetivo Qwen3.8-27B están bajo Apache 2.0, pero el borrador añade términos propios que deben revisarse para uso comercial.
- Hardware: el despliegue previsto es sobre NVIDIA Groq 3 LPU y NVIDIA Blackwell; el rendimiento en otras plataformas no está cuantificado.
- Idiomas: la lista oficial de idiomas soportados figura como no disponible; el entrenamiento cubre solo cinco idiomas además del inglés.
- Fecha de publicación en la model card (17/11/2026) posterior a la fecha de creación del repositorio en Hugging Face (11/11/2026); conviene verificar la versión del checkpoint (v1.0).

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Qwen3.5-4B-Qwen3.8-27B-Draft
- Modelo base del borrador: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
