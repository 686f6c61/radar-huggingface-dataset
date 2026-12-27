# Xylolabs/GLM-4.7-Flash-MLX-4bit

## Resumen

GLM-4.7-Flash-MLX-4bit es una cuantizacion en 4 bits del modelo zai-org/GLM-4.7-Flash, desarrollada por Xylolabs para su ejecucion en Apple Silicon mediante el framework MLX. El modelo base emplea la arquitectura `glm4_moe_lite` (una variante Mixture-of-Experts ligera de la familia GLM-4), y esta version cuantizada reduce el peso en disco a 18,4 GB en el repositorio, lo que permite ejecutarlo en equipos Mac con memoria unificada de 36 GB o superior. Esta pensado para generacion de texto y uso conversacional, con soporte de contextos de hasta 32K tokens segun la documentacion del autor.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en hardware de Apple sin necesidad de GPUs dedicadas, manteniendo una fidelidad respecto al modelo de referencia en BF16 medida mediante divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada. Segun los datos del autor, la cuantizacion 4-bit OBS logra un acuerdo top-1 del 91,48% en WikiText-2 y del 92,36% en el conjunto reservado, con una divergencia KL media de 0,0585 y 0,0625 respectivamente.

El modelo se distribuye bajo licencia MIT, lo que facilita su uso comercial e integracion en productos. La cuantizacion combina precisiones mixtas de 4, 6 y 8 bits con escalas y sesgos en BF16, un esquema agresivo que busca equilibrar tamano y calidad para despliegues en portatiles y equipos de escritorio Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe_lite (Mixture-of-Experts ligera de la familia GLM-4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit / 6-bit / 8-bit mixta (affine g=64), con normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-4.7-Flash utiliza la arquitectura `glm4_moe_lite`, una variante de tipo Mixture-of-Experts de la familia GLM-4. La informacion disponible no detalla el numero de parametros totales ni activos, ni la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica el numero de tokens de entrenamiento. Esta ficha se limita a los datos publicados por el autor de la cuantizacion.

La innovacion tecnica principal de esta version es el esquema de cuantizacion denominado "4-bit OBS" (4-bit/6-bit/8-bit mixto con cuantizacion affine y group size 64), en el que las normas, escalas y sesgos se mantienen en BF16 para preservar la precision numerica. El autor reporta metricas de fidelidad frente al modelo de referencia en BF16: divergencia KL media de 0,058462 y acuerdo top-1 del 91,48% en WikiText-2, y 0,062533 y 92,36% respectivamente en un conjunto de prosa reservado. Existe tambien una version de 8 bits (Xylolabs/GLM-4.7-Flash-MLX-8bit) con 31,82 GB y metricas superiores (KL 0,0307 en WikiText-2 y top-1 del 93,69%).

## Capacidades

- Generacion de texto conversacional en el pipeline `text-generation`.
- Razonamiento y generacion de codigo como capacidades implicitas del modelo base GLM-4.7-Flash (no se detallan en la model card).
- Soporte multilingue: no especificado en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la model card de esta cuantizacion; deben consultarse en la ficha del modelo base zai-org/GLM-4.7-Flash.
- Compatibilidad con `mlx-lm` para ejecucion en Apple Silicon (y con la advertencia del autor sobre CUDA en NVIDIA: ejecutar un prompt cada vez con MLX 0.32.5 y 0.33.0).

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede integrarse en editores o CLIs sobre Apple Silicon mediante `mlx-lm.generate`, aprovechando el contexto de 32K tokens para trabajar con archivos y repositorios de tamano medio sin salir del portatil.
- Atencion al cliente automatizada en entornos privados: la ventana de 32K permite gestionar conversaciones multi-turno con historial extenso en un despliegue local que mantiene los datos en el dispositivo.
- Procesamiento de documentos largos en escritorio: resumen y extraccion de informacion de contratos, informes o articulos que encajen en 32K tokens, ejecutado en Mac Studio o MacBook Pro sin costes de API.
- Prototipado de agentes conversacionales: uso en fases de desarrollo para validar flujos conversacionales antes de migrar a un despliegue en servidor, gracias a la licencia MIT y a la cuantizacion ligera.
- Educacion e investigacion en IA local: ejecucion de experimentos con un modelo MoE de la familia GLM-4 en entornos academicos con equipos Apple, comparando la fidelidad de la cuantizacion 4-bit frente a la version 8-bit (31,82 GB) publicada por el mismo autor.
- Generacion de texto en entornos con restricciones de red o privacidad: la ejecucion local elimina la dependencia de APIs externas y permite cumplir politicas de soberania de datos en casos donde no se puede usar servicios en la nube.
- Integracion en pipelines de CI/CD con herramientas de agente: el autor proporciona un prompt de "Quickstart with agents" para que un agente de codigo ejecute el modelo en `mlx-lm`, lo que facilita pruebas automatizadas y demos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 18,38 GB | 0,058462 | 91,48% | 0,062533 | 92,36% |
| Xylolabs MLX 8-bit | 31,82 GB | 0,030652 | 93,69% | 0,051276 | 94,25% |

Estas cifras miden la fidelidad de la cuantizacion respecto al modelo original y no el rendimiento intrinseco del modelo base en tareas de razonamiento o codigo.

## Requisitos de hardware

- Memoria unificada: el autor indica compatibilidad con equipos Apple de 36 GB, 48 GB, 64 GB, 128 GB y 256 GB de memoria unificada, en todos los casos con contexto de 32K tokens.
- Equipos recomendados: MacBook Pro (36/48/64 GB), Mac mini (48 GB), Mac Studio (64/128 GB) y Mac Studio Ultra (256 GB).
- Cabida en GPU de consumo: el despliegue objetivo es Apple Silicon con memoria unificada; la informacion no detalla requisitos para GPUs NVIDIA o AMD dedicadas.
- Opciones de despliegue: `mlx-lm` mediante `mlx_lm.generate`; tambien se referencia la guia del Model Zoo de Xylolabs. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores para esta cuantizacion.
- Advertencia en NVIDIA: el autor senala que, en GPUs NVIDIA con CUDA de MLX 0.32.5 y 0.33.0, deben ejecutarse los prompts de uno en uno, porque se mezclan las peticiones concurrentes con este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Fidelidad / rendimiento |
|---|---|---|---:|---:|---|---|
| Xylolabs/GLM-4.7-Flash-MLX-4bit | no disponible | 32K | 4-bit mixta | 18,38 GB | MIT | KL 0,0585 (WikiText-2), top-1 91,48% |
| Xylolabs/GLM-4.7-Flash-MLX-8bit | no disponible | 32K (no confirmado en la card) | 8-bit | 31,82 GB | MIT | KL 0,0307 (WikiText-2), top-1 93,69% |
| zai-org/GLM-4.7-Flash (BF16, referencia) | no disponible | no disponible | BF16 | no disponible | no disponible | Referencia de fidelidad |

La unica comparativa documentada en la informacion disponible es frente a la version 8-bit del mismo autor y al modelo BF16 de referencia. No hay datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una divergencia respecto al BF16 de referencia: acuerdo top-1 del 91,48% en WikiText-2 implica que aproximadamente 1 de cada 12 tokens predichos difiere del modelo original, lo que puede afectar a tareas sensibles a precision (codigo, matematicas, extraccion exacta).
- La cuantizacion es mixta de 4/6/8 bits, no uniforme en 4 bits, por lo que el rendimiento en velocidad y memoria puede variar segun la distribucion de bit-width por capa (no se detalla en la card).
- No se especifican los idiomas soportados; el uso en castellano u otras lenguas distintas del ingles no esta documentado.
- No hay datos de sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad publicados en esta ficha de cuantizacion.
- No se documentan capacidades de tool calling, agentes, vision ni modo thinking en esta version; deben verificarse en el modelo base antes de usarlo en produccion para esos casos.
- Advertencia de concurrencia en CUDA (MLX 0.32.5 y 0.33.0): no ejecutar prompts en paralelo en GPUs NVIDIA con este modelo.
- La licencia MIT permite uso comercial, pero conviene revisar la licencia del modelo base zai-org/GLM-4.7-Flash por si impone condiciones adicionales.
- El conteo de parametros no esta verificado y no debe inferirse el tamano ni la VRAM a partir del tamano del repositorio.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-4bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-8bit
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/glm-4.7-flash-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks del autor: BENCHMARKS.md (en el repositorio del modelo)
