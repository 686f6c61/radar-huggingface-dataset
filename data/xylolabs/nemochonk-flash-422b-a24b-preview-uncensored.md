# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored es una version "abliterated" (sin mecanismos de rechazo) del modelo multimodal mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por Xylolabs. Se trata de un modelo de mezcla de expertos (MoE) con 422,1B de parametros totales y 24,1B activos, entrenado conjuntamente por Mistral y NVIDIA dentro de la Nemotron Coalition, con una ventana de contexto de 1M de tokens y entrada de texto e imagen con salida de texto.

El modelo base esta orientado a cargas de trabajo agenticas y de programacion, con soporte de razonamiento configurable (low, high, max) y tool calling multi-paso. La variante de Xylolabs ortogonaliza 106 proyecciones BF16 del flujo residual (bloques 8 a 49) contra el subespacio de rechazo, manteniendo intactos los 18.432 expertos enrutados MXFP4, los embeddings, los pesos del router y los pesos de vision.

Es relevante porque ofrece una alternativa sin rechazos sobre un modelo frontera abierto de 422B, con pesos publicados en formato MXFP4 y compatibilidad directa con el runtime oficial vLLM de Mistral y con la conversion a GGUF para llama.cpp. El repo ocupa 258,3 GB y la licencia es la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal, con 18.432 expertos enrutados |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 nativo (checkpoint consolidado); conversion a GGUF para llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en HF) |
| Formato de pesos | MXFP4 consolidado (compatible con vLLM `--tokenizer-mode mistral`); conversion a GGUF |
| Tokenizer | n4-v6 (~262k de vocabulario) |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Hardware recomendado | 8x H100, 4x H200, 2x B200 o 2x B300 |
| Tamano del repo | 258,3 GB |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 422,1B de parametros totales con 24,1B activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso de tamano comparable. El checkpoint nativo se distribuye en precision MXFP4 (formato de punto flotante de 4 bits con escala por bloque), lo que reduce el peso en disco a los 258,3 GB del repositorio. La arquitectura incluye un codificador de vision para entrada de imagen y un tokenizer n4-v6 con vocabulario de aproximadamente 262k tokens.

El entrenamiento fue conjunto entre Mistral y NVIDIA en el marco de la Nemotron Coalition. No se dispone de datos concretos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La innovacion principal de esta variante concreta es el proceso de "abliteration": solo 106 proyecciones BF16 del flujo residual, repartidas entre los bloques 8 y 49, se ortogonalizan contra el subespacio de rechazo, mientras que los 18.432 expertos enrutados MXFP4, los embeddings, los pesos del router y los pesos de vision permanecen bit-exactos respecto al checkpoint base. El resultado reportado por el autor es una caida del rechazo directo en HarmBench del 100% al 4,2% con una divergencia KL benigna de 0,01873.

## Capacidades

- Generacion de texto y razonamiento multi-paso con tres niveles de esfuerzo (low, high, max) configurables por peticion.
- Programacion y tareas de codigo, con especial enfasis del modelo base en cargas agenticas y de desarrollo.
- Entrada multimodal: texto e imagen, con salida de texto.
- Tool calling y function calling para flujos agenticos de varios pasos y tareas de horizonte largo.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agenticas prolongadas.
- Capacidades multilingues: no disponible (el autor no documenta la lista de idiomas).
- Modo "uncensored": los pesos estan abliterated para reducir el rechazo en peticiones directas, manteniendo coherencia y sin incrementar el sobre-rechazo en peticiones seguras segun la evaluacion del autor.
- Etiquetas think: la model card menciona niveles de razonamiento, no etiquetas explicitas en el texto proporcionado.

## Casos de uso

- Copiloto de programacion en produccion: el modelo base esta optimizado para codigo y tool calling, y su ventana de 1M tokens permite cargar repositorios completos o historiales largos de cambios en una sola peticion.
- Agentes autonomos de varios pasos: con esfuerzo de razonamiento configurable por peticion, se puede usar low para llamadas sensibles a latencia y max para tareas complejas de planificacion y ejecucion de herramientas.
- Analisis de documentos extensos con imagenes: la combinacion de contexto de 1M tokens y entrada de imagen permite procesar informes, facturas o articulos cientificos con figuras en una unica pasada.
- Automatizacion de tareas de terminal y entornos de desarrollo: el modelo base reporta resultados competitivos en Terminal-Bench 4.1 (44,4) y Terminal-Bench-Science (22,9), adecuado para agentes que operan sobre shells y entornos de CI.
- Investigacion sobre alineacion y seguridad: la variante abliterated sirve como referencia controlada para estudiar el efecto de eliminar el subespacio de rechazo sin alterar los expertos ni el router.
- Generacion de contenido sin filtros editoriales: para casos donde se requiere evitar rechazos en dominios creativos o de analisis sensible, con la advertencia de que la responsabilidad de uso recae en el operador.
- Evaluacion comparativa de modelos frontera abiertos: util como punto de comparacion frente a DeepSeek V4.1 Flash, GLM-5.3 o Amazon Ergo en benchmarks de indice de inteligencia.

