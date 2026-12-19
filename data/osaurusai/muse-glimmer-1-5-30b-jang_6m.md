# OsaurusAI/Muse-Glimmer-1.5-30B-JANG_6M

## Resumen

OsaurusAI/Muse-Glimmer-1.5-30B-JANG_6M es una cuantizacion de 6 bits (perfil JANG_6M) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por OsaurusAI y orientada a ejecucion en Apple Silicon mediante el runtime Osaurus (vmlx-swift). El modelo base es un vision-language de 29.78B parametros en BF16 con capacidades de razonamiento, tool use y conversacion image-text-to-text; esta version cuantizada reduce el peso a 28.26 GB (26.32 GiB) en 7 shards alineados, con una media de 7.59 bits por peso.

La ficha tecnica combina cuantizacion GPTQ con calibracion de Hessian completa en las 52x3 proyecciones MLP del bloque, manteniendo atencion, embeddings y `lm_head` en 8 bits afines (grupo 64) y los 809 tensores de vision en BF16 sin perdida. Ademas incluye el drafter especulativo DFlash-2 en BF16 sin modificar bajo `dflash2/`, lo que habilita decodificacion especulativa en el runtime. La fidelidad frente al BF16 original es muy alta: KL media 0.0013, acuerdo Top-1 del 98.97% y delta NLL medio de +0.0004 sobre 28.408 tokens de evaluacion disjuntos.

Su relevancia radica en que permite ejecutar un modelo multimodal de ~30B con razonamiento y tool calling en equipos Apple Silicon con memoria unificada, manteniendo una licencia permisiva (Apache-2.0) y un formato optimizado para el ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) con decodificacion especulativa DFlash-2; detalles internos de la arquitectura base no disponibles |
| Parametros totales | 29.78B en BF16 (drafter excluido); recuento sin verificar segun la model card |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | JANG_6M: 8-bit affine g64 en atencion, embeddings y `lm_head`; 6-bit affine g64 con GPTQ full-Hessian en las 52x3 proyecciones MLP; vision en BF16 sin perdida; media 7.59 bits/peso |
| Idiomas soportados | Ingles y multilingue (sin lista detallada) |
| Licencia | Apache-2.0 (se aplica tambien la Muse Glimmer Usage Policy del modelo base) |
| Formato de pesos | MLX / safetensors (layout jang_affine), 7 shards alineados, tamano 28.26 GB (26.32 GiB) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un modelo vision-language de ~29.78B parametros en BF16, con 52 bloques y tres proyecciones MLP por bloque (52x3), mas 809 tensores de vision. Esta version no reentrena el modelo: aplica una cuantizacion JANG con GPTQ y calibracion de Hessian completa sobre las proyecciones MLP, mientras que atencion, embeddings y `lm_head` se cuantizan a 8 bits afines con grupo de 64. Los tensores de vision se conservan en BF16 sin perdida.

Junto al modelo se distribuye el drafter especulativo DFlash-2 en BF16 sin modificar bajo el directorio `dflash2/`, lo que permite decodificacion especulativa en el runtime Osaurus. La evaluacion de fidelidad frente al BF16 se realizo sobre 28.408 tokens disjuntos de texto y vision, con KL media de 0.0013 (mediana 0.00003, p95 0.0064), acuerdo Top-1 del 98.97%, delta NLL medio de +0.0004 y coseno minimo de 0.9982 en los taps del drafter DFlash-2. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos, ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en modalidad image-text-to-text.
- Razonamiento (etiquetas think segun los tags del modelo) y capacidades de vision-language.
- Tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues, con ingles como idioma principal.
- Decodificacion especulativa mediante el drafter DFlash-2 incluido.
- Ejecucion optimizada en Apple Silicon a traves del runtime Osaurus 1.0.24 o superior (`model_version: 1`).

## Casos de uso

