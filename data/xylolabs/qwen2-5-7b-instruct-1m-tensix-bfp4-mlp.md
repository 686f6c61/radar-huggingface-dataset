# Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct-1M de Alibaba Qwen, adaptada especificamente para su ejecucion en NPUs Tensix de Tenstorrent. El trabajo lo firma Xylolabs, que publica los pesos ya empaquetados en el formato de tiles nativo de TT-NN (tt-metal/ttnn) y distribuye las herramientas de carga y desempaquetado en sus repositorios tensix-runner y tensix-bfp-gptq. El modelo base es un transformer denso de 7B parametros con ventana de contexto de hasta 1M tokens, disenado para generacion de texto y conversacion instruida.

La relevancia de esta ficha no esta en el modelo linguistico en si, sino en la cadena de cuantizacion: Xylolabs aplica block floating point (BFP) sobre los pesos, usando bfloat4_b en las capas MLP y bfloat8_b en la atencion, manteniendo el resto en bf16. El checkpoint BFP4 ocupa 6.269 GB empaquetado y presenta una divergencia media de KL respecto a BF16 de 0.03451 sobre 16.184 posiciones de texto en ingles y coreano; el checkpoint BFP8 ocupa 9.121 GB con un KL de 0.00154. Es, por tanto, un artefacto orientado a despliegue en hardware Tenstorrent mas que a inferencia generica en GPU.

Este modelo resulta util para equipos que ya trabajan con aceleradores Tenstorrent y necesitan ejecutar un LLM instruido de 7B con contexto largo sin recurrir a precision completa. No es un checkpoint de Transformers estandar: los pesos estan en bytes de tiles Tensix y requieren tensix-runner (version e4361257 o posterior) o un desempaquetado previo a bf16 mediante tensix_bfp.packed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-7B-Instruct-1M), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct-1M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | hasta 1M tokens (segun el modelo base Qwen2.5-1M) |
| Tipos de cuantizacion | BFP4: MLP en bfloat4_b, atencion en bfloat8_b, resto bf16; BFP8: atencion y MLP en bfloat8_b, resto bf16 |
| Idiomas soportados | en (declarado en la model card); el modelo base Qwen2.5 soporta multiples idiomas, pero esta ficha solo declara ingles |
| Licencia | apache-2.0 (igual que el modelo base) |
| Formato de pesos | safetensors con bytes de tiles Tensix (tensix_pack.json, quant4.json); desempaquetable a bf16 para Transformers |
| Tamano del repo | 13.2 GB |
| Tamano empaquetado BFP4 | 6.269 GB |
| Tamano empaquetado BFP8 | 9.121 GB |
| Divergencia KL media (BFP4 vs BF16) | 0.03451 sobre 16.184 posiciones |
| Divergencia KL media (BFP8 vs BF16) | 0.00154 sobre 16.184 posiciones |
| Libreria declarada | transformers (para el desempaquetado a bf16) |
| Hardware objetivo | NPUs Tenstorrent Tensix (tt-metal, ttnn, tt-forge) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen2.5-7B-Instruct-1M: un transformer denso de 7B parametros con atencion por ventana larga y las optimizaciones que el equipo Qwen introdujo en la familia Qwen2.5-1M para extender el contexto hasta 1M tokens (recogidas en el informe tecnico arXiv:2501.15383). No se ha reentrenado el modelo: la intervencion de Xylolabs es exclusivamente de cuantizacion post-entrenamiento. Los datos de entrenamiento originales (numero de tokens, composicion del dataset, fases de RLHF/DPO) corresponden al modelo base y no se detallan en la informacion disponible de esta ficha.

La innovacion tecnica esta en el esquema de cuantizacion BFP (block floating point) con formato de tiles Tensix. Cada bloque de pesos comparte un exponente y almacena mantisas de 4 u 8 bits, lo que reduce el espacio y se adapta al flujo de datos de las NPUs Tensix. Los pesos se empaquetan como bytes de tile mediante tensix_pack.json y quant4.json, y la model card indica que los valores empaquetados son identicos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0). La evaluacion de fidelidad se realiza con divergencia KL frente a BF16 sobre WikiText-2 y Wikipedia en coreano, lo que da una medida cuantitativa de la perdida de calidad por capa y formato.

## Capacidades

