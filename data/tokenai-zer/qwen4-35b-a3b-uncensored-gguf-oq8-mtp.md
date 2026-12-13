# TokenAI-zer/Qwen4-35B-A3B-Uncensored-GGUF-oQ8-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ8-mtp es una cuantizacion no oficial del modelo Qwen4-35B-A3B Uncensored en formato BF16 de AtomicChat, realizada por TokenAI-zer para Apple Silicon mediante la libreria MLX y el formato propietario oMLX oQ8. El modelo base es un transformer MoE multimodal (image-text-to-text) de la familia Qwen4, con 56.823 millones de parametros totales y 35.038 millones en el modelo de lenguaje, disenado para generacion de texto, razonamiento y vision.

La variante conserva el encoder de vision, la cabeza MTP (multi-token prediction) para decodificacion especulativa Lightning MTP de oMLX y una tabla de embeddings n-gram de 20.480 millones de parametros. La cuantizacion aplica Affine 8-bit con distintos tamanos de grupo segun el componente, alcanzando 8.736 bits por peso efectivos sobre el checkpoint completo y un directorio de 57,82 GiB.

Es relevante porque ofrece una via para ejecutar un MoE multimodal de gran tamano en hardware Apple Silicon con memoria unificada, manteniendo la cabeza MTP para acelerar la decodificacion. El modelo base esta marcado como "uncensored", lo que implica ausencia de filtros de seguridad en las respuestas, un aspecto critico para cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE multimodal con Gated DeltaNet y Qwen Sparse Attention 3:1, 40 capas) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 35.038B en el modelo de lenguaje (top-8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens en config; contexto usable limitado por memoria disponible |
| Tipos de cuantizacion | oMLX oQ8 (Affine 8-bit, grupos de 64/32/128); variantes oQ4 y oQ6 disponibles en la misma familia |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (13 shards, 57,79 GiB); requiere Trust Remote Code |
| Bits por peso efectivos | 8.736 (checkpoint completo); LM 8.50, tabla n-gram 9.00, MTP 8.50, vision 16.00 (BF16) |
| Tamano del repositorio | 62,1 GB (directorio del modelo 57,82 GiB) |
| Libreria | mlx (oMLX 0.8.6rc1 o superior) |
| Hardware objetivo | Apple Silicon |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas que combina Gated DeltaNet y Qwen Sparse Attention en una proporcion 3:1, con tamano oculto de 2048. Incorpora 256 expertos enrutados con activacion top-8 mas un experto compartido, y una tabla de embeddings n-gram ubicada en la capa 2 que anade 20.480 millones de parametros logicos. Incluye un encoder de vision de 0,447B parametros (mantenido en BF16) y una cabeza MTP de 0,859B parametros para decodificacion especulativa.

Esta ficha corresponde a una cuantizacion, no a un entrenamiento original: los pesos derivan de los pesos BF16 fusionados de AtomicChat (revision 95e7771c7eddf10c46201b6f425bf03d353b175c). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de esta variante es la preservacion de la cabeza MTP mediante la opcion preserve-MTP de oQ, que habilita la decodificacion especulativa Lightning MTP de oMLX, y la cuantizacion diferenciada de la tabla n-gram (grupo 32) respecto al resto del modelo (grupo 64).

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al encoder de vision integrado.
- Decodificacion especulativa mediante cabeza MTP (Lightning MTP de oMLX), con tasas de aceptacion de borradores entre el 69,9% y el 79,9% en las pruebas publicadas.
- Modo de razonamiento configurable (parametro reasoning_effort, con valores como low).
- Generacion de codigo, incluyendo funciones con type hints, docstrings y tests (demostrado en el prompt de prueba del autor).
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Variante "uncensored": sin filtros de seguridad en las respuestas.
- No se documenta soporte explicito de tool calling, function calling ni comportamiento agentico multi-paso en la informacion disponible.

## Casos de uso

- Asistencia de codigo en local sobre Apple Silicon: el modelo genera funciones Python con type hints, docstrings y tests, y la cabeza MTP acelera la decodificacion en un entorno MLX sin dependencia de la nube.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en flujos de trabajo locales.
- Prototipado de investigación en entornos con requisitos de privacidad: al ejecutarse sobre memoria unificada del Mac, los datos no salen del dispositivo, adecuado para experimentacion con material sensible.
- Procesamiento de contexto largo en ingles o chino: con ventana configurada de hasta 1.048.576 tokens (limitada por memoria), sirve para resumir o consultar corpus extensos en esos idiomas.
- Desarrollo de asistentes sin restricciones de contenido: la naturaleza "uncensored" lo hace util para investigación sobre seguridad, red teaming o generacion de contenido creativo sin filtros, siempre con las advertencias legales correspondientes.
- Evaluacion comparativa de cuantizaciones: las variantes oQ4, oQ6 y oQ8 permiten medir el compromiso entre huella de memoria y velocidad (129,1, 92,1 y 102,2 tok/s respectivamente en las pruebas del autor).
- Experimentacion con decodificacion especulativa: la cabeza MTP preservada permite estudiar el rendimiento de Lightning MTP en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica mediciones de velocidad de decodificacion en un MacBook Pro con Apple M5 Max (18 nucleos CPU, 40 nucleos GPU, 128 GB de memoria unificada, macOS 27.2.1, oMLX 0.8.6rc1), con reasoning_effort=low, max_tokens=4096 y Lightning MTP activado:

| Variante | Tokens generados (media de 3 ejecuciones) | Velocidad de decodificacion media | Borradores MTP aceptados |
|---|---|---|---|
| oQ4-mtp | 1.097 | 129,1 tok/s (rango 106-154) | 72,8%-79,9% |
| oQ6-mtp | 1.004 | 92,1 tok/s (rango 84-98) | 77,0%-80,4% |
| oQ8-mtp | 915 | 102,2 tok/s (rango 84-127) | 69,9%-79,6% |

El autor advierte que son pruebas cortas de una sola peticion y que un benchmark completo deberia evaluar tambien precision y contexto largo.

## Requisitos de hardware

- Memoria: el directorio del modelo ocupa 57,82 GiB; se recomienda al menos 64 GB de memoria unificada y, para uso comodo con contexto largo, 96-128 GB.
- Hardware objetivo: Apple Silicon con MLX. El autor midio en un M5 Max de 128 GB; no se documenta soporte para GPU NVIDIA ni CUDA.
- No cabe en GPUs de consumo tradicionales (RTX 4090 de 24 GB) ni en Macs con menos de 64 GB de memoria unificada sin recurrir a memory-mapping agresivo de la tabla n-gram desde SSD.
- Despliegue: oMLX 0.8.6rc1 o superior, con Trust Remote Code activado (el tokenizer y el chat rendering ejecutan codigo Python incluido en el repositorio: tokenization_qwen4.py, encoding_qwen4.py).
- Rendimiento medido: 102,2 tok/s de media en oQ8 con MTP; 129,1 tok/s en oQ4.
- Alternativas de cuantizacion de la misma familia: oQ4 (32,82 GiB) y oQ6 (45,40 GiB), ambas con encoder de vision y cabeza MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-oQ8-mtp (esta ficha) | 56,8B totales / 35,0B LM | 1.048.576 | MLX safetensors oQ8 | apache-2.0 | Hugging Face, Apple Silicon |
| Qwen4-35B-A3B-Uncensored-MLX-oQ4-mtp | 56,8B totales | 1.048.576 | MLX safetensors oQ4 | apache-2.0 | Hugging Face, Apple Silicon |
| Qwen4-35B-A3B-Uncensored-MLX-oQ6-mtp | 56,8B totales | 1.048.576 | MLX safetensors oQ6 | apache-2.0 | Hugging Face, Apple Silicon |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (base) | 56,8B totales | 1.048.576 | GGUF / BF16 | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica filtros de seguridad, por lo que puede generar contenido danino, ofensivo o ilegal; requiere supervision humana y controles propios en produccion.
- La cuantizacion es con perdida (lossy); el autor no publica evaluacion de degradacion de calidad respecto al BF16 original.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- Requiere Trust Remote Code y ejecuta codigo Python del repositorio, lo que supone un riesgo de seguridad si no se audita el codigo antes de cargar el modelo.
- Contexto usable real limitado por la memoria disponible, muy por debajo de los 1.048.576 tokens configurados en la practica.
- Solo funciona en Apple Silicon con MLX/oMLX; no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- El autor declara ser independiente de AtomicChat, Qwen y Alibaba Cloud; es una cuantizacion no oficial sin respaldo de los desarrolladores originales.
- Las mediciones de velocidad son de una sola peticion y no representan throughput sostenido ni concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-GGUF-oQ8-mtp
- Variante oQ4: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ4-mtp
- Variante oQ6: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ6-mtp
- Modelo base (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Pesos BF16 de referencia: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16
- Licencia: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16/LICENSE
