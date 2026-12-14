# Xylolabs/Hy-MT3-7B-NVFP4

## Resumen

Hy-MT3-7B-NVFP4 es una cuantización de precisión FP4 de 4 bits del modelo tencent/Hy-MT3-7B, publicada por Xylolabs. El modelo base es un transformer denso de 7.000 millones de parámetros desarrollado por Tencent, orientado a generación de texto y conversación. Esta versión no entrena un modelo nuevo: aplica cuantización de pesos en grupos de 16 mediante OBS/GPTQ con el formato ModelOpt NVFP4, reduciendo el checkpoint a 4,976 GB.

La relevancia de esta ficha está en que permite ejecutar un modelo de 7B con un consumo de memoria muy inferior al de los pesos BF16, manteniendo una fidelidad alta respecto al original. Según la model card, la variante W4A16 alcanza un KL medio de 0,057683 y un 91,75% de coincidencia top-1 en WikiText-2, con 28 de 33 respuestas greedy idénticas a las del modelo BF16 en el conjunto de evaluación del autor.

El checkpoint está pensado para despliegue en producción con vLLM 0.34.0 o superior sobre GPU NVIDIA Hopper con el kernel `HummingNvFp4LinearKernel`, y para aceleración nativa W4A4 requiere hardware Blackwell. La licencia es Apache 2.0, heredada de la revisión fijada del modelo upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (clase `hunyuan_v1_dense` en transformers) |
| Parámetros totales | 7B (según el nombre del modelo base; recuento no verificado) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada; el ejemplo de despliegue usa `--max-model-len 1024` |
| Tipos de cuantización | NVFP4 (FP4 de 4 bits), pesos en grupos de 16; variantes W4A16 (pesos FP4, activaciones BF16) y W4A4 (pesos y activaciones FP4 simuladas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Hunyuan (identificador de arquitectura `hunyuan_v1_dense`), con 7.000 millones de parámetros. Esta publicación no incluye entrenamiento propio: es una cuantización del checkpoint tencent/Hy-MT3-7B en la revisión `769b1a2c00af`. El proceso de cuantización usa OBS/GPTQ con agrupación de 16 pesos y el formato ModelOpt NVFP4, que almacena pesos en FP4 de 4 bits con escalas calibradas.

La innovación técnica principal es el soporte de dos modos de ejecución: W4A16, con pesos FP4 y activaciones BF16, que funciona en GPU Hopper mediante el kernel `HummingNvFp4LinearKernel` de vLLM; y W4A4, con activaciones FP4 simuladas mediante escalas de entrada calibradas, que requiere aceleración nativa en Blackwell. La model card indica que la generación greedy coincidió en los dos primeros token IDs con el modelo BF16 en ambas prompts de prueba. No se detallan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) porque corresponden al modelo upstream y no se incluyen en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y respuesta a instrucciones heredados del modelo base Hy-MT3-7B.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en las etiquetas).
- Ejecución con transformers y con vLLM mediante `--quantization modelopt_fp4`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de chat en producción con memoria reducida: el checkpoint de 4,976 GB permite servir un modelo de 7B en una sola GPU con menos VRAM que la versión BF16, usando vLLM y el flag `--quantization modelopt_fp4`.
- Inferencia en GPU de gama alta con requisitos de latencia: el modo W4A16 con kernel Hopper evita la penalización de las activaciones FP4 y mantiene una fidelidad alta (KL medio 0,057683), adecuado para servicios interactivos.
- Evaluación de cuantizaciones en pipelines de investigación: las métricas de KL y top-1 frente a WikiText-2, chat y texto reservado permiten comparar esta variante con GGUF Q4_K_M (KL medio 0,073611) antes de adoptarla.
- Sustitución de pesos BF16 en entornos con restricciones de memoria: al conservar 28 de 33 respuestas greedy idénticas al original, sirve para tareas de generación donde el ahorro de memoria prima sobre la fidelidad absoluta.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` y la compatibilidad con transformers permiten integrarlo en aplicaciones de chat sin infraestructura dedicada.
- Aceleración en Blackwell: el modo W4A4, con activaciones FP4 simuladas, está pensado para aprovechar la aceleración nativa de las GPU NVIDIA Blackwell en cargas de alto throughput.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La media da el mismo peso a WikiText-2, chat y texto reservado. Las puntuaciones W4A4 usan activaciones FP4 simuladas con las escalas de entrada calibradas.

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Reservado KL | Top-1 | KL medio | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 4,976 GB | 0,055471 | 91,75% | 0,018960 | 95,06% | 0,098618 | 90,76% | 0,057683 | 28/33 |
| Xylolabs NVFP4-W4A4 | 4,976 GB | 0,187537 | 85,62% | 0,055345 | 91,68% | 0,223572 | 85,56% | 0,155485 | 28/33 |

Comparativa con llama.cpp Q4_K_M indicada en la model card: 29/33 respuestas greedy y KL medio de 0,073611. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 4,976 GB en disco; a ello hay que sumar la memoria de activaciones, caché KV y overhead del runtime. El tamaño exacto de VRAM en ejecución no está disponible en la información proporcionada.
- GPU recomendadas: NVIDIA Hopper para el modo W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleración nativa W4A4.
- GPU de consumo: no se confirma compatibilidad con GPU consumer en la información disponible; el soporte documentado se limita a Hopper y Blackwell.
- Opciones de despliegue: vLLM 0.34.0 o superior con `vllm serve Xylolabs/Hy-MT3-7B-NVFP4 --quantization modelopt_fp4 --max-model-len 1024`; también transformers. No se mencionan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | KL medio | Respuestas greedy | Licencia |
|---|---|---:|---|---:|---:|---|
| Xylolabs Hy-MT3-7B-NVFP4 (W4A16) | 7B | no disponible | NVFP4 W4A16 | 0,057683 | 28/33 | Apache 2.0 |
| Xylolabs Hy-MT3-7B-NVFP4 (W4A4) | 7B | no disponible | NVFP4 W4A4 | 0,155485 | 28/33 | Apache 2.0 |
| llama.cpp Q4_K_M (referencia del autor) | 7B | no disponible | GGUF Q4_K_M | 0,073611 | 29/33 | Apache 2.0 |
| tencent/Hy-MT3-7B (BF16) | 7B | no disponible | BF16 | referencia | referencia | Apache 2.0 |

La comparativa se limita a las variantes citadas en la model card; no se dispone de datos de otros modelos de 7B comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: el modo W4A16 baja del 100% de coincidencia top-1 del BF16 a 91,75% en WikiText-2 y el W4A4 a 85,62%.
- El modo W4A4 presenta un KL medio de 0,155485, más de 2,5 veces el de W4A16; no es recomendable para tareas que exijan alta fidelidad.
- El soporte documentado se limita a vLLM 0.34.0 sobre Hopper y Blackwell; otros runtimes o GPU pueden no funcionar.
- No se detallan sesgos conocidos ni tasas de alucinación del modelo base en la información disponible.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto no confirmada; el ejemplo de despliegue fija `--max-model-len 1024`, lo que sugiere que contextos mayores pueden requerir ajuste o no estar validados.
- Licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribución recaen sobre las notices incluidas y la revisión upstream fijada.
- El recuento de parámetros no está verificado y no debe inferirse de los pesos ni de la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Revisión upstream fijada: https://huggingface.co/tencent/Hy-MT3-7B/tree/769b1a2c00af445807aa1b623a43f21549b9feae
- Model card upstream: https://huggingface.co/tencent/Hy-MT3-7B/blob/769b1a2c00af445807aa1b623a43f21549b9feae/README.md
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4/blob/main/BENCHMARKS.md
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
