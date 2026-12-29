# Trecto/Qwen4-35B-A3B-abliterated-BCQ

## Resumen

Qwen4-35B-A3B-abliterated-BCQ es una cuantizacion en formato BCQ (`short-v3`) del modelo orcarouter/Qwen4-35B-A3B-abliterated, elaborada por el usuario Trecto. El modelo base es un transformer MoE de 35.000 millones de parametros con aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B), orientado a tareas multimodales de imagen-texto a texto y conversacionales. Esta version concreta aplica una cuantizacion mixta de baja precision disenada especificamente para la GPU AMD BC-250 de 16 GB, dejando los pesos en 11.978 GiB residentes en VRAM.

El modelo hereda la naturaleza "abliterated" (sin censura) del modelo base: se han reducido los rechazos del modelo original mediante tecnicas de abliteracion, lo que implica que puede producir contenido sensible. El formato BCQ no es GGUF ni safetensors estandar, sino un contenedor propietario que solo se ejecuta con el runtime PreonStar (`p36`), lo que limita su portabilidad frente a otros formatos ampliamente adoptados.

Su relevancia actual radica en demostrar que un modelo MoE de 35B con atencion dispersa (QSA) y prediccion multi-token (MTP) puede ejecutarse de forma nativa en una GPU de gama de consumo con 16 GB de memoria (AMD BC-250) a velocidades de decodificacion superiores a 100 tokens por segundo, empleando asignacion de bits por sensibilidad y codecs vectoriales globales para preservar calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atencion dispersa QSA, GatedDeltaNet y multi-token prediction (MTP) |
| Parametros totales | 35B (32.21B en expertos enrutados; 40 capas x 256 expertos) |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | Hasta 192K en BC-250 de 16 GB con atencion dispersa QSA |
| Tipos de cuantizacion | BCQ (`short-v3`): codecs `pv2` (2.125 bpw), `pv25` (2.625 bpw), `nf4b` (4.125 bpw), `q6r` (6.125 bpw), `q8r` (8.125 bpw); f16/f32/bf16 en capas de norma |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ nativo (`short-v3`) en safetensors por componente (trunk, head, mtp, experts, ple); no GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 256 expertos enrutados por capa, lo que suma 32.21 mil millones de parametros en expertos, mas un tronco de atencion y componentes auxiliares. Incluye atencion dispersa QSA, capas GatedDeltaNet (atencion lineal), hiper-conexiones, un indexer y un experto compartido. La cuantizacion BCQ usa una mezcla de codecs vectoriales globales (`pv2`, `pv25`, `nf4b`) con una media de 2.670 bits por peso en los expertos enrutados, rotaciones Hadamard WHT-32 por capa y asignacion de bits por sensibilidad mediante GPTQ secuencial con amortiguacion adaptativa por experto y refinamiento de escalas. El tronco sensible se mantiene en `q8r` (8.125 bpw) o `q6r` (6.125 bpw), mientras que las normas y componentes auxiliares permanecen en f16/f32/bf16.

