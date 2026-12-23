# wiltodelta/raiw-text-rewriter-4b-mlx-4bit

## Resumen

`wiltodelta/raiw-text-rewriter-4b-mlx-4bit` es una cuantizacion MLX de 4 bits del modelo `wiltodelta/raiw-text-rewriter-4b`, un rewriter de texto orientado a la reescritura de borradores generados por IA para reducir marcas estilisticas reconocibles ("humanizer"). El modelo base deriva de `google/gemma-4-E4B-it` (licencia Apache-2.0) y el checkpoint afinado se identifica como `gemma4-e4b-v11-2-dpo`, lo que indica un ajuste fino con DPO sobre la variante instruct de Gemma 4 de 4B parametros.

La cuantizacion emplea `q_bits=4` y `q_group_size=64` en el framework MLX de Apple, con un peso total de 3,94 GiB, pensada para ejecutarse en Macs con Apple Silicon y 8 GB de memoria unificada. Soporta nueve idiomas (ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano) y se distribuye como libreria MLX con pesos en safetensors.

Su relevancia actual radica en que cubre una tarea especializada y poco servida por modelos generalistas: reescribir texto manteniendo fidelidad factual y numerica mientras elimina patrones estilisticos asociados a generacion automatica, con una huella de memoria lo bastante reducida para portatiles consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 E4B-it) |
| Parametros totales | 4B (segun nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit (`q_bits=4`, `q_group_size=64`), 3,94 GiB |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion MLX de 4 bits del checkpoint `wiltodelta/raiw-text-rewriter-4b`, que a su vez parte de `google/gemma-4-E4B-it` (Apache-2.0). El identificador del checkpoint (`gemma4-e4b-v11-2-dpo`) indica una version 11.2 afinada mediante DPO (Direct Preference Optimization) sobre la base instruct de Gemma 4 E4B. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles de la fase de RLHF/DPO.

La cuantizacion se realiza con la libreria MLX de Apple empleando 4 bits por peso y tamano de grupo 64, lo que reduce el peso a 3,94 GiB. El modelo se distribuye con la etiqueta `gemma4` y la libreria `mlx`, orientado a ejecucion nativa en Apple Silicon. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reescritura de texto generado por IA para reducir marcas estilisticas reconocibles ("humanizer").
- Preservacion de fidelidad factual y numerica en la reescritura (fechas, cifras, porcentajes y entidades).
- Generacion de texto conversacional en modo text-generation.
- Capacidad multilingue en nueve idiomas: en, ru, de, fr, es, pt, zh, ja, ko.
- Integracion con la CLI `remove-ai-watermarks` mediante backend MLX (`--rewriter-backend mlx`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Limpieza de borradores generados por IA en publicaciones: el modelo reescribe un texto manteniendo fechas, cifras y entidades, util para reducir patrones estilisticos detectables antes de publicar.
- Normalizacion de textos en pipelines editoriales: integrado via `remove-ai-watermarks text invisible draft.md -o clean.md --rewriter-backend mlx`, permite procesar borradores en local sin enviar contenido a servicios externos.
- Procesamiento local en Mac con 8 GB de RAM: su peso de 3,94 GiB y la etiqueta `apple-silicon` lo hacen adecuado para portatiles con memoria unificada reducida.
- Reescritura multilingue de contenidos: al cubrir nueve idiomas, sirve para homogeneizar el estilo de textos en espanol, ingles, aleman, frances, portugues, ruso, chino, japones y coreano.
- Evaluacion comparativa de humanizadores: el autor publica un leaderboard interactivo (`ai-text-humanizer-leaderboard`) donde se puede comparar este 4B frente al 12B y otras variantes.
- Integracion en flujos de revision de documentos: la CLI permite automatizar la reescritura de borradores en pipelines de CI o scripts locales antes de una revision humana.
- Despliegue en Ollama o llama.cpp: existe una variante GGUF (`raiw-text-rewriter-4b-GGUF`) y una imagen en Ollama (`ollama.com/wiltodelta/ai-text-humanizer:4b`) para entornos no Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor referencia un dataset de evaluacion (`wiltodelta/ai-text-humanizer-bench`) y un leaderboard interactivo, pero no se incluyen cifras en la model card proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: 3,94 GiB de pesos en cuantizacion MLX 4-bit (`q_bits=4`, `q_group_size=64`); el repo ocupa 6,6 GB.
- GPU recomendadas: Apple Silicon (etiqueta `apple-silicon`); el autor indica que en un Mac de 8 GB se empiece con esta variante 4-bit y un borrador corto.
- Cabe en GPU consumer: si, en Macs con Apple Silicon y 8 GB de memoria unificada como minimo segun el autor.
- Opciones de despliegue: MLX (libreria nativa), CLI `remove-ai-watermarks[text-mlx]`, GGUF para Ollama y llama.cpp, y variante 12B MLX 4-bit (6,27 GiB) como alternativa de mayor tamano.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wiltodelta/raiw-text-rewriter-4b-mlx-4bit` | 4B | no disponible | MLX 4-bit (3,94 GiB) | Apache-2.0 | Hugging Face, Ollama, GGUF |
| `wiltodelta/raiw-text-rewriter-4b` | 4B | no disponible | bf16 | Apache-2.0 | Hugging Face |
| `wiltodelta/raiw-text-rewriter-12b-mlx-4bit` | 12B | no disponible | MLX 4-bit (6,27 GiB) | Apache-2.0 | Hugging Face |
| `google/gemma-4-E4B-it` | 4B | no disponible | bf16 | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo autor y al modelo base, ya que no se dispone de datos de rendimiento ni de contexto para contrastar con otros humanizadores.

## Limitaciones y advertencias

- Riesgo de alucinacion y perdida de fidelidad: el propio autor advierte de que "either model can make mistakes" y que la reescritura debe verificar que se mantienen fechas, cifras y entidades; cambiar el significado aunque coincidan los numeros es un fallo posible.
- La reescritura puede alterar matices semanticos (por ejemplo, convertir una accion futura en pasada), por lo que requiere revision humana en contextos criticos.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Limitaciones de contexto: la longitud de contexto no esta especificada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base es Gemma 4 y conviene verificar las condiciones de la licencia de Gemma si se redistribuye.
- Dependencia de plataforma: la variante MLX requiere macOS en Apple Silicon con Python 3.11-3.14; para otros entornos debe usarse la variante GGUF o bf16.
- El recuento de parametros no esta verificado (nota de Hugging Face), por lo que el tamano de 4B proviene del nombre del modelo.
- Uso etico: la tarea de "eliminar marcas de IA" puede entrar en conflicto con politicas de transparencia o normativas sobre contenido generado; conviene evaluar su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Modelo base (bf16): https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Variante GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Variante 12B MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Leaderboard interactivo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Demo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- Ollama: https://ollama.com/wiltodelta/ai-text-humanizer:4b
- Dataset de evaluacion: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
