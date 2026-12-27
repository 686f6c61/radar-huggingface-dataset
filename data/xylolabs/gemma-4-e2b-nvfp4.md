# Xylolabs/gemma-4-E2B-NVFP4

## Resumen

`Xylolabs/gemma-4-E2B-NVFP4` es una version cuantizada en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo multimodal `google/gemma-4-E2B`, publicada por Xylolabs. La cuantizacion reduce las dimensiones del checkpoint a 7,97 GB manteniendo las proyecciones de atencion, los pesos de vision y el proyector en BF16, lo que conserva la fidelidad numerica en las partes mas sensibles del modelo. El proposito es servir el modelo base con un consumo de memoria y un ancho de banda notablemente menores en GPUs NVIDIA con soporte de FP4.

El modelo resuelve el problema de desplegar un modelo multimodal (entrada imagen y texto, salida texto) en entornos donde el peso en BF16 es prohibitivo. El checkpoint se distribuye en formato `safetensors` compatible con `transformers` y esta preparado para su uso con `vLLM` mediante el backend `modelopt_fp4`, con una longitud de contexto de 32K segun el ejemplo de despliegue del propio autor.

Su relevancia actual radica en que la cuantizacion NVFP4 (W4A16) se ha vuelto operativa en la pila de inferencia de NVIDIA, y esta ficha ofrece datos medibles de fidelidad frente a BF16 (KL de 0,0337 de media, 92% de coincidencia top-1), lo que permite evaluar el compromiso precision-eficiencia antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) heredada de `google/gemma-4-E2B`; la cuantizacion aplica NVFP4 a los pesos lineales del decodificador y mantiene en BF16 atencion, vision y proyector |
| Parametros totales | no disponible (el autor advierte de que el recuento de parametros publicado no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | 32 768 tokens (segun la orden de servicio `--max-model-len 32768` documentada) |
| Tipos de cuantizacion | NVFP4 (W4A16), cuantizacion OBS/GPTQ en grupos de 16 pesos; activaciones de 4 bits opcionales (resultado con peor perplexidad) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de la revision fijada del modelo upstream) |
| Formato de pesos | safetensors (checkpoint de 7,97 GB, repositorio de 8,0 GB) |

## Arquitectura y entrenamiento

El modelo subyacente, `google/gemma-4-E2B`, es un transformer multimodal de la familia Gemma 4 que acepta texto e imagenes como entrada y genera texto, segun el pipeline `image-text-to-text` declarado en la ficha de Hugging Face. Sobre esa base, Xylolabs aplica una cuantizacion de pesos a 4 bits en formato NVFP4 (W4A16) mediante el metodo OBS/GPTQ en grupos de 16 pesos, tomando como referencia la revision `433813a66963` del modelo original. Las proyecciones de atencion, los pesos de vision y el proyector se mantienen en BF16, lo que explica que la degradacion medida sea contenida pese a la reduccion a 4 bits.

No hay informacion disponible sobre el número de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni innovaciones de decodificacion especulativa del modelo base en la documentacion consultada. La cuantizacion se ha evaluado mide KL y acuerdo top-1 frente a BF16 en tres conjuntos: 80 bloques de WikiText-2, 40 bloques de chat y 40 bloques retenidos, todos de 512 tokens y tomando las posiciones 256 a 510.

## Capacidades

- Generacion de texto condicional con entrada de imagen (pipeline `image-text-to-text`).
- Razonamiento y generacion en el dominio textual heredados del modelo base.
- Capacidades de vision limitadas a las que el modelo base soporte; el proyector de vision mantiene BF16.
- Longitud de contexto documentada de 32 768 tokens en el despliegue de ejemplo con vLLM.
- Compatibilidad con endpoints y con el ecosistema `transformers`.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion consultada.
- Capacidad de modo pensamiento (etiquetas think): no disponible en la informacion consultada.
- Capacidad audio: no disponible.

## Casos de uso

- Servicio de chat multimodal en produccion: el checkpoint ocupa 7,97 GB y, con vLLM y `--max-model-len 32768`, permite servir conversaciones con imagenes de entrada a 32K tokens de contexto en una sola GPU NVIDIA H200, con la fidelidad medida de 92% de coincidencia top-1 frente a BF16.
- Analisis de imagenes en pipelines internos: escenarios de clasificacion o extraccion de informacion de capturas, ticketes o documentos escaneados donde el pipeline `image-text-to-text` del modelo base cubra la tarea y el ahorro de memoria frente a BF16 sea critico.
- Evaluacion comparativa de cuantizaciones: el repo incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, lo que permite reproducir y comparar la degradacion NVFP4 frente a BF16 en H200 y DGX Spark para fijar umbrales de aceptacion.
- Despliegue en estaciones de trabajo con NPU/GPU FP4: el autor valida el formato en una DGX Spark (perplexidad 12,8 y 12,4 en WikiText-2 y conjunto retenido), lo que lo hace apto para pruebas locales en hardware de escritorio con soporte NVFP4.
- Prototipado de funcionalidades de agentes de codigo: el propio autor propone una ruta de arranque automatico (configurar la URL del modelo en vLLM) para entornos de desarrollo asistido por agentes, usando el endpoint expuesto.
- Busqueda y respuesta sobre imagenes con contexto largo: el contexto de 32 768 tokens permite introducir documentos con figuras y preguntas de seguimiento dentro de una misma ventana.
- Benchmarking de infraestructura de inferencia: por sus datos de perplexidad por GPU (H200 y DGX Spark) puede usarse como referencia estable para validar cambios en el runtime de vLLM.

