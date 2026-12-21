# Xylolabs/TML-d24-varloop-research-MLX

## Resumen

TML-d24-varloop-research-MLX es la exportacion cuantizada en formato MLX del modelo thinkingmachines/TML-d24-varloop-research, realizada por Xylolabs. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mixture of experts) y un mecanismo denominado "inkling2_loop" en la libreria MLX, disenado para ejecutarse de forma nativa en Apple Silicon mediante el framework MLX.

El modelo conserva la torre de vision del modelo base y aplica cuantizacion mixta: NVFP4/MXFP8 para las capas de expertos y pesos de 8 bits para el resto de capas lineales, lo que reduce el peso total del repositorio a 18,09 GB. La cuantizacion reporta una divergencia KL de 0,003331 frente a BF16 en WikiText-2 con una tasa de coincidencia top-1 del 97,436%.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de contexto muy largo (hasta 1M de tokens) en equipos Apple Silicon con memoria unificada de 36 GB o mas, algo que en BF16 requeriria recursos considerablemente mayores. Esta publicado bajo licencia Apache-2.0 con la politica de uso aceptable de Thinking Machines como restriccion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal image-text-to-text con mecanismo inkling2_loop |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M de tokens (segun memoria unificada disponible: ~200K en 36 GB, 469K en 48 GB, 1M en 96 GB+) |
| Tipos de cuantizacion | NVFP4/MXFP8 para expertos y 8 bits para el resto de capas lineales (4-bit segun tag) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0, sujeta a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | MLX (safetensors), 18,09 GB |
| Modelo base | thinkingmachines/TML-d24-varloop-research |
| Libreria | mlx / mlx-lm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE multimodal que combina una torre de vision con un modelo de lenguaje basado en mezcla de expertos. El export de Xylolabs mantiene intacta la torre de vision y cuantiza de forma diferenciada: los expertos usan NVFP4/MXFP8 y las demas capas lineales 8 bits. El tag "inkling2_loop" indica un mecanismo de bucle o iteracion especifico del modelo base que requiere soporte explicito en mlx-lm (PR 2086).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. Tampoco se detallan innovaciones de decodificacion especulativa ni atencion lineal. La informacion disponible se limita a los datos de cuantizacion y a las metricas de fidelidad frente a BF16.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), gracias a la torre de vision conservada.
- Razonamiento de multiples pasos y conversaciones multi-turno, con ventanas de contexto que alcanzan hasta 1M de tokens en configuraciones de alta memoria.
- Procesamiento de contexto extremadamente largo (hasta 1M de tokens), adecuado para documentos extensos o analisis de repositorios completos.
- Capacidad multimodal de entrada (imagen y texto); no se especifica generacion de imagenes.
- No se confirma soporte de tool calling ni function calling en la informacion disponible.
- No se confirma soporte de modo thinking ni de audio.

## Casos de uso

- Analisis de documentos extensos en local: con hasta 1M de tokens de contexto en equipos de 96 GB, el modelo puede procesar libros completos, expedientes o bases de conocimiento sin fragmentacion, algo util para investigadores que trabajan con corpus largos en Apple Silicon.
- Asistente multimodal de escritorio: la torre de vision permite interpretar capturas de pantalla, diagramas o imagenes junto a instrucciones de texto, integrable en aplicaciones macOS mediante MLX.
- Revision de codigo con contexto de repositorio: la ventana larga permite cargar archivos multiples y mantener coherencia en tareas de analisis estatico o explicacion de codigo en ingles.
- Prototipado de investigacion en modelos MoE: al ser un export cuantizado con fidelidad documentada frente a BF16 (KL 0,003331 en WikiText-2), sirve para experimentar con arquitecturas MoE y mecanismos de bucle sin requerir GPUs dedicadas.
- Extraccion de informacion de imagenes y texto combinados: procesamiento de formularios, articulos con figuras o documentacion tecnica ilustrada en flujos locales.
- Evaluacion de cuantizacion: el modelo incluye graficas de KL y top-1 por tamano de archivo, por lo que es util como referencia para estudiar el impacto de NVFP4/MXFP8 en calidad.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con MLX, los datos no salen del dispositivo, adecuado para datos sensibles que no pueden enviarse a APIs en la nube.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a BF16, segun la model card:

| Metrica | WikiText-2 | Chat | Held-out |
|---|---|---|---|
| KL divergence | 0,003331 | 0,019627 | 0,002881 |
| Top-1 agreement | 97,436% | 96,696% | 97,520% |

Tamano del export: 18,09 GB. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 36 GB en Apple Silicon para ~200K tokens de contexto.
- 48 GB de memoria unificada: ~469K tokens de contexto.
- 96 GB o mas: contexto completo de 1M de tokens.
- Tamano del export: 18,09 GB en disco.
- No es ejecutable en GPUs NVIDIA/AMD convencionales mediante este export; esta orientado a MLX en Apple Silicon.
- Despliegue mediante mlx-lm (requiere la version con soporte Inkling-2 loop, PR 2086) y el comando `mlx_lm.generate`.
- No se dispone de datos de latencia ni throughput estimados.
- No cabe en GPUs de consumo tipo RTX 4090 con 24 GB de VRAM por el requisito de memoria unificada de 36 GB+ y la dependencia de MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/TML-d24-varloop-research-MLX | no disponible | hasta 1M | Apache-2.0 + politica de uso | MLX (safetensors), 18,09 GB | Hugging Face |
| thinkingmachines/TML-d24-varloop-research (base) | no disponible | no disponible | Apache-2.0 | safetensors (BF16) | Hugging Face |
| Otros MoE multimodales en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada. El principal punto de comparacion es el propio modelo base en BF16, del que este export es una version cuantizada con fidelidad documentada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues confirmadas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- La cuantizacion introduce divergencia respecto a BF16 (KL de 0,003331 en WikiText-2 y 0,019627 en chat), lo que puede degradar tareas sensibles a precision.
- Licencia Apache-2.0 con la restriccion adicional de la Model Acceptable Use Policy de Thinking Machines; es necesario revisar dicha politica antes de uso comercial.
- Requiere hardware Apple Silicon con al menos 36 GB de memoria unificada; no es portable a GPUs NVIDIA sin reconversion.
- Depende de una version especifica de mlx-lm con soporte Inkling-2 loop (PR 2086); versiones sin ese soporte no cargaran el modelo correctamente.
- No se confirma soporte de tool calling, agentes o modo thinking, lo que limita su uso en pipelines agenticos.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo tiene muy pocas descargas (598) y un solo like, por lo que su validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/TML-d24-varloop-research-MLX
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/tml-d24-varloop-research-mlx/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- PR de soporte Inkling-2 loop: https://github.com/ml-explore/mlx-lm/pull/2086
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Politica de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
