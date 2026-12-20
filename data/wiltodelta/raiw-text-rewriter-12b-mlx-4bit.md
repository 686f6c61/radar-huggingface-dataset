# wiltodelta/raiw-text-rewriter-12b-mlx-4bit

## Resumen

RAIW Text Rewriter 12B (MLX 4-bit) es una cuantizacion en 4 bits para Apple Silicon de `wiltodelta/raiw-text-rewriter-12b`, un modelo especializado en reescritura de prosa generada por IA para darle una cadencia mas humana. El modelo parte de `google/gemma-4-12B-it` (licencia Apache-2.0) y ha sido ajustado por el autor `wiltodelta` para una tarea concreta: el style transfer factual, es decir, reescribir texto manteniendo intactos numeros, fechas, listas y estructura Markdown.

La version aqui descrita es una cuantizacion MLX de 4 bits (`q_bits=4`, `q_group_size=64`, 4.501 bits por peso, 6.27 GiB) generada con `mlx-lm`, pensada para ejecutarse en equipos con chip de Apple. El modelo cubre 9 idiomas (ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano) y esta integrado en la herramienta de linea de comandos `remove-ai-watermarks`, que lo selecciona automaticamente cuando se usa el backend `mlx`.

Su relevancia actual radica en que aborda un nicho emergente: la reescritura de textos para reducir las marcas estilisticas asociadas a contenido generado por IA, con enfasis declarado en la preservacion de hechos y en la evasion de detectores como GPTZero. El autor reporta metricas no verificadas de hasta un 99,1 % de NLI bidireccional en idiomas distintos del ingles y un 100 % de preservacion exacta de numeros y listas en modo API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, `gemma4_unified`); detalles internos no disponibles |
| Parametros totales | 12B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit (`q_bits=4`, `q_group_size=64`, 4.501 bpw, 6.27 GiB) |
| Idiomas soportados | Ingles, ruso, aleman, frances, espanol, portugues, chino, japones, coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (formato `mlx`); existe version GGUF en `wiltodelta/ai-text-humanizer` |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-4-12B-it`, un transformer de la familia Gemma 4 en version instruct. Sobre esa base, el autor ha aplicado un ajuste especifico para reescritura de texto con transferencia de estilo factual. La model card menciona la variante `gemma4-12b-v11-2-dpo`, lo que indica que el proceso de alineamiento incluyo DPO (Direct Preference Optimization) sobre la version 11 del pipeline. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF adicional.

La innovacion tecnica principal no esta en la arquitectura sino en la tarea: el modelo esta optimizado para reescribir prosa de IA en una sola pasada ("1 shot") preservando hechos concretos, numeros, fechas y estructura Markdown. La cuantizacion MLX 4-bit reduce el peso a 6,27 GiB con 4,501 bits por peso, lo que permite ejecutarlo en Apple Silicon con memoria unificada. El modelo se integra como backend del CLI `remove-ai-watermarks` y se selecciona automaticamente cuando se invoca `--rewriter-backend mlx`.

## Capacidades

- Reescritura de texto generado por IA hacia una cadencia mas humana, en una sola pasada.
- Transferencia de estilo factual: preservacion de numeros, fechas, listas y estructura Markdown.
- Soporte multilingue en 9 idiomas (EN, RU, DE, FR, ES, PT, ZH, JA, KO).
- Generacion de texto conversacional (`pipeline_tag: text-generation`).
- Integracion como backend del CLI `remove-ai-watermarks` para reescritura invisible de texto.
- Capacidad declarada de reducir marcas detectables por GPTZero (metrica reportada del 50 % de tasa humana en 12 publicaciones largas).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Reescritura de borradores generados por IA antes de publicar: el modelo transforma prosa de LLM en texto con cadencia humana preservando cifras y listas, util para blogs y articulos donde el autor quiere reducir el tono "robotico" sin perder datos verificables.
- Edicion editorial automatizada en redacciones: se integra en un pipeline que pasa articulos por el rewriter para homogeneizar el estilo hacia una voz mas natural, manteniendo la estructura Markdown y los hechos intactos.
- Localizacion multilingue de contenido: al cubrir 9 idiomas, permite reescribir textos en espanol, frances, aleman, chino o japones con la misma tarea de humanizacion, util para equipos de contenido internacional.
- Procesamiento por lotes en Apple Silicon: al ser una cuantizacion MLX 4-bit de 6,27 GiB, se puede ejecutar en un Mac con memoria unificada para reescribir carpetas enteras de documentos mediante el CLI `remove-ai-watermarks text invisible`.
- Preprocesado para evaluaciones de detectores: investigadores que estudian la robustez de detectores como GPTZero pueden usar el modelo para generar variantes humanizadas de un corpus controlado y medir tasas de deteccion.
- Normalizacion de estilo en documentacion tecnica: el modelo reescribe guias y README generados por IA manteniendo numeros de version, comandos y listas, lo que reduce el tono generico sin romper la exactitud tecnica.
- Prototipado de asistentes de escritura: integrado como funcion de reescritura en un editor, permite al usuario seleccionar un parrafo y obtener una version con estilo mas humano en una sola llamada.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Factual AI Text Humanization (9 idiomas) | RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11) | Non-EN Bidirectional NLI (mDeBERTa-v3), accuracy | 99,1 |
| Factual AI Text Humanization (9 idiomas) | RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11) | API-Mode Exact Numeric & List Preservation (N=18), accuracy | 100 |
| Factual AI Text Humanization (9 idiomas) | RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11) | Live GPTZero 5.0b Human Rate (Real Long Posts & Blogs, N=12), accuracy | 50 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 6,27 GiB de pesos en cuantizacion MLX 4-bit; el consumo total dependera del contexto y del framework.
- GPU recomendadas: chips de Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente; no esta pensado para GPU NVIDIA en este formato.
- Cabe en GPU consumer: si, en equipos Apple Silicon con al menos 8-16 GB de memoria unificada, segun el contexto.
- Opciones de despliegue: `mlx-lm` (formato nativo), CLI `remove-ai-watermarks` con `--rewriter-backend mlx`; para Ollama o `llama.cpp` existe la version GGUF `wiltodelta/ai-text-humanizer`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wiltodelta/raiw-text-rewriter-12b-mlx-4bit | 12B (sin verificar) | No disponible | Reescritura humanizadora MLX 4-bit | Apache-2.0 | Hugging Face (MLX) |
| wiltodelta/raiw-text-rewriter-12b | 12B (sin verificar) | No disponible | Version completa bf16 del mismo modelo | Apache-2.0 | Hugging Face |
| wiltodelta/raiw-text-rewriter-9b-mlx-4bit | 9B (sin verificar) | No disponible | Version legacy basada en Qwen3.5-9B, MLX 4-bit | No disponible | Hugging Face (MLX) |
| wiltodelta/raiw-text-rewriter-4b-mlx-4bit | 4B (sin verificar) | No disponible | Version compacta MLX 4-bit | No disponible | Hugging Face (MLX) |
| wiltodelta/ai-text-humanizer | No disponible | No disponible | Version GGUF para Ollama/llama.cpp | No disponible | Hugging Face (GGUF) |

## Limitaciones y advertencias

- Las metricas de benchmarks son declaradas por el autor y no estan verificadas (`verified: false` en todas).
- La tasa humana reportada frente a GPTZero es solo del 50 % en 12 publicaciones largas, lejos de ser fiable para evadir detectores en todos los casos.
- El modelo esta disenado para reescribir prosa de IA y reducir marcas detectables; su uso para evadir controles de integridad academica o editorial puede tener implicaciones eticas y legales segun el contexto.
- La cuantizacion 4-bit introduce perdida de precision respecto a la version bf16, con posible degradacion en tareas fuera de la reescritura.
- Los detalles de arquitectura interna, contexto maximo y datos de entrenamiento no estan disponibles en la informacion proporcionada.
- La longitud de contexto no se documenta, lo que limita planificar su uso en documentos muy largos.
- Aunque la licencia es Apache-2.0, el modelo base es `google/gemma-4-12B-it`, por lo que conviene revisar las condiciones de uso del modelo original.
- El formato MLX limita el despliegue a Apple Silicon salvo que se use la variante GGUF.
- No hay evidencia de soporte para tool calling, agentes o modo de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Modelo base (bf16): https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Version GGUF para Ollama / llama.cpp: https://huggingface.co/wiltodelta/ai-text-humanizer
- Version legacy 9B MLX: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-mlx-4bit
- Version compacta 4B MLX: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Repositorio GitHub del CLI: https://github.com/wiltodelta/remove-ai-watermarks
