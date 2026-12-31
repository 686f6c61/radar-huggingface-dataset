# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de arquitectura mixta de expertos (MoE) desarrollado conjuntamente por Mistral y NVIDIA dentro de la Nemotron Coalition. Cuenta con 95.200 millones de parametros totales y solo 6.700 millones activos por token, lo que permite servir una capacidad de nivel frontera en una unica GPU H100 o H200. Esta ficha cubre la version cuantizada publicada por Xylolabs en formato GGUF con su esquema propietario GSQ-RCO de precision mixta, pensada para ejecutarse en llama.cpp.

El modelo destaca por su ventana de contexto de 1 millon de tokens, su capacidad multimodal (entrada de texto e imagen, salida de texto) y un esfuerzo de razonamiento configurable en tres niveles (low, high, max). El repositorio de cuantizaciones ocupa 321 GB e incluye pesos desde 28,2 GB (IQ2_XXS) hasta 53,4 GB (MXFP4_MOE), cubriendo desde tarjetas de 32 GB hasta H100 y superiores.

Su relevancia actual reside en la combinacion de un coste de inferencia muy bajo (6,7B parametros activos) con autonomia agente de largo alcance, lo que lo hace atractivo para despliegues de alto volumen y para investigadores que quieran ejecutar y ajustar un modelo de nivel frontera en hardware local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens (1M); en las cuantizaciones GGUF, hasta 256K segun la memoria disponible |
| Tipos de cuantizacion | GSQ-RCO de precision mixta: MXFP4_MOE, Q3_K_XL, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | Aproximadamente 50 idiomas (segun la model card del modelo base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | GGUF (llama.cpp); tokenizer n4-v6 con vocabulario de ~262k |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts sobre un backbone transformer. Con 95,2B parametros totales y 6,7B activos por token, el enrutamiento disperso reduce de forma significativa el coste computacional frente a un modelo denso equivalente. La model card indica que fue preentrenado de forma conjunta por Mistral y NVIDIA a traves de la Nemotron Coalition, y que el checkpoint original se distribuye en precision MXFP4.

Las cuantizaciones de Xylolabs aplican el esquema GSQ-RCO, una cuantizacion de precision mixta calibrada con imatrix. La model card publica metricas de fidelidad frente a la referencia BF16 + OCP MXFP4 nativa, evaluadas en WikiText-2, el chat de Mistral v15 y texto reservado. Los pesos GGUF incluyen plantilla de chat Jinja actualizada el 28 de diciembre de 2026; el modelo no tiene modo sin razonamiento, por lo que el valor `none` equivale a `low`. Se recomienda llama.cpp b13445 o superior.

## Capacidades

- Generacion de texto en aproximadamente 50 idiomas.
- Razonamiento multietapa con esfuerzo configurable (low, high, max; por defecto high).
- Entrada multimodal de texto e imagen, con salida de texto.
- Generacion de codigo y asistencia a copilotos.
- Resumen de documentos largos y traduccion aprovechando la ventana de 1M tokens (hasta 256K en las versiones GGUF segun memoria).
- Soporte de tool calling y flujos agenticos de larga duracion.
- Autonomia agente extendida gracias al contexto de 1M tokens.
- No dispone de modo sin razonamiento: el parametro `none` se degrada a `low`.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno extensas con hasta 256K tokens de contexto en las cuantizaciones GGUF, manteniendo el historial completo y reduciendo el coste por token gracias a los 6,7B activos.
- Generacion de codigo en produccion: integrado en pipelines CI/CD con soporte de tool calling y esfuerzo de razonamiento ajustable por peticion para equilibrar latencia y calidad.
- Agentes autonomos de largo alcance: la ventana de 1M tokens permite sesiones agenticas prolongadas que mantienen estado y trazas de herramientas sin truncado agresivo.
- Analisis de documentos extensos: resumen y extraccion de informacion de informes, contratos o codebases completos en una sola pasada.
- Traduccion multilingue: cobertura de aproximadamente 50 idiomas con calidad de nivel frontera y despliegue en una sola GPU.
- Asistentes de investigacion con entrada de imagen: transcripcion y analisis de capturas, diagramas o documentos escaneados junto con texto.
- Copilotos internos de empresa: despliegue de alto volumen en una H100 o H200 con coste de inferencia muy contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card si publica metricas de fidelidad de cuantizacion frente a la referencia BF16 + OCP MXFP4, medidas en NVIDIA H200 con llama.cpp (`-ngl 99 -fa on -fit off`):

| Cuantizacion | Tamano | Mean KL | Mean top-1 |
|---|---:|---:|---:|
| GSQ-RCO MXFP4_MOE | 53,383 GB | 0,001924 | 98,23% |
| GSQ-RCO Q3_K_XL | 49,795 GB | 0,008345 | 96,32% |
| GSQ-RCO IQ3_S | 44,171 GB | 0,017898 | 94,86% |
| GSQ-RCO IQ3_XXS | 41,375 GB | 0,022269 | 94,23% |
| GSQ-RCO IQ2_M | 37,031 GB | 0,037705 | 92,67% |
| GSQ-RCO IQ2_S | 34,049 GB | 0,053759 | 91,13% |
| GSQ-RCO IQ2_XS | 32,437 GB | 0,117698 | 88,33% |
| GSQ-RCO IQ2_XXS | 28,207 GB | 0,165587 | 85,59% |

## Requisitos de hardware

- VRAM estimada: desde 28,2 GB (IQ2_XXS) hasta 53,4 GB (MXFP4_MOE), mas la cache KV y 1 GB de buffers.
- GPU recomendadas por memoria: 32 GB con IQ2_XXS (contexto 256K), 48 GB con IQ3_S (contexto 256K), y H100/H200 de 80 GB o superiores con MXFP4_MOE (contexto 256K).
- Cabe en GPU de consumo de 32 GB (por ejemplo, RTX 5090) usando IQ2_XXS; para 48 GB se puede usar IQ3_S.
- Opciones de despliegue: llama.cpp (llama-server, b13445 o superior), con soporte de `-ngl 99 -fa on`; formato GGUF compatible con ecosistema llama.cpp, Ollama y similares.
- Latencia y throughput: no se han publicado datos concretos; el autor documenta que la evaluacion se realizo en H200 con llama.cpp.
- Almacenamiento: el repositorio completo ocupa 321 GB.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (esta ficha, version GGUF) | 95,2B / 6,7B | 1M (original); hasta 256K en GGUF segun memoria | Mistral 5 Ecosystem Open-Weight | Multimodal texto+imagen; esfuerzo de razonamiento configurable |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Pesos BF16/MXFP4 nativos; misma arquitectura |
| Otros modelos MoE de ~100B de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento ni de otras alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el autor advierte que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: no se documenta informacion especifica; es un riesgo inherente en modelos de este tipo.
- Limitaciones de contexto: aunque el modelo original soporta 1M tokens, las cuantizaciones GGUF publicadas se validan hasta 256K segun memoria disponible.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License; revisar condiciones de uso comercial en LICENSE.md.
- No existe modo sin razonamiento (`reasoning_effort=none` se comporta como `low`), lo que puede incrementar latencia en flujos que requieran respuestas directas.
- Las cuantizaciones han sido reemplazadas varias veces (fechas 25, 26 y 27 de diciembre de 2026); conviene descargar las versiones actuales y revisar BENCHMARKS.md para conocer el historial.
- Requiere llama.cpp b13445 o superior y plantilla de chat Jinja para que las respuestas terminen correctamente.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nemochonk-nano-95b-a7b-preview-gsq-rco-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Tensix BFP GPTQ (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat template: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/blob/main/chat_template.jinja
- Metricas por split: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/blob/main/LICENSE.md
