# XiajieGuo/vyutpatti-tangut-4b-base

## Resumen

`vyutpatti-tangut-4b-base` es un modelo de lenguaje base especializado en tangut (xixia), una lengua sino-tibetana extinta documentada entre los siglos XI y XIV, desarrollado por Xiajie Guo. Se construye mediante preentrenamiento continuado (CPT) sobre el modelo `Qwen/Qwen3-4B`, al que se le añaden 6.176 tokens atómicos de ideogramas tangut en Unicode, ampliando el vocabulario de 151.669 a 157.845 entradas (con padding hasta 157.888).

La innovación principal es la tokenización nativa del tangut: se pasa de una media de 3,975 tokens por carácter a 1,000 tokens por carácter (una reducción del 74,84 %), lo que se traduce en una aceleración de inferencia de 1,84× de extremo a extremo. El modelo está pensado como una base limpia para fine-tuning posterior en tareas de filología tangut, como glosado interlineal de Leipzig, análisis sintáctico con Universal Dependencies o traducción de textos budistas.

El entrenamiento se realizó con 3 épocas sobre 10.051 documentos (7,11 millones de tokens, 124.865 grafías tangut) con `embed_tokens` descongelado y LoRA de rango 64 (536,3 millones de parámetros entrenables). Todo el corpus es 100 % open-safe bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con vocabulario extendido |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B; no se detalla el conteo exacto tras la extensión) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible en la model card; se documenta conversión a MLX 4-bit (~2,5 GB) |
| Idiomas soportados | txg (tangut), zh (chino), en (inglés), bo (tibetano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato estándar de `transformers`); convertible a MLX |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B`, un transformer decoder-only de 4.000 millones de parámetros. La modificación arquitectónica clave es la extensión del vocabulario en 6.176 tokens atómicos de ideogramas tangut Unicode, de los cuales 6.073 fueron inicializados semánticamente a partir de `GX2024.11` y glosas bilingües. El vocabulario resultante tiene 157.845 tokens (con padding a 157.888).

El entrenamiento continuado se llevó a cabo durante 3 épocas sobre 10.051 documentos que suman 7,11 millones de tokens y contienen 124.865 grafías tangut, con `embed_tokens` descongelado y adaptadores LoRA de rango 64 (536,3 millones de parámetros entrenables). La pérdida final de entrenamiento (`cpt_train_loss`) fue de 0,9464, y el proceso completo requirió 36,2 minutos en una A100 de 40 GB. El corpus está compuesto exclusivamente por fuentes de dominio público de los siglos XI-XIV (*Leilin*, *Suijin*, *Ezang 15*, *Juyongguan* 1345 CE, *Wenhai*, *Heart Sūtra*, *Sāgara-nāgarāja-paripṛcchā* T599) y tablas académicas con licencia abierta (`UD_Tangut-MiCA` CC-BY-SA, `semakosa/tangut-pronunciation-db`, índice BabelStone *Wenhai*, `tinbreaker/tangut-text`). Se excluyen estrictamente monografías modernas y diccionarios con derechos de autor.

## Capacidades

- Generación de texto en tangut, chino, inglés y tibetano.
- Tokenización nativa de ideogramas tangut con ratio 1,000 token/carácter (frente a 3,975 del Qwen3-4B original).
- Base para tareas de filología digital: glosado interlineal de Leipzig, análisis sintáctico en formato CoNLL-U (Universal Dependencies), restauración de manuscritos clásicos con lagunas (`□`), transcripción fonológica (`GX2024.11` y *Wenhai*) y traducción paralela de textos budistas.
- Capacidad de razonamiento y código heredada de Qwen3-4B (no cuantificada específicamente en la model card).
- Soporte multilingüe limitado a los cuatro idiomas declarados.
- No se documenta soporte explícito de tool calling, function calling ni modo agente en esta etapa base.

## Casos de uso

- Glosado interlineal de Leipzig de manuscritos tangut: el modelo puede generar anotaciones morfológicas y glosas interlineales sobre textos tangut, tarea en la que el modelo SFT de la familia alcanza un 43,05 % frente al 0,00 % del Qwen3-4B original.
- Traducción paralela de textos budistas tangut a chino e inglés: útil para investigadores que trabajan con el canon budista en tangut (T599, Heart Sūtra), donde la variante RLVR de la familia logra un 55,68 % frente al 3,92 % del modelo base original.
- Análisis sintáctico con Universal Dependencies: generación de árboles CoNLL-U para corpus tangut, con un 24,43 % en la variante RLVR frente al 0,00 % del original.
- Restauración de manuscritos clásicos dañados: el modelo puede completar lagunas (`□`) en textos tangut fragmentarios, tarea en la que la familia alcanza un 12,33 % frente al 6,00 % del Qwen3-4B.
- Transcripción fonológica: consulta y generación de reconstrucciones fonológicas según `GX2024.11` y *Wenhai*, con un 84,67 % de acierto en la variante SFT.
- Punto de partida para fine-tuning filológico: al ser una base CPT sin SFT, es adecuada para investigadores que quieran entrenar sus propios adaptadores LoRA sobre tareas tangut específicas sin contaminación de datos.
- Investigación en lingüística histórica comparada: análisis de correspondencias sino-tibetanas y estudio de la escritura xixia con un modelo que tokeniza correctamente los ideogramas.

## Benchmarks y rendimiento

Los resultados publicados corresponden a las etapas SFT y RLVR de la familia, no directamente a esta etapa base. Se incluyen como referencia del techo alcanzable tras fine-tuning.

| Tarea (`Tangut-Bench`) | Qwen/Qwen3-4B original | vyutpatti-tangut-4b-sft | vyutpatti-tangut-4b-rlvr |
|---|---:|---:|---:|
| Fonología `GX2024.11` y *Wenhai* | 0,00 % | 84,67 % | 82,33 % |
| Traducción budista paralela (Txg→Zh/En) | 3,92 % | 55,38 % | 55,68 % |
| Glosado interlineal de Leipzig sin léxico | 0,00 % | 43,05 % | 43,05 % |
| Sintaxis Universal Dependencies (CoNLL-U) | 0,00 % | 24,09 % | 24,43 % |
| Restauración de lagunas en manuscritos (`□`) | 6,00 % | 12,33 % | 12,33 % |
| Media macro de 5 tareas | 1,98 % | 43,90 % (22,2×) | 43,57 % (22,0×) |
| Tiempo de inferencia extremo a extremo (150 ítems) | 3.062,7 s | 1.663,6 s (1,84×) | 1.665,8 s (1,84×) |

Evaluación sobre 150 ítems held-out en A100 40 GB. No se publican resultados de benchmarks para la etapa base (`vyutpatti-tangut-4b-base`) de forma aislada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8-9 GB (4B parámetros × 2 bytes + overhead de activaciones y KV cache).
- VRAM estimada en cuantización 4-bit (MLX): ~2,5 GB según la model card.
- GPU recomendadas: A100 40 GB (usada en el entrenamiento y evaluación), H100, RTX 4090 (24 GB, holgada para bf16), RTX 3090 (24 GB).
- Cabe en GPUs de consumo: sí, en RTX 4090, 3090, 4080 (16 GB) en bf16; en GPUs de 8-12 GB mediante cuantización 4-bit o 8-bit.
- Opciones de despliegue: `transformers` (biblioteca nativa), MLX en Apple Silicon (conversión documentada a 4-bit), y por compatibilidad con pesos de Qwen3-4B, potencialmente vLLM, llama.cpp u Ollama tras conversión a GGUF (no documentado explícitamente en la model card).
- Latencia y throughput: la model card reporta una aceleración de 1,84× en tiempo de inferencia extremo a extremo respecto al Qwen3-4B original (1.663,6 s frente a 3.062,7 s para 150 ítems en A100 40 GB), atribuible a la compresión de tokenización tangut.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Rendimiento en Tangut-Bench (macro) | Licencia |
|---|---|---|---|---|---|
| `XiajieGuo/vyutpatti-tangut-4b-base` | 4B | no disponible | txg, zh, en, bo | no publicado (etapa base) | Apache-2.0 |
| `XiajieGuo/vyutpatti-tangut-4b-sft` | 4B | no disponible | txg, zh, en, bo | 43,90 % | Apache-2.0 |
| `XiajieGuo/vyutpatti-tangut-4b-rlvr` | 4B | no disponible | txg, zh, en, bo | 43,57 % | Apache-2.0 |
| `Qwen/Qwen3-4B` (modelo base original) | 4B | no disponible | multilingüe general | 1,98 % | Apache-2.0 |

No se conocen otros modelos públicos especializados en tangut con los que comparar directamente.

## Limitaciones y advertencias

- Es un modelo base sin SFT: no está optimizado para seguir instrucciones ni para conversación; requiere fine-tuning para tareas concretas.
- El corpus de entrenamiento es pequeño (7,11 millones de tokens), lo que limita la cobertura lingüística y puede provocar alucinaciones en textos tangut poco representados.
- La evaluación se realizó sobre 150 ítems held-out, una muestra reducida que puede no reflejar el rendimiento en dominios más amplios.
- La restauración de lagunas en manuscritos tiene un rendimiento bajo (12,33 %), por lo que no es fiable para reconstrucción filológica automática sin revisión humana.
- El soporte de idiomas se limita a tangut, chino, inglés y tibetano; el rendimiento en chino e inglés puede degradarse respecto al Qwen3-4B original tras el CPT.
- La tokenización nativa del tangut depende de que el texto esté en Unicode tangut correctamente codificado; textos en transliteración o con caracteres no estándar pueden tokenizarse de forma subóptima.
- Licencia Apache-2.0: permite uso comercial, pero el corpus de entrenamiento incluye tablas con licencia CC-BY-SA (`UD_Tangut-MiCA`), lo que puede requerir atribución en productos derivados.
- No se documenta la longitud de contexto efectiva tras el CPT; se asume la de Qwen3-4B, pero no está verificada.
- No se documenta soporte de tool calling ni modo agente en esta etapa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-base
- Repositorio de código y datasets: https://github.com/LeonieGUO/vyutpatti-tangut
- Workbench de filología digital: https://github.com/LeonieGUO/vyutpatti
- Aplicación web online: https://leonieguo.github.io/vyutpatti/
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Etapa SFT: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft
- Etapa RLVR: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-rlvr
