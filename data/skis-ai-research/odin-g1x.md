# SKIS-AI-Research/ODIN-G1X

## Resumen

ODIN-G1X (On-Device accelerated Intelligent Network - General, 1 eXtreme) es un checkpoint experimental de precisión mixta derivado de Mistral 5 Nano (mistralai/NemoChonk-Nano-95B-A7B-Preview), publicado por SKIS-AI-Research. Su rasgo distintivo es que las 40 capas principales del modelo de lenguaje almacenan las proyecciones gate, up y down de los expertos enrutados como signos binarios empaquetados con una escala FP32 por cada 128 pesos de entrada, lo que equivale a 1,25 bits por peso enrutado incluyendo escalas. Los expertos compartidos, routers, atención, Gated DeltaProduct y embeddings conservan sus tipos de tensor y valores originales.

El modelo se presenta como una prueba de concepto de cuantización extrema (aproximadamente 1 bit) aplicada a un modelo MoE grande, orientada a reducir el tamaño en disco y el ancho de banda de memoria en inferencia. El repositorio ocupa 1.230,5 GB en total, con unos 50,53 GiB de datos de tensor distribuidos en 25 archivos safetensors, de los cuales `odin-experts.safetensors` contiene únicamente los expertos binarios y sus escalas.

Es relevante ahora porque explora una vía poco habitual (signos binarios con escalas por bloque) sobre un MoE de 95B parámetros totales y 7B activos, y porque su formato personalizado no es compatible con la carga estándar de Transformers: requiere un lector propio incluido en el repositorio. No se publican afirmaciones de paridad de calidad ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer con Gated DeltaProduct (según model card); capas de lenguaje con expertos enrutados binarios empaquetados |
| Parametros totales | 95B (según el nombre del modelo base: 95B-A7B) |
| Parametros activos | 7B (según el nombre del modelo base: A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados: signos binarios empaquetados + 1 escala FP32 por 128 pesos de entrada (1,25 bits/peso enrutado incluyendo escalas); resto de tensores en sus tipos originales; existe una variante GGUF separada con precisión distinta en las capas no enrutadas |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos originales de Qwen4 bajo Apache 2.0 según el aviso incluido) |
| Formato de pesos | safetensors (25 archivos, ~50,53 GiB de datos de tensor); formato empaquetado propio documentado en `odin-format.json`; variante GGUF en repositorio aparte |

## Arquitectura y entrenamiento

ODIN-G1X parte de Mistral 5 Nano (95B totales, 7B activos) y modifica únicamente las proyecciones gate, up y down de los expertos enrutados en 40 capas: cada peso enrutado se reduce a un signo binario empaquetado, con una escala FP32 compartida por cada 128 pesos de entrada. Los expertos compartidos, los routers, la atención, el bloque Gated DeltaProduct y las tablas de embeddings mantienen sus tipos y valores originales. Los tensores de visión y MTP se incluyen por preservación, pero el cargador de texto no los utiliza. La tabla de embeddings PLE grande se mantiene mapeada en memoria en CPU durante la inferencia de referencia.

El entrenamiento se documenta en un snapshot con paso 426, 2.262 ejemplos y 712.808 tokens registrados. Se emplearon actualizaciones de signo DUET y Adafactor sin momento con un profesor no cuantizado, sobre la vista de respuesta final del conjunto beyoru/kimi-k3-distillation. El repositorio incluye un lector propio (`odin_mixed.py`) con comandos de verificación de manifiesto y de prueba de forward en CPU; no implementa un kernel nativo de multiplicación matricial de 1 bit y no es compatible con la carga estándar de AutoModel de Transformers. Existe un repositorio GGUF separado orientado a llama.cpp cuya precisión en capas no enrutadas difiere de este checkpoint; el autor no realiza afirmaciones de paridad de calidad ni de benchmarks.

## Capacidades

- Generación de texto en inferencia de referencia mediante el cargador incluido (`odin_mixed.py`), con expansión de expertos activos bajo demanda.
- Razonamiento y generación de código heredados del modelo base, aunque no verificados en este checkpoint por ausencia de benchmarks.
- Soporte de tool calling y de agentes: no disponible de forma documentada en la información proporcionada.
- Capacidades multilingües: no disponible.
- Tensores de visión y MTP presentes en el repositorio, pero no utilizados por el cargador de texto de referencia.
- Inferencia en CPU con la tabla de embeddings PLE mapeada en memoria; no hay kernel nativo de 1 bit para GPU en el código de referencia.

