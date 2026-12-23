# nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-B22

## Resumen

Muse-Glimmer-1.5-30B-B-Line-Mix-B22 es una cuantizacion de precision mixta del modelo base `meta-models/Muse-Glimmer-1.5-30B` (Meta Superintelligence Labs), publicada por el usuario `nxtlvltech` bajo licencia Apache-2.0. El pack ocupa 21,822 GB con un promedio de 6,268 bits por peso y esta optimizado para GPUs Intel Arc Pro B70 mediante el runtime B-Line, un fork modificado de Xenithium.

El modelo combina tensores `Q5_K` (156) y `Q8_0` (262) con un imatrix publico de cinco dominios (codigo, matematicas, chat, prosa y tool-calling), manteniendo embeddings, `lm_head`, atencion y layer norms en mayor precision. La verificacion de integridad cubre 418 modulos con SHA-256 y cadena de hash de decodificacion completa.

Su relevancia radica en que ofrece un equilibrio entre calidad y tamano para despliegue en hardware Intel Arc, con metricas de velocidad especificas para ese ecosistema (prefill de 686,8 tok/s a 4K en una B70) y soporte de contexto largo mediante KV cache cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 30B; el pack es una cuantizacion) |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo); el pack documenta escenarios de hasta 1M con KV cuantizada |
| Tipos de cuantizacion | Precision mixta: `Q5_K`, `Q8_0`, `Q6_K`, `Q4_K`, `int4_asym_g32`; promedio 6,268 bits/peso |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible explicitamente (tensores cuantizados compatibles con B-Line/Xenithium; tamano del repo 21,9 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `Muse-Glimmer-1.5-30B` en la informacion proporcionada. El pack documenta que el modelo base incluye un vision tower ViT-G/14 de 50 capas (publicado aparte como `Vision-Q8`, 2,05 GB) y que la atencion usa una mezcla de capas sliding y global (39 sliding + 13 global segun la documentacion de KV cache).

El proceso de cuantizacion se realizo con `bline-quant` usando exclusivamente datos publicos de calibracion: un imatrix de cinco dominios con 80 x 512 = 40.960 tokens. La receta aplica precision mixta consciente de componentes: embeddings, `lm_head` y atencion en `Q8_0`/`Q6_K`, capas MLP/FFN en `Q5_K`/`Q4_K`/`int4_asym_g32` ponderadas por imatrix, y layer norms exactas en BF16. Cada shard cuantizado se verifico con hash (`q_sha256`) y re-decuantizacion desde disco (`dec_sha256`) antes de generar `SHA256SUMS`. No se documenta entrenamiento adicional (fine-tuning) sobre el modelo base.

## Capacidades

- Generacion de texto y razonamiento (el pack reporta evaluaciones en GSM8K con 20 prompts held-out).
- Capacidades de vision mediante el pack separado `Vision-Q8` (ViT-G/14 de 50 capas), con 22/22 en Q&A visual segun el autor.
- Tool calling: el imatrix de calibracion incluye un dominio especifico de tool-calling.
- Code editing mediante `--copy-lookup 1` (lookup de copia sin perdida, 0,00 GiB de VRAM adicional).
- Contexto largo: escenarios documentados de 128K y hasta 1M tokens con KV int8/int4.
- Decodificacion especulativa con el drafter `DBlaze-P7` (DFlash-2, entrenado on-policy con temp=1.0 en VRAM de Intel B70).
- Multiusuario: `--slots 8` con hasta 8 x 1M tokens vivos en 48,4 GiB (2x B70).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servidor de inferencia en Intel Arc Pro B70: el pack esta calibrado y verificado para B-Line sobre B70, con 686,8 tok/s de prefill a 4K y 12,5-13,3 tok/s en decodificacion plana (30,9 tok/s con DFlash-2 D7), lo que permite desplegar un endpoint compatible con OpenAI SSE streaming.
- Atencion al cliente multi-turno con contexto largo: con KV int4 la cache de 128K ocupa unos 526 MB por usuario, permitiendo conversaciones largas con historial extenso en una sola GPU.
- Edicion de codigo asistida: el modo `--copy-lookup 1` alcanza 1.165-1.781 tok/s en tareas de edicion de codigo sin consumo adicional de VRAM, adecuado para pipelines de refactorizacion.
- Procesamiento multiusuario concurrente: con `--slots 8` el motor reporta 507,8 tok/s agregados a 8K de contexto en 2x B70, util para servicios compartidos por equipos.
- Razonamiento matematico y Q&A: las evaluaciones GSM8K held-out y el modo greedy (193,9-200,2 tok/s en una B70 via HTTP) lo hacen viable para asistentes de resolucion de problemas.
- Analisis de imagenes: con `--vision 1` (64 ms en GPU) o `--vision-cpu 1` (0 GB de VRAM) se puede integrar en flujos de inspeccion visual sin penalizar la decodificacion de texto (0,0% de caida reportada).
- Despliegue en entornos con VRAM limitada: la variante hermana `IQ4-XS` (14,83 GB) esta pensada para Arc Pro B60 de 24 GB, aunque este pack Mix-B22 requiere el presupuesto completo de 21,9 GB.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL vs Q8_0 (87-ctx / 696-pos) | 0,00196 (-62% frente a B70-Max 0,0051) |
| KL vs BF16 | 0,00189 (top-1 97,8%, greedy 10/10, exact-48 60%) |
| Weight SQNR vs BF16 | 39,21 dB (imatrix-weighted: 39,92 dB) |
| Prefill 1x B70 (4K) | 686,8 tok/s (0 faults) |
| Decode 1x B70 (Plain / DFlash-2 D7) | 12,5-13,3 / 30,9 tok/s (6,30 tok/step) |
| B-Line + DBlaze (tw15, K=15), temp=1.0 | 164,7 / 243,6 / 317,9 tok/s (1x/2x/4x B70, mediana) |
| B-Line + DBlaze (HTTP, greedy) | 193,9-200,2 / 294,8-298,9 / 399,4 tok/s (1x/2x/4x B70) |
| Direct CLI 256 tok (greedy) | 385,3 (pico 524) en 2x B70; 471,9 (pico 683) en 4x B70 |
| Multi-user `--slots 8`, temp=1.0 | 507,8 (8K) / 323,1 (128K) en 2x B70; 277,4 agregado en 4x B70 |
| Copy lookup (`--copy-lookup 1`) | 1.165 / 1.781 tok/s (temp=1.0 / 0.0), 33,2 tok/step |
| Vision (`--vision 1` / `--vision-cpu 1`) | 64 ms / 0 GB; 22/22 Q&A visual; 0,0% caida de decode |
| KV cache 128K por usuario | ~965 MB (int8) / ~526 MB (int4, -45,5% VRAM) |

Los datos de velocidad corresponden al runtime B-Line v1.4.0-rc1 sobre Intel Arc Pro B70 y a una configuracion especifica (QAT INT4 de Meta repackado para el path XMX oneDNN INT8xINT4, KV rotada int4 y drafter DBlaze-P7). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack pesa 21,822 GB en disco; con overhead de runtime y KV cache, se necesita una GPU de al menos 24 GB para el modelo solo (los 48,4 GiB para 8 slots x 1M se reparten en 2x B70).
- GPU recomendadas: Intel Arc Pro B70 (objetivo principal, validado con 0 faults); Arc Pro B60 de 24 GB solo con la variante `IQ4-XS` (14,83 GB).
- Cabe en consumer GPU: no disponible; el pack esta orientado a GPUs Intel Arc Pro, no se documenta compatibilidad con GPUs de consumo.
- Opciones de despliegue: B-Line (fork de Xenithium) mediante `xenithium-muse-engine --model ./muse-mix-b22 --context 32768 --kv int8`; servidor HTTP con streaming OpenAI SSE; modo CLI directo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: prefill 686,8 tok/s (4K, 1x B70); decode plano 12,5-13,3 tok/s; con DFlash-2 D7 30,9 tok/s; con DBlaze y decodificacion especulativa hasta 193,9-200,2 tok/s en greedy (1x B70) y 471,9 tok/s en CLI directo (4x B70).

## Comparativa con modelos similares

| Pack | Tamano | Precision | KL vs BF16 | Rol |
|---|---:|---|---:|---|
| Mix-B22 (este) | 21,85 GB | `Q8_0`/`Q5_K` | 0,00189 | Mayor precision de la coleccion |
| Mix-A18 | 18,19 GB | `Q8_0`/`Q6_K`/`Q4_K` | 0,00823 | Equilibrio calidad/tamano |
| W4-g32 | 16,13 GB | group-32 4-bit | no disponible | Base para overlay XMX QAT |
| IQ4-XS | 14,83 GB | 4-bit ajustado | no disponible | Menor huella (Arc Pro B60 24 GB) |
| Vision-Q8 | 2,05 GB | Q8 | no disponible | Encoder ViT-G/14 de 50 capas |
| DBlaze-P7 | 5,20 GB | no disponible | no disponible | Drafter DFlash-2 on-policy |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una cuantizacion del modelo base, hereda los sesgos de `Muse-Glimmer-1.5-30B`, no documentados aqui.
- Riesgo de alucinacion: no evaluado en la informacion disponible; las metricas publicadas son de fidelidad de cuantizacion (KL, SQNR) y velocidad, no de veracidad.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; el contexto de ejemplo es 32.768 tokens y los escenarios de 1M dependen de KV cuantizada y configuracion especifica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el runtime B-Line es un fork de Xenithium (tambien Apache-2.0) y el modelo base pertenece a Meta Superintelligence Labs; conviene revisar las condiciones del modelo base.
- Caveats para produccion: los datos de rendimiento provienen de un runtime en estado release candidate (v1.4.0-rc1) y de configuraciones muy concretas (QAT INT4 repackado, KV int4, drafter DBlaze); el soporte de herramientas de terceros (vLLM, llama.cpp, Ollama) no esta documentado. El pack exige verificar `SHA256SUMS` antes de usar y depende de hardware Intel Arc Pro especifico.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-B22
- Repositorio del runtime B-Line (v1.4.0-rc1): https://github.com/nxtlvlyt/b-line/releases/tag/v1.4.0-rc1
- Pack Mix-A18: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-A18
- Pack W4-g32: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-W4-g32
- Pack IQ4-XS: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-IQ4-XS
- Pack Vision-Q8: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Vision-Q8
- Drafter DBlaze-P7: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P7
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; no verificado en la busqueda)