- Analisis de documentos e imagenes en local: el modelo procesa entradas image-text-to-text y puede describir, extraer informacion o responder preguntas sobre capturas, diagramas y documentos escaneados en equipos Apple Silicon sin enviar datos a la nube.
- Asistentes de codigo con tool calling: al soportar function calling y razonamiento multi-paso, puede integrarse en flujos de desarrollo que consultan herramientas externas (busqueda, ejecucion, linters) y encadenan llamadas dentro de un agente.
- Automatizacion de atencion al cliente en escritorio: conversaciones multi-turno con contexto visual (por ejemplo, capturas de error enviadas por el usuario) ejecutadas localmente con la licencia Apache-2.0.
- Agentes autonomos de escritorio en macOS: el runtime Osaurus y el formato MLX permiten desplegar el modelo como backend de agentes que combinan vision, razonamiento y llamadas a herramientas del sistema.
- Prototipado e investigacion en vision-language: la fidelidad frente al BF16 (KL media 0.0013, Top-1 98.97%) permite usar la version cuantizada como sustituto practico del modelo completo en experimentos con recursos limitados.
- Generacion aumentada por recuperacion multimodal: indexar imagenes y texto y usar el modelo para responder consultas que requieren razonar sobre ambos tipos de contenido.
- Evaluacion de decodificacion especulativa: el drafter DFlash-2 incluido permite medir ganancias de throughput en el runtime Osaurus sin modificar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento proporcionados son las metricas de fidelidad de la cuantizacion frente al BF16:

| Metrica (vs BF16, 28.408 tokens texto + vision) | Valor |
|---|---|
| KL media | 0.0013 |
| KL mediana | 0.00003 |
| KL p95 | 0.0064 |
| Acuerdo Top-1 | 98.97% |
| Delta NLL medio | +0.0004 |
| Coseno minimo en taps DFlash-2 | 0.9982 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 28.26 GB (26.32 GiB) de pesos, mas el drafter DFlash-2 en BF16 y el overhead del runtime; se recomienda al menos 32 GB de memoria unificada, y 36-48 GB para margen con contexto largo.
- GPU recomendadas: equipos Apple Silicon (M-series) con memoria unificada suficiente; el modelo esta empaquetado para el runtime Osaurus (vmlx-swift) en Apple Silicon.
- Compatibilidad con GPU de consumo: no esta pensado para GPU NVIDIA; el formato es MLX/jang_affine y la libreria declarada es mlx.
- Opciones de despliegue: runtime Osaurus 1.0.24 o superior (`model_version: 1`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificacion especulativa con DFlash-2 puede reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OsaurusAI/Muse-Glimmer-1.5-30B-JANG_6M | 29.78B (BF16 equivalentes) | No disponible | MLX, JANG_6M (7.59 bits/peso) | Apache-2.0 | Hugging Face, runtime Osaurus |
| meta-models/Muse-Glimmer-1.5-30B (base) | 29.78B | No disponible | BF16 | Apache-2.0 + Usage Policy | Hugging Face |
| Otras alternativas de ~30B vision-language | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se documenta; como modelo de lenguaje multimodal, puede generar contenido incorrecto en tareas de vision y razonamiento.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; el soporte multilingue no detalla que idiomas estan cubiertos, con ingles como idioma principal.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se aplica tambien la Muse Glimmer Usage Policy del modelo base, que debe revisarse antes de desplegar en produccion.
- Dependencia del runtime: requiere Osaurus 1.0.24 o superior y esta orientado a Apple Silicon; no es directamente portable a otros backends sin reconversion.
- Fidelidad cuantizada: aunque la KL media es muy baja (0.0013), el p95 de 0.0064 y el acuerdo Top-1 del 98.97% implican pequenas divergencias frente al BF16 en algunos tokens.
- El recuento de parametros de 29.78B no esta verificado segun la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/OsaurusAI/Muse-Glimmer-1.5-30B-JANG_6M
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime Osaurus: https://osaurus.ai
- Contacto: eric@osaurus.ai
