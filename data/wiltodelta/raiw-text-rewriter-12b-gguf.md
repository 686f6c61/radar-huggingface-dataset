# wiltodelta/raiw-text-rewriter-12b-GGUF

## Resumen

RAIW Text Rewriter 12B GGUF es la distribucion cuantizada en formato GGUF de `wiltodelta/raiw-text-rewriter-12b`, un modelo afinado por wiltodelta a partir de `google/gemma-4-12B-it` (licencia Apache-2.0) especializado en reescribir texto generado por IA para que adopte una cadencia mas humana. El modelo opera en un solo paso sobre 9 idiomas (ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano) y su objetivo declarado es el "factual style transfer": cambiar el estilo preservando hechos, cifras, fechas y estructura Markdown.

El checkpoint pesa 11.907.350.576 parametros en precision completa y esta disponible en dos cuantizaciones GGUF (Q4_K_M de 6,9 GiB y Q8_0 de 11,8 GiB), pensadas para ejecutarse en Ollama, llama.cpp y LM Studio. Es relevante porque cubre una necesidad concreta de equipos de contenido y producto: reducir la deteccion de texto sintetico por clasificadores tipo GPTZero sin alterar la informacion factual, algo que la mayoria de modelos genericos no garantiza de forma controlada.

La ficha se basa en la model card publicada por el autor; los datos de evaluacion son declarados por el propio autor y no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de `google/gemma-4-12B-it`); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (4 bits) y Q8_0 (8 bits); existe tambien una version MLX 4-bit en otro repo |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors bf16 en el repo base `wiltodelta/raiw-text-rewriter-12b`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `google/gemma-4-12B-it` (etiqueta `gemma4` en los tags del repo), por lo que hereda la arquitectura transformer decoder-only de la familia Gemma 4 en su variante de 12B parametros. La model card no detalla la configuracion de capas, atencion ni ventana de contexto. El identificador interno del checkpoint es `gemma4-12b-v11-2-dpo`, lo que indica una etapa de DPO (Direct Preference Optimization) sobre el ajuste supervisado; no se especifica el numero de tokens de entrenamiento, la composicion del dataset ni otros detalles del pipeline.

La innovacion principal es la tarea para la que se entrena: reescritura de estilo con preservacion factual en un solo paso. El autor reporta un modo "API" con enmascarado de hechos que fuerza la conservacion exacta de numeros y listas, y evalua la fidelidad semantica con NLI bidireccional usando mDeBERTa-v3. No se documentan tecnicas de decodificacion especulativa ni mecanismos de atencion especiales.

## Capacidades

- Generacion de texto y reescritura de prosa generada por IA hacia una cadencia mas humana ("humanizacion").
- Transferencia de estilo factual: conservacion de numeros, fechas, listas y estructura Markdown.
- Parafraseo y reescritura de estilo en 9 idiomas, con evaluacion especifica para idiomas no ingleses.
- Modo API con enmascarado de hechos para preservacion exacta de cifras y listas.
- Soporte conversacional (tag `conversational` y `text-generation` en el pipeline).
- Compatibilidad declarada con Ollama, llama.cpp y LM Studio; endpoint compatible segun tags del Hub.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Redaccion editorial y contenidos de blog: reescribir borradores generados por LLM antes de publicar para que suenen naturales, con Q4_K_M en una GPU de 10 GB o mas y latencia baja en textos de pocos cientos de palabras.
- Localizacion de contenido en 9 idiomas: aplicar el mismo pipeline de humanizacion a traducciones generadas por IA en ES, PT, DE, FR, RU, ZH, JA y KO, aprovechando la evaluacion NLI no inglesa que reporta el autor.
- Generacion de documentacion tecnica: reescribir guias y READMEs manteniendo intactas cifras, versiones y listas numeradas gracias al modo API con enmascarado de hechos (18/18 exactos segun el autor).
- Preparacion de materiales de marketing y newsletters: ajustar el registro de textos sinteticos para reducir la deteccion por clasificadores tipo GPTZero, dentro de las limitaciones que el propio autor reconoce (50% de tasa humana en posts largos).
- Integracion en pipelines de CMS o CI de contenidos: usar llama.cpp o Ollama como servicio local sobre servidores con 16 GB de VRAM (Q8_0) o 10 GB (Q4_K_M) para procesar lotes de articulos.
- Prototipado en Apple Silicon: la variante MLX 4-bit del mismo modelo permite ejecutar la reescritura en portatiles con memoria unificada, sin depender de GPU dedicada.
- Evaluacion de sesgos y deteccion: usar el modelo como generador de texto "humanizado" controlado en estudios sobre clasificadores de contenido IA, aunque con cautela por las advertencias eticas.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados de forma independiente). El dataset de evaluacion es "RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11)".

