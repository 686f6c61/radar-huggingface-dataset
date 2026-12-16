# Xylolabs/Qwen2.5-7B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen2.5-7B-Instruct de Alibaba Qwen. La cuantizacion se ha realizado con ModelOpt usando OBS/GPTQ en las 28 capas del decodificador, con formato FP4 E2M1 y agrupacion de 16 elementos (W4A16: pesos en 4 bits, activaciones en 16 bits). Los embeddings, las capas de normalizacion y la cabeza lm_head se mantienen en BF16.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct (7.610 millones de parametros en el checkpoint original, contexto nativo de 32.768 tokens extensible a 131.072) pero reduce el peso del repositorio a 5.851 GB, lo que facilita el despliegue en GPU con soporte de FP4 nativo, como las NVIDIA Blackwell o H200. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que ofrece una alternativa de precision reducida con perdida de calidad medida y documentada: KL de 0,0318 en WikiText-2 y 92,42 % de coincidencia top-1 frente al modelo BF16, lo que lo hace util para inferencia de bajo coste en produccion cuando se dispone de hardware compatible con NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.610 millones (modelo base); pesos cuantizados a 4 bits en capas lineales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos (extensible a 131.072 en el modelo base) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16, W4A16); embeddings, norms y lm_head en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen2.5-7B-Instruct (revision a09a35458c) realizada por Xylolabs con ModelOpt. La cuantizacion aplica OBS/GPTQ sobre las 28 capas del decodificador, usando formato NVFP4 con bloque de grupo 16 y precision W4A16 (pesos en 4 bits, activaciones en 16 bits). Los embeddings, las capas de normalizacion y la cabeza lm_head permanecen en BF16 para preservar la fidelidad de la salida.

No se han publicado detalles sobre el proceso de entrenamiento del modelo base en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF/DPO). El modelo base Qwen2.5-7B-Instruct incorpora las innovaciones estandar de la familia Qwen2.5, pero la model card de esta cuantizacion no las detalla. La unica innovacion destacable de esta version es el esquema de cuantizacion NVFP4 con agrupacion de 16 elementos, orientado a hardware NVIDIA con soporte nativo de FP4.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno.
- Razonamiento, matematicas y generacion de codigo (heredadas del modelo base Qwen2.5-7B-Instruct).
- Soporte de tool calling y function calling (propio de la variante Instruct de Qwen2.5).
- Capacidades de agente y razonamiento multi-paso.
- Capacidades multilingues: no detalladas en la informacion disponible, aunque el modelo base Qwen2.5 soporta multiples idiomas.
- No se mencionan capacidades de vision, audio ni modo de pensamiento explicito en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens, suficiente para historiales largos de cliente y documentacion de soporte, con un coste de inferencia reducido gracias a los pesos en 4 bits.
- Generacion de codigo en produccion: al soportar tool calling y heredar las capacidades de codigo de Qwen2.5-7B-Instruct, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o asistencia en IDE.
- Asistentes de documentacion tecnica: con 32K de contexto puede procesar manuales extensos y responder preguntas sobre ellos en entornos con GPU de gama alta donde el ahorro de memoria es critico.
- Despliegue en edge o servidores con VRAM limitada: el repositorio de 5,85 GB permite cargar el modelo en GPU consumer de 8-12 GB con cuantizacion adicional o en GPU profesionales con soporte FP4, reduciendo costes de infraestructura.
- Prototipado rapido de agentes: la combinacion de tool calling, contexto largo y bajo coste de memoria lo hace adecuado para experimentar con flujos de agentes multi-paso en entornos de investigacion.
- Clasificacion y extraccion de informacion: tareas de procesamiento de lenguaje natural como resumen, extraccion de entidades o clasificacion de documentos, donde la perdida de calidad del 7-8 % en top-1 frente a BF16 es aceptable a cambio de menor huella de memoria.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, medidos en NVIDIA H200 con PyTorch y transformers 5.27.0 (W4A16) frente al modelo BF16:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 5,851 GB |
| WikiText-2 KL | 0,031770 |
| WikiText-2 top-1 | 92,42 % |
| Chat KL | 0,058661 |
| Chat top-1 | 92,73 % |
| Held-out KL | 0,021591 |
| Held-out top-1 | 93,81 % |
| Answer check | 30/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite a BENCHMARKS.md y accuracy-by-size.csv para comparativas completas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB para los pesos en NVFP4 mas overhead de activaciones y KV cache; con contexto de 32K la KV cache anade varios GB adicionales.
- GPU recomendadas: NVIDIA H200 (donde se midieron los benchmarks), GPU Blackwell con soporte nativo de FP4; en GPUs sin soporte FP4 el modelo puede requerir de-cuantizacion o kernels especificos.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas (RTX 3060 12GB, RTX 4070, RTX 4090) siempre que el runtime soporte NVFP4; en GPUs sin soporte FP4 sera necesario convertir a otro formato.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible); no se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-NVFP4 | 7,6B | 32.768 (ext. 131.072) | NVFP4 W4A16 | Apache 2.0 | Hugging Face (78 descargas) |
| Qwen/Qwen2.5-7B-Instruct (BF16) | 7,6B | 32.768 (ext. 131.072) | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-7B-Instruct (GPTQ, AWQ, GGUF) | 7,6B | 32.768 | 4-8 bits | Apache 2.0 | Hugging Face |

La ventaja de esta version frente al BF16 es el menor tamano (5,85 GB frente a ~15 GB) con una perdida de calidad medida y documentada. Frente a otras cuantizaciones de 4 bits, NVFP4 esta orientado a hardware NVIDIA con soporte FP4 nativo, por lo que su ventaja depende del hardware disponible.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: 92,42 % de coincidencia top-1 en WikiText-2 y 92,73 % en chat frente al BF16, lo que puede afectar tareas sensibles a la precision.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 7B; la cuantizacion puede amplificarlo en casos limite.
- La cuantizacion NVFP4 requiere hardware y runtime compatibles; en GPUs sin soporte FP4 el modelo no puede ejecutarse directamente y necesitara conversion.
- Los idiomas soportados no estan detallados en la informacion proporcionada; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero se deben conservar los avisos de licencia y NOTICE.
- La model card no documenta el proceso de entrenamiento del modelo base ni detalles de sesgos; se recomienda consultar la model card de Qwen/Qwen2.5-7B-Instruct.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio del proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4/blob/main/NOTICE
