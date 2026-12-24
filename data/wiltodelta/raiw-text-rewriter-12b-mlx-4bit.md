# wiltodelta/raiw-text-rewriter-12b-mlx-4bit

## Resumen

RAIW Text Rewriter 12B MLX 4-bit es una cuantizacion en 4 bits para Apple Silicon de `wiltodelta/raiw-text-rewriter-12b`, un modelo especializado en reescritura de texto con preservacion de hechos y cambio de estilo (humanizacion de texto generado por IA). Lo publica el usuario wiltodelta y deriva de `google/gemma-4-12B-it` (licencia Apache-2.0), sobre el que se ha aplicado un ajuste fino con DPO segun la model card (checkpoint `gemma4-12b-v11-2-dpo`).

El modelo resuelve un problema muy concreto: reescribir borradores de texto para que suenen menos mecanicos o reconocibles como generados por IA, manteniendo intactos numeros, listas, fechas y relaciones semanticas. Su proposito declarado incluye la eliminacion de marcas de agua de IA y la evasion de detectores como GPTZero, lo que lo situa en un ambito de uso controvertido.

Esta variante esta cuantizada con `mlx-lm` a 4 bits (`q_bits=4, q_group_size=64`, 4.501 bits por peso, 6.27 GiB) y esta pensada exclusivamente para macOS sobre Apple Silicon, con Python 3.11-3.14. Soporta nueve idiomas (en, ru, de, fr, es, pt, zh, ja, ko) y se distribuye como parte de la herramienta de linea de comandos `remove-ai-watermarks`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de `google/gemma-4-12B-it`), cuantizado en MLX |
| Parametros totales | 12B (segun el nombre del modelo y la model card) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (`q_bits=4`, `q_group_size=64`, 4.501 bpw, 6.27 GiB) |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); existe version GGUF en `wiltodelta/ai-text-humanizer` |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it`, un transformer de 12.000 millones de parametros de la familia Gemma 4 en su variante instruct. Sobre ese checkpoint, el autor ha realizado un ajuste fino con DPO (Direct Preference Optimization) para especializarlo en reescritura con transferencia de estilo preservando hechos; el checkpoint resultante se identifica en la model card como `gemma4-12b-v11-2-dpo`.

Esta publicacion concreta es una cuantizacion de 4 bits generada con `mlx-lm` para Apple Silicon, con un presupuesto de pesos de 6.27 GiB y una media de 4.501 bits por peso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni detalles adicionales del proceso de ajuste.

## Capacidades

- Generacion y reescritura de texto en nueve idiomas (ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano).
- Transferencia de estilo y parafraseo orientados a reducir rasgos estilisticos tipicos de texto generado por IA.
- Preservacion de hechos: la model card insiste en mantener numeros, fechas, listas y relaciones semanticas (por ejemplo, distinguir entre una revision que se realizo y una que estaba pendiente).
- Modo API con preservacion exacta de valores numericos y listas (segun el benchmark declarado por el autor).
- Generacion conversacional y de texto de uso general heredada del modelo base.
- Integracion como backend de reescritura en la CLI `remove-ai-watermarks` (`--rewriter-backend mlx`).
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Reescribir borradores tecnicos o editoriales para reducir el tono mecanico manteniendo cifras y listas: el modelo esta ajustado especificamente para conservar valores numericos y estructuras de lista, lo que lo hace adecuado para informes con datos.
- Limpieza de estilo en documentacion interna: pasar textos generados por asistentes a un registro mas natural antes de publicarlos, usando la CLI `remove-ai-watermarks` sobre ficheros Markdown.
- Adaptacion multilingue de contenido: al cubrir nueve idiomas, permite reescribir el mismo texto en espanol, frances, aleman, portugues, ruso, chino, japones o coreano sin cambiar de modelo.
- Normalizacion de textos largos de blog o publicaciones: la model card menciona evaluacion sobre publicaciones y blogs largos, por lo que el caso de uso previsto incluye articulos extensos.
- Procesamiento local en equipos Apple Silicon: al ocupar 6.27 GiB en pesos cuantizados, se puede ejecutar en un Mac con 8-16 GB de memoria unificada sin depender de la nube.
- Flujos de parafraseo en pipelines de contenido: integrable como paso de reescritura en scripts que procesen lotes de documentos Markdown mediante la libreria `remove-ai-watermarks`.
- Evaluacion comparativa de estilos de redaccion: util para estudiar como cambia un texto al aplicar transferencia de estilo factual, con la advertencia de que el propio autor reconoce que el modelo puede cometer errores.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset / tarea | Valor |
|---|---|---|
| Non-EN Bidirectional NLI (mDeBERTa-v3) | Factual AI Text Humanization (9 idiomas), RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11) | 99.1 |
| API-Mode Exact Numeric & List Preservation (N=18) | RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11) | 100 |
| Live GPTZero 5.0b Human Rate (Real Long Posts & Blogs, N=12) | RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11) | 50 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria unificada estimada: la model card indica un presupuesto de unos 10 GB para un modelo de 12B a 4 bits; los pesos de esta cuantizacion ocupan 6.27 GiB, por lo que el consumo total con contexto y overhead rondara los 8-10 GB.
- Plataforma: exclusivamente Apple Silicon con macOS (formato MLX); no es ejecutable en GPU NVIDIA o AMD con este formato.
- Equipos recomendados: Mac con 16 GB o mas de memoria unificada para margen comodo; en equipos de 8 GB el autor recomienda la variante de 4B (`wiltodelta/raiw-text-rewriter-4b`) con borradores cortos.
- Opciones de despliegue: `mlx-lm` y la CLI `remove-ai-watermarks` con `--rewriter-backend mlx`; para entornos no Apple existe la variante GGUF `wiltodelta/ai-text-humanizer` compatible con Ollama y `llama.cpp`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / plataforma | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `wiltodelta/raiw-text-rewriter-12b-mlx-4bit` (este) | 12B | MLX 4-bit, Apple Silicon | 9 | Apache-2.0 | Cuantizacion 4-bit, 6.27 GiB |
| `wiltodelta/raiw-text-rewriter-12b` | 12B | bf16 (pesos completos) | 9 | Apache-2.0 | Version de referencia con benchmarks completos |
| `wiltodelta/raiw-text-rewriter-9b-mlx-4bit` | 9B | MLX 4-bit, Apple Silicon | no disponible | Apache-2.0 | Basado en Qwen3.5-9B, marcado como legado |
| `wiltodelta/raiw-text-rewriter-4b-mlx-4bit` | 4B | MLX 4-bit, Apple Silicon | no disponible | Apache-2.0 | Version compacta para equipos de 8 GB |
| `wiltodelta/ai-text-humanizer` | no disponible | GGUF (Ollama / llama.cpp) | no disponible | no disponible | Variante para entornos no Apple |

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede cometer errores: en el ejemplo de la model card senala que cambiar el significado de una frase (por ejemplo, afirmar que una segunda revision ya ocurrio) alteraria el contenido aunque coincidan todos los numeros.
- Riesgo de alucinacion y de deriva semantica en reescrituras: la preservacion de hechos no es garantizada, solo es el objetivo del ajuste.
- El benchmark declarado de tasa humana en GPTZero 5.0b es del 50% sobre 12 muestras, lo que indica un rendimiento limitado y una muestra muy pequena; todos los resultados estan marcados como no verificados.
- Ambito de uso controvertido: los tags y la descripcion incluyen explicitamente la eliminacion de marcas de agua de IA y la evasion de detectores. Su uso para ocultar el origen generado por IA de un texto puede incumplir politicas de plataformas, normativa de transparencia o condiciones contractuales, y conlleva riesgos reputacionales y legales.
- Dependencia de plataforma: esta cuantizacion solo funciona en Apple Silicon con MLX; para otros entornos hay que recurrir a la variante GGUF o a los pesos bf16.
- Longitud de contexto no disponible: no se puede confirmar el tamano maximo de entrada para documentos largos.
- Licencia Apache-2.0 en el modelo, pero el uso comercial de la funcionalidad de evasion de detectores debe evaluarse por separado frente a las politicas de los servicios afectados.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Modelo base bf16 y benchmarks: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Variante GGUF para Ollama / llama.cpp: https://huggingface.co/wiltodelta/ai-text-humanizer
- Variante legado Qwen3.5-9B MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-mlx-4bit
- Variante compacta 4B MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Repositorio GitHub (CLI y libreria): https://github.com/wiltodelta/remove-ai-watermarks