| Metrica | Valor |
|---|---|
| Non-EN Bidirectional NLI (mDeBERTa-v3) | 99,1 |
| API-Mode Exact Numeric & List Preservation (N=18) | 100 |
| Live GPTZero 5.0b Human Rate (Real Long Posts & Blogs, N=12) | 50 |

La model card anade que, en GPTZero 5.0b, 6 de 12 textos fueron clasificados como humanos y 3 de 12 cumplieron simultaneamente `Human + NLI>=0.80 + num_exact`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM recomendada por el autor: 10 GB o mas para Q4_K_M (6,9 GiB en disco) y 16 GB o mas para Q8_0 (11,8 GiB en disco).
- GPU de datacenter: A100, H100 o L40S con holgura para Q8_0 y batching.
- GPU consumer: cabe en RTX 4090 (24 GB) con Q8_0; en RTX 3080/4070 (10-12 GB) con Q4_K_M; en GPUs de 8 GB puede requerir descarga parcial a RAM.
- Apple Silicon: ejecutable via MLX 4-bit o llama.cpp con memoria unificada.
- Despliegue: Ollama (`ollama run hf.co/wiltodelta/raiw-text-rewriter-12b-GGUF:Q4_K_M`), llama.cpp, LM Studio; el repo incluye un `Modelfile`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos comparativos publicados en la informacion disponible. Como referencia estructural, el modelo se deriva de `google/gemma-4-12B-it` (misma arquitectura y licencia Apache-2.0, sin la especializacion en humanizacion) y el autor mantiene variantes previas `raiw-text-rewriter-9b` (basada en Qwen3.5-9B) y `raiw-text-rewriter-4b` (compacta), pero no se aportan metricas cruzadas.

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| RAIW Text Rewriter 12B GGUF | 11,9B | no disponible | Humanizacion multilingue | Apache-2.0 |
| `google/gemma-4-12B-it` | ~12B | no disponible | Instrucciones generales | Apache-2.0 |
| `wiltodelta/raiw-text-rewriter-9b` | ~9B | no disponible | Humanizacion (legacy) | no disponible |
| `wiltodelta/raiw-text-rewriter-4b` | ~4B | no disponible | Humanizacion (compacta) | no disponible |

## Limitaciones y advertencias

- La tasa de exito frente a GPTZero 5.0b en textos largos reales es del 50% (6/12) segun el propio autor; no debe presentarse como evasion garantizada de detectores.
- Todos los benchmarks son declarados por el autor y estan marcados como no verificados.
- La model card no documenta sesgos conocidos ni composicion del dataset de entrenamiento; el riesgo de alucinacion en reescrituras largas no esta cuantificado.
- La preservacion de hechos se evalua en modo API con enmascarado; en uso libre la fidelidad puede degradarse.
- No se especifica la longitud de contexto soportada, lo que limita planificar documentos muy largos.
- El uso esta orientado a reescritura de estilo; emplearlo para ocultar autoria de contenido generado por IA puede tener implicaciones eticas, academicas o legales segun el contexto, aunque la licencia Apache-2.0 no impone restricciones de uso.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario minimos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-GGUF
- Modelo base (bf16): https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Mirror / alias: https://huggingface.co/wiltodelta/ai-text-humanizer
- Variante MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Variante legacy 9B: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Variante compacta 4B: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- GitHub (CLI y libreria): https://github.com/wiltodelta/remove-ai-watermarks
