# zoloziak/Muse-Glimmer-1.5-30B-Uncensored-mlx-m2pro32

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-mlx-m2pro32 es una cuantización mixta en MLX de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, un modelo denso de 30 000 millones de parámetros sin censura de la familia Muse-Glimmer 1.5. La publica el usuario zoloziak el 26 de diciembre de 2026 con el objetivo explícito de encajar en una máquina Apple M2 Pro con 32 GB de memoria unificada: ocupa 27,4 GB en disco (unos 25 GB de pesos) y está pensado para residir íntegramente en RAM, sin paginación desde SSD.

Su relevancia radica en la receta de cuantización per-tensor: no aplica un 4-bit uniforme, sino que reserva 8 bits para atención, embeddings y `lm_head`, 6 bits (grupo 32) para las proyecciones de bajada de los MLP, 6 bits (grupo 64) para gate/up y nunca baja de 4 bits (grupo 32) en tablas de embeddings N-gram, además de proteger cabezas MTP y expertos compartidos cuando la arquitectura los incluye. Está pensado para ejecutarse con `mlx-lm` y `mlx-vlm`.

No hay datos publicados de evaluación ni resultados de benchmarks; el autor indica que la evaluación está pendiente. El pipeline, los idiomas y los parámetros exactos no se han declarado en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Muse-Glimmer 1.5, según la model card) |
| Parametros totales | 30B (según el nombre del modelo; recuento sin verificar y no declarado en la metadata) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta MLX: 8-bit (atención, embeddings, lm_head), 6-bit grupo 32 (down-projections MLP), 6-bit grupo 64 (gate/up), mínimo 4-bit grupo 32 en embeddings N-gram |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | MLX + safetensors (repo de 27,4 GB) |
| Libreria | mlx |
| Modelo base | OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored |

## Arquitectura y entrenamiento

La ficha del autor identifica el modelo base como un transformer denso de 30B de la familia Muse-Glimmer 1.5, finetuneado sin filtros de contenido ("uncensored"). No se proporcionan datos sobre el número de tokens de preentrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO. Tampoco se confirma si la arquitectura incorpora elementos tipo MoE, atención lineal o decodificación especulativa; la model card menciona "shared experts and MTP heads" de forma genérica en las directrices de cuantización, pero no acredita que este modelo concreto los use.

La innovación técnica documentada está en la cuantización: predeterminado mixto affine por tensor sobre `mlx-lm` / `mlx-vlm`, con receta completa en `recipe-m2pro32.json` y verificación previa de conteo de tensores antes de escribir pesos. Se citan como motivación calibraciones GSQ-RCO y MACaQ-R, que coinciden en que las tablas de embeddings N-gram son sensibles y los expertos enrutados no. No hay información sobre el procedimiento de conversión ni sobre la metodología de calibración.

## Capacidades

- Generación de texto en lengua natural en modo base/chat, según el finetune sin censura del modelo base.
- Razonamiento y generación de código: no documentado en la model card; depende del modelo base.
- Multilingüismo: no disponible.
- Tool calling / function calling: no documentado.
- Uso en agentes y razonamiento de múltiples pasos: no documentado.
- Visión: la model card indica compatibilidad con `mlx-vlm`, pero no confirma que el modelo acepte entradas de imagen.
- Capacidades especiales (modo thinking, audio, decodificación especulativa): no disponibles.

## Casos de uso

