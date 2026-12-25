# nkiyohara/ia-350m-fineweb-edu

## Resumen

`ia-350m-fineweb-edu` es un modelo de lenguaje causal de 377.360.768 parámetros desarrollado por Naoki Kiyohara (y coautores en el paper asociado) que implementa la arquitectura Interdomain Attention, un híbrido entre attention recurrente y modelos de espacio de estados (S4D). En lugar de mantener una caché key-value clásica que crece con la longitud del prefijo, cada query lee una memoria recurrente de claves que combina información de una segunda memoria de valores, con un coste de memoria fijo de 25.755.648 bytes por secuencia en FP32 independientemente de la longitud del contexto.

El modelo se entrenó sobre 6.999.769.088 tokens del subconjunto FineWeb-Edu 100BT en secuencias de 4.096 tokens, con 24 capas, ancho de 1.024, 16 cabezas de 64 dimensiones y 64 modos S4D por cabeza. Se distribuye con licencia Apache 2.0 y pesos en safetensors, orientado a investigación y experimentación con arquitecturas alternativas a la attention cuadrática estándar.

Es relevante ahora porque acompaña al paper "Interdomain Attention: Beyond Token-Level Key-Value Memory" (ICLR 2027, arXiv:2605.24330) y ofrece un checkpoint reproducible con métricas de perplejidad publicadas, útil para quienes estudian eficiencia de memoria en contextos largos y arquitecturas híbridas SSM-attention.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Interdomain Attention (attention recurrente + S4D, híbrido SSM) |
| Parametros totales | 377.360.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; entrenado con secuencias de 4.096 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch) |

Datos adicionales: 24 capas, ancho 1.024, 16 cabezas de 64 dimensiones, 64 modos S4D por cabeza, proyección de salida de 32.000 tokens sin atar (untied). Tamaño del repositorio: 1,5 GB.

## Arquitectura y entrenamiento

El modelo es un decoder causal basado en Interdomain Attention. Cada query lee una memoria recurrente de claves que a su vez combina información de una segunda memoria de valores; las dos memorias y los historiales de convolución ocupan 25.755.648 bytes por secuencia en FP32 con independencia de la longitud del prefijo (sin contar pesos, activaciones ni logits). Integra 64 modos S4D por cabeza como componente de espacio de estados, lo que da al modelo un comportamiento híbrido entre attention y SSM.

El entrenamiento utilizó 6.999.769.088 tokens del subconjunto FineWeb-Edu 100BT, en secuencias de 4.096 tokens y orden barajado. El paper reporta perplejidad de validación de 11,47 (NLL 2,439508) en el paso 13.000, mejor resultado de la ejecución; el checkpoint final exportado en este repositorio corresponde al paso 13.351 con NLL 2,466228 y perplejidad 11,78 (cada validación usó 200 iteraciones). No se documenta uso de RLHF ni DPO: es un modelo base entrenado para completar texto. El tokenizador es externo (Llama 2, 32.000 tokens) y no se incluye en el repositorio.

## Capacidades

- Generación de texto autoregresiva (modelo base de completado, no afinado para instrucciones).
- Razonamiento y conocimiento general limitado al corpus FineWeb-Edu sobre el que fue entrenado.
- Memoria de contexto de coste fijo por secuencia, independiente de la longitud del prefijo.
- Soporte multilingüe: no documentado en la model card.
- Tool calling / function calling: no disponible (modelo base sin post-entrenamiento instructivo).
- Uso como agente o razonamiento multi-paso: no soportado de forma nativa.
- Capacidades especiales: arquitectura experimental Interdomain Attention con modos S4D; requiere el paquete de referencia `interdomain_attention` para cargar el modelo.

## Casos de uso

