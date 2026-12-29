# Xylolabs/Qwen3-VL-2B-Instruct-NVFP4

## Resumen

Qwen3-VL-2B-Instruct-NVFP4 es una version cuantizada en NVFP4 (W4A16, formato `nvfp4-pack-quantized` de `compressed-tensors`) del modelo multimodal Qwen/Qwen3-VL-2B-Instruct, publicada por Xylolabs. Mantiene las capacidades visuales y de conversacion odo-texto del modelo original, pero reduce el peso en disco a 2,30 GB (un solo shard `model.safetensors`), lo que permite servir un modelo vision-lenguaje en GPU de consumo de 12 GB o en dispositivos como NVIDIA DGX Spark.

La cuantizacion se aplica con OBS/GPTQ a las capas 1 a 27 del decodificador, dejando en BF16 los pesos visuales (`model.visual.*`), la capa 0 del decodificador, los embeddings, las normas y el `lm_head`. Segun el autor, la desviacion KL media frente a BF16 es de 0,03602 con un 91,56 % de acuerdo top-1 sobre ventanas de 512 tokens (WikiText-2, chat y conjunto held-out), lo que sitúa la perdida de calidad en un rango bajo para una cuantizacion de 4 bits.

La relevancia actual radica en que demuestra una via practica para desplegar modelos Qwen3-VL de 2B con `compressed-tensors` en vLLM (probado en vLLM 0.35.0rc1.dev1031 sobre una DGX Spark) con contexto de hasta 32 768 tokens, licencia Apache 2.0 heredada y un repositorio de 2,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL: torre visual + decodificador de lenguaje) |
| Parametros totales | 2B segun la denominacion del modelo base (recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | NVFP4 W4A16 (`nvfp4-pack-quantized`, `compressed-tensors`); pesos visuales, capa 0, embeddings, normas y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 2,302 GB); repo de 2,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-2B-Instruct combina un codificador visual con un decodificador de lenguaje de estilo transformer, entrenado para tareas image-text-to-text y conversacionales. La variante NVFP4 de Xylolabs no modifica la arquitectura: cuantiza las capas 1 a 27 del decodificador mediante OBS/GPTQ (optimizacion de escalas con calibracion basada en GPTQ) en formato NVFP4 de `compressed-tensors`, manteniendo en BF16 la torre visual, las capas de entrada y salida y las normas. En la revision del 22 de diciembre de 2026 las capas que vLLM fusiona comparten una unica escala, lo que reduce el numero de escalas en el checkpoint servido.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones especificas en esta version cuantizada mas alla del esquema de cuantizacion. La evaluacion publicada por el autor se limita a la fidelidad de la cuantizacion: divergencia KL y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, con perplejidad servida de 19,3 en WikiText-2 y 15,7 en held-out (frente a 18,8 y 15,0 en BF16).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno en modalidad odo-texto.
- Comprension de imagenes: pipeline `image-text-to-text`, con la torre visual intacta en BF16.
- Descripcion de imagenes, respuesta a preguntas visuales y lectura de documentos o capturas.
- Razonamiento visual-lenguaje en el contexto de 32 768 tokens.
- Capacidades multilingues del modelo base Qwen3-VL (no documentadas en esta ficha).
- Soporte de llamadas a herramientas y agentes propios del modelo base (no verificado en esta version cuantizada).
- Compatible con el servidor vLLM mediante `--quantization compressed-tensors`.

## Casos de uso

- Atencion al cliente multimodal: el operador envia capturas o fotos junto con texto y el modelo responde en conversaciones multi-turno con hasta 32 768 tokens de contexto.
- Analisis de documentos e imagenes escaneadas: extraccion de campos, resumen de facturas o tickets y preguntas sobre el contenido visual mediante la API de chat de vLLM.
- Asistente de accesibilidad: descripcion de imagenes y lectura de texto en capturas para usuarios con discapacidad visual, desplegable en una GPU de 12 GB.
- Moderacion y etiquetado automatico de contenido visual: clasificacion de imagenes subidas por usuarios con salida textual estructurada.
- Automatizacion de tareas de escritorio o agentes visuales: integracion con pipelines que capturan pantallas y consultan al modelo para decidir el siguiente paso.
- Prototipado e investigacion en servidores modestos o DGX Spark: permite evaluar Qwen3-VL en configuraciones sin GPUs de gama alta gracias a sus 2,3 GB de pesos.
- Educacion asistida: correccion de ejercicios manuscritos o diagramas a partir de la imagen, siempre que el caso no exija precision absoluta.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de fidelidad de la cuantizacion frente al modelo BF16:

| Metrica | NVFP4 (W4A16) | BF16 |
|---|---:|---:|
| Tamano de pesos | 2,30 GB | no disponible |
| WikiText-2 KL | 0,03197 | referencia |
| Chat KL | 0,03720 | referencia |
| Held-out KL | 0,03888 | referencia |
| KL medio | 0,03602 | referencia |
| Acuerdo top-1 | 91,56 % | referencia |
| Perplejidad WikiText-2 (vLLM, DGX Spark) | 19,3 | 18,8 |
| Perplejidad held-out (vLLM, DGX Spark) | 15,7 | 15,0 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,3 GB de pesos mas 3,8 GB de cache para un contexto de 32K, mas los buffers de vLLM; el autor recomienda planificar para 12 GB de GPU.
- GPU recomendadas: NVIDIA DGX Spark (entorno de referencia probado); cualquier GPU NVIDIA con NVFP4 o 12 GB o mas de memoria.
- GPU de consumo: cabe en GPUs de 12 GB o superiores; con cuantizaciones alternativas del modelo base puede entrar en GPUs mas pequenas, aunque no es el objetivo de este checkpoint.
- Despliegue: vLLM (`vllm serve Xylolabs/Qwen3-VL-2B-Instruct-NVFP4 --quantization compressed-tensors --max-model-len 32768 --gpu-memory-utilization 0.8`) probado en vLLM 0.35.0rc1.dev1031. No se documentan instrucciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3-VL-2B-Instruct-NVFP4 | 2B (sin verificar) | 32 768 | KL medio 0,03602 frente a BF16; top-1 91,56 % | Apache 2.0 | Hugging Face (322 descargas) |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible en esta ficha | referencia BF16 (perplejidad 18,8 en WikiText-2) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones NVFP4 del mismo modelo base | 2B | no disponible | el autor remite a BENCHMARKS.md y accuracy-by-size.csv | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible: perplejidad 19,3 frente a 18,8 en WikiText-2 y acuerdo top-1 del 91,56 % respecto a BF16.
- Las salidas pueden contener errores o alucinaciones, especialmente en tareas visuales o de razonamiento; no se ha evaluado su comportamiento en tareas de codigo, matematicas o agentes.
- El checkpoint fue actualizado el 22 de diciembre de 2026 (escalas compartidas en capas fusionadas); si se descargo una version anterior hay que volver a descargarla.
- El ejemplo de lanzamiento exige vLLM 0.35.0rc1.dev1031 o posterior y el backend `compressed-tensors`; no hay soporte documentado para otros motores.
- El recuento de parametros no esta verificado y no debe inferirse el tamano ni la VRAM a partir de el; los requisitos de memoria dados por el autor asumen 12 GB.
- Licencia Apache 2.0 heredada del modelo base; revisar `LICENSE` y `NOTICE` del repositorio antes de un uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni sobre el impacto de la cuantizacion en tareas fuera del conjunto de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-vl-2b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
