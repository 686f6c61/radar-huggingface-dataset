# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit es una cuantizacion de 2,5 bits del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, realizada por NetProjects con su receta LayerFit v3 y empaquetada en formato MLX para Apple Silicon. El modelo base es un mixture-of-experts de 30B parametros totales con aproximadamente 3B activos, disenado para programacion agentica, uso de herramientas y razonamiento, con una ventana de contexto de hasta 1M tokens.

La relevancia de este build concreto es que comprime el modelo original BF16 a 13,4 GB, lo que permite ejecutarlo en Macs de 24 GB de memoria unificada con margen para contexto, manteniendo una fidelidad alta respecto al original: un 93,7% de coincidencia en el siguiente token sobre respuestas propias del modelo y un KL de 0,046 frente al BF16. La cuantizacion combina grupos de expertos en 3 bits y 2 bits seleccionados por sensibilidad, con capas de atencion, Mamba, expertos compartidos, embeddings y capa de salida en 8 bits, y routers y normas en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H: transformer hibrido con capas Mamba y mixture-of-experts (128 expertos en cada una de las 23 capas de expertos) |
| Parametros totales | 30B (segun nombre del modelo base; no verificado) |
| Parametros activos | ~3B (segun nombre del modelo base; no verificado) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | 2,5 bits mixta: 24 de 46 grupos de expertos en 3 bits, 22 en 2 bits; atencion, Mamba, expertos compartidos, embeddings y salida en 8 bits; routers y normas en BF16; GPTQ con feedback de error |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW License Agreement 1.1 (openmdw-1.1) |
| Formato de pesos | MLX safetensors (13,4 GB; repo de 13,5 GB) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Nemotron H, un diseno hibrido que combina capas de atencion con capas Mamba (space-state models) y capas de mezcla de expertos. Cada una de las 23 capas MoE contiene 128 expertos, lo que da al modelo una gran capacidad de parametros con un coste de inferencia bajo, al activar solo unos 3B parametros por token. La ventana de contexto alcanza hasta 1M tokens.

Sobre el entrenamiento del modelo base no se proporciona informacion en la model card disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO: no disponible). La innovacion tecnica destacable de este build es LayerFit v3, una receta de cuantizacion que busca el rango de redondeo de cada grupo de pesos segun la importancia de cada entrada sobre texto de muestra, y luego redondea con feedback de error GPTQ (Frantar et al., ICLR 2023). En el caso de los expertos, cada uno se redondea sobre el texto que realmente se enruta hacia el, y se conserva el redondeo mas cercano al original sobre texto reservado. El texto de calibracion mezcla respuestas propias del modelo, texto general, codigo y varios idiomas, incluido el conjunto de calibracion de oMLX (Apache-2.0). La receta completa esta en `layerfit-recipe.json`.

## Capacidades

- Generacion de texto conversacional con plantilla de chat.
- Razonamiento con modo "thinking" activado por defecto: la respuesta comienza con razonamiento que termina en etiquetas think; se puede desactivar con `enable_thinking=False`.
- Programacion y codigo (el modelo esta orientado a programacion agentica).
- Uso de herramientas y function calling; `mlx_lm.server` expone una API compatible con OpenAI con soporte de tool calls.
- Razonamiento multi-paso y flujos de agentes.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingues: la calibracion incluye varios idiomas, pero la lista oficial de idiomas soportados no esta disponible.
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo en un Mac de 24 GB gracias a sus 13,4 GB de pesos y su modo de razonamiento, sin depender de la nube.
- Agentes de codigo con tool calling: integrado via `mlx_lm.server` (API compatible con OpenAI), puede invocar herramientas y encadenar pasos en pipelines de desarrollo locales.
- Analisis de documentacion tecnica extensa: la ventana de hasta 1M tokens permite cargar manuales o repositorios completos y hacer preguntas sobre ellos; el build mantiene un 85,8% de coincidencia en el siguiente token sobre documentos frente al BF16.
- Atencion al cliente automatizada en local: conversaciones multi-turno con contexto largo y razonamiento, ejecutadas en hardware Apple Silicon sin coste de API.
- Prototipado de razonamiento y evaluacion de agentes: el modo thinking permite inspeccionar la cadena de razonamiento antes de la respuesta final, util para depurar flujos agenticos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local con MLX, los datos no salen del equipo, adecuado para codigo propietario o documentacion sensible.
- Educacion e investigacion: ejecucion de un MoE de 30B en un portatil para experimentos de cuantizacion y comparativas de fidelidad (el propio build incluye metricas de KL y GSM8K).

## Benchmarks y rendimiento

