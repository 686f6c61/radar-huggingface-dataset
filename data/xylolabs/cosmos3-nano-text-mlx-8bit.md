# Xylolabs/Cosmos3-Nano-Text-MLX-8bit

## Resumen

Cosmos3-Nano-Text-MLX-8bit es una cuantizacion en 8 bits del modelo nvidia/Cosmos3-Nano, publicada por Xylolabs el 3 de diciembre de 2026 y pensada para ejecutarse con el framework MLX de Apple en equipos con Apple Silicon. El modelo base pertenece a la familia Cosmos3 de NVIDIA, orientada a generacion de texto conversacional, y la cuantizacion usa una rejilla afina de 8 bits con grupos de 64 y normas, escalas y sesgos mantenidos en BF16.

La relevancia de esta version radica en que comprime el modelo base hasta un repositorio de 8,7 GB, lo que permite ejecutar el modelo en Mac con 16 GB de memoria unificada (hasta 8K de contexto) y con 24 GB o mas (hasta 32K de contexto), manteniendo una divergencia KL media de 0,001394 frente a la referencia BF16 en WikiText-2 y un 98,08 % de acuerdo top-1. El autor publica ademas una variante de 4 bits con OBS para entornos con menos memoria.

Aunque la model card verifica el pipeline de text-generation y la libreria mlx, no se declaran parametros totales, arquitectura interna detallada ni idiomas soportados, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | 8K en 16 GB de memoria unificada; 32K desde 24 GB (segun la model card) |
| Tipos de cuantizacion | 8-bit affine con grupo de 64 y normas/escalas/sesgos en BF16; variante hermana en 4 bits (OBS) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base nvidia/Cosmos3-Nano) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base: no se especifica si se trata de un transformer denso, MoE o hibrido, ni el numero de capas, atencion o embedding. La unica referencia tecnica es la etiqueta `qwen3` en los metadatos de Hugging Face, que apunta a que el modelo base utiliza una topologia inspirada en Qwen3, pero no se detalla ni se confirma en la model card.

Respecto al entrenamiento y al proceso de cuantizacion, la model card indica que los pesos se han convertido a 8 bits affine con grupos de 64, conservando normas, escalas y sesgos en BF16, y que la variante de 4 bits se obtuvo mediante tecnicas OBS. Las cifras de fidelidad frente a la referencia BF16 son 0,001394 de divergencia KL media y 98,08 % de acuerdo top-1 en WikiText-2, y 0,001197 y 98,31 % en prosa retenida. No se ofrecen detalles sobre el dataset de cuantizacion ni sobre el proceso de entrenamiento original (tokens, composicion, RLHF o DPO).

## Capacidades

- Generacion de texto en registro conversacional (pipeline `text-generation`, tags `conversational`).
- Ejecucion local en Apple Silicon a traves de MLX y `mlx-lm`, sin necesidad de GPU dedicada.
- Decodificacion de hasta 8K de contexto en Mac con 16 GB de memoria unificada y de hasta 32K a partir de 24 GB.
- Cuantizacion de baja perdida (98,08 % de acuerdo top-1 frente a BF16 en WikiText-2) que mantiene el comportamiento del modelo original.
- Posibilidad de usar el modelo como base textual de la familia Cosmos3-Nano, que puede incluir capacidades multimodales no detalladas en la card.
- Soporte de tool calling, agentes, razonamiento multi-paso, matematicas, codigo o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatiles Mac: el modelo puede cargarse en un MacBook Air con 16 GB y responder en conversaciones multi-turno con hasta 8K de contexto, sin conexion a la nube ni GPU discreta.
- Prototipado rapido de aplicaciones LLM con `mlx-lm`: basta ejecutar `mlx_lm.generate --model Xylolabs/Cosmos3-Nano-Text-MLX-8bit --prompt "Hello"` para disponer de un modelo de 8,7 GB en un Mac de desarrollo.
- Integracion en pipelines de agentes de codigo: la model card propone un prompt especifico que permite a un agente programador cargar y ejecutar el modelo en `mlx-lm`, lo que encaja con flujos de trabajo automatizados sobre Apple Silicon.
- Servicio de generacion de texto en Mac Studio con 32K de contexto: la variante de 8 bits ocupa menos de 9 GB, dejando margen para el sistema y para atender contextos largos en tareas de resumen o analisis de documentos.
- Evaluacion comparativa de cuantizaciones: junto con la variante de 4 bits, permite medir el impacto de reducir precision (KL de 0,0014 frente a 0,023) y decidir la mejor relacion tamano/calidad para cada despliegue.
- Uso en entornos con restricciones de conectividad o privacidad: al ejecutarse en local con pesos safetensors cuantizados, los datos no salen del equipo, lo que es aplicable a tareas internas de generacion de texto.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,70 GB | 0,001394 | 98,08 % | 0,001197 | 98,31 % |
| Xylolabs MLX 4-bit (OBS) | 4,72 GB | 0,0232825 | 92,75 % | 0,0195975 | 93,70 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB (MacBook Air o Mac mini) para ejecutar la variante de 8 bits con hasta 8K de contexto.
- Memoria recomendada: 24 GB o mas para alcanzar los 32K de contexto; la model card cubre configuraciones de 24, 36, 48, 64, 128 y 256 GB.
- Tamano en disco de los pesos: 8,70 GB para la variante de 8 bits; 4,72 GB para la hermana de 4 bits.
- GPU: el modelo esta preparado para Apple Silicon mediante MLX; no se documentan requisitos para CUDA, NVIDIA A100/H100 ni RTX 4090.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta publicacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Formato | Fidelidad frente a BF16 |
|---|---:|---:|---|---|---|
| Xylolabs/Cosmos3-Nano-Text-MLX-8bit | 8,70 GB | 8K–32K segun memoria | other | safetensors MLX | KL 0,001394; top-1 98,08 % (WikiText-2) |
| Xylolabs/Cosmos3-Nano-Text-MLX-4bit | 4,72 GB | no disponible | other | safetensors MLX | KL 0,02328; top-1 92,75 % (WikiText-2) |
| nvidia/Cosmos3-Nano (BF16 base) | no disponible | no disponible | other | no disponible | referencia |

No se dispone de otros modelos comparables con datos suficientes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other" heredada de nvidia/Cosmos3-Nano: las condiciones exactas de uso comercial no se detallan en la ficha y deben consultarse en el modelo base.
- No se especifican idiomas soportados, lo que impide garantizar un rendimiento multilingue fiable.
- No se documentan sesgos ni tasas de alucinacion del modelo base; en un modelo conversacional deben asumirse riesgos habituales.
- La cuantizacion en 8 bits introduce una pequena perdida de fidelidad (0,14 % de acuerdo top-1 inferior a BF16 en WikiText-2); la variante de 4 bits eleva la perdida al 7,25 %.
- El contexto maximo depende de la memoria unificada disponible: en equipos de 16 GB el limite recomendado es 8K y no 32K.
- La ejecucion esta restringida a Apple Silicon con MLX; no hay instrucciones para plataformas CUDA, ROCm ni CPU convencional.
- La model card no informa de parametros totales ni de la arquitectura, por lo que el dimensionamiento para produccion requiere pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Variante 4-bit: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-4bit
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/cosmos3-nano-text-mlx-8bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
