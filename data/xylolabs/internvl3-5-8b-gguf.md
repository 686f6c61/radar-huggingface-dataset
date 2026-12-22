# Xylolabs/InternVL3.5-8B-GGUF

## Resumen

InternVL3.5-8B-GGUF es la version cuantizada en formato GGUF del modelo multimodal InternVL3.5-8B, desarrollado originalmente por OpenGVLab, y empaquetada por Xylolabs para su uso con llama.cpp. Se trata de un modelo de 8.190.735.360 parametros (~8,19 B) pensado para generacion de texto con capacidades de vision, ya que incluye sidecars de proyeccion multimodal (`mmproj`) que permiten alimentar imagenes junto al prompt.

La relevancia de esta ficha radica en que ofrece cuantizaciones calibradas con imatrix en un rango amplio, desde IQ1_S (2,12 GB) hasta Q8_0 (8,71 GB), lo que permite ejecutar un modelo de 8B con vision en GPUs de consumo de 16 GB o en Apple Silicon manteniendo contextos de hasta 32K. El repositorio ocupa 75,5 GB en total porque agrupa todas las variantes de cuantizacion y los sidecars multimodales, no porque cada fichero sea de ese tamano.

La licencia es Apache 2.0, lo que facilita el uso comercial y la redistribucion, y el pipeline declarado en el Hub es `text-generation`, aunque la presencia de `llama-mtmd-cli` y los ficheros `mmproj` confirman el soporte multimodal del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base InternVL3.5-8B de OpenGVLab; no se detalla en la informacion proporcionada) |
| Parametros totales | 8.190.735.360 (~8,19 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K segun la model card (en configuracion Q8_0 con 16 GB+ de VRAM) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecars `mmproj` en BF16 y Q8_0 |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base OpenGVLab/InternVL3_5-8B ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el proceso de cuantizacion: Xylolabs genera cuantizaciones GGUF calibradas con imatrix a partir del checkpoint `9bb6a56a` del modelo base, cubriendo desde IQ1_S hasta Q8_0, e incluye sidecars de proyeccion multimodal (`mmproj-InternVL3.5-8B-BF16.gguf` de 0,679 GB y `mmproj-InternVL3.5-8B-Q8_0.gguf` de 0,365 GB) para habilitar la entrada de imagenes en llama.cpp mediante `llama-mtmd-cli`.

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 GGUF: divergencia KL media y acuerdo top-1 sobre WikiText-2 y prosa reservada. Estos datos permiten evaluar el compromiso entre tamano y perdida de calidad, algo poco habitual en repositorios GGUF comunitarios.

## Capacidades

- Generacion de texto conversacional en formato GGUF compatible con llama.cpp.
- Soporte multimodal de vision mediante los sidecars `mmproj` (entrada de imagenes junto al prompt con `llama-mtmd-cli`).
- Ejecucion local en llama.cpp, con soporte de cuantizaciones desde 2,12 GB hasta 8,71 GB.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, modo thinking ni soporte de audio.
- Cobertura multilingue: no disponible.

## Casos de uso

- Inferencia local de un modelo de 8B con vision en equipos de 16 GB de VRAM o Apple Silicon: usando Q4_K_M (5,03 GB) o Q5_K_M (5,85 GB) junto al sidecar `mmproj` Q8_0 (0,365 GB) se obtiene un asistente multimodal ejecutable en portatiles con GPU consumer.
- Procesamiento de imagenes en flujos offline: con `llama-mtmd-cli` y el `mmproj` correspondiente se pueden describir, clasificar o extraer informacion de imagenes sin depender de APIs externas, util en entornos con requisitos de privacidad.
- Despliegue en servidores con llama.cpp como backend: el formato GGUF y la compatibilidad con endpoints permiten servir el modelo tras una capa HTTP para aplicaciones internas de generacion de texto.
- Evaluacion de compromiso calidad/tamano: las tablas de KL y top-1 publicadas permiten elegir la cuantizacion adecuada (por ejemplo Q4_K_M con 93,05% de acuerdo top-1 en WikiText-2) segun la restriccion de memoria del entorno.
- Prototipado rapido de asistentes conversacionales: el modelo base esta orientado a `text-generation` y se puede integrar en scripts de chat multi-turno con llama.cpp sin infraestructura adicional.
- Educacion e investigacion: al ser Apache 2.0 y ejecutable en hardware consumer, sirve para experimentos academicos de vision-lenguaje sin coste de licencia ni de GPU en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de fidelidad de cuantizacion frente a la referencia BF16 GGUF:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,71 GB | 0,001405 | 98,25% | 0,001959 | 97,78% |
| Q6_K | 6,73 GB | 0,012655 | 96,29% | 0,012007 | 95,84% |
| Q5_K_M | 5,85 GB | 0,024618 | 95,12% | 0,011489 | 95,29% |
| Q4_K_M | 5,03 GB | 0,025523 | 93,05% | 0,036708 | 92,02% |
| Q4_K_S | 4,80 GB | 0,034110 | 92,38% | 0,038937 | 91,56% |
| IQ4_NL | 4,79 GB | 0,103151 | 89,94% | 0,095611 | 89,33% |
| IQ4_XS | 4,56 GB | 0,104689 | 90,29% | 0,061315 | 90,55% |
| Q3_K_M | 4,12 GB | 0,200476 | 84,36% | 0,247526 | 82,95% |
| IQ3_M | 3,90 GB | 0,098597 | 86,36% | 0,141560 | 83,52% |
| IQ3_S | 3,79 GB | 0,176411 | 84,31% | 0,306299 | 80,72% |
| IQ3_XXS | 3,37 GB | 0,212728 | 81,36% | 0,356768 | 77,55% |
| Q2_K | 3,28 GB | 0,351296 | 76,18% | 0,551576 | 72,87% |
| IQ2_M | 3,05 GB | 0,445596 | 73,96% | 0,466245 | 72,31% |
| IQ2_S | 2,86 GB | 0,498866 | 71,93% | 0,565075 | 68,93% |
| IQ2_XS | 2,70 GB | 0,887631 | 66,05% | 0,807264 | 64,31% |
| IQ2_XXS | 2,49 GB | 1,391491 | 59,63% | 1,244840 | 55,50% |
| IQ1_M | 2,26 GB | 1,939662 | 48,98% | 1,867265 | 46,22% |
| IQ1_S | 2,12 GB | 2,747040 | 39,53% | 2,599883 | 35,78% |

## Requisitos de hardware

- VRAM estimada: desde ~2,5 GB con IQ2_XXS hasta ~9,1 GB con Q8_0 mas el sidecar `mmproj` Q8_0 (0,365 GB). La model card indica que el modelo cabe en GPUs de 16 GB o superiores y en Apple Silicon con contexto de hasta 32K usando Q8_0 (8,7 GB) + `mmproj` Q8_0 (0,36 GB).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por tamano, cualquier GPU con 16 GB o mas de VRAM es suficiente para las cuantizaciones altas, y GPUs de 8 GB pueden usar Q4_K_M o inferiores.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas para Q8_0 y en tarjetas de 8 GB para Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp (comando documentado `llama-mtmd-cli -m InternVL3.5-8B-Q4_K_M.gguf --mmproj mmproj-InternVL3.5-8B-Q8_0.gguf`), con soporte de endpoints. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (8B multimodal en GGUF) para establecer una comparativa con parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- La informacion disponible no documenta sesgos conocidos del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como todo modelo generativo de 8B, debe validarse en produccion.
- Las cuantizaciones por debajo de Q4 muestran perdidas notables de fidelidad: IQ2_XXS baja al 59,63% de acuerdo top-1 en WikiText-2 e IQ1_S al 39,53%, por lo que no son recomendables para tareas sensibles a la precision.
- Cobertura de idiomas no disponible; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base OpenGVLab/InternVL3_5-8B por si impone requisitos adicionales.
- El repositorio ocupa 75,5 GB en total; descargar el repo completo no es necesario si solo se requiere una cuantizacion concreta y su sidecar `mmproj`.
- El pipeline declarado es `text-generation`; las capacidades de vision dependen de usar `llama-mtmd-cli` y los sidecars `mmproj`, no de una API estandar de texto.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no asumir su disponibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/InternVL3.5-8B-GGUF
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/internvl3.5-8b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (assets referenciados): https://github.com/XylolabsInc/tensix-bfp-gptq