## Benchmarks y rendimiento

Datos de fidelidad numérica frente a BF16 (80 bloques de WikiText-2, 40 de chat y 40 retenidos, 512 tokens, posiciones 256 a 510):

| Version | Tamano | WikiText-2 KL | Chat KL | Retenido KL | Media KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 7,97 GB | 0,03245 | 0,03186 | 0,03686 | 0,03372 | 92,00% |

Perplexidad servida en vLLM, redondeando solo los pesos:

| Version | Hardware | WikiText-2 | Retenido |
|---|---|---:|---:|
| Xylolabs NVFP4 | NVIDIA H200 | 12,8 | 12,4 |
| BF16 | NVIDIA H200 | 12,5 | 11,9 |
| Xylolabs NVFP4 | NVIDIA DGX Spark | 12,8 | 12,4 |
| BF16 | NVIDIA DGX Spark | 12,5 | 11,9 |

Con activaciones tambien en 4 bits, la perplexidad en DGX Spark empeora hasta 13,6 y 13,2. No hay datos de MMLU, HumanEval, GSM8K u otros benchmarks de razonamiento o codigo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 7,97 GB en pesos NVFP4; las proyecciones de atencion, vision y proyector en BF16 anaden margen, pero no hay cifra publicada de VRAM total. No debe inferirse un tamaño de parametros a partir del recuento sin verificar.
- GPU validadas por el autor: NVIDIA H200 (servido con vLLM 0.35.0) y NVIDIA DGX Spark. El formato NVFP4 requiere soporte de FP4 en la GPU; en hardware sin ese soporte la ejecucion por este camino no esta garantizada.
- Cabe en GPU de consumo: no disponible; no hay evidencia en la informacion consultada de ejecucion en RTX 4090 o similares con este formato.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando documentado: `vllm serve Xylolabs/gemma-4-E2B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`); tambien es compatible con `transformers`. No hay soporte documentado de llama.cpp, Ollama ni TGI para este formato.
- Rendimiento: no se han publicado cifras de latencia ni throughput; si la perplexidad medida en H200 y DGX Spark, que es identica en ambos (12,8 y 12,4).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Despliegue |
|---|---|---:|---:|---|---|
| Xylolabs/gemma-4-E2B-NVFP4 | Cuantizacion NVFP4 W4A16 de Gemma 4 E2B | 7,97 GB | 32K (segun ejemplo) | Apache 2.0 | vLLM (`modelopt_fp4`), transformers |
| google/gemma-4-E2B (BF16) | Modelo base multimodal | no disponible | no disponible en esta ficha | Apache 2.0 | transformers, vLLM, resto del ecosistema Gemma |
| Otras cuantizaciones de Gemma 4 E2B (GGUF, AWQ, GPTQ) | Cuantizaciones de la misma base | no disponible | dependiente del runtime | Apache 2.0 | llama.cpp, Ollama, TGI, entre otros |

No se dispone de benchmarks comparativos con alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL medio de 0,03372, 92% de coincidencia top-1 y una subida de perplexidad de 12,5 a 12,8 en WikiText-2 y de 11,9 a 12,4 en el conjunto retenido frente a BF16.
- El uso de activaciones tambien en 4 bits empeora la perplexidad hasta 13,6 y 13,2; no conviene activarlo sin una evaluacion en la tarea concreta.
- El formato NVFP4 exige GPU NVIDIA con soporte de FP4; no hay datos de funcionamiento en GPU de consumo ni en aceleradores de otros fabricantes.
- La licencia Apache 2.0 proviene de la revision fijada del modelo upstream y de los avisos incluidos; conviene revisar los terminos de la model card original de `google/gemma-4-E2B` antes de un uso comercial.
- El recuento de parametros publicado no esta verificado por el autor; no se debe usar para estimar VRAM ni requisitos de memoria.
- No hay informacion sobre idiomas soportados, sesgos, tasas de alucinacion ni soporte de tool calling o agentes, por lo que estos aspectos requieren evaluacion propia antes de llevarlo a produccion.
- El contexto documentado es de 32 768 tokens solo en la orden de servicio de ejemplo; el modelo base podria soportar otro maximo no recogido aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Revision fijada del modelo base: https://huggingface.co/google/gemma-4-E2B/tree/433813a669639fd7eaa83155828e9000ed357d53
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Resultados sin procesar: https://huggingface.co/Xylolabs/gemma-4-E2B-NVFP4/blob/main/BENCHMARKS.md
- Tabla de precision por tamano: https://huggingface.co/Xylolabs/gemma-4-E2B-NVFP4/blob/main/accuracy-by-size.csv
