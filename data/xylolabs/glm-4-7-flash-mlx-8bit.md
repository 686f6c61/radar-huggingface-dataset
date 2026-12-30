# Xylolabs/GLM-4.7-Flash-MLX-8bit

## Resumen

GLM-4.7-Flash-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs el 4 de diciembre de 2026. El modelo base emplea la arquitectura glm4_moe_lite, una variante de mezcla de expertos (MoE) orientada a generacion de texto conversacional. Esta version cuantizada reduce el peso del modelo a 31,82 GB y esta pensada para ejecutarse en Apple Silicon mediante la libreria MLX.

La ficha se centra en la version cuantizada distribuida por Xylolabs, que incluye datos propios de fidelidad frente a la referencia en BF16 (divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada). Se distribuye bajo licencia MIT y con pesos en safetensors, con la etiqueta de modelo base zai-org/GLM-4.7-Flash.

La relevancia de esta publicacion reside en que permite ejecutar un modelo MoE de gran tamano en hardware Apple con una perdida medida de precision (KL de 0,03065 en WikiText-2 y acuerdo top-1 del 93,69 %), y ofrece una alternativa de 4 bits (18,38 GB) del mismo autor para entornos con menos memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe_lite (mezcla de expertos, MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (afina g=64), con normas, escalas y sesgos en BF16; existe variante de 4 bits (OBS) del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), tamano del repo 31,8 GB |

## Arquitectura y entrenamiento

El modelo base es zai-org/GLM-4.7-Flash, con arquitectura glm4_moe_lite, una variante de mezcla de expertos (MoE) disenada para generacion de texto conversacional. La version distribuida por Xylolabs es una cuantizacion de 8 bits en formato MLX (afina de grupo g=64), manteniendo normas, escalas y sesgos en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La model card de esta version solo documenta el proceso de cuantizacion y sus metricas de fidelidad frente a la referencia en BF16: divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada. Tampoco se detallan innovaciones tecnicas del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Etiqueta de modelo conversacional en los metadatos de Hugging Face.
- No se documentan capacidades de razonamiento, codigo, matematicas, vision, audio ni tool calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta soporte multilingue (idiomas no disponibles).
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Ejecucion local en Apple Silicon: con 31,82 GB de pesos en formato MLX, el modelo puede cargarse en equipos Mac con memoria unificada suficiente mediante mlx-lm, lo que permite inferencia local sin GPU dedicada.
- Prototipado de aplicaciones conversacionales en escritorio: la etiqueta text-generation y el pipeline conversacional permiten integrar el modelo en herramientas de chat locales usando la libreria mlx-lm.
- Evaluacion de cuantizacion de 8 bits: las metricas de divergencia KL y acuerdo top-1 frente a BF16 facilitan comparar el impacto de la cuantizacion antes de decidir entre la version de 8 bits y la de 4 bits.
- Despliegue con restricciones de memoria media: la variante de 8 bits (31,82 GB) sirve cuando no se puede usar el modelo en BF16 completo pero se requiere mayor fidelidad que la variante de 4 bits (18,38 GB).
- Flujos reproducibles de investigacion: la libreria MLX y los comandos de mlx-lm permiten reproducir generaciones con un prompt sencillo para validar el comportamiento del modelo.
- Entornos Linux con GPU NVIDIA: MLX incluye soporte CUDA, aunque la model card advierte de que debe ejecutarse un prompt a la vez por un problema de mezcla de peticiones concurrentes en MLX CUDA 0.32.5 y 0.33.0.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a la referencia BF16 (divergencia KL media y acuerdo top-1) sobre WikiText-2 y prosa reservada:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afina g=64, normas/escalas/sesgos BF16) | 31,82 GB | 0,03065 | 93,69 % | 0,05128 | 94,25 % |
| Xylolabs MLX 4-bit (OBS) | 18,38 GB | 0,05846 | 91,48 % | 0,06253 | 92,36 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 31,82 GB de pesos en 8 bits; la variante de 4 bits ocupa 18,38 GB.
- GPU recomendadas: no se especifican; el formato MLX esta orientado a Apple Silicon con memoria unificada.
- Cabe en equipos Apple con memoria unificada suficiente (no se detalla el minimo oficial).
- Opciones de despliegue: mlx-lm (libreria MLX). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- En GPU NVIDIA con MLX CUDA 0.32.5 y 0.33.0: ejecutar un prompt a la vez, segun advierte la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (KL WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/GLM-4.7-Flash-MLX-8bit | no disponible | no disponible | 0,03065 (top-1 93,69 %) | MIT | Hugging Face |
| Xylolabs/GLM-4.7-Flash-MLX-4bit (OBS) | no disponible | no disponible | 0,05846 (top-1 91,48 %) | MIT (segun licencia del autor) | Hugging Face |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | referencia BF16 | no disponible | Hugging Face |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base no documenta metricas de fiabilidad.
- Limitaciones de contexto o idioma: no disponibles (longitud de contexto e idiomas sin documentar).
- Restricciones de licencia: MIT, sin restricciones de uso comercial segun la etiqueta; debe revisarse tambien la licencia del modelo base zai-org/GLM-4.7-Flash, que no se detalla en la informacion proporcionada.
- En NVIDIA con MLX CUDA 0.32.5 y 0.33.0, esta documentado un fallo de mezcla de peticiones concurrentes: ejecutar un prompt cada vez.
- La cuantizacion introduce perdida de precision frente a BF16 (KL de 0,03065 en WikiText-2 y 0,05128 en prosa reservada).
- El tamano de parametros no se verifico y no debe inferirse a partir de los datos del recuento.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no asumirlas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante 4-bit OBS: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-4bit
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/glm-4.7-flash-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio XylolabsInc tensix-bfp-gptq (assets e imagenes): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y documentos LICENSE/NOTICE: referenciados en la model card, disponibles en el repositorio del modelo.
