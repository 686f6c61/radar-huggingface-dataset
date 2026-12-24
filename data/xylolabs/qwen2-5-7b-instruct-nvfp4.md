# Xylolabs/Qwen2.5-7B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-NVFP4 es una version cuantizada en formato NVFP4 (grupo de 16, FP4 E2M1, esquema W4A16) del modelo Qwen2.5-7B-Instruct de Qwen (Alibaba). La cuantizacion se ha realizado con ModelOpt y GPTQ/OBS sobre las 28 capas del decodificador, manteniendo en BF16 las capas de embeddings, normas y `lm_head`. Resuelve el problema de servir un modelo instructivo de 7.000 millones de parametros en hardware NVIDIA moderno con una huella de pesos de 5,85 GB, aproximadamente una cuarta parte de la del checkpoint original en BF16.

El modelo base es un transformer decoder-only con atencion por softmax completo y una ventana de contexto de 32.768 tokens, tal como aparece en la orden de servicio de vLLM de la propia model card. Al ser una cuantizacion del checkpoint oficial de Qwen, hereda las capacidades del original (generacion de texto, razonamiento, codigo, matematicas y soporte conversacional), con una perdida de fidelidad medida frente a BF16 (KL media de 0,0393 y 92,26 % de coincidencia top-1 sobre las ventanas de evaluacion).

Su relevancia actual es practica: las GPU Blackwell y plataformas como la NVIDIA DGX Spark incorporan aceleracion nativa para NVFP4, y este tipo de checkpoints permite desplegar un modelo de 7B con maxima ventana de contexto en un unico nodo de consumo profesional. El repositorio es pequeno (5,9 GB), esta bajo licencia Apache 2.0 y se sirve directamente con vLLM mediante el backend `modelopt_fp4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5), 28 capas de decodificador |
| Parametros totales | ~7.000 millones (heredados de Qwen2.5-7B-Instruct; el recuento del repo no se ha inferido) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun la orden de vLLM de la model card) |
| Tipos de cuantizacion | NVFP4 (ModelOpt), grupo de 16, FP4 E2M1, esquema W4A16; embeddings, normas y `lm_head` en BF16 |
| Idiomas soportados | No disponibles en la ficha del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM con backend ModelOpt) |

Otros datos tecnicos: tamano del repositorio, 5,9 GB; tamano de los pesos cuantizados, 5,85 GB; base declarada, `Qwen/Qwen2.5-7B-Instruct` en la revision `a09a35458c702b33eeacc393d103063234e8bc28`.

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del Qwen2.5-7B-Instruct. Sobre la arquitectura original (transformer decoder-only de 28 capas con atencion por softmax y RoPE), Xylolabs aplica ModelOpt con cuantizacion por grupos de 16 en FP4 E2M1 y metodos OBS/GPTQ a lo largo de todas las capas del decodificador, mientras embeddings, normas y `lm_head` permanecen en BF16 para preservar la fidelidad. El esquema es W4A16: pesos en FP4 y activaciones en 16 bits.

En la actualizacion del 22 de diciembre de 2026 se reemplazaron los pesos para que las capas que vLLM fusiona compartan una unica escala, lo que reduce discrepancias entre lo servido y lo evaluado. No se ha publicado informacion sobre proceso de entrenamiento adicional, RLHF o datos de destilacion en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato instructivo, heredada de Qwen2.5-7B-Instruct.
- Razonamiento, codigo y resolucion de problemas matematicos basicos y medios, segun las capacidades del base.
- Soporte de llamadas a herramientas (tool calling / function calling) como el modelo Qwen2.5 Instruct original.
- Ejecucion de tareas multiturno con prompts estructurados (formato de chat de Qwen2.5).
- Contexto largo de hasta 32.768 tokens en la configuracion recomendada de vLLM.
- Multiidioma segun Qwen2.5-7B-Instruct (la model card del repositorio no detalla lista de idiomas).
- No se anuncian capacidades de vision, audio ni modo de razonamiento explicito en esta cuantizacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multiturno con hasta 32.768 tokens de contexto, lo que permite mantener historial largo y documentacion de producto en el prompt. La cuantizacion NVFP4 reduce el coste por replica.
- Generacion de codigo asistida en IDE o pipelines: puede completar y explicar fragmentos de codigo con llamadas a funciones, y su formato W4A16 permite servir varias instancias en una sola GPU profesional.
- Agentes de una sola vuelta con herramientas: con soporte de function calling heredado de Qwen2.5, puede orquestar busquedas, calculos y consultas a APIs en flujos step-by-step.
- Analisis y extraccion de informacion en documentos largos: con 32K de contexto, es adecuado para resumir informes, contratos o tickets extensos en una sola llamada.
- Asistentes internos de bajo coste en infraestructura NVIDIA Blackwell o DGX Spark: al estar disenado para NVFP4, es la opcion natural cuando se dispone de ese hardware y se busca maxima densidad de modelos por nodo.
- Prototipado rapido de aplicaciones con vLLM/TGI: al ser compatible con endpoints de text-generation-inference y transformers, se puede desplegar con un solo comando (`vllm serve ... --quantization modelopt_fp4`).
- Evaluacion comparativa de calidades: el repo publica metricas de KP frente a BF16, por lo que sirve tambien como referencia para medir el impacto real de la cuantizacion en tareas de chat.

## Benchmarks y rendimiento

Las metricas de fidelidad publicadas por el autor son las siguientes (divergencia KL y coincidencia top-1 con BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 de held-out, con 512 tokens por ventana):

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL held-out | KL media | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 5,85 GB | 0,03596 | 0,05890 | 0,02305 | 0,03930 | 92,26 % | 6/7 (BF16: 6/7) |

Perplejidad servida en vLLM sobre NVIDIA DGX Spark:

| Servido en vLLM | Precisión | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | Solo pesos | 10,4 | 10,4 |
| BF16 | - | 10,0 | 10,3 |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,85 GB de pesos, mas memoria para KV cache y activaciones. Con 32K de contexto el consumo real de memoria es sensiblemente mayor y depende del batch y de la implementacion de atencion.
- GPU recomendadas: NVIDIA DGX Spark (verificado por el autor con vLLM 0.35.0rc1.dev1031), y en general GPU Blackwell con soporte para NVFP4 y el backend `modelopt_fp4` de vLLM.
- GPU de consumo: no consta compatibilidad con GeForce RTX 4090 u otras GPU Ampere/Ada sin NVFP4 acelerado por hardware; en esos casos conviene usar checkpoints alternativos en INT4/INT8 con kernels AWQ o GPTQ.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --max-model-len 32768`; compatible con text-generation-inference (taglist `text-generation-inference` y `endpoints_compatible`) y con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---:|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-NVFP4 | 7B | 32.768 tokens | NVFP4 (W4A16), 5,85 GB | Apache 2.0 | 0,0393 de KL media frente a BF16; 92,26 % top-1 | Hugging Face, 438 descargas |
| Qwen/Qwen2.5-7B-Instruct (BF16) | 7B | 32.768 tokens (formato Qwen2.5) | BF16 | Apache 2.0 | Referencia de fidelidad (perplejidad 10,0 en WikiText-2) | Hugging Face, ampliamente usado |
| Otras cuantizaciones de Qwen2.5-7B-Instruct (GPTQ/AWQ) | 7B | Depende de la implementacion | INT4/INT8 | Apache 2.0 | No comparables con NVFP4 sin ejecutar en mismo hardware | Comunidad |
| Modelos 7B alternativos como Llama 3.1 8B Instruct o Mistral 7B Instruct | 7-8B | 32.768 en casos concretos | Varias | Licencias propias | No disponible | Ampliamente disponibles |

