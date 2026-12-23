# XiajieGuo/vyutpatti-tangut-4b-sft

## Resumen

`XiajieGuo/vyutpatti-tangut-4b-sft` es un modelo de lenguaje especializado en lengua tangut (xixia) y filología histórica, desarrollado por XiajieGuo. Se construye sobre `XiajieGuo/vyutpatti-tangut-4b-base` (a su vez derivado de `Qwen/Qwen3-4B`), al que se le amplió el vocabulario con 6.176 tokens Unicode nativos de ideogramas tangut, pasando de un ratio de 3,975 tokens por carácter a 1,000 y reduciendo la longitud de secuencia un 74,84 %. Sobre esa base se aplicó un ajuste supervisado (SFT) multi-tarea de siete tareas filológicas.

El modelo resuelve un problema concreto: los modelos generalistas como Qwen3-4B obtienen un 1,98 % de media macro en `Tangut-Bench`, mientras que esta versión alcanza un 43,90 % (22,2 veces más), con un 84,67 % en fonología GX2024.11 y *Wenhai*, un 55,38 % en traducción paralela de textos budistas y un 43,05 % en glosado interlinear de Leipzig sin léxico. Es relevante porque demuestra que un modelo de 4B parámetros con tokenización nativa y datos abiertos puede cubrir tareas de filología computacional que antes requerían pipelines ad hoc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B) con vocabulario ampliado |
| Parametros totales | 4B (aproximado, heredado de Qwen3-4B; no se detalla el recuento exacto tras ampliar embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card documenta conversión a MLX 4-bit, ~2,5 GB) |
| Idiomas soportados | txg (tangut), zh, en, bo |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (biblioteca transformers); conversión documentada a MLX 4-bit |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B`, un transformer decoder-only de 4B parámetros, y le añade 6.176 tokens atómicos Unicode de ideogramas tangut, llevando el vocabulario a 157.845 tokens (con padding hasta 157.888). Esta ampliación es la innovación principal: reduce la tokenización de 3,975 a 1,000 tokens por carácter, lo que se traduce en un 74,84 % menos de compresión y una aceleración de inferencia de 1,84 veces de extremo a extremo (3.062,7 s a 1.663,6 s sobre 150 ítems en A100 40GB).

El entrenamiento se organiza en etapas: una fase de preentrenamiento continuado (stage 2, `vyutpatti-tangut-4b-base`) con 7,11 M de tokens Open-Safe, seguida del SFT multi-tarea de siete tareas (stage 3, este modelo) con 13.756 ejemplos de entrenamiento y 723 de validación, ejecutado en 2 h 34 min sobre una A100 40GB. Las métricas reportadas son `sft_train_loss = 0,2114` y `sft_eval_loss = 0,1989`. Existe una etapa posterior de RLVR/GRPO (`vyutpatti-tangut-4b-rlvr`) orientada a mejorar traducción budista y sintaxis UD.

La higiene de datos es explícita: el autor declara un 100 % Open-Safe (Apache-2.0), excluyendo monografías modernas y prosa de diccionarios con derechos de autor, y entrenando solo con testigos tangut de dominio público de los siglos XI-XIV (*Leilin*, *Suijin*, *Ezang 15*, *Juyongguan* 1345 CE, *Wenhai*, *Heart Sūtra*, *Sāgara-nāgarāja-paripṛcchā* T599) y tablas académicas de licencia abierta (`UD_Tangut-MiCA` CC-BY-SA, `semakosa/tangut-pronunciation-db` GX2024.11, índice *Wenhai* de BabelStone, `tinbreaker/tangut-text`). No se documenta el uso de RLHF/DPO en esta etapa SFT.

## Capacidades

- Generación de texto en tangut, chino, inglés y tibetano (bo), con etiquetas think heredadas de Qwen3.
- Fonología histórica: reconstrucción de pronunciación GX2024.11 y clasificación de rimas del *Wenhai*.
- Traducción paralela de textos budistas tangut a chino e inglés.
- Glosado interlinear de Leipzig sin diccionario (zero-lexicon glossing).
- Anotación sintáctica en formato Universal Dependencies (CoNLL-U).
- Restauración de lagunas en manuscritos clásicos (tarea de cloze con marcador `□`).
- Instrucciones multi-tarea mediante plantilla de chat (`apply_chat_template`) con mensaje de sistema específico de filología.
- No se documenta soporte de tool calling, function calling, visión, audio ni razonamiento multi-paso agéntico.

## Casos de uso

- Edición crítica de manuscritos tangut: el modelo restaura lagunas marcadas con `□` en textos medievales (12,33 % en `Tangut-Bench`, frente al 6,00 % de Qwen3-4B), útil para preparar ediciones diplomáticas de fragmentos dañados.
- Lexicografía histórica asistida: dado un ideograma tangut, devuelve su reconstrucción fonológica GX2024.11, la clase de rima del *Wenhai* y el significado nuclear (84,67 % de acierto en fonología), acelerando la redacción de fichas de diccionario.
- Traducción de corpus budista: traducción paralela tangut→chino/inglés (55,38 % en `Tangut-Bench`) para digitalizar y alinear el canon tangut con versiones chinas existentes.
- Anotación sintáctica para corpus UD: generación de análisis CoNLL-U (24,09 %) como borrador que un filólogo revisa, reduciendo el coste de anotar manualmente el corpus `UD_Tangut-MiCA`.
- Glosado interlinear automático: producción de glosas de Leipzig sin diccionario previo (43,05 %), útil para primeras pasadas sobre inscripciones o documentos recién digitalizados.
- Investigación reproducible en filología computacional: al ser Apache-2.0 y con datos Open-Safe, sirve como línea base pública para comparar métodos de tokenización nativa en lenguas de baja recursos.
- Despliegue local en estación de trabajo: con conversión a MLX 4-bit (~2,5 GB) puede ejecutarse en Apple Silicon para consultas interactivas de filología sin GPU dedicada.

## Benchmarks y rendimiento

Resultados en `Tangut-Bench` (150 ítems reservados, A100 40GB):

| Tarea (`Tangut-Bench`) | Stock `Qwen/Qwen3-4B` | `vyutpatti-tangut-4b-sft` | `vyutpatti-tangut-4b-rlvr` |
|---|---:|---:|---:|
| Fonología `GX2024.11` y *Wenhai* | 0,00 % | **84,67 %** | 82,33 % |
| Traducción paralela budista (Txg→Zh/En) | 3,92 % | 55,38 % | **55,68 %** |
| Glosado interlinear de Leipzig sin léxico | 0,00 % | **43,05 %** | **43,05 %** |
| Sintaxis Universal Dependencies (CoNLL-U) | 0,00 % | 24,09 % | **24,43 %** |
| Restauración de lagunas en manuscritos (`□`) | 6,00 % | **12,33 %** | **12,33 %** |
| Media macro de 5 tareas | 1,98 % | **43,90 % (22,2×)** | 43,57 % (22,0×) |
| Tiempo de inferencia extremo a extremo (150 ítems) | 3.062,7 s | **1.663,6 s (1,84×)** | 1.665,8 s (1,84×) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; por tamaño (4B parámetros en bfloat16) se sitúa en torno a 8-10 GB, y en MLX 4-bit el autor reporta ~2,5 GB.
- GPU recomendadas: el autor reporta entrenamiento e inferencia de evaluación en A100 40GB; no se documentan otras GPU.
- Cabe en GPU de consumo: no se confirma en la información disponible; la conversión a MLX 4-bit (~2,5 GB) sugiere viabilidad en Apple Silicon.
- Opciones de despliegue: transformers (código de ejemplo con `AutoModelForCausalLM` y `apply_chat_template`), MLX (`mlx_lm convert -q --q-bits 4`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.663,6 s para 150 ítems en A100 40GB (frente a 3.062,7 s de Qwen3-4B stock), es decir, 1,84× más rápido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tangut-Bench (macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `XiajieGuo/vyutpatti-tangut-4b-sft` | 4B | No disponible | 43,90 % | Apache-2.0 | Hugging Face |
| `XiajieGuo/vyutpatti-tangut-4b-base` | 4B | No disponible | No disponible (etapa CPT) | Apache-2.0 | Hugging Face |
| `XiajieGuo/vyutpatti-tangut-4b-rlvr` | 4B | No disponible | 43,57 % | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3-4B` (stock) | 4B | No disponible | 1,98 % | Apache-2.0 | Hugging Face |