## Casos de uso

- Investigación en cuantización extrema de MoE: el checkpoint sirve como banco de pruebas para estudiar el impacto de reducir los expertos enrutados a signos binarios con escalas por bloque de 128 pesos, comparando frente al modelo base no cuantizado.
- Prototipado de cargadores y formatos personalizados: el repositorio incluye manifiesto (`odin-format.json`), verificación de checksums y un lector de referencia, útil para desarrollar herramientas de carga alternativas o kernels de multiplicación binaria.
- Evaluación de pipelines de destilación: el snapshot de entrenamiento (426 pasos, 712.808 tokens, profesor no cuantizado, dataset kimi-k3-distillation) permite reproducir y analizar el procedimiento DUET con Adafactor sin momento.
- Inferencia de texto en CPU para pruebas de humo: el comando `--probe` ejecuta un forward corto en CPU, adecuado para validar la integridad del checkpoint en entornos sin GPU.
- Integración en llama.cpp vía GGUF: la variante GGUF del repositorio hermano permite experimentar con despliegue en llama.cpp, teniendo en cuenta que su precisión no enrutada difiere.
- Estudio de memoria y ancho de banda: con 1,25 bits por peso enrutado y el archivo de expertos separado (`odin-experts.safetensors`), el modelo es útil para medir ahorros de almacenamiento y de tráfico de memoria en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no realiza afirmaciones de paridad de calidad ni de rendimiento frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 1.230,5 GB y los datos de tensor unos 50,53 GiB; el cargador de referencia mantiene la tabla PLE mapeada en CPU, pero no se documenta un requisito de VRAM concreto.
- GPU recomendadas: no disponible. El lector de referencia no implementa kernel nativo de 1 bit y ejecuta la prueba de forward en CPU.
- Cabe en GPU de consumo: no disponible; no hay datos que lo confirmen.
- Opciones de despliegue: lector de referencia incluido (`odin_mixed.py`, con `--verify` y `--probe`); variante GGUF para llama.cpp en repositorio separado; carga estándar con Transformers AutoModel no soportada.
- Latencia y throughput: no disponible.
- Dependencias del lector de referencia: torch>=2.6, safetensors>=0.6, numpy, transformers==5.27.1, tiktoken.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ODIN-G1X | 95B totales / 7B activos | no disponible | safetensors empaquetado propio; GGUF aparte | MIT (originales Apache 2.0) | Expertos enrutados a 1,25 bits/peso; requiere lector propio |
| Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview) | 95B totales / 7B activos | no disponible | safetensors estándar | no disponible | Modelo base sin cuantización binaria de expertos |
| ODIN-G1X-GGUF | 95B totales / 7B activos | no disponible | GGUF | no disponible | Variante para llama.cpp con precisión no enrutada distinta |

No se dispone de datos de benchmarks ni de contexto para una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- No es compatible con la carga estándar de Transformers AutoModel: el formato empaquetado de expertos exige el lector incluido en el repositorio.
- El lector de referencia no implementa un kernel nativo de multiplicación matricial de 1 bit, por lo que el rendimiento en producción no está caracterizado.
- No hay benchmarks ni afirmaciones de paridad de calidad frente al modelo base; el propio autor lo advierte.
- Los tensores de visión y MTP están presentes pero no se usan en el cargador de texto, por lo que no hay capacidades multimodales operativas documentadas.
- La licencia del repositorio es MIT, pero los pesos originales de Qwen4 conservan sus términos upstream (Apache 2.0 según el aviso incluido); hay que revisar ambos antes de uso comercial.
- El snapshot de entrenamiento es muy corto (426 pasos, 712.808 tokens), lo que limita las garantías sobre el comportamiento del modelo.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Idiomas soportados no documentados; riesgo de alucinación y sesgos no evaluados en la información disponible.
- La variante GGUF tiene una precisión distinta en las capas no enrutadas, por lo que los resultados pueden diferir del checkpoint safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SKIS-AI-Research/ODIN-G1X
- Repositorio GGUF: https://huggingface.co/SKIS-AI-Research/ODIN-G1X-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Snapshot de entrenamiento: https://huggingface.co/Entity-27th/ODIN-G1X-duet/tree/5490d8b5255f8d528b8f6568f096faab8a4108fa/runs/k3-mi300x-qad-01
- Dataset de destilación: https://huggingface.co/datasets/beyoru/kimi-k3-distillation/tree/f437eb4b4c77f13a83643c08be7e25ede3954023
