# prithivMLmods/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion es un modelo de lenguaje de pesos abiertos desarrollado por Zyphra, construido sobre la arquitectura ZAYA1-8B. Combina un núcleo de mezcla de expertos (MoE) de 8,8 mil millones de parámetros con 1,3 mil millones activos por token, sobre 40 capas de atención convolucional comprimida con enrutamiento top-1 sobre 16 expertos, junto con cabezas de borrador de difusión de Markov de rango 256 que suman 0,67 mil millones de parámetros adicionales. El checkpoint completo alcanza los 9,5 mil millones de parámetros y ofrece una ventana de contexto de 131.072 tokens.

La innovación principal es la decodificación especulativa automática mediante difusión enmascarada de un solo paso: un único conjunto de pesos genera 7 tokens borrador y los verifica de forma autorregresiva en el mismo forward pass, preservando exactamente la distribución de salida autorregresiva a cualquier temperatura. Esto permite alcanzar aproximadamente 1.215 tokens por segundo en decodificación para una petición individual (un speedup de 2,1 veces) y más de 25.400 tokens por segundo con 128 peticiones concurrentes en una NVIDIA B200.

Esta ficha corresponde a la cuantización GGUF publicada por prithivMLmods, que facilita la ejecución del modelo mediante llama.cpp en hardware más modesto. El modelo ha sido post-entrenado con preentrenamiento continuado de bloques enmascarados al estilo TiDAR, midtraining agéntico y destilación de aprendizaje por refuerzo multidominio, y soporta pensamiento híbrido y tool calling nativo al estilo OpenAI. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atención convolucional comprimida y cabezas de difusión especulativa (Markov, rango 256) |
| Parametros totales | 8.840.069.624 (núcleo); 9,5 mil millones incluyendo cabezas de borrador |
| Parametros activos | 1,3 mil millones por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16, Q3_K_S, Q3_K_M, Q3_K_L, Q4_1, Q4_K_S, Q4_K_M, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también disponible en safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de mezcla de expertos con 40 capas de atención convolucional comprimida y enrutamiento top-1 sobre 16 expertos, lo que resulta en 1,3 mil millones de parámetros activos por token sobre un total de 8,8 mil millones en el núcleo. Sobre esta base se añaden cabezas de borrador de difusión de Markov de rango 256 (0,67 mil millones de parámetros) que implementan decodificación especulativa automática: un único conjunto de pesos genera 7 tokens candidatos y los verifica autorregresivamente en el mismo forward pass, manteniendo la distribución de salida autorregresiva exacta a cualquier temperatura.

El post-entrenamiento incluyó preentrenamiento continuado de bloques enmascarados al estilo TiDAR, midtraining agéntico y destilación de aprendizaje por refuerzo multidominio. El modelo soporta pensamiento híbrido y tool calling nativo al estilo OpenAI. El número de tokens de entrenamiento y la composición exacta del dataset no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento matemático avanzado (77,5% en HMMT Feb 2026).
- Generación y resolución de código y tareas de ingeniería de software (61,1% en SWE-bench Verified, 58,3% en SWE-bench Pro v2).
- Tool calling nativo al estilo OpenAI (function calling).
- Capacidades agénticas y razonamiento multi-paso (midtraining agéntico).
- Pensamiento híbrido (modo de razonamiento configurable).
- Decodificación especulativa mediante difusión para acelerar la inferencia preservando la distribución autorregresiva.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Resolución automática de incidencias de software: el modelo puede integrarse en pipelines de CI/CD para analizar repositorios, localizar errores y proponer parches, aprovechando su rendimiento del 61,1% en SWE-bench Verified y su ventana de contexto de 131.072 tokens para manejar bases de código extensas.
- Agentes autónomos de múltiples pasos: gracias al tool calling nativo y al midtraining agéntico, puede orquestar llamadas a APIs, consultas a bases de datos y ejecución de comandos en flujos de trabajo complejos.
- Asistente de razonamiento matemático y científico: adecuado para resolver problemas de competición y demostraciones paso a paso, con un 77,5% en HMMT Feb 2026.
- Atención al cliente automatizada: puede gestionar conversaciones multi-turno con contexto largo gracias a sus 131.072 tokens de ventana, manteniendo coherencia en diálogos extensos.
- Generación de código en producción: soporta tool calling y puede integrarse en entornos de desarrollo para autocompletar, revisar y refactorizar código con latencia reducida gracias a la decodificación especulativa.
- Despliegue en hardware de consumo mediante GGUF: las cuantizaciones Q4_K_M (5,61 GB) y Q5_K_M (6,48 GB) permiten ejecutar el modelo en GPUs consumer con llama.cpp u Ollama para prototipado y aplicaciones locales.
- Servicio de inferencia de alto rendimiento: con las imágenes personalizadas de vLLM (`vllm/vllm-openai:zaya`) puede atender más de 25.400 tokens por segundo con 128 peticiones concurrentes en una NVIDIA B200, adecuado para cargas de producción intensivas.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| SWE-bench Verified | 61,1% |
| SWE-bench Pro v2 | 58,3% |
| HMMT Feb 2026 | 77,5% |
| Media en 16 benchmarks (código, agentes, razonamiento) | 49,5% |

