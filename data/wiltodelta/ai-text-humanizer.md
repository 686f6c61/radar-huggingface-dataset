# wiltodelta/ai-text-humanizer

## Resumen

`wiltodelta/ai-text-humanizer` es un modelo de generacion de texto de 12B parametros, publicado por el autor independiente wiltodelta, especializado en reescritura de texto generado por IA para que suene mas humano ("humanizacion" o *factual style transfer*). Se distribuye como cuantizaciones GGUF oficiales del checkpoint `wiltodelta/raiw-text-rewriter-12b`, que a su vez deriva de `google/gemma-4-12B-it` bajo licencia Apache-2.0.

El modelo resuelve un problema concreto: reescribir borradores manteniendo intactos los hechos, cifras y listas, pero cambiando el estilo para reducir las marcas estilisticas tipicas de texto generado por IA. El autor lo orienta a la preservacion factual estricta (fechas, porcentajes, nombres) y a la eliminacion de marcas de agua estadisticas detectables por clasificadores como GPTZero.

Es relevante porque combina un tamano manejable (12B, ejecutable en GPU de consumo con cuantizacion 4-bit), soporte multilingue en nueve idiomas (en, ru, de, fr, es, pt, zh, ja, ko) y un formato listo para Ollama, llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-12B-it); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4-bit), Q8_0 (8-bit); pesos bf16 completos en el repo base; MLX 4-bit en repo aparte |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp/Ollama/LM Studio); bf16 en el repo base; MLX 4-bit |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF del checkpoint `gemma4-12b-v11-2-dpo` de `wiltodelta/raiw-text-rewriter-12b`, construido sobre `google/gemma-4-12B-it`. El sufijo `dpo` del checkpoint indica una etapa de ajuste con *Direct Preference Optimization* orientada a la tarea de reescritura con preservacion factual. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros.

La innovacion tecnica destacable no es arquitectonica sino de objetivo: el modelo se evalua con un protocolo especifico de "humanizacion factual" que mide simultaneamente la fidelidad de los hechos (NLI bidireccional con mDeBERTa-v3 y preservacion exacta de numeros y listas en modo API) y la tasa de deteccion como humano en clasificadores reales (GPTZero 5.0b). El autor publica el dataset de evaluacion `wiltodelta/ai-text-humanizer-bench` y un leaderboard interactivo.

## Capacidades

- Reescritura de texto generado por IA con preservacion de hechos, cifras, fechas y listas.
- Transferencia de estilo (*style transfer*) hacia un registro mas humano.
- Reduccion de marcas de agua estadisticas detectables por clasificadores tipo GPTZero.
- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Multilingue en nueve idiomas: ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano.
- Integracion con tooling de inferencia local: Ollama, llama.cpp y LM Studio.
- No se documenta soporte especifico de tool calling, agentes, vision ni modo de razonamiento extendido.

## Casos de uso

- Reescritura de borradores en espanol para blogs y boletines: se introduce el texto generado por IA y el modelo devuelve una version con estilo mas natural manteniendo fechas, porcentajes y nombres, util cuando el contenido factual debe quedar intacto.
- Edicion editorial asistida: un redactor pasa un borrador y recibe una variante alternativa de estilo para comparar y fusionar manualmente, gracias a la preservacion exacta de numeros y listas verificada en modo API.
- Preparacion de documentacion tecnica multilingue: al cubrir nueve idiomas, permite homogeneizar el tono de manuales y guias en distintos mercados sin cambiar especificaciones ni cifras.
- Normalizacion de textos en pipelines editoriales: integrable via Ollama o llama.cpp en scripts que procesan lotes de articulos y aplican una pasada de humanizacion antes de publicar.
- Prototipado en entornos con GPU de consumo: con Q4_K_M (6,9 GiB) cabe en equipos de 10 GB o mas de VRAM/RAM, lo que permite ejecutar la tarea en local sin depender de APIs.
- Evaluacion de detectores de IA: util para investigadores que quieran medir la robustez de clasificadores como GPTZero frente a reescrituras con preservacion factual controlada.
- Reescritura de correos y comunicaciones internas: convertir borradores generados automaticamente en mensajes con registro mas natural antes de enviarlos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`), sobre el dataset RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11):

| Metrica | Valor |
|---|---|
| Non-EN Bidirectional NLI (mDeBERTa-v3) | 99,1 % |
| API-Mode Exact Numeric & List Preservation (N=18) | 100 % |
| Live GPTZero 5.0b Human Rate (posts y blogs largos, N=12) | 50 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M (6,9 GiB de archivo) requiere 10 GB o mas; Q8_0 (11,8 GiB) requiere 16 GB o mas.
- GPU recomendadas: no se especifican modelos concretos; por tamano, cabe en RTX 4090 (24 GB) con Q8_0 y en GPUs de 10-12 GB (RTX 3060 12 GB, RTX 4070) con Q4_K_M.
- En GPU de consumo: si, con Q4_K_M en tarjetas de 10 GB o mas; el autor sugiere el modelo 4B para maquinas de 8 GB.
- Opciones de despliegue: Ollama (`ollama run wiltodelta/ai-text-humanizer`), llama.cpp, LM Studio, y MLX 4-bit para Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| wiltodelta/ai-text-humanizer (12B) | ~12B | No disponible | Humanizacion con preservacion factual | Apache-2.0 |
| wiltodelta/raiw-text-rewriter-4b | 4B | No disponible | Misma tarea, version compacta | No disponible |
| wiltodelta/raiw-text-rewriter-9b (Qwen3.5-9B) | 9B | No disponible | Misma tarea, checkpoint legacy | No disponible |
| google/gemma-4-12B-it | 12B | No disponible | Modelo base generalista | Apache-2.0 |

El modelo base `gemma-4-12B-it` es de proposito general; el humanizer lo especializa en reescritura estilistica con fidelidad factual. Las versiones 4B y 9B del mismo autor cubren el mismo nicho con menor huella de memoria.

## Limitaciones y advertencias

- Riesgo de alucinacion y de cambio de significado: la propia model card advierte de que el modelo puede cometer errores y que alterar matices (por ejemplo, si una segunda revision ya ocurrio o no) cambia el sentido aunque los numeros coincidan.
- Tasa de exito limitada frente a GPTZero: solo el 50 % de los textos largos evaluados (N=12) pasaron como humanos, por lo que no debe asumirse evasion garantizada de detectores.
- Metricas no verificadas: todos los resultados del model-index tienen `verified: false` y proceden de un dataset propio del autor.
- Longitud de contexto no documentada: no se puede asumir manejo de documentos largos sin pruebas.
- Sesgos: no se documentan analisis de sesgo; al ser un modelo de reescritura hereda los del base.
- Uso comercial: permitido bajo Apache-2.0, pero el uso para ocultar la procedencia de contenido generado por IA puede tener implicaciones eticas, legales o de politica editorial segun el contexto.
- Calidad multilingue: las metricas no-EN se basan en NLI con mDeBERTa-v3; no hay evaluacion humana por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/wiltodelta/ai-text-humanizer
- Modelo base (bf16 y benchmarks): https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Version MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Version compacta 4B: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Version legacy 9B (Qwen3.5-9B): https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Ollama Registry: https://ollama.com/wiltodelta/ai-text-humanizer
- Leaderboard interactivo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Dataset de evaluacion: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
- GitHub (CLI y libreria): https://github.com/wiltodelta/remove-ai-watermarks
