# wiltodelta/raiw-text-rewriter-4b-mlx-4bit

## Resumen

RAIW Factual AI Text Humanizer E4B MLX 4-bit (`gemma4-e4b-v11-2-dpo`) es una cuantizacion de 4 bits en formato MLX del modelo `wiltodelta/raiw-text-rewriter-4b`, a su vez derivado de `google/gemma-4-E4B-it` bajo licencia Apache-2.0. El modelo esta especializado en reescribir texto generado por IA para eliminar marcas estilisticas detectables ("humanizar" texto) manteniendo la fidelidad factual del contenido original, con enfasis declarado en preservar cifras y entidades exactas.

La cuantizacion usa `q_bits=4` y `q_group_size=64`, con un peso total de 3.94 GiB, lo que permite ejecutarlo en Macs con Apple Silicon de 8 GB o mas de memoria unificada mediante la libreria MLX. Soporta nueve idiomas (ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano) y se distribuye como parte del ecosistema `remove-ai-watermarks`, una herramienta de linea de comandos para procesar documentos.

Su relevancia radica en que cubre una tarea muy concreta (reescritura estilistica con preservacion factual) con una huella de memoria muy reducida, lo que lo hace util en flujos locales de edicion de texto en portatiles Apple sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base `google/gemma-4-E4B-it`, familia Gemma 4) |
| Parametros totales | No disponible (el autor no publica el recuento; el tag indica "4b" en el nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (`q_bits=4`, `q_group_size=64`) |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); existe variante GGUF para Ollama y llama.cpp |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B-it`, un transformer de la familia Gemma 4 en su variante instruct. Sobre esa base, el autor aplica un ajuste especifico denominado `gemma4-e4b-v11-2-dpo`, que segun la nomenclatura emplea DPO (Direct Preference Optimization) para alinear las reescrituras hacia un estilo menos detectable como generado por IA. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o SFT.

La cuantizacion se realiza con la libreria MLX de Apple, con 4 bits por peso y tamano de grupo 64, lo que reduce el espacio de almacenamiento a 3.94 GiB. El autor reporta que esta cuantizacion conserva metricas del modelo original: `0.998` de NLI bidireccional en idiomas no ingleses, `0.077` en el benchmark Desklib AI y `18/18` de coincidencia exacta de cifras en modo API. No se describe ninguna innovacion arquitectonica adicional (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Generacion y reescritura de texto en nueve idiomas (en, ru, de, fr, es, pt, zh, ja, ko).
- Humanizacion de texto generado por IA: elimina marcas estilisticas detectables y reduce la probabilidad de ser clasificado como texto automatico.
- Preservacion factual: el autor enfatiza la retencion exacta de cifras y entidades, con una metrica reportada de `18/18` en modo API.
- Traduccion y reescritura bidireccional entre idiomas segun la metrica NLI no inglesa (`0.998`).
- Modo conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Integracion en la CLI `remove-ai-watermarks` mediante el backend `mlx`.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Edicion local de documentos en Mac: la CLI `remove-ai-watermarks text invisible draft.md -o clean.md --rewriter-backend mlx --rewriter-model wiltodelta/raiw-text-rewriter-4b-mlx-4bit` permite reescribir borradores completos sin salir del portatil, aprovechando que el modelo cabe en 8 GB de memoria unificada.
- Publicacion de articulos y blogs: reescritura de textos redactados con asistencia de IA para reducir la senal estilistica detectable antes de publicar, manteniendo cifras, nombres y referencias intactas.
- Traduccion con reescritura: para contenidos multilingues (es, fr, de, pt, zh, ja, ko, ru), el modelo puede reformular texto traducido para que suene natural en el idioma destino, aprovechando la metrica NLI bidireccional reportada.
- Preparacion de documentacion tecnica: reescritura de manuales o notas generadas por IA preservando valores numericos (puertos, versiones, parametros), donde la metrica `18/18` de coincidencia exacta de cifras es relevante.
- Flujos de correo y comunicacion interna: reformulacion de borradores generados por asistentes para que se integren en la voz de la organizacion, ejecutandose en local sin enviar contenido sensible a la nube.
- Prototipado de pipelines de humanizacion: el modelo sirve como referencia compacta para evaluar la tarea frente al modelo `bf16` completo (`wiltodelta/raiw-text-rewriter-4b`) o al flagship de 12B, midiendo el coste de la cuantizacion a 4 bits.

## Benchmarks y rendimiento

El autor reporta las siguientes metricas en la model card para esta cuantizacion MLX 4-bit:

| Metrica | Valor |
|---|---|
| NLI bidireccional no ingles | 0.998 |
| Desklib AI | 0.077 |
| Coincidencia exacta de cifras (modo API) | 18/18 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se ofrecen comparaciones numericas con otros modelos en la model card.

## Requisitos de hardware

- VRAM/memoria estimada: 3.94 GiB de pesos en 4 bits; con overhead de inferencia, el autor indica que cabe "comodamente" en Macs con Apple Silicon de 8 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (serie M). No se mencionan GPU NVIDIA ni AMD; el formato MLX es exclusivo de Apple.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y 8 GB+ de memoria unificada.
- Opciones de despliegue: libreria MLX (`pip install "remove-ai-watermarks[text-mlx]"`); para Ollama y llama.cpp existe la variante GGUF `wiltodelta/raiw-text-rewriter-4b-GGUF` y la imagen `ollama.com/wiltodelta/ai-text-humanizer:4b`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `wiltodelta/raiw-text-rewriter-4b-mlx-4bit` (este) | No disponible (tag "4b") | No disponible | MLX safetensors 4-bit, 3.94 GiB | Apache-2.0 | Especializado en humanizacion, 9 idiomas |
| `wiltodelta/raiw-text-rewriter-4b` | No disponible (tag "4b") | No disponible | bf16 | Apache-2.0 | Version completa sin cuantizar; referencia de calidad |
| `wiltodelta/raiw-text-rewriter-12b-mlx-4bit` | No disponible (tag "12b") | No disponible | MLX safetensors 4-bit, 6.27 GiB | Apache-2.0 | Flagship del mismo autor, requiere mas memoria |
| `google/gemma-4-E4B-it` | No disponible | No disponible | safetensors | Apache-2.0 | Base instruct generalista sin ajuste de humanizacion |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a tamano, formato y licencia.

## Limitaciones y advertencias

- El alcance del recuento de parametros no esta verificado; no se debe inferir el tamano real del modelo a partir del tag "4b" del nombre.
- La cuantizacion a 4 bits introduce perdida de precision frente al modelo `bf16`; el autor no publica la diferencia exacta de calidad entre ambas versiones.
- La metrica Desklib AI reportada (`0.077`) es muy baja y no se acompana de una explicacion del rango o la direccion de la escala, por lo que no es interpretable de forma aislada.
- El modelo esta orientado a una tarea muy especifica (humanizacion de texto); su rendimiento en tareas generales de razonamiento, codigo o matematicas no esta documentado.
- El formato MLX solo es ejecutable en Apple Silicon; para otros entornos hay que usar la variante GGUF.
- La reescritura de texto para "eliminar marcas de IA" puede entrar en conflicto con politicas editoriales o academicas sobre el uso de contenido generado; el usuario debe verificar la normativa aplicable.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base `google/gemma-4-E4B-it` tiene su propia licencia que debe respetarse adicionalmente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Modelo base bf16: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Variante GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Flagship 12B MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Leaderboard y demo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Demo interactiva: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- Ollama: https://ollama.com/wiltodelta/ai-text-humanizer:4b
- Dataset de benchmark: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