No se conocen otros modelos comparables especializados en tangut en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento absoluto sigue siendo bajo en tareas complejas: 24,09 % en sintaxis UD y 12,33 % en restauración de lagunas, insuficiente para uso autónomo sin revisión humana.
- Riesgo de alucinación en fonología y traducción: aunque la precisión en fonología es alta (84,67 %), el 15 % restante puede producir reconstrucciones plausibles pero incorrectas; conviene verificar contra fuentes primarias.
- El modelo está especializado en tangut y filología; su uso fuera de ese dominio no está evaluado y probablemente degrada respecto a Qwen3-4B.
- Cobertura idiomática limitada a txg, zh, en y bo; no se documenta soporte para otras lenguas.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento incluyen `UD_Tangut-MiCA` bajo CC-BY-SA, cuya atribución debe respetarse si se redistribuyen derivados.
- La longitud de contexto no está documentada; se desconoce si se mantiene la de Qwen3-4B o se modificó durante el ajuste.
- El autor reporta 0 descargas y 0 likes en el momento de la consulta; el modelo es reciente y carece de validación independiente por parte de la comunidad.
- No se documenta soporte de tool calling ni de modos agénticos, por lo que no es adecuado para pipelines que requieran invocación de funciones.

## Enlaces

- Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft
- Repositorio de código, datasets y notebooks: https://github.com/LeonieGUO/vyutpatti-tangut
- Workbench de filología digital: https://github.com/LeonieGUO/vyutpatti
- Aplicación web: https://leonieguo.github.io/vyutpatti/
- Modelo base (stage 2): https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-base
- Modelo RLVR (stage 4): https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-rlvr
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B