- Generacion de texto y conversacion instruida multi-turno, heredadas del modelo base Qwen2.5-7B-Instruct-1M.
- Razonamiento y respuesta a instrucciones en ingles (unico idioma declarado en la model card de esta version).
- Procesamiento de contexto muy largo, hasta 1M tokens, gracias al modelo base Qwen2.5-1M.
- Generacion de codigo y matematicas: capacidades propias de Qwen2.5-Instruct, aunque no se documentan evaluaciones especificas en esta ficha.
- Ejecucion en NPUs Tenstorrent Tensix mediante tensix-runner, con dos perfiles de precision (BFP4 y BFP8).
- Desempaquetado a bf16 para su uso con Transformers mediante tensix_bfp.packed.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: equipos con NPUs Tensix pueden ejecutar un LLM instruido de 7B directamente con tensix-runner, sin depender de GPUs NVIDIA, usando el perfil BFP4 para minimizar huella (6.269 GB).
- Procesamiento de documentos extensos: la ventana de 1M tokens permite resumir, extraer informacion o responder preguntas sobre libros, expedientes o bases de codigo completas en una sola pasada.
- Analisis de repositorios de codigo: el contexto largo y las capacidades de codigo del modelo base permiten revisar ficheros y dependencias cruzadas dentro de un mismo prompt.
- Generacion aumentada por recuperacion (RAG) con corpus grandes: al admitir contextos de hasta 1M tokens, se pueden inyectar muchos fragmentos recuperados sin trocear en exceso.
- Evaluacion de cuantizacion en produccion: el par BFP4/BFP8 con KL medido permite comparar el compromiso precision-tamano antes de fijar un perfil de despliegue.
- Prototipado de asistentes conversacionales en ingles: conversacion multi-turno con instrucciones, adecuada para demos y validaciones internas en hardware Tensix.
- Investigacion en formatos block floating point: sirve como referencia reproducible para estudiar el impacto de bfloat4_b y bfloat8_b en un transformer de 7B.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El unico dato cuantitativo disponible es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL medio vs BF16 | Posiciones evaluadas |
|---|---|---|---|
| BFP4 (MLP bfloat4_b, atencion bfloat8_b) | 6.269 | 0.03451 | 16.184 |
| BFP8 (atencion y MLP bfloat8_b) | 9.121 | 0.00154 | 16.184 |

La evaluacion de KL cubre texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (no GPU). El modelo esta empaquetado en formato de tiles TT-NN y no se ejecuta de forma nativa en CUDA.
- Huella de almacenamiento: 6.269 GB para BFP4 y 9.121 GB para BFP8 (tamanos de carpeta empaquetada).
- VRAM estimada para inferencia en GPU: no disponible; requeriria desempaquetar a bf16 (aproximadamente 14 GB de pesos en bf16, mas overhead de activaciones y cache KV para contexto largo).
- GPU recomendadas: no aplica al formato nativo; si se desempaqueta a bf16 para Transformers, se necesitaria una GPU con al menos 16-24 GB de memoria para contexto moderado, y mucho mas para contextos cercanos a 1M tokens.
- Cabe en GPU consumer: solo tras desempaquetar a bf16 y con cuantizacion adicional; el formato Tensix no es compatible con GPU consumer.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para ejecucion nativa en Tensix; tensix_bfp.packed para desempaquetar a bf16 y usar con Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP | 7B | hasta 1M | BFP4/BFP8 en tiles Tensix | apache-2.0 | Hugging Face (128 descargas) |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7B | hasta 1M | safetensors bf16, GPU/CPU | apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (sin 1M) | 7B | 32K (tipico) | safetensors bf16, GPU/CPU | apache-2.0 | Hugging Face |

La comparativa directa con otras cuantizaciones para Tensix no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia principal es el formato de pesos y el hardware objetivo; frente a la variante sin 1M, la ventana de contexto.

## Limitaciones y advertencias

- El checkpoint no es un modelo de Transformers estandar: los pesos estan en bytes de tiles Tensix y requieren tensix-runner o un desempaquetado previo a bf16.
- Dependencia de version: se exige tensix-runner e4361257 o posterior; versiones anteriores pueden no cargar los ficheros.
- Solo se declara soporte de ingles en la model card, aunque el modelo base Qwen2.5 es multilingue; el coreano aparece solo en la evaluacion de KL, no como idioma soportado declarado.
- La cuantizacion BFP4 introduce una divergencia KL media de 0.03451 frente a BF16, mayor que la de BFP8 (0.00154); para tareas sensibles a la precision conviene validar el perfil BFP4 antes de produccion.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones adicionales en esta version.
- No se documentan sesgos conocidos especificos de esta cuantizacion; los del modelo base Qwen2.5 aplican.
- Licencia apache-2.0, igual que el modelo base, lo que permite uso comercial; las modificaciones se detallan en el fichero NOTICE del repositorio.
- El modelo se creo y actualizo en fechas de 2026 segun los metadatos del repositorio; conviene verificar la vigencia de las herramientas asociadas.
- No se publican benchmarks de tareas, por lo que la evaluacion de calidad funcional queda a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Informe tecnico Qwen2.5-1M: https://arxiv.org/abs/2501.15383
- Benchmarks completos: BENCHMARKS.md dentro del repositorio del modelo en Hugging Face
