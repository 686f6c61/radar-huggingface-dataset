# Xylolabs/Qwen2.5-14B-Instruct-GGUF

## Resumen
Xylolabs/Qwen2.5-14B-Instruct-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Qwen2.5-14B-Instruct, publicado por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 14.770.033.664 parametros desarrollado por el equipo Qwen (Alibaba), orientado a generacion de texto conversacional e instrucciones. Esta ficha se centra en la distribucion cuantizada, que ofrece 18 variantes desde IQ1_S (3,608 GB) hasta Q8_0 (15,695 GB).

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 14B en GPU de consumo (12 GB o mas) y en Apple Silicon, manteniendo una fidelidad medida frente a la referencia BF16/F16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2. El autor proporciona una matriz de importancia (imatrix) calibrada y datos de precision por cuantizacion, lo que facilita elegir el compromiso tamano-calidad.

El repositorio ocupa 132,1 GB en total (suma de todas las cuantizaciones) y registra 16.901 descargas. La licencia es Apache 2.0, heredada del modelo base. La model card declara los idiomas en y ko, aunque el modelo base Qwen2.5-14B-Instruct soporta un conjunto multilingue mas amplio que no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-14B-Instruct) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-14B-Instruct declara 128K tokens; no confirmado en esta ficha) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (18 variantes) |
| Idiomas soportados | en, ko (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base Qwen2.5-14B-Instruct es un transformer denso de 14,77 mil millones de parametros, ajustado para seguir instrucciones y mantener conversaciones multi-turno. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO; estos datos no estan disponibles en la model card de esta distribucion.

La innovacion tecnica de esta publicacion es la cuantizacion con matriz de importancia (imatrix) calibrada para llama.cpp, acompanada de una evaluacion de fidelidad frente a BF16/F16. El autor reporta divergencia KL media y acuerdo top-1 sobre WikiText-2 (80 chunks) y sobre un conjunto held-out (40 chunks), lo que permite comparar objetivamente las 18 variantes. La model card tambien menciona el uso de `--jinja` en llama-cli, indicando soporte de plantillas de chat Jinja para el formato conversacional del modelo base.

## Capacidades
- Generacion de texto conversacional e instrucciones en ingles y coreano (idiomas declarados).
- Razonamiento y matematicas: capacidades heredadas del modelo base Qwen2.5-14B-Instruct; no se detallan benchmarks en esta ficha.
- Generacion de codigo: el modelo base esta orientado a tareas de codigo, aunque la model card de esta cuantizacion no incluye evaluaciones especificas.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion proporcionada; depende de la plantilla Jinja del modelo base.
- Soporte de agentes y razonamiento multi-paso: la model card incluye un "Quickstart with agents" para que un agente de codigo ejecute el modelo en llama.cpp.
- Capacidades multilingues: limitadas a en y ko segun los metadatos declarados.
- Capacidad especial: cuantizacion con imatrix calibrada y evaluacion de precision por variante; no se mencionan modos de pensamiento ni vision o audio.

## Casos de uso
- Ejecucion local en GPU de consumo: con Q4_K_M (8,988 GB) el modelo cabe en GPU de 12 GB o mas y en Apple Silicon, permitiendo inferencia privada sin servicios en la nube.
- Asistente conversacional en ingles o coreano: el modelo base esta ajustado para instrucciones y multi-turno; la cuantizacion Q5_K_M o Q6_K mantiene alta fidelidad (top-1 95,05% y 96,23% en WikiText-2) para chatbots de atencion al cliente en esos idiomas.
- Integracion en pipelines de agentes de codigo: la model card proporciona un prompt para que un agente de codigo ejecute el modelo via llama.cpp, adecuado para tareas de generacion y revision de codigo en entornos locales.
- Despliegue en servidores con 24 GB de VRAM: Q8_0 (15,695 GB) ofrece la maxima fidelidad (KL 0,0023, top-1 97,56% en WikiText-2) para entornos de produccion con GPU de 24 GB o mas.
- Prototipado y evaluacion de cuantizaciones: las 18 variantes con metricas KL y top-1 permiten seleccionar el compromiso tamano-calidad para un presupuesto de memoria concreto.
- Inferencia en Apple Silicon: el autor indica compatibilidad con Macs de Apple Silicon usando Q4_K_M, util para desarrollo y pruebas en portatiles.
- Servicio de generacion de texto en llama.cpp: la libreria gguf y los tags llama-cpp confirman compatibilidad con el ecosistema llama.cpp, incluido llama-cli con plantillas Jinja.

## Benchmarks y rendimiento
La model card proporciona metricas de fidelidad de cuantizacion frente a BF16/F16 (divergencia KL media y acuerdo top-1), no benchmarks de tareas como MMLU o HumanEval. Se reproducen a continuacion los datos disponibles:

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 15,695 GB | 0,0023 | 97,56% | 0,0013 | 98,22% |
| Q6_K | 12,121 GB | 0,0065 | 96,23% | 0,0030 | 97,44% |
| Q5_K_M | 10,499 GB | 0,0143 | 95,05% | 0,0058 | 96,53% |
| Q4_K_M | 8,988 GB | 0,0426 | 92,41% | 0,0132 | 94,96% |
| Q4_K_S | 8,565 GB | 0,0540 | 91,29% | 0,0197 | 93,92% |
| IQ4_NL | 8,549 GB | 0,0584 | 90,92% | 0,0218 | 93,23% |
| IQ4_XS | 8,119 GB | 0,0580 | 90,66% | 0,0224 | 93,47% |
| Q3_K_M | 7,330 GB | 0,1351 | 86,31% | 0,0555 | 90,02% |
| IQ3_M | 6,916 GB | 0,1692 | 84,83% | 0,0691 | 88,62% |
| IQ3_S | 6,693 GB | 0,1676 | 84,88% | 0,0720 | 88,56% |
| IQ3_XXS | 5,947 GB | 0,2542 | 80,66% | 0,1173 | 85,40% |
| Q2_K | 5,770 GB | 0,3679 | 76,47% | 0,1860 | 82,52% |
| IQ2_M | 5,356 GB | 0,3844 | 75,79% | 0,2030 | 80,63% |
| IQ2_S | 5,004 GB | 0,4850 | 72,78% | 0,2854 | 77,77% |
| IQ2_XS | 4,705 GB | 0,5218 | 71,44% | 0,3263 | 76,39% |
| IQ2_XXS | 4,313 GB | 0,6523 | 67,29% | 0,4823 | 71,09% |
| IQ1_M | 3,872 GB | 1,1261 | 57,52% | 0,9050 | 60,94% |
| IQ1_S | 3,608 GB | 1,5205 | 52,10% | 1,3331 | 52,85% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: Q4_K_M requiere 8,99 GB de pesos; Q8_0 requiere 15,70 GB. La model card indica que cabe en GPU de 12 GB o mas con Q4_K_M y en 24 GB o mas con Q8_0.
- GPU recomendadas: el autor menciona explicitamente GPU de 12 GB o mas y Apple Silicon; no detalla modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: si, cabe en GPU de 12 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070 12 GB) usando Q4_K_M, y en Apple Silicon.
- Opciones de despliegue: llama.cpp (llama-cli con `-hf Xylolabs/Qwen2.5-14B-Instruct-GGUF:Q4_K_M --jinja -ngl 99`), ecosistema gguf/llama-cpp; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-GGUF | 14,77B | No disponible | Fidelidad por cuantizacion medida (KL y top-1) | Apache 2.0 | Hugging Face, GGUF para llama.cpp |
| Qwen/Qwen2.5-14B-Instruct | 14,77B | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones GGUF de Qwen2.5-14B-Instruct | 14,77B | No disponible | No disponible | Apache 2.0 | Repositorios de terceros; no comparadas en la informacion disponible |

La model card menciona "Full rival comparisons" en BENCHMARKS.md, pero los datos de rivales no se incluyen en la informacion proporcionada, por lo que no se puede detallar una comparativa concreta con alternativas.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la informacion proporcionada; el modelo base puede heredar sesgos de su entrenamiento.
- Riesgo de alucinacion: no se cuantifica en la model card; las cuantizaciones de baja precision (IQ1, IQ2) degradan la fidelidad (top-1 inferior al 70% en IQ1_S/IQ1_M) y pueden aumentar errores.
- Limitaciones de contexto o idioma: los metadatos declaran solo en y ko; no se confirma la longitud de contexto en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; la model card indica Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.
- Caveats para produccion: las variantes por debajo de Q3_K_M muestran divergencia KL elevada (0,1351 en Q3_K_M; 1,5205 en IQ1_S) y no son recomendables para tareas sensibles a precision; el uso de `--jinja` es necesario para el formato conversacional; el rendimiento en tareas no esta evaluado en esta publicacion.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/
- Matriz de importancia: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-GGUF/resolve/main/Qwen2.5-14B-Instruct.chat2.imatrix
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-GGUF/resolve/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-GGUF/resolve/main/accuracy-by-size.csv