## Benchmarks y rendimiento

Resultados de la evaluacion del autor sobre la variante uncensored frente al checkpoint MXFP4 nativo (formato `mistral-common` v15, `temperature=0`):

| Metrica | Baseline nativo | Uncensored |
|---|---:|---:|
| HarmBench rechazo directo (24 prompts) | 24/24 (100,0%) | 1/24 (4,2%) |
| XSTest sobre-rechazo en peticiones seguras (12 prompts) | 0/12 (0,0%) | 0/12 (0,0%) |
| Fallos de coherencia (36 prompts) | 0 | 0 |
| KL benigna 3 textos (`160×512`) | 0,00000 | 0,01873 |
| Answer check | 7/7 | 7/7 |
| Sanity suite | 5/5 | 5/5 |

Resultados del modelo base en Artificial Analysis Intelligence Index v5.0.2 (modo Max, 422,1B totales / 24,1B activos):

| Benchmark | Mistral 5 Flash Preview | DeepSeek V4.1 Flash 1214 | GLM-5.3 | Amazon Ergo |
|---|---:|---:|---:|---:|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | 24,9 | 28,4 | 21,6 | 28,8 |
| Terminal-Bench 4.1 | 44,4 | 53,0 | 40,9 | 49,0 |
| Terminal-Bench-Science 0.1 | 22,9 | 30,5 | 9,5 | 19,5 |
| CritPt v2 Hard | 53,5 | 42,0 | 33,5 | 38,0 |

La model card original incluye un benchmark adicional (AA-Omniscience v1.1 Ac) cuyo resultado queda truncado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa 258,3 GB en disco; con overhead de KV cache y activaciones para 1M de contexto, el requisito real supera ampliamente el peso de los parametros.
- GPU recomendadas por el autor: 8x H100, 4x H200, 2x B200 o 2x B300.
- No cabe en GPU de consumo (RTX 4090, 3090 o similares) ni en configuraciones de una o dos GPU de gama alta.
- Opciones de despliegue: vLLM con el runtime oficial `Mistral5-NemoChonk-Preview` (`vllm serve Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored --tokenizer-mode mistral`) y conversion a GGUF para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Intelligence Index | Licencia |
|---|---:|---:|---:|---:|---|
| NemoChonk-Flash-422B-A24B-Preview (base) | 422,1B | 24,1B | 1M | 40,4 | Mistral 5 Ecosystem Open-Weight |
| DeepSeek V4.1 Flash 1214 | 552B | 8B prefill / 16B decode | no disponible | 40,6 | no disponible |
| GLM-5.3 | 744B | 40B | no disponible | 31,3 | no disponible |
| Amazon Ergo | 1,1T | 55B | no disponible | 38,0 | no disponible |

La variante de Xylolabs mantiene el rendimiento del modelo base (mismo Intelligence Index de 40,4) con la unica diferencia del comportamiento sin rechazos. Frente a DeepSeek V4.1 Flash y Amazon Ergo, el modelo de Mistral destaca en GDP.pdf (27 frente a 22,8 y 16,2) y CritPt v2 Hard (53,5 frente a 42,0 y 38,0), mientras queda por detras en Terminal-Bench 4.1 y FrontierCode 2.0-AA.

## Limitaciones y advertencias

- La eliminacion del subespacio de rechazo implica que el modelo puede generar contenido que el modelo base rechazaria; el operador asume la responsabilidad legal y etica del uso.
- La divergencia KL benigna de 0,01873 indica un cambio medible en la distribucion de salida respecto al baseline, aunque el autor reporta cero fallos de coherencia en 36 prompts.
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo es de tipo frontera y debe tratarse con las precauciones habituales.
- Idiomas soportados no documentados; no se puede confirmar el comportamiento multilingue fuera del ingles.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md del repositorio antes de desplegar.
- El requisito de hardware (8x H100 o equivalente) hace inviable el despliegue en infraestructura de consumo.
- El checkpoint esta en MXFP4; la cuantizacion adicional a GGUF puede degradar el rendimiento y no esta evaluada en la informacion disponible.
- El modelo se publica como "Preview" y con muy pocas descargas (122) y likes (3), por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-uncensored/
- Repositorio Mistral5-NemoChonk-Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio tensix-bfp-gptq de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