Los pesos de expertos suman 10.013 GiB, el tronco 1.485 GiB y `lm_head` 0.481 GiB, con 11.978 GiB residentes en GPU. Opcionalmente se incluye una capa MTP de 259.7 MiB (`q8r` + `pv2`) para decodificacion especulativa. Las tablas `embed_tokens` (970 MiB en BF16) y `ple/ple_ngram.bin` (10.13 GiB en Q4) permanecen en host-mmap y no se cargan en VRAM. No se han publicado en la informacion disponible datos sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base; el modelo es una cuantizacion, no un entrenamiento nuevo.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y tareas de codigo, con evidencia de rendimiento en evaluaciones KLD por dominio (reasoning top-1 94.3%, code 93.4%).
- Procesamiento de imagen y texto (`image-text-to-text`): soporte de vision mediante un proyector multimodal BCQ-nativo opcional (`q6r` o `q8r`).
- Decodificacion especulativa mediante la capa MTP (multi-token prediction) opcional.
- Atencion dispersa QSA para mantener contexto largo (hasta 192K en 16 GB).
- Capacidad de "thinking" y razonamiento multi-paso implicita en el modelo base, aunque no detallada en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en GPU BC-250: el modelo puede servir conversaciones multi-turno con contexto largo (hasta 192K) gracias a la atencion dispersa QSA, con 12.23 GiB residentes y decodificacion superior a 100 t/s, adecuado para despliegues sin conexion.
- Generacion y revision de codigo en estaciones de trabajo con GPU de gama de consumo: la evaluacion KLD en dominio de codigo (0.072, top-1 93.4%) indica que la cuantizacion preserva calidad suficiente para asistencia de programacion.
- Analisis de imagenes y documentos: mediante el proyector multimodal opcional `mmproj-Qwen4-35B-A3B-q6r.safetensors` (338 MiB), el modelo puede describir imagenes o extraer texto, aunque el caso de uso esta condicionado al soporte de vision del runtime PreonStar.
- Razonamiento y resolucion de problemas tecnicos: el dominio de reasoning tiene KLD 0.055 y top-1 94.3%, lo que permite usos de analisis tecnico en ingles y chino.
- Despliegue experimental en entornos AMD/Vulkan: gracias al formato BCQ y al runtime PreonStar, es util para investigadores que quieran evaluar modelos MoE cuantizados en GPUs AMD sin soporte CUDA.
- Generacion de texto sin restricciones de contenido (uncensored): para entornos de investigacion controlados donde se requiere reducir rechazos, siempre con capas de moderacion propias del despliegador.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| KLD evaluacion all-32 (ref_top64, FP32 teacher) | 0.2025 (p99 3.324, top-1 agree 86.9%) |
| KLD evaluacion non-chat | 0.1159 (top-1 agree 89.2%) |
| KLD / top-1 reasoning | 0.055 / 94.3% |
| KLD / top-1 docs | 0.065 / 90.5% |
| KLD / top-1 code | 0.072 / 93.4% |
| KLD / top-1 wiki | 0.191 / 86.1% |
| KLD / top-1 multilingual | 0.208 / 79.9% |
| Velocidad decodificacion BC-250 (plain) | ~93-103 t/s |
| Velocidad decodificacion BC-250 (MTP d5/m1) | ~135-143 t/s |
| Decodificacion a 123K QSA | ~71.5 t/s |
| Burst frio 48 tokens | 107.8 t/s (MTP d5/m1) |
| Verificacion bit-pack (40 capas) | PASS (max_abs_diff <= 4.77e-7 tronco, 3.58e-7 expertos) |
| FlashHead (lm_head 512 x 485 k-means) | PASS (0 diffs en 248.320 filas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores corresponden a verificaciones de cuantizacion y velocidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: 12.23 GiB residentes en GPU (11.978 GiB de pesos + overhead), disenado para AMD BC-250 de 16 GB.
- GPU recomendadas: AMD BC-250 (GPU objetivo), Vulkan como backend. Otras GPUs compatibles con Vulkan pueden funcionar, aunque no se han publicado datos de rendimiento para ellas.
- Cabe en GPU de consumo: si, en BC-250 de 16 GB; no se especifica compatibilidad con RTX 4090 u otras GPU NVIDIA en la informacion disponible.
- Opciones de despliegue: exclusivamente PreonStar (`p36-server`) con flag `--vulkan`, commit minimo PreonStar `feat/bcq` P9+ o `main`. No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato BCQ propietario.
- Latencia y throughput: 93-103 t/s en decodificacion plana y 135-143 t/s con MTP d5/m1 (burst frio 107.8 t/s); 71.5 t/s con contexto de 123K con QSA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-abliterated-BCQ | 35B (A3B) | hasta 192K (BC-250 16 GB) | BCQ short-v3 | Apache 2.0 | PreonStar (Vulkan) |
| Trecto/Qwen4-35B-A3B-BCQ | 35B (A3B) | hasta 192K (BC-250 16 GB) | BCQ short-v3 | no disponible | PreonStar |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B (A3B) | no disponible | safetensors (FP32/FP16) | no disponible | Transformers, vLLM, etc. |
| Qwen/Qwen4-35B-A3B | 35B (A3B) | no disponible | safetensors | no disponible | Transformers, vLLM, etc. |

La version BCQ comparte layout y mezcla de codecs con Trecto/Qwen4-35B-A3B-BCQ, con velocidad equivalente (~93-103 t/s plana, 135-143 t/s con MTP). Frente a las versiones sin cuantizar, ofrece menor huella de VRAM (11.978 GiB) a costa de una perdida de precision medida por KLD (0.2025 en all-32) y de la perdida de portabilidad del formato.

## Limitaciones y advertencias

- Modelo abliterated (uncensored) con rechazos reducidos: no debe exponerse directamente a usuarios finales sin una capa de moderacion propia.
- Riesgo de alucinacion inherente a modelos de lenguaje; la cuantizacion a 2.670 bpw media en expertos introduce perdida de precision adicional (KLD all-32 0.2025, top-1 agree 86.9%).
- El rendimiento multilingue cae notablemente en el dominio multilingual (top-1 79.9%), y el modelo solo soporta ingles y chino oficialmente.
- El formato BCQ no es estandar y solo funciona con PreonStar `p36` en commits recientes (`feat/bcq` P9+), lo que impide su uso con runtimes habituales.
- La licencia es Apache 2.0 segun los metadatos, pero no se detallan restricciones adicionales del modelo base abliterated en la informacion disponible.
- La cuantizacion es especifica para la BC-250 de 16 GB; no hay datos de rendimiento ni compatibilidad garantizada en otras GPU.
- El modelo depende de tablas host-mmap de 10.13 GiB (`ple_ngram.bin`) y 970 MiB (`embed_tokens`), por lo que requiere RAM de sistema suficiente ademas de la VRAM.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K), lo que dificulta la comparacion con modelos de la misma categoria.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-abliterated-BCQ
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Version BCQ sin abliterar: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
