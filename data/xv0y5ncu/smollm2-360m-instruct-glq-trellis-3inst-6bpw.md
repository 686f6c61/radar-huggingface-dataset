# xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-6bpw

## Resumen

SmolLM2-360M-Instruct-GLQ-trellis-3inst-6bpw es un checkpoint cuantizado del modelo SmolLM2-360M-Instruct de Hugging Face, generado con la herramienta GLQ (github.com/cnygaard/glq) mediante un codebook trellis de estilo QTIP (TCQ) a 6 bits por peso, en la variante 3INST sin tablas de búsqueda y con tasa uniforme en todas las capas. El autor del checkpoint es xv0y5ncu y el modelo base pertenece a la familia SmolLM2 de Hugging Face TB, una saga de modelos compactos de 135M, 360M y 1.7B parámetros pensada para ejecución en dispositivo.

La relevancia de esta versión reside en el compromiso entre huella de memoria y calidad: el checkpoint ocupa 0,31 GiB en pesos cargados frente al bf16 de referencia, con una perplejidad en wikitext-2 de 12,755 frente a 12,735 del original (+0,16 %), medido a través de vLLM. El modelo base fue entrenado sobre 4 billones de tokens con FineWeb-Edu, DCLM, The Stack y datasets filtrados propios, y posteriormente ajustado con SFT y DPO sobre UltraFeedback.

El checkpoint está validado exclusivamente en vLLM con glq >= 0.8.8; la ruta de transformers de Hugging Face no ha sido probada para esta cuantización. La licencia es Apache 2.0 y el repositorio ocupa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama), cuantizado con codebook trellis TCQ de GLQ |
| Parametros totales | 165.755.840 (metadatos del Hub); el modelo base SmolLM2-360M-Instruct declara 360M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2 se evalua con seqlen 2048 en la medicion de PPL) |
| Tipos de cuantizacion | GLQ trellis (TCQ) 3INST a 6 bits por peso, tasa uniforme en todas las capas; la familia incluye variantes de 5, 4 y 3 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria trellis) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del transformer decoder-only SmolLM2-360M-Instruct. La cuantizacion emplea GLQ con un codebook trellis de estilo QTIP (TCQ) a 6 bits por peso, variante 3INST sin tablas de búsqueda y con tasa uniforme en todas las capas. El proceso se ejecutó con `GLQ_TRELLIS_VARIANT=3inst glq-quantize --model HuggingFaceTB/SmolLM2-360M-Instruct --codebook trellis --bpw 6 --nsamples 128 --seqlen 2048`, con 128 muestras de calibración de 2048 tokens. Las variantes trellis y 3inst son las predeterminadas desde glq 0.8.8.

El modelo base SmolLM2-360M-Instruct se entrenó sobre 4 billones de tokens con una combinación de FineWeb-Edu, DCLM, The Stack y datasets filtrados propios. La versión instruct se obtuvo mediante SFT con datasets públicos y propios (smol-smoltalk) y posteriormente con DPO sobre UltraFeedback. El modelo base incorpora soporte de reescritura de texto, resumen y function calling (este último documentado para la variante de 1.7B).

## Capacidades

- Generación de texto en formato de chat mediante plantilla de conversación; el autor confirma salida coherente en la prueba de humo con plantilla de chat en los cuatro niveles de cuantización.
- Razonamiento y conocimiento general heredados de SmolLM2-360M-Instruct, con mejoras sobre SmolLM1 en seguimiento de instrucciones, conocimiento y razonamiento según la model card del base.
- Reescritura de texto y resumen, según la model card del modelo base.
- Function calling: documentado para la variante de 1.7B del modelo base; no confirmado para la variante de 360M en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos de razonamiento extendido, visión ni audio en la información disponible.

## Casos de uso

- Inferencia en dispositivo y entornos con VRAM muy limitada: con 0,31 GiB de pesos cargados a 6 bpw, el modelo cabe en GPUs de gama de entrada y en CPU, lo que permite desplegar un asistente conversacional en equipos sin acelerador dedicado.
- Servicio de chat de alto rendimiento en lote: el autor reporta 4.466 tokens/s agregados con B=32 en una RTX PRO 6000 Blackwell, adecuado para procesar grandes volúmenes de peticiones cortas con TTFT de 16 ms a B=1.
- Clasificación y etiquetado de texto a gran escala: la ventana de contexto de 2048 tokens usada en la calibración y el bajo coste por token permiten procesar corpus masivos para tareas de etiquetado o filtrado.
- Prototipado de pipelines de agentes y tool calling: el modelo base incluye datos de function calling (Synth-APIGen-v0.1) y la variante instruct soporta plantilla de chat, útil para validar flujos de llamada a herramientas antes de escalar a modelos mayores.
- Generación de resúmenes y reescritura en aplicaciones de productividad: tareas documentadas en la model card del base, ejecutables localmente sin conexión.
- Evaluación de técnicas de cuantización: el checkpoint forma parte de una escalera de 6, 5, 4 y 3 bpw con métricas de PPL, SQNR y throughput medidas en la misma sesión, lo que lo convierte en un banco de pruebas reproducible para investigar el compromiso entre huella y calidad.
- Despliegue en vLLM como servidor compatible con la API de OpenAI: el autor proporciona el comando `vllm serve ... --quantization glq`, lo que facilita integrarlo en infraestructuras existentes.

