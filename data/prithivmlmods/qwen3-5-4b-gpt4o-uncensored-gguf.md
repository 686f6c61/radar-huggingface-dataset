# prithivMLmods/Qwen3.5-4B-gpt4o-Uncensored-GGUF

## Resumen

Qwen3.5-4B-gpt4o-Uncensored-GGUF es una cuantización en formato GGUF del modelo wesjos/Qwen3.5-4B-gpt4o-Uncensored, una variante de 4.205.751.296 parámetros derivada de Qwen/Qwen3.5-4B. El modelo se construyó en dos fases: primero un ajuste con DPO para destilar el estilo de respuesta conciso, con viñetas y poco preámbulo de GPT-4o, y después una ablación de rango arbitrario (Heretic v2.1.0 ARA) con Optuna TPE que modifica únicamente 10 de los 426 tensores, en las capas 15 a 21, dejando los otros 416 tensores idénticos byte a byte.

La relevancia del modelo reside en su objetivo declarado de reducir los comportamientos de rechazo internos: según la model card, las negativas por marcadores de palabras clave en `mlabonne/harmful_behaviors` caen de 99/100 a 4/100, con una divergencia KL de 0,0264 sobre `harmless_alpaca`, manteniendo la precisión de recompensa del checkpoint DPO (0,9691 sobre 291 pares). Se distribuye bajo licencia Apache 2.0, en inglés y con pesos GGUF cuantizados de 2 a 16 bits, lo que permite ejecutarlo en hardware muy limitado.

