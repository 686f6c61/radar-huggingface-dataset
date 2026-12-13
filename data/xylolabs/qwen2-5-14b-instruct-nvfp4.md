# Xylolabs/Qwen2.5-14B-Instruct-NVFP4

## Resumen

Qwen2.5-14B-Instruct-NVFP4 es una version cuantizada en formato NVFP4 (punto flotante de 4 bits de NVIDIA, esquema W4A16) del modelo Qwen/Qwen2.5-14B-Instruct, publicada por Xylolabs. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer decoder-only denso de 14.770.033.664 parametros, entrenado para instrucciones y conversacion. Esta version reduce el peso de los pesos a 10,548 GB (frente a los aproximadamente 29,5 GB en BF16), manteniendo `embed_tokens`, `lm_head` y las layer norms en BF16.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 14B en GPUs con menos VRAM y con aceleracion nativa de FP4 en hardware Blackwell, con una perdida de fidelidad medida muy baja respecto al modelo original. El autor reporta una divergencia KL de 0,0627 en WikiText-2 y un 91,50 % de acuerdo top-1 con BF16, ademas de 32/33 respuestas correctas en una comprobacion de respuestas (identico a BF16, sin regresiones).

La cuantizacion se ha realizado con ModelOpt en el formato `W4A16_NVFP4`, lo que implica que los pesos se almacenan en 4 bits pero las activaciones se computan en 16 bits. El modelo se distribuye en 3 shards safetensors y es compatible con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-14B-Instruct soporta 131.072 tokens, pero esta ficha no lo confirma) |
| Tipos de cuantizacion | NVFP4 (W4A16, ModelOpt); pesos en FP4, activaciones en 16 bits; `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, 10,548 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen2.5-14B-Instruct original: un transformer decoder-only denso con atencion por query/key/value agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU, con 14.770.033.664 parametros. No se trata de un modelo MoE ni hibrido. La innovacion de esta publicacion no esta en la arquitectura, sino en el proceso de cuantizacion: se aplica ModelOpt para producir pesos en NVFP4 con esquema W4A16, dejando en BF16 las capas sensibles (embedding de tokens, cabeza de salida y layer norms) para preservar la calidad.

No se detallan en la informacion proporcionada los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO). La model card unicamente referencia la model card upstream de Qwen para esos detalles. Tampoco se describe ninguna tecnica adicional como decodificacion especulativa o atencion lineal; el interes tecnico reside en la fidelidad de la cuantizacion medida frente a BF16.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredadas del modelo base Qwen2.5-14B-Instruct.
- Razonamiento y matematicas de nivel medio-alto, segun las capacidades del modelo base (no verificadas de forma independiente en esta ficha).
- Generacion de codigo, con soporte del modelo base para lenguajes habituales.
- Soporte de tool calling / function calling, segun el modelo base.
- Capacidades multilingues: el modelo base Qwen2.5 soporta varios idiomas, aunque la lista concreta no se detalla en la informacion disponible.
- Formato de cuantizacion NVFP4 compatible con aceleracion en hardware NVIDIA Blackwell.
- No se documentan capacidades de vision, audio ni modo thinking explicitas en esta publicacion.

## Casos de uso

- Despliegue en produccion con VRAM limitada: al ocupar 10,548 GB en pesos, el modelo cabe en GPUs de 16 GB o 24 GB con margen para KV cache, lo que permite servir un 14B en tarjetas consumer de gama alta o en instancias cloud mas economicas.
- Inferencia de baja latencia en hardware Blackwell: el formato NVFP4 aprovecha las unidades FP4 de las GPU de nueva generacion, reduciendo el coste por token en comparacion con BF16.
- Atencion al cliente automatizada: el modelo base esta entrenado para instrucciones y conversacion multi-turno; la version cuantizada mantiene un 92,63 % de acuerdo top-1 en chat respecto a BF16, por lo que es apta para dialogos de soporte.
- Asistente de codigo en pipelines de CI/CD: el modelo base soporta tool calling, lo que permite integrarlo en flujos de revision o generacion de codigo con llamadas a herramientas.
- Prototipado rapido en investigacion: al ser un checkpoint pequeno (10,5 GB) y con licencia Apache 2.0, facilita experimentos de evaluacion de cuantizacion y comparativas de fidelidad.
- Fine-tuning o adaptacion ligera sobre la version cuantizada: aunque el fine-tuning directo en NVFP4 es limitado, sirve como referencia para evaluar la degradacion antes de aplicar LoRA sobre el modelo BF16.
- Evaluacion de calidad de cuantizacion: el autor publica metricas KL y top-1 frente a BF16, lo que lo convierte en un caso de estudio util para equipos que valoran NVFP4 frente a otras tecnicas (GPTQ, AWQ).

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas de fidelidad de cuantizacion publicadas por el autor, medidas en NVIDIA H200 con PyTorch y `transformers 5.27.0` en W4A16 frente a BF16:

| Metrica | Valor NVFP4 | Referencia BF16 |
|---|---|---|
| Tamano | 10,548 GB | no disponible |
| WikiText-2 KL | 0,062670 | 0 (referencia) |
| WikiText-2 top-1 | 91,50 % | 100 % (referencia) |
| Chat KL | 0,069258 | 0 (referencia) |
| Chat top-1 | 92,63 % | 100 % (referencia) |
| Held-out KL | 0,018111 | 0 (referencia) |
| Held-out top-1 | 94,63 % | 100 % (referencia) |
| Answer check | 32/33 | 32/33 (0 regresiones) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta version cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 10,548 GB; con KV cache y overhead de runtime, se recomienda al menos 14-16 GB de VRAM para contextos moderados.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones), asi como GPUs Blackwell con soporte nativo de FP4 para aprovechar la aceleracion. En GPUs Ampere o Hopper el formato puede ejecutarse mediante de-cuantizacion, con menor ventaja de rendimiento.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas (por ejemplo RTX 4080/4090 de 16-24 GB), siempre que el runtime soporte NVFP4 o lo de-cuantice a 16 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se confirma soporte de llama.cpp, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput: no disponibles. El autor solo reporta mediciones de precision, no de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-NVFP4 | 14,77 B | no disponible | NVFP4 (W4A16) | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct (BF16) | 14,77 B | 131.072 tokens (segun modelo base) | BF16 | apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GPTQ/AWQ) | 14,77 B | depende del checkpoint | 4-8 bits | apache-2.0 | Hugging Face |

La comparativa con alternativas de otros fabricantes no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo BF16 es el tamano (10,548 GB frente a aproximadamente 29,5 GB) y el esquema de cuantizacion, con una perdida de fidelidad medida baja.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto a BF16: KL de 0,0627 en WikiText-2 y 8,5 % de desacuerdo top-1, lo que puede afectar a tareas sensibles a tokens concretos.
- El modelo hereda los sesgos y riesgos de alucinacion del Qwen2.5-14B-Instruct original; no se han realizado evaluaciones de sesgo especificas para esta version.
- La informacion sobre idiomas soportados no esta disponible en la ficha; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- El rendimiento optimo de NVFP4 depende de hardware Blackwell; en GPUs anteriores puede requerir de-cuantizacion y perder la ventaja de velocidad.
- No se confirma soporte en runtimes distintos de transformers y TGI; verificar compatibilidad con vLLM, llama.cpp u Ollama antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE y la licencia del modelo base.
- El modelo fue publicado el 2026-12-13 y no tiene descargas ni likes registrados; su madurez en produccion no esta contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Revision del modelo base: cf98f3b3bbb457ad9e2bb7baf9a0125b6b88caa8
