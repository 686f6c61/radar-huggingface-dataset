# Xylolabs/gemma-4-E2B-GGUF

## Resumen

`Xylolabs/gemma-4-E2B-GGUF` es la cuantizacion a formato GGUF de `google/gemma-4-E2B`, el modelo multimodal pequeno de la familia Gemma 4 de Google DeepMind, preparada por Xylolabs para su ejecucion con `llama.cpp`. El modelo base es un transformer multimodal de 4.647.450.147 parametros (segun los metadatos del Hub) que procesa texto e imagen, con soporte nativo de audio en la variante E2B, y que forma parte de una familia que incluye variantes densas y MoE de hasta 31B.

La relevancia de esta ficha radica en que ofrece un abanico de 18 cuantizaciones GGUF con curvas de degradacion medidas frente a los pesos BF16, lo que permite elegir el equilibrio tamano/precision con datos objetivos. El modelo esta disenado para ejecucion local en GPU de 8 GB o superiores y en Apple Silicon, con soporte de contexto de hasta 32K en las configuraciones documentadas, lo que lo situa como candidato para despliegues en portatil o en el borde.

La licencia declarada es Apache 2.0 tanto en el modelo base como en esta cuantizacion, y el repositorio incluye proyectores multimodales cuantizados (Q8_0 y BF16) para entrada de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4; densa y MoE en la familia, variante E2B no especificada en detalle) |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K en el modelo base; hasta 32K documentado en esta cuantizacion GGUF |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; proyectores multimodal en Q8_0 y BF16 |
| Idiomas soportados | en, ko en esta ficha; el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E2B` pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y de mezcla de expertos (MoE) en cinco tamanos: E2B, E4B, 12B, 26B A4B y 31B. La variante E2B, de la que deriva esta cuantizacion, es multimodal: acepta texto e imagen como entrada y genera texto, con soporte nativo de audio en E2B, E4B y 12B. La familia incorpora modos de razonamiento configurables (etiquetas think) y una ventana de contexto de hasta 256K tokens en el modelo base.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo se distribuye en variantes preentrenada e instruida; esta ficha corresponde a una cuantizacion GGUF de la variante base E2B. La cuantizacion la realiza Xylolabs con `imatrix` (archivo sidecar `gemma-4-E2B.imatrix` de 5,66 MB) y requiere `llama.cpp` b8730 o superior.

## Capacidades

- Generacion de texto en ingles y coreano (el modelo base declara mas de 140 idiomas).
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Entrada multimodal de imagen con soporte de relacion de aspecto y resolucion variables; audio nativo en la variante E2B.
- Soporte de video en la familia Gemma 4.
- Generacion de codigo y tareas de matematicas (segun la documentacion de la familia).
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documenta en la informacion disponible soporte explicito de tool calling ni de agentes multi-paso.

## Casos de uso

- **Asistente conversacional local en portatil**: con la cuantizacion Q4_K_M (3,427 GB) o Q5_K_M (3,627 GB) el modelo cabe en GPU de 8 GB y mantiene una fidelidad alta frente a BF16 (top-1 del 91,2% y 95,1% respectivamente), lo que permite conversaciones multi-turno en local sin conexion.
- **Analisis de imagenes en el borde**: usando `mmproj-gemma-4-E2B-Q8_0.gguf` (0,56 GB) con `llama-mtmd-cli`, el modelo puede describir o responder preguntas sobre imagenes en un portatil o Mac con Apple Silicon, util para clasificacion visual rapida o accesibilidad.
- **Transcripcion y comprension de audio en dispositivo**: la variante E2B soporta audio de forma nativa, lo que habilita prototipos de asistente de voz o resumen de notas de audio sin salida a la nube.
- **Generacion de codigo asistida en IDE local**: con Q6_K (3,840 GB) o Q8_0 (4,958 GB) se obtiene una fidelidad muy cercana a BF16 (top-1 del 97,0% y 98,2%) adecuada para autocompletado y explicacion de codigo en un entorno de desarrollo local.
- **Procesamiento de documentos largos con contexto extendido**: la cuantizacion soporta hasta 32K de contexto en configuraciones de 8 GB, lo que permite resumir articulos, contratos o informes extensos en una sola pasada.
- **Despliegue en servidor con vLLM o llama.cpp server**: al ser GGUF compatible con `llama.cpp` y con endpoints, puede servirse como API interna para tareas de generacion de texto en ingles y coreano con coste de infraestructura reducido.
- **Evaluacion comparativa de cuantizaciones**: las tablas de KL y top-1 frente a BF16 permiten a un equipo elegir la cuantizacion minima aceptable para su presupuesto de VRAM, por ejemplo Q4_K_S (3,365 GB, top-1 del 90,7%) frente a IQ4_NL, que degrada drasticamente (top-1 del 49,1%).

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cada cuantizacion frente a los pesos BF16 del modelo (WikiText-2 KL, top-1 y held-out):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,958 GB | 0,001667 | 98,167% | 0,002171 | 97,706% | 6/7 |
| Q6_K | 3,840 GB | 0,004696 | 96,990% | 0,005515 | 95,745% | 6/7 |
| Q5_K_M | 3,627 GB | 0,011240 | 95,147% | 0,012424 | 93,961% | 6/7 |
| Q4_K_M | 3,427 GB | 0,040073 | 91,225% | 0,043000 | 88,922% | 6/7 |
| Q4_K_S | 3,365 GB | 0,043101 | 90,696% | 0,048305 | 88,216% | 7/7 |
| IQ4_XS | 3,303 GB | 0,048299 | 90,480% | 0,057354 | 88,000% | 6/7 |
| Q3_K_M | 3,200 GB | 0,177145 | 82,275% | 0,191855 | 78,745% | 6/7 |
| Q2_K | 2,987 GB | 0,526959 | 69,039% | 0,675012 | 62,902% | 5/7 |
| IQ4_NL | 3,369 GB | 2,732696 | 49,098% | 2,301237 | 56,843% | - |
| IQ3_M | 3,144 GB | 2,630729 | 48,990% | 2,311513 | 55,275% | - |
| IQ3_S | 3,121 GB | 2,621797 | 48,108% | 2,321914 | 54,510% | - |
| IQ3_XXS | 2,678 GB | 2,458139 | 46,765% | 2,039744 | 54,569% | - |
| IQ2_M | 2,583 GB | 2,668981 | 42,039% | 2,095139 | 48,157% | - |
| IQ2_S | 2,531 GB | 2,468553 | 40,431% | 1,968937 | 45,824% | - |
| IQ2_XS | 2,509 GB | 2,577794 | 38,176% | 2,037168 | 42,843% | - |
| IQ2_XXS | 2,452 GB | 2,953505 | 34,627% | 2,398855 | 37,961% | - |
| IQ1_M | 2,387 GB | 3,318104 | 28,225% | 2,888391 | 28,569% | - |
| IQ1_S | 2,348 GB | 4,093614 | 21,735% | 3,541942 | 23,078% | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde 2,35 GB (IQ1_S) hasta 4,96 GB (Q8_0) para el modelo de texto; anadir 0,56 GB si se usa el proyector multimodal Q8_0.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; la model card indica que cabe en GPU de 8 GB o superiores y en Apple Silicon.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB como RTX 3060/4060/3070; en configuracion Q4_K_M (3,427 GB) o Q5_K_M (3,627 GB) queda margen para contexto.
- Opciones de despliegue: `llama.cpp` b8730 o superior (`llama-completion`, `llama-mtmd-cli` para multimodal), y por compatibilidad de endpoints, servidores tipo `llama.cpp server` o vLLM con soporte GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Contexto: hasta 32K documentado en configuracion Q8_0 + mmproj Q8_0 en 8 GB.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. Dentro de la propia familia Gemma 4, la variante E2B es la menor de las cinco (E2B, E4B, 12B, 26B A4B, 31B), y esta cuantizacion GGUF compite con las cuantizaciones oficiales de `google/gemma-4-E2B` y con otras cuantizaciones comunitarias del mismo modelo base. Los datos de fidelidad de la tabla anterior permiten comparar esta cuantizacion con rivales, pero dichos rivales no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de Q3_K_M degradan gravemente la fidelidad: IQ4_NL, IQ3_M, IQ3_S e inferiores muestran top-1 por debajo del 50% frente a BF16, lo que las hace inadecuadas para uso en produccion.
- La cuantizacion Q2_K cae al 69,0% de top-1; solo es aceptable en escenarios de extrema restriccion de memoria.
- El modelo base declara soporte de mas de 140 idiomas, pero esta ficha solo lista en y ko; conviene verificar el rendimiento en castellano antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas medidas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia es Apache 2.0, lo que permite uso comercial, pero deben revisarse los archivos `LICENSE` y `NOTICE` del repositorio.
- Requiere `llama.cpp` b8730 o superior; versiones anteriores pueden no cargar correctamente los pesos o los proyectores multimodales.
- El contexto maximo de 32K documentado en esta cuantizacion es inferior al 256K del modelo base; no se detalla la causa ni si es configurable.
- El repositorio ocupa 57,4 GB por incluir 18 cuantizaciones y proyectores; descargar solo los archivos necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Guia de ejecucion de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-e2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
