# Xylolabs/Nemotron-3-Nano-4B-MLX-8bit

## Resumen

Nemotron-3-Nano-4B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, publicada por Xylolabs. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos orientada a la inferencia eficiente en hardware Apple Silicon mediante la libreria MLX. El modelo base pertenece a la familia Nemotron 3 de NVIDIA, identificada en los metadatos con la arquitectura nemotron_h, y esta disenado para generacion de texto y conversacion.

La relevancia de esta ficha radica en que el artefacto publicado es una variante cuantizada: su interes practico esta en el equilibrio entre tamano en disco (4,22 GB) y fidelidad respecto a la referencia BF16. La model card reporta metricas de divergencia KL y de coincidencia top-1 frente al modelo original, lo que permite evaluar la perdida de calidad de la cuantizacion de forma objetiva. El repo incluye tambien variantes de 4 y 6 bits del mismo autor para comparacion.

Conviene subrayar que la informacion disponible sobre el modelo base (parametros exactos, longitud de contexto, datos de entrenamiento, idiomas o benchmarks de tareas) no aparece en la model card proporcionada; esta remite a la model card de NVIDIA. Por tanto, muchos campos de esta ficha se marcan como no disponibles y deben contrastarse con la fuente original antes de tomar decisiones de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (segun metadatos; detalles no disponibles en la model card) |
| Parametros totales | no disponible (el nombre sugiere escala 4B; el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien variantes de 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (codigo de modelado bajo Apache-2.0) |
| Formato de pesos | safetensors (MLX), tamano del repo 4,2 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de la etiqueta nemotron_h en los metadatos. No se detalla si se trata de un transformer denso, un modelo de mezcla de expertos, una arquitectura hibrida o un modelo con atencion lineal, ni se aportan datos sobre el numero de tokens de entrenamiento, la composicion del dataset o las etapas de alineacion (RLHF, DPO u otras). Toda esa informacion corresponde a la model card upstream de nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, a la que el autor remite explicitamente.

La innovacion tecnica documentada en esta publicacion es la cuantizacion. Xylolabs aplica un esquema de cuantizacion OBS/GPTQ sobre los pesos BF16 del modelo base y evalua la fidelidad frente a la referencia. Los ficheros configuration_nemotron_h.py y modeling_nemotron_h.py se distribuyen bajo Apache-2.0, mientras que los pesos quedan sujetos a la licencia de NVIDIA. El proceso de conversion parte del checkpoint dfaf35de del modelo original.

## Capacidades

- Generacion de texto y conversacion: el pipeline declarado es text-generation con etiqueta conversational.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible; depende de las capacidades del modelo base.
- Tool calling y function calling: no disponible en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se enumeran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia en Apple Silicon: soportada via MLX con el comando mlx_lm.generate.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamano de 4,22 GB permiten ejecutar el modelo en equipos con memoria unificada moderada usando mlx_lm, sin necesidad de GPU dedicada.
- Prototipado rapido de asistentes conversacionales: al ser un modelo de generacion de texto conversacional, sirve para construir demos de chat en local antes de escalar a infraestructura mayor.
- Evaluacion de cuantizacion en pipelines de investigacion: las metricas KL y top-1 frente a BF16 permiten estudiar el impacto de la cuantizacion de 8 bits en la calidad de las respuestas.
- Comparacion de variantes de precision: el autor publica versiones de 4, 6 y 8 bits con el mismo protocolo de evaluacion, lo que facilita seleccionar el punto de equilibrio entre tamano y fidelidad para un despliegue concreto.
- Desarrollo offline o con requisitos de privacidad: la ejecucion local en MLX evita enviar datos a servicios externos, adecuado para entornos con datos sensibles.
- Base para ajuste fino o experimentacion: al mantener la estructura del modelo original con codigo de modelado bajo Apache-2.0, puede servir como punto de partida para pruebas sobre el modelo Nemotron 3 Nano.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.), que no estan disponibles en la informacion proporcionada.

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,22 GB | 0,000684 | 98,51% | 0,000598 | 99,02% | 0,000621 | 98,77% | 7/7 |
| MLX 6-bit | 3,23 GB | 0,001836 | 97,63% | 0,001770 | 98,28% | 0,001746 | 97,82% | 7/7 |
| MLX 4-bit | 2,24 GB | 0,019778 | 92,65% | 0,020367 | 93,30% | 0,018886 | 92,78% | 7/7 |

Los valores KL mas bajos y los porcentajes top-1 mas altos indican mayor fidelidad respecto a BF16. La variante de 8 bits es la mas fiel de las tres, con una divergencia KL en el orden de 6e-4 y una coincidencia top-1 superior al 98% en los tres conjuntos evaluados.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 4,22 GB en disco; la memoria necesaria para inferencia sera algo superior por el estado de ejecucion y el contexto, aunque la cifra exacta no esta disponible.
- Hardware objetivo: Apple Silicon con MLX; no se especifican modelos de chip ni minimos de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no documentadas; el artefacto esta pensado para MLX, no para CUDA.
- Despliegue: mlx_lm (comando mlx_lm.generate); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B-MLX-8bit (este) | no disponible | no disponible | 8 bits | NVIDIA Nemotron Open Model License | safetensors MLX |
| Nemotron-3-Nano-4B-MLX-6bit (Xylolabs) | no disponible | no disponible | 6 bits | NVIDIA Nemotron Open Model License | safetensors MLX |
| Nemotron-3-Nano-4B-MLX-4bit (Xylolabs) | no disponible | no disponible | 4 bits | NVIDIA Nemotron Open Model License | safetensors MLX |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (base) | no disponible | no disponible | BF16 | NVIDIA Nemotron Open Model License | safetensors |

Las alternativas mas directas son las otras cuantizaciones del mismo autor y el modelo base BF16. No se dispone de datos para comparar con modelos de otras familias de tamano equivalente.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: aunque en 8 bits la divergencia KL es muy baja, no es identica al modelo BF16.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la model card proporcionada.
- Se desconocen los idiomas soportados y la longitud de contexto, lo que limita la planificacion de despliegues multilingues o con contextos largos.
- La licencia NVIDIA Nemotron Open Model License no es una licencia de codigo abierto estandar; deben revisarse sus terminos antes de uso comercial.
- El codigo de modelado es Apache-2.0, pero los pesos quedan bajo la licencia de NVIDIA; la distincion es relevante para redistribucion.
- El formato MLX limita el despliegue a entornos Apple; no es directamente compatible con stacks CUDA habituales.
- El recuento de parametros no esta verificado y no debe inferirse del nombre del modelo ni del tamano de los pesos.
- Para production seria necesario contrastar todos los datos con la model card upstream de NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 4 bits: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