## Benchmarks y rendimiento

El autor publica una tabla comparativa de los cuatro niveles de cuantización frente a la referencia bf16, medida en una RTX PRO 6000 Blackwell con vLLM 0.27.1, glq 0.8.8, CUDA graphs completos y decodificación de 256 tokens:

| Nivel | Pesos cargados | PPL wikitext-2 | SQNR medio de pesos | B=1 tok/s | B=32 tok/s agregados |
|---|---|---|---|---|---|
| bf16 (referencia) | — | 12,735 | — | — | — |
| 6 bpw (este checkpoint) | 0,31 GiB | 12,755 (+0,16 %) | 33,20 dB | 264 | 4.466 |
| 5 bpw | 0,27 GiB | 12,834 (+0,78 %) | 27,67 dB | 264 | 4.383 |
| 4 bpw | 0,24 GiB | 13,085 (+2,7 %) | 22,04 dB | 303 | 6.478 |
| 3 bpw | 0,20 GiB | 14,173 (+11,3 %) | 16,19 dB | 294 | 6.650 |

El TTFT fue de 16 ms a B=1 en todos los niveles. Los niveles inferiores decodifican más rápido por el menor tráfico de memoria; los de 5 y 6 bpw pagan además una segunda etapa RVQ apilada. La perplejidad se midió con teacher forcing sobre wikitext-2 (seqlen 2048, 128 ventanas no solapadas) a través de vLLM, con la referencia bf16 ejecutada en la misma sesión, por lo que las diferencias son comparables internamente pero no deben mezclarse con series de PPL medidas con la librería de Hugging Face. El autor indica que no se ejecutaron evaluaciones de tareas a este tamaño de modelo.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 0,31 GiB solo en pesos a 6 bpw; hay que sumar la caché KV y el overhead de vLLM, que a 2048 tokens de contexto es reducido pero no está cuantificado en la información disponible.
- GPU recomendadas: el autor validó en una RTX PRO 6000 Blackwell; por el tamaño del modelo, cualquier GPU con al menos 1-2 GB de VRAM libre debería ser suficiente, aunque no se han publicado mediciones en otras GPUs.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo moderna (por ejemplo, series RTX 30/40) e incluso en iGPU o CPU, dado el tamaño de los pesos.
- Opciones de despliegue: vLLM con glq >= 0.8.8 es la única ruta validada. La ruta de transformers de Hugging Face no está probada para este checkpoint. No se documentan soportes para llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFT de 16 ms a B=1; 264 tokens/s a B=1 y 4.466 tokens/s agregados a B=32 en la RTX PRO 6000 Blackwell con decodificación de 256 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL wikitext-2 (medida) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-GLQ-trellis-3inst-6bpw (este) | 165.755.840 en metadatos; base 360M | no disponible (calibracion a 2048) | 12,755 a 6 bpw (+0,16 % vs bf16) | apache-2.0 | Hugging Face, 38 descargas |
| SmolLM2-360M-Instruct (bf16) | 360M | no disponible | 12,735 (referencia) | apache-2.0 | Hugging Face |
| GLQ trellis 3inst 5 bpw | 360M (base) | no disponible | 12,834 (+0,78 %) | apache-2.0 | Hugging Face (mismo autor) |
| GLQ trellis 3inst 3 bpw | 360M (base) | no disponible | 14,173 (+11,3 %) | apache-2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de tareas para comparar con otros modelos de la misma categoría (por ejemplo, Qwen2.5-0.5B o Llama-3.2-1B) en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: inherente a un modelo de 360M parámetros; el autor no ejecutó evaluaciones de tareas, por lo que no hay datos de fiabilidad en generación factual.
- Contexto limitado: no se documenta la longitud máxima de contexto del checkpoint; la calibración y la medición de PPL usan 2048 tokens, por lo que no hay garantía de comportamiento más allá de esa ventana.
- Idiomas: no se especifican los idiomas soportados; el modelo base está orientado principalmente al inglés según su documentación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener sus propias condiciones; conviene revisar la licencia de SmolLM2 y de los datasets citados.
- Compatibilidad de runtime: solo validado en vLLM con glq >= 0.8.8; la ruta de transformers no está probada y otros runtimes (llama.cpp, Ollama, TGI) no están soportados.
- Métricas no comparables: la PPL publicada se midió a través de vLLM en una sesión concreta y no debe mezclarse con series de PPL medidas con la librería de Hugging Face.
- Calidad a 3 bpw: el nivel de 3 bpw pierde aproximadamente un 11 % de perplejidad, por lo que no es recomendable para tareas sensibles a la calidad.
- Repositorio con pocas descargas (38) y sin likes: no hay validación comunitaria independiente del checkpoint.
- El número de parámetros en los metadatos del Hub (165.755.840) no coincide con los 360M declarados para el modelo base; probablemente refleja el empaquetado cuantizado, pero no está explicado en la información disponible.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-6bpw
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio GLQ: https://github.com/cnygaard/glq
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Repositorio SmolLM: https://github.com/huggingface/smollm
- Dataset SFT smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraFeedback: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Alignment handbook: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Variante 5 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-5bpw
- Variante 4 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-4bpw
- Variante 3 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-3bpw