La comparativa no incluye cifras de modelos alternativos porque no se dispone de datos verificados en la informacion proporcionada. La ventaja principal del checkpoint es el uso de FP4 con grupos de 16 sobre hardware Blackwell, y su licencia Apache 2.0, que no impone restricciones adicionales al uso comercial.

## Limitaciones y advertencias

- Riesgo de alucinacion presente como en cualquier modelo de 7B, y ligeramente incrementado por la cuantizacion (KL media de 0,0393 frente a BF16).
- Los sesgos conocidos de Qwen2.5-7B-Instruct se heredan sin cambios; la cuantizacion no mitiga ni agrava de forma verificada esos sesgos.
- La lista de idiomas soportados no se detalla en la ficha; la cobertura multilingue depende del modelo base.
- La cuantizacion NVFP4 requiere soporte hardware-especifico (Blackwell/NVFP4) y del backend `modelopt_fp4` de vLLM; no es portable a GPU sin esa aceleracion.
- La ventana de 32.768 tokens solo es aplicable si se configura `--max-model-len 32768`; no se ha verificado el comportamiento con prompts mas largos.
- El checkpoint fue actualizado el 22 de diciembre de 2026; conviene fijar la revision en produccion para evitar cambios inesperados de pesos.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir con los avisos de copyright del NOTICE del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guia de despliegue de Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio XylolabsInc/tensix-bfp-gptq (referenciado en los assets de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y accuracy-by-size.csv dentro del propio repositorio de Hugging Face
- Paper o blog del autor: no disponible en la informacion proporcionada
