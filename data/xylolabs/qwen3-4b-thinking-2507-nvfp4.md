# Xylolabs/Qwen3-4B-Thinking-2507-NVFP4

## Resumen

Qwen3-4B-Thinking-2507-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, publicada por Xylolabs. Se trata de un checkpoint de 2,822 GB en un unico shard safetensors, obtenido mediante ModelOpt con el esquema W4A16_NVFP4: pesos en FP4 de 4 bits con activaciones en 16 bits. El modelo base pertenece a la familia Qwen3 y esta orientado a generacion de texto con modo de razonamiento explicito (etiquetas think).

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de 4.000 millones de parametros con una huella de memoria muy reducida, manteniendo una fidelidad alta frente al modelo original en BF16: la model card reporta una divergencia KL media de 0,0219 en WikiText-2 y una coincidencia top-1 del 94,04 %. Esto lo hace interesante para despliegues en GPU NVIDIA con soporte de FP4, como H100, H200 o Blackwell, donde la cuantizacion reduce el coste de inferencia sin degradar de forma apreciable la calidad.

El modelo conserva la licencia Apache 2.0 del modelo base, lo que facilita su uso comercial. Xylolabs mantiene ademas un Model Zoo con instrucciones de ejecucion y enlaces a vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), pesos cuantizados NVFP4 con ModelOpt W4A16_NVFP4 |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el modelo base es Qwen3-4B, 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16: pesos 4 bits, activaciones 16 bits); embedding y lm_head atados, layer norms en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 2,822 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen/Qwen3-4B-Thinking-2507 (revision 768f209d9e). La arquitectura subyacente es un transformer denso de la familia Qwen3, con la capa de embeddings y la de salida (lm_head) atadas y las layer norms mantenidas en BF16 para preservar la estabilidad numerica. La cuantizacion se realizo con NVIDIA ModelOpt bajo el esquema W4A16_NVFP4, que almacena los pesos en FP4 de 4 bits y ejecuta las operaciones en precision de 16 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La model card solo documenta la evaluacion de fidelidad de la cuantizacion frente al modelo en BF16, medida en NVIDIA H200 con PyTorch y transformers 5.27.0.

## Capacidades

- Generacion de texto conversacional y de un solo turno.
- Modo de razonamiento explicito mediante etiquetas think, heredado del modelo base Thinking-2507.
- Razonamiento multi-paso y resolucion de problemas complejos.
- Generacion de codigo y matematicas (capacidades del modelo base Qwen3-4B).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (el pipeline es text-generation).

## Casos de uso

- Razonamiento en local con VRAM limitada: al ocupar 2,822 GB en pesos, el modelo cabe en GPU de consumo con 8 GB o mas, permitiendo ejecutar un modelo de razonamiento de 4B en equipos modestos siempre que el runtime soporte NVFP4.
- Despliegue en vLLM: la model card enlaza vllm-project/vllm y un Model Zoo run guide, lo que facilita servir el modelo como endpoint compatible con la API de OpenAI en entornos de produccion.
- Generacion de codigo en pipelines de CI/CD: el modelo base Qwen3-4B tiene buenas capacidades de codigo; la version cuantizada permite integrarlo en herramientas de revision o generacion de tests con menor coste de GPU.
- Asistentes conversacionales de bajo coste: el pipeline es text-generation con tag conversational, adecuado para chatbots con presupuesto de inferencia reducido.
- Prototipado de investigacion en cuantizacion: util como referencia para comparar fidelidad NVFP4 frente a BF16 en tareas de razonamiento, dado que la model card publica metricas KL y top-1.
- Evaluacion de hardware FP4: sirve para validar el rendimiento de GPUs con soporte NVFP4 (H100, H200, Blackwell) en cargas de razonamiento de 4B.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente al modelo en BF16, medidas en NVIDIA H200 con PyTorch y transformers 5.27.0 (W4A16):

| Metrica | Valor |
|---|---|
| Tamano | 2,822 GB |
| WikiText-2 KL | 0,021887 |
| WikiText-2 top-1 | 94,04 % |
| Chat KL | 0,037057 |
| Chat top-1 | 93,97 % |
| Held-out KL | 0,021861 |
| Held-out top-1 | 94,03 % |
| Answer check | 16/40 (BF16: 16/40) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB solo para pesos en NVFP4; con overhead de activaciones y KV cache, el consumo real dependera de la longitud de contexto y del runtime.
- GPU recomendadas: NVIDIA H100, H200 o Blackwell, que soportan NVFP4 de forma nativa. La model card cita mediciones en H200.
- GPU de consumo: el tamano de pesos (2,822 GB) permitiria teoricamente ejecutarlo en GPUs con 8 GB o mas, pero la ejecucion NVFP4 requiere soporte del runtime y del hardware; no se confirma compatibilidad con RTX 4090 en la informacion disponible.
- Opciones de despliegue: vLLM (enlazado en la model card), transformers con ModelOpt; no se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-NVFP4 | 4B (base) | no disponible | NVFP4 (W4A16) | Apache 2.0 | Hugging Face, 212 descargas |
| Qwen/Qwen3-4B-Thinking-2507 (BF16) | 4B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-4B (GGUF, AWQ, GPTQ) | 4B | no disponible | 4-8 bits | Apache 2.0 | Hugging Face |

La ventaja diferencial de esta version es el esquema NVFP4 con fidelidad documentada (KL ~0,022, top-1 ~94 %), orientado a hardware NVIDIA reciente. Frente a GGUF o AWQ, NVFP4 requiere GPUs con soporte FP4, pero ofrece un tamano de pesos menor (2,822 GB).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Qwen3-4B.
- Riesgo de alucinacion: presente como en cualquier modelo de 4B; el modo de razonamiento con etiquetas think no elimina el riesgo.
- Limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion; revisar LICENSE y NOTICE del repositorio.
- Caveat de produccion: la cuantizacion NVFP4 requiere hardware y runtime compatibles; no se confirma funcionamiento en GPUs sin soporte FP4. El recuento de parametros del repo no esta verificado y no debe usarse para inferir VRAM.
- La model card no documenta tool calling, agentes ni capacidades multilingues; no asumir estas funciones sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-NVFP4/blob/main/accuracy-by-size.csv