El modelo iguala a Nemotron 3.5 Lightning de clase 32B según la media de 16 benchmarks. No se han publicado resultados detallados por benchmark individual (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: BF16 requiere 17,8 GB; Q8_0, 9,53 GB; Q6_K, 7,4 GB; Q5_K_M, 6,48 GB; Q4_K_M, 5,61 GB; Q3_K_S, 4,17 GB.
- GPU recomendadas para máximo rendimiento: NVIDIA B200 (referencia de 1.215 tokens/s en decodificación y más de 25.400 tokens/s con 128 peticiones concurrentes), NVIDIA Blackwell, H200, DGX Spark y AMD Instinct MI355X.
- Compatibilidad con GPU consumer: sí, las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070); Q8_0 requiere al menos 10 GB.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, vLLM con imágenes personalizadas (`vllm/vllm-openai:zaya` y `vllm/vllm-openai-rocm:zaya`), Hugging Face Transformers (clase `ZayaForCausalLM`), text-generation-inference.
- Latencia y throughput: aproximadamente 1.215 tokens/s en decodificación para una petición individual en B200 (speedup de 2,1 veces); más de 25.400 tokens/s con 128 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion | 8,8B (1,3B activos) + 0,67B borrador | 131.072 | 61,1% SWE-bench Verified; 49,5% media 16 benchmarks | Apache 2.0 | GGUF y safetensors |
| Nemotron 3.5 Lightning | Clase 32B | No disponible | Igualado por ZAYA1.5 según media de 16 benchmarks | No disponible | No disponible |
| Alternativas de clase 8B | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible solo permite comparar con Nemotron 3.5 Lightning, que el modelo iguala en la media de 16 benchmarks pese a tener un tamaño menor. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés de forma oficial; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en tareas de razonamiento abierto y generación de código sin verificación.
- Los sesgos conocidos no están documentados en la información disponible; se recomienda evaluar en el dominio de aplicación antes de producción.
- La decodificación especulativa por difusión requiere las imágenes personalizadas de vLLM o la clase `ZayaForCausalLM` de Transformers; en llama.cpp la aceleración por difusión no está disponible, por lo que el rendimiento será el de un modelo autorregresivo convencional.
- El tamaño del repositorio GGUF es de 84,6 GB, lo que requiere espacio de almacenamiento considerable para alojar todas las cuantizaciones.
- Aunque la licencia Apache 2.0 permite uso comercial, se recomienda revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- La ventana de contexto de 131.072 tokens puede degradar la calidad en los extremos; se recomienda validar el rendimiento en contextos largos para cada caso de uso.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/prithivMLmods/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/prithivMLmods
