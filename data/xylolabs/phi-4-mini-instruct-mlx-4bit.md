# Xylolabs/Phi-4-mini-instruct-MLX-4bit

## Resumen

Phi-4-mini-instruct-MLX-4bit es una cuantizacion en 4 bits del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon a traves de la libreria mlx-lm. El modelo base es un transformer de la familia Phi-3/Phi-4 de Microsoft orientado a generacion de texto conversacional, y esta version reduce el espacio en disco a 2,55 GB mediante una cuantizacion mixta de 4, 6 y 8 bits con calibracion OBS basada en Hessian.

La relevancia de esta ficha radica en que permite ejecutar un modelo instructivo de la familia Phi-4 en equipos Mac con memoria unificada de 16 GB o superior, manteniendo una ventana de contexto de 32K tokens. Xylolabs publica ademas una variante de 8 bits (4,08 GB) y metricas de divergencia KL y acuerdo top-1 frente a la referencia en BF16, lo que facilita evaluar la perdida de calidad introducida por la cuantizacion.

El modelo esta distribuido con licencia MIT, lo que permite uso comercial sin restricciones adicionales, y se integra en el ecosistema MLX mediante un unico comando de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-3/Phi-4, tag `phi3` en el repo) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits mixta (4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16); existe variante de 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`), tamano de repo 2,6 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint microsoft/Phi-4-mini-instruct (commit `cfbefacb`), un transformer decoder-only de la familia Phi-3/Phi-4. La cuantizacion aplica un esquema mixto de 4, 6 y 8 bits con agrupacion affine de tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16. La calibracion se realiza con OBS (Optimal Brain Surgeon) basado en Hessian, segun indica la model card en la entrada de actualizaciones del 3 de diciembre de 2026.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, ya que la model card de esta cuantizacion no los detalla. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno, con etiquetas de chat propias del modelo base.
- Razonamiento y resolucion de problemas de complejidad media, heredados del modelo base Phi-4-mini-instruct.
- Generacion de codigo y matematicas, segun las capacidades declaradas del modelo base.
- Ventana de contexto de 32K tokens, adecuada para documentos largos y conversaciones extensas.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta soporte multimodal (vision, audio) en esta cuantizacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.generate` en equipos con 16 GB de memoria unificada, gestionando conversaciones multi-turno con hasta 32K tokens de contexto sin depender de la nube.
- Generacion de codigo en el portatil del desarrollador: al caber en un MacBook Air de 16 GB, permite autocompletado y explicacion de codigo en local, con la ventaja de no enviar codigo propietario a servicios externos.
- Resumen y analisis de documentos largos: la ventana de 32K tokens permite procesar informes, articulos o contratos de decenas de paginas en una sola pasada, util en entornos con requisitos de privacidad.
- Prototipado rapido de aplicaciones de IA: gracias a la licencia MIT y a la integracion con mlx-lm, es adecuado para validar ideas de producto en fase temprana sin coste de API.
- Educacion y experimentacion: investigadores y estudiantes pueden estudiar el efecto de la cuantizacion 4-bit comparando esta version con la de 8 bits del mismo autor usando las metricas de KL y top-1 publicadas.
- Procesamiento de texto en lote en Mac Studio: con 64 GB o mas de memoria unificada, se pueden cargar varias instancias o procesar lotes grandes de prompts para tareas de clasificacion, extraccion o reescritura.
- Base para ajuste fino ligero (LoRA) en Apple Silicon: el checkpoint cuantizado sirve como punto de partida para experimentos de adaptacion de dominio en entornos MLX, aunque la cuantizacion puede limitar la calidad del ajuste.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia en BF16, medidas como divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada (held-out):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 2,55 GB | 0,106258 | 83,59% | 0,139254 | 81,32% |
| Xylolabs MLX 8-bit | 4,08 GB | 0,077579 | 86,05% | 0,112911 | 83,14% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas anteriores miden la degradacion respecto al modelo en BF16, no el rendimiento absoluto del modelo en tareas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,55 GB de pesos en 4 bits; la model card indica que cabe con holgura en equipos de 16 GB de memoria unificada manteniendo 32K de contexto.
- Equipos recomendados por el autor: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra, con configuraciones de 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada, todos con contexto de 32K.
- GPU compatibles: exclusivamente Apple Silicon mediante MLX; no se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en este formato.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon y al menos 16 GB de memoria unificada.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Phi-4-mini-instruct-MLX-4bit --prompt "Hello"`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-MLX-4bit | No disponible | 32K | MLX 4-bit (2,55 GB) | MIT | Hugging Face, 172 descargas |
| Xylolabs/Phi-4-mini-instruct-MLX-8bit | No disponible | No disponible | MLX 8-bit (4,08 GB) | No disponible | Hugging Face |
| microsoft/Phi-4-mini-instruct (base) | No disponible | No disponible | Safetensors BF16 | MIT | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables. La diferencia principal entre las dos cuantizaciones de Xylolabs es el tamano (2,55 GB frente a 4,08 GB) y la fidelidad: la version de 8 bits reduce la divergencia KL de 0,106 a 0,078 en WikiText-2 y mejora el acuerdo top-1 de 83,59% a 86,05%.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una perdida medible de calidad: el acuerdo top-1 frente a BF16 cae al 83,59% en WikiText-2 y al 81,32% en prosa reservada, con divergencia KL de 0,106 y 0,139 respectivamente. Para tareas sensibles a la precision, la variante de 8 bits es preferible.
- La calibracion OBS se realizo sobre WikiText-2 y prosa reservada; el comportamiento en dominios muy alejados (codigo, matematicas, idiomas no ingleses) no esta documentado.
- Riesgo de alucinacion: no se documenta ninguna evaluacion especifica de alucinacion para esta cuantizacion; el modelo base Phi-4-mini-instruct es conocido por generar respuestas plausibles pero incorrectas en dominios especializados.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; la model card no declara cobertura multilingue, por lo que el uso en castellano u otros idiomas distintos del ingles debe validarse empiricamente.
- Restricciones de licencia: la licencia MIT permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del modelo base microsoft/Phi-4-mini-instruct, que tambien es MIT segun los tags del repo.
- Dependencia de plataforma: el formato MLX solo es ejecutable en Apple Silicon; no hay pesos GGUF ni safetensors estandar para GPU NVIDIA en este repositorio.
- El recuento de parametros del repo no esta verificado y no debe inferirse el tamano del modelo a partir de el.
- La fecha de creacion del repositorio (diciembre de 2026) y el bajo numero de descargas (172) sugieren que la cuantizacion es reciente y poco validada por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Variante de 8 bits del mismo autor: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-8bit
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md dentro del repositorio del modelo
