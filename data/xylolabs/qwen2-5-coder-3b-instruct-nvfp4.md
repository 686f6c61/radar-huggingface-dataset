# Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4 es una cuantizacion NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo Qwen2.5-Coder-3B-Instruct, desarrollado por Qwen (Alibaba). La cuantizacion la firma Xylolabs y convierte los pesos originales en BF16 a un formato W4A16 con el que el modelo ocupa apenas 2,18 GB en un unico shard, frente a los aproximadamente 6 GB que ocuparia en BF16. El resultado se sirve directamente con vLLM usando el backend `modelopt_fp4`.

El modelo base es un transformer decoder-only de 3.300 millones de parametros orientado a codigo e instrucciones conversacionales, con capacidad de generacion de texto y tool calling. La cuantizacion de Xylolabs mantiene las capas de normalizacion y los embeddings atados (`embed_tokens`/`lm_head`) en BF16 y cuantifica el resto a NVFP4 con ModelOpt (W4A16_NVFP4), de modo que la degradacion frente al modelo en BF16 es medible y pequena: una divergencia KL media de 0,01989 y un 92,86 % de acuerdo top-1 sobre ventanas de 512 tokens.

Es relevante ahora porque reduce drasticamente los requisitos de memoria y permite desplegar el modelo con ventanas de 32.768 tokens en hardware consumer o en dispositivos compactos como una NVIDIA DGX Spark, manteniendo una calidad muy cerca del BF16 original (perplejidad 16,3 frente a 15,9 en WikiText-2). El repositorio pesa 2,2 GB y acumula 433 descargas desde su publicacion el 13 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | Aproximadamente 3.300 millones (modelo base; recuento sin verificar en el repo cuantizado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (recomendado `--max-model-len 32768` en vLLM) |
| Tipos de cuantizacion | NVFP4 W4A16 con ModelOpt; capas norm y embeddings atados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Other (ver LICENSE y NOTICE del repositorio) |
| Formato de pesos | Safetensors (1 shard, 2,18 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2, es decir, un transformer decoder-only con atencion por ventana (sliding window) y rotatory position embedding (RoPE), entrenado originalmente por Qwen sobre un corpus de codigo y texto general. La version Instruct incorpora ajuste fino supervisado y aprendizaje por refuerzo para seguir instrucciones y realizar llamadas a funciones.

La cuantizacion de Xylolabs aplica el formato NVFP4 de ModelOpt (W4A16_NVFP4): los pesos lineales se comprimen a 4 bits con escalas de bloque, mientras que las capas de normalizacion y el par `embed_tokens`/`lm_head` (atados) se mantienen en BF16 para preservar la precision numerica de las operaciones mas sensibles. La revision publicada el 23 de diciembre de 2026 fusiona las escalas de las capas que vLLM combina para que la inferencia coincida con la evaluacion. No hay informacion disponible sobre el proceso de destilacion ni sobre si se aplico calibracion con datos especificos para cuantizar.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes (el modelo base Qwen2.5-Coder esta entrenado para Python, C++, Java, JavaScript, Rust, etc., aunque la model card no detalla la lista).
- Razonamiento paso a paso y respuesta a instrucciones en modo conversacional.
- Tool calling y function calling nativos de la variante Instruct.
- Soporte para agentes y razonamiento multi-paso en entornos de codigo.
- Capacidades multilengues heredadas del modelo base, sin datos concretos en la model card.
- Relleno de codigo (fill-in-the-middle) disponible en la familia Qwen2.5-Coder, no confirmado en la model card de esta cuantizacion.
- Ventana de contexto de 32.768 tokens, adecuada para ficheros y repositorios medianos.

## Casos de uso

- Autocompletado de codigo en IDE: con 32.768 tokens de contexto el modelo puede analizar un archivo completo y proponer continuaciones coherentes, y su tamano de 2,18 GB permite cargarlo en un portatil con una GPU de 8 GB.
- Asistente de revision de codigo en CI: integrado mediante vLLM o llama.cpp, el modelo puede analizar diffs y dejar comentarios sobre errores comunes, con la ventaja de que la cuantizacion reduce el coste de inferencia en pipelines automatizados.
- Generacion de tests unitarios: al soportar tool calling, el modelo puede invocar un runner de tests y generar casos de prueba iterativamente en un bucle agentico.
- Explicacion de codigo legado: la ventana de 32K permite pasar modulos completos y obtener documentacion o traduccion entre lenguajes sin perder el contexto de cabecera.
- Chat tecnico de atencion a desarrolladores: el modelo puede responder preguntas sobre APIs y patrones de codigo manteniendo conversaciones multi-turno largas con el estado conversacional que soporta la variante Instruct.
- Despliegue en borde con GPU compacta: el formato NVFP4 y el peso de 2,18 GB lo hacen apto para servir en estaciones de trabajo con una sola GPU consumer (RTX 4090, RTX 3090) o en dispositivos tipo DGX Spark, donde el BF16 original no cabria sin compresion adicional.
- Traduccion de codigo entre lenguajes en pipelines de migracion: el modelo puede convertir fragmentos de un lenguaje a otro y, gracias a tool calling, llamar a un ejecutor para verificar que la traduccion compila.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al BF16 original (no benchmarks estandar como MMLU o HumanEval):

| Metrica | NVFP4 W4A16 | BF16 |
|---|---|---|
| Tamano de pesos | 2,18 GB | Aproximadamente 6,2 GB (inferido del ratio 4 bits/BF16) |
| KL WikiText-2 | 0,02020 | 0 |
| KL chat | 0,01972 | 0 |
| KL held-out | 0,01975 | 0 |
| KL media | 0,01989 | 0 |
| Acuerdo top-1 | 92,86 % | 100 % |
| Respuestas correctas (chat) | 6/7 | 6/7 |
| Perplejidad WikiText-2 | 16,3 | 15,9 |
| Perplejidad held-out | 16,7 | 16,5 |

Evaluados sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, con las escalas que aplica vLLM. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para los pesos en NVFP4 mas la cache KV; con contexto de 32K la cache KV del Qwen2.5-Coder-3B (28 capas, cabezas de 128, GQA 4:1) anade varios GB segun el lote.
- GPUs recomendadas: NVIDIA DGX Spark (validada por el autor), A100, H100, L40S, RTX 6000 Ada.
- GPUs consumer: cabe en RTX 4090, RTX 4080, RTX 3090 y, con contexto corto, en RTX 4060 Ti de 16 GB; el backend NVFP4 requiere GPU con soporte de formato FP4 (Blackwell para aceleracion nativa, Ampere/Ada para emulacion segun vLLM).
- Despliegue: vLLM 0.35.0rc1.dev499 o superior con `--quantization modelopt_fp4`; la model card indica que arranca en una NVIDIA DGX Spark. No se documentan recetas para llama.cpp, Ollama o TGI, y el formato NVFP4 no es compatible directamente con llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4 | 3,3 B | 32K | NVFP4 W4A16 | Other | Hugging Face, vLLM |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3,3 B | 32K | BF16 (original) | Qwen License | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (cuantizado GGUF) | 1,5 B | 32K | Q4_K_M y otros | Qwen License | Hugging Face, llama.cpp |
| Qwen2.5-Coder-7B-Instruct (cuantizado GGUF) | 7,6 B | 32K | Q4_K_M y otros | Qwen License | Hugging Face, llama.cpp |

No se dispone de datos de benchmarks comparables en la informacion proporcionada; la comparacion se limita a tamano, contexto, formato y licencia.

## Limitaciones y advertencias

- El modelo es un derivado cuantizado a 4 bits: la perdida de precision, aunque pequena en perplejidad y acuerdo top-1, puede ampliarse en tareas de codigo muy sensibles o con contexto largo.
- El formato NVFP4 exige hardware y software especificos (vLLM con `modelopt_fp4`); no es portable a llama.cpp ni a Ollama sin conversion previa, lo que limita su despliegue en entornos no NVIDIA o consumer en Linux/Windows sin GPU compatible.
- La licencia "other" remite a LICENSE y NOTICE del repositorio; no se detallan en la informacion disponible las condiciones de uso comercial, por lo que debe revisarse antes de produccion.
- La model card no documenta los idiomas soportados; hay que asumir los del modelo base Qwen2.5-Coder, predominantemente ingles y chino, con soporte limitado de otros idiomas.
- Riesgo de alucinacion inherente a modelos de 3B; conviene validar cualquier codigo generado mediante ejecucion o tests automaticos.
- El tamano de contexto de 32K se anuncia en la receta de vLLM; el rendimiento en ventanas cercanas al limite puede degradarse y depende de la GPU.
- Los datos de fidelidad (KL y top-1) se han evaluado sobre ventanas de 512 tokens; no hay mediciones publicadas a contextos mas largos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-coder-3b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