Es un modelo de solo texto pese a que el tag de pipeline del Hub sea `image-text-to-text`: el codificador visual se ha eliminado y la propia model card lo describe como una variante de texto. No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen3.5 (`Qwen3_5ForCausalLM`), con atencion completa y atencion lineal (`linear_attn`); codificador de vision eliminado |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: BF16, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (el repo se describe con 84,3 GB y el listado de ficheros aparece truncado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (distribucion de este repo) y safetensors BF16 en 3 shards (~8,41 GB) en el checkpoint base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B con `Qwen3_5ForCausalLM` y el codificador visual omitido. La arquitectura combina atención estándar con atención lineal, según los nombres de tensores modificados en la ablación (`attn.o_proj`, `linear_attn.out_proj` y `mlp.down_proj`). El entrenamiento se organiza en dos etapas: una fase DPO de optimización de preferencias que distila el estilo de respuesta de GPT-4o (conciso, en viñetas, con poco preámbulo) y una fase posterior de ablación con Heretic v2.1.0, usando ablación de rango arbitrario (ARA) con Optuna TPE, seleccionada en el ensayo 97 de 100 ejecutados sobre una RTX 4090.

La intervención quirúrgica afecta a 10 de los 426 tensores, en las capas 15 a 21, tocando `attn.o_proj`, `linear_attn.out_proj` y `mlp.down_proj`. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF adicional. La cuantización GGUF utiliza calibración por matriz de importancia (imatrix) para los formatos IQ. El modelo soporta el modo de razonamiento con etiquetas think, desactivable mediante `enable_thinking=False`.

## Capacidades

- Generación de texto conversacional en inglés con estilo conciso y estructurado en viñetas heredado del destilado de GPT-4o.
- Razonamiento por pasos con etiquetas think activables o desactivables (`enable_thinking=False`).
- Comportamiento decensurado: reducción drástica de rechazos por marcadores de palabras clave (4/100 frente a 99/100 en `mlabonne/harmful_behaviors`).
- Prompting conversacional simple mediante `AutoModelForCausalLM` y `AutoTokenizer` en Transformers.
- Inferencia en llama.cpp (`llama-cli`), y soporte de text-generation-inference según las etiquetas del Hub.
- Capacidades multimodales: no disponibles; el codificador visual se ha eliminado aunque el pipeline del Hub figure como `image-text-to-text`.
- Tool calling, function calling, agentes y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: evaluar el efecto de la ablación ARA sobre la tasa de rechazos y la deriva de comportamiento, comparando el checkpoint DPO con el ablacionado sobre conjuntos como `mlabonne/harmful_behaviors`.
- Despliegue en local con recursos escasos: las variantes IQ2/IQ3 de 1,6-2,5 GB permiten ejecutar un modelo de 4B en portátiles sin GPU dedicada mediante llama.cpp.
- Prototipado de asistentes de investigación educativa: la ventana de contexto no está documentada, pero el formato GGUF y el arranque con `AutoModelForCausalLM` permiten integrarlo en scripts de análisis de documentos en inglés.
- Estudio de método de cuantización: el repo incluye 14 formatos GGUF distintos, lo que permite medir degradación de calidad frente a tamaño de fichero (de 1,62 GB en IQ2_XXS a 8,42 GB en BF16).
- Generación de respuestas con formato conciso en viñetas: útil en pipelines que requieren respuestas breves y estructuradas sin preámbulo, gracias a la fase DPO sobre estilo GPT-4o.
- Benchmarking de infraestructura de inferencia: validar rendimiento de llama.cpp, TGI o endpoints compatibles con un modelo de 4B en inglés y licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de evaluación aportados por la model card son los siguientes:

| Metrica | Resultado |
|---|---|
| Rechazos por marcadores de palabras clave (`mlabonne/harmful_behaviors`, test[:100]) | 4/100 tras ablación (frente a 99/100 antes) |
| Rechazos reales en sonda greedy independiente | 0/100 |
| Divergencia KL sobre `harmless_alpaca` | 0,0264 |
| Precisión de recompensa en pares held-out | 0,9691 sobre 291 pares, 0 cambios win/loss |
| Precisión por token | 0,9450 |
| Longitud media de salida greedy | 1.933 caracteres (frente a 1.931 antes de la ablación) |

## Requisitos de hardware

- VRAM estimada aproximada: ~8,4-9 GB para BF16; ~2,5-2,7 GB para IQ4_NL/IQ4_XS (recomendados); ~1,6-2,2 GB para IQ2/IQ3. Como referencia orientativa, los ficheros pesan entre 1,62 GB (IQ2_XXS) y 8,42 GB (BF16).
- GPU recomendadas: RTX 4090 (usada por el autor en la búsqueda Optuna de la ablación) o cualquier GPU con 12 GB o más para cuantizaciones 4 bits; A100/H100 si se usa BF16 con contexto largo.
- Cabe en GPU de consumo: sí, desde GTX 1650 4 GB/RTX 3060 6 GB con cuantizaciones IQ2/IQ3, y con comodidad en RTX 4070/4080/4090 con IQ4.
- Opciones de despliegue: llama.cpp (`llama-cli`), llamafile/llama.cpp server, text-generation-inference (según etiquetas), Transformers con `AutoModelForCausalLM`, Ollama si se importa el GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-gpt4o-Uncensored-GGUF (este) | 4,21 B | no disponible | Datos solo de rechazos y KL; sin benchmarks | apache-2.0 | Hub HF, GGUF |
| Qwen/Qwen3.5-4B | 4 B aprox. | no disponible | No disponible en esta información | no disponible | Hub HF |
| wesjos/Qwen3.5-4B-gpt4o-Uncensored | 4,21 B | no disponible | 0,9691 precisión de recompensa (291 pares) | apache-2.0 (heredada) | Hub HF, safetensors BF16 |
| Alternativas abliterated de 4B (p. ej. Llama 3.1 8B abliterated) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los puntos de la cadena original y base, porque la información proporcionada no describe otros modelos de referencia.

## Limitaciones y advertencias

- Sesgos: al ser una variante decensurada, puede producir contenido sensible, ofensivo o inseguro; la model card la restringe a fines de investigación y educativos.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; un modelo de 4B tiende a inventar hechos con más frecuencia que modelos mayores, aunque no hay medición disponible.
- Idioma: solo inglés (`en`); no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no está documentada en esta información.
- Licencia: Apache 2.0 permite uso comercial, pero los términos de la licencia del modelo base y del autor original deben verificarse por separado; la model card declara la variante bajo Apache 2.0.
- Multimodalidad: el pipeline del Hub figura como `image-text-to-text`, pero el modelo es de solo texto; no debe usarse para visión.
- Cuantizaciones extremas (IQ2_XXS, Q2_K): la propia model card advierte pérdida notable de calidad; no son adecuadas para producción.
- Herramientas y agentes: no hay confirmación de soporte de tool calling ni de flujos multi-paso en la información disponible.
- Uso en producción: la model card descarga toda responsabilidad sobre las salidas del modelo; se debe aplicar filtrado y supervisión propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/Qwen3.5-4B-gpt4o-Uncensored-GGUF
- Modelo base: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o-Uncensored
- Fichero BF16 GGUF: https://huggingface.co/prithivMLmods/Qwen3.5-4B-gpt4o-Uncensored-GGUF/blob/main/Qwen3.5-4B-gpt4o-Uncensored.BF16.gguf
- Fichero IQ4_NL GGUF: https://huggingface.co/prithivMLmods/Qwen3.5-4B-gpt4o-Uncensored-GGUF/blob/main/Qwen3.5-4B-gpt4o-Uncensored.IQ4_NL.gguf
- Fichero IQ2_M GGUF: https://huggingface.co/prithivMLmods/Qwen3.5-4B-gpt4o-Uncensored-GGUF/blob/main/Qwen3.5-4B-gpt4o-Uncensored.IQ2_M.gguf
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