- Investigación en arquitecturas eficientes: reproducción de los experimentos de scaling del paper arXiv:2605.24330 con el checkpoint final exportado, comparando perplejidad frente a transformers de tamaño similar.
- Estudio de memoria en contextos largos: el coste fijo de 25.755.648 bytes por secuencia permite analizar degradación de recall al aumentar la longitud del prefijo sin crecimiento de memoria.
- Completado de texto en dominios educativos: al entrenarse sobre FineWeb-Edu, es adecuado para generar continuaciones de contenido divulgativo y material didáctico en inglés.
- Benchmarking de SSM híbridos: línea base para comparar S4D frente a Mamba u otras variantes en tareas de modelado de lenguaje a escala 350M.
- Experimentos de destilación o fine-tuning: punto de partida de 377M parámetros con licencia Apache 2.0 para adaptar con SFT sobre tareas concretas.
- Docencia y prototipado de nuevos mecanismos de atención: el código de referencia v1.0.0 y la API expuesta (`IALanguageModel.from_pretrained`) permiten sustituir módulos de atención en ejercicios prácticos.
- Evaluación de alucinación y sesgos en modelos base pequeños: útil para estudiar cómo la memoria acotada afecta a la recuperación exacta de datos en tareas de QA.

## Benchmarks y rendimiento

| FineWeb-Edu validation | Paso | NLL | Perplejidad |
|---|---:|---:|---:|
| Mejor resultado del paper | 13.000 | 2,439508 | 11,47 |
| Checkpoint final exportado | 13.351 | 2,466228 | 11,78 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; solo se reporta perplejidad de validación sobre FineWeb-Edu.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: alrededor de 0,75 GB solo para pesos (377M parámetros), más activaciones y memorias de secuencia; en FP32, aproximadamente 1,5 GB de pesos.
- El repositorio ocupa 1,5 GB, coherente con pesos en precisión completa.
- Cabe en GPUs de consumo: cualquier GPU con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en FP16.
- GPUs de datacenter (A100, H100) solo necesarias para entrenamiento o experimentos de scaling; no son requisito para inferencia.
- Opciones de despliegue: el modelo se carga vía PyTorch con el paquete de referencia `interdomain_attention`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no estándar no es probable que funcione sin conversión en esos motores.
- Latencia y throughput: no disponibles.
- Tokenizador externo: requiere acceso autenticado al modelo `meta-llama/Llama-2-7b-hf` en el Hub.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ia-350m-fineweb-edu | 377.360.768 | Entrenado a 4.096 tokens (máximo no documentado) | Interdomain Attention + S4D | Apache 2.0 | Hugging Face (130 descargas) |
| Modelos transformers de ~350-400M | ~350-400M (no especificado) | Variables | Transformer estándar | Mayoritariamente permisivas | Amplia en el Hub |
| Modelos SSM híbridos de ~350M | ~350M | Variables | Mamba / SSM híbridos | Apache 2.0 o similar | Amplia en el Hub |

No se dispone de una comparativa cuantitativa de benchmarks frente a alternativas concretas en la información proporcionada; la única métrica publicada es la perplejidad sobre FineWeb-Edu. Los comparables de referencia son modelos base de 350M de la familia transformer y otros modelos SSM, pero no hay datos de rendimiento cruzados disponibles.

## Limitaciones y advertencias

- Modelo base sin instrucciones: no está afinado con SFT, RLHF ni DPO, por lo que puede generar texto falso, sesgado u ofensivo.
- La memoria fija puede descartar detalles necesarios para recuperación exacta; el autor recomienda evaluar recall y precisión sobre los datos de destino antes de usar en producción.
- No hay datos publicados de tamaño máximo de contexto soportado; el entrenamiento se realizó a 4.096 tokens, por lo que extrapolar a longitudes mayores requiere validación adicional.
- Idiomas soportados no documentados; el corpus FineWeb-Edu es predominantemente en inglés.
- No soporta tool calling ni uso agéntico de forma nativa.
- Dependencia de un tokenizador externo sujeto a la Llama 2 Community License Agreement; no se incluyen assets del tokenizador en el repositorio.
- El uso de la arquitectura requiere el paquete `interdomain_attention` (versión v1.0.0); no funciona con `transformers` estándar.
- Licencia Apache 2.0 permite uso comercial de los pesos, pero el dataset FineWeb-Edu (ODC-By 1.0) y el tokenizador de Llama 2 imponen sus propias condiciones.
- Modelo experimental de investigación: solo 130 descargas y 0 likes en el momento de la consulta, sin comunidad establecida que haya validado su comportamiento fuera del paper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkiyohara/ia-350m-fineweb-edu
- Paper (arXiv): https://arxiv.org/abs/2605.24330
- Código de referencia (GitHub): https://github.com/nkiyohara/interdomain-attention
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Tokenizador Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