Los datos disponibles son mediciones de fidelidad de la cuantizacion frente al BF16 de NVIDIA en MLX, sobre texto no usado para construir los builds, realizadas en un MacBook Pro M5 Max (128 GB) el 19 de diciembre de 2026. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL respuestas propias | KL documentos | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 4-bit | 18,9 GB | 96,7% | 92,2% | 0,012 | 0,040 | 46/50 | 20,8 GB |
| Plain 4-bit | 18,9 GB | 95,6% | 90,8% | 0,020 | 0,054 | 48/50 | 20,8 GB |
| LayerFit 3-bit | 15,2 GB | 95,2% | 88,9% | 0,026 | 0,083 | 47/50 | 17,2 GB |
| Plain 3-bit | 15,2 GB | 92,7% | 85,5% | 0,060 | 0,130 | 45/50 | 17,2 GB |
| LayerFit 2,5-bit (este build) | 13,4 GB | 93,7% | 85,8% | 0,046 | 0,142 | 47/50 | 15,4 GB |
| Plain 2,5-bit | 13,4 GB | 90,8% | 82,0% | 0,095 | 0,218 | 46/50 | 15,4 GB |
| LayerFit 2-bit | 11,5 GB | 91,2% | 81,9% | 0,090 | 0,221 | 47/50 | 13,5 GB |
| Plain 2-bit | 11,5 GB | 85,7% | 74,8% | 0,236 | 0,409 | 39/50 | 13,5 GB |

## Requisitos de hardware

- Memoria: el build ocupa 13,4 GB en disco; la memoria pico medida en las pruebas es de 15,4 GB, por lo que encaja en Macs de 24 GB con margen para contexto.
- Hardware objetivo: Apple Silicon exclusivamente (formato MLX). No es ejecutable directamente en GPU NVIDIA sin conversion.
- Equipo de referencia de las mediciones: MacBook Pro M5 Max con 128 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (chat CLI, API Python y `mlx_lm.server` con API compatible con OpenAI y tool calls). Para llama.cpp existe una version GGUF separada del mismo modelo (enlace en la seccion de enlaces).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ajuste por memoria (segun la tabla del autor): 32 GB o mas -> LayerFit 4-bit (18,9 GB); 24 GB -> LayerFit 3-bit (15,2 GB) o LayerFit 2,5-bit (13,4 GB) si se necesita mas espacio para contexto; 18 GB -> LayerFit 2-bit (11,5 GB).

## Comparativa con modelos similares

| Build | Tamano | Mismo token (respuestas) | KL respuestas | GSM8K | Licencia |
|---|---|---|---|---|---|
| LayerFit 2,5-bit (este) | 13,4 GB | 93,7% | 0,046 | 47/50 | OpenMDW 1.1 |
| Plain 2,5-bit | 13,4 GB | 90,8% | 0,095 | 46/50 | OpenMDW 1.1 |
| oQ3.5e (masaomi346) | 15,2 GB | 94,7% | 0,032 | no disponible | no disponible |
| oQ4e (dsif2012) | 18,9 GB | 96,7% | 0,012 | no disponible | no disponible |
| LayerFit 2-bit | 11,5 GB | 91,2% | 0,090 | 47/50 | OpenMDW 1.1 |

La comparativa se limita a otros builds cuantizados del mismo modelo base, ya que no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada. Frente al build "Plain 2,5-bit" del mismo tamano, LayerFit reduce el KL de 0,095 a 0,046 en respuestas propias y de 0,218 a 0,142 en documentos.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits introduce perdida de fidelidad: un 6,3% de discrepancias en el siguiente token sobre respuestas propias y un 14,2% sobre documentos respecto al BF16.
- El modelo base puede alucinar; la cuantizacion agresiva puede amplificar errores en tareas de razonamiento largo o generacion de codigo complejo.
- La lista de idiomas soportados no esta disponible; la calibracion incluye varios idiomas, pero no hay garantia de calidad multilingue uniforme.
- La licencia OpenMDW 1.1 incluye notas de sesgo, explicabilidad, privacidad y seguridad de NVIDIA; es necesario revisar `LICENSE` y `NOTICE` antes de uso comercial.
- El build es exclusivo para Apple Silicon (MLX); no se puede cargar en vLLM, TGI ni llama.cpp directamente (para llama.cpp existe el build GGUF separado).
- El modo thinking esta activado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva con `enable_thinking=False`.
- Los parametros totales y activos (30B y ~3B) provienen del nombre del modelo base y no estan verificados en la model card; no se deben inferir tamanos de pesos ni VRAM a partir de ellos.
- El recuento de descargas y likes es 0 en el momento de la consulta; el build es reciente (creado el 19 de diciembre de 2026) y tiene poca validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build LayerFit 4-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- Build LayerFit 3-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Build LayerFit 2-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Version GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Build publico oQ4e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Build publico oQ3.5e: https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibracion oMLX: https://github.com/jundot/omlx
- Paper GPTQ (arXiv:2210.17323): https://arxiv.org/abs/2210.17323
- Codigo original GPTQ: https://github.com/IST-DASLab/gptq
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