- Inferencia local en portátiles Apple con 32 GB: el modelo cabe entero en memoria unificada (unos 25 GB de pesos), dejando margen para caché KV y contexto, lo que permite trabajo offline sin GPU dedicada.
- Generación de texto creativo sin filtros: al derivar de un base "Uncensored", es adecuado para escritura de ficción, guiones o respuestas con menor rechazo, siempre que el usuario asuma la responsabilidad del contenido.
- Asistentes privados en local: procesar conversaciones confidenciales sin enviar datos a la nube, aprovechando la ejecución local en MLX.
- Investigación sobre cuantización mixta: el repo incluye `recipe-m2pro32.json`, que sirve como referencia reproducible para estudiar el impacto de asignar distintos bits por tensor en modelos de 30B.
- Evaluación de modelos en entornos sin acceso a internet: la ventana de contexto no está documentada, así que solo se recomienda para prompts moderados.
- Prototipado con `mlx-lm`: la línea de comandos documentada (`mlx_lm.generate --model ... --prompt ...`) permite probar el modelo en unos minutos en hardware equivalente.
- Base para futuros fine-tunes: al ser un modelo sin censura y en formato safetensors/MLX, puede cuantizarse o adaptarse de nuevo con LoRA/QLoRA en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la evaluación está pendiente y que no publicará afirmaciones de rendimiento hasta medirlo en el hardware objetivo (Apple M2 Pro 32 GB).

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 25 GB de pesos en disco (27,4 GB de repo) y 25 GB residentes en RAM. Con caché KV y activaciones, se recomienda un mínimo de 32 GB de memoria unificada; típicamente entre 27 y 29 GB en uso real dependerá de la longitud de contexto, que no está documentada.
- GPU objetivo: Apple M2 Pro con 32 GB de memoria unificada (diseño explícito del autor). Cualquier Mac con 32 GB o más de memoria unificada y chip de la serie M debería poder cargarlo; 16 GB no es suficiente.
- En GPU NVIDIA: no es el formato de destino; los pesos MLX no se ejecutan directamente en CUDA. Para NVIDIA habría que usar el modelo base en safetensors con otra cuantización (p. ej. GGUF o GPTQ/AWQ) y contar con 24 GB+ para una versión equivalente.
- Opciones de despliegue: `mlx-lm` (verificado por el autor), `mlx-vlm` (indicado como compatible). No se menciona vLLM, llama.cpp, Ollama ni TGI, que no consumen pesos MLX nativamente.
- Latencia y throughput: no disponibles; el autor no ha publicado mediciones en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-mlx-m2pro32 (esta ficha) | 30B denso | no disponible | Mixta MLX 8/6/4-bit, ~25 GB | other | Hugging Face, 0 descargas a fecha de alta |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B denso | no disponible | safetensors originales (no cuantizado) | other | Hugging Face |
| Cuantización MLX uniforme 4-bit de un modelo 30B | 30B denso | no disponible | 4-bit uniforme, ~15-16 GB | depende del base | Genérica, multitud de repos comunitarios |

No se dispone de modelos comparables documentados con datos de rendimiento en la información proporcionada. Comparaciones cuantitativas con alternativas cuantizadas serían posibles solo tras evaluar el modelo, lo que el autor no ha hecho.

## Limitaciones y advertencias

- Sin evaluación: no existen benchmarks ni mediciones de calidad; es un modelo recién publicado con 0 descargas y 0 likes a fecha de creación.
- Recuento de parámetros no verificado: la identificación "30B" procede del nombre del modelo y de la model card; la metadata de Hugging Face indica explícitamente que el recuento de parámetros no está verificado.
- Contexto longitudes desconocidas: el tamaño máximo de contexto no se declara; no se asumen capacidades de ventana larga.
- Idiomas desconocidos: no hay lista de idiomas soportados; no se asume cobertura más allá del inglés del base.
- Contenido sin censura: el finetune suprime los filtros del modelo base, con implicaciones legales y de seguridad para uso comercial o público.
- Licencia "other" no especificada: la model card indica que la licencia hereda del base, pero no detalla condiciones de uso comercial, atribución ni redistribución. Verificar la licencia de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored antes de desplegar.
- Restricción de hardware: los pesos en MLX no son portables a CUDA ni a otros runtimes; el uso en máquinas no Apple es inviable sin reconvertir o usar el base.
- Alucinación: no hay datos sobre tasas de alucinación; como en todo fine-tune sin RLHF documentado, cabe esperar incidencia no despreciable en tareas factuales.
- Comparaciones de calidad con cuantizaciones uniformes: la afirmación de que la receta mixta "mejora" frente a un 4-bit uniforme no viene respaldada por mediciones en el repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zoloziak/Muse-Glimmer-1.5-30B-Uncensored-mlx-m2pro32
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Receta de cuantización: `recipe-m2pro32.json` dentro del repositorio de Hugging Face citado.
