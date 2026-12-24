# thepiratelab/NemoChonk-Nano-95B-A7B-EXL3-Trunk-d7v6

## Resumen

NemoChonk-Nano-95B-A7B-EXL3-Trunk-d7v6 es un paquete de pesos cuantizados en formato EXL3 MUL1 publicado por thepiratelab para el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un transformer MoE multimodal de Mistral AI con 95,2B parámetros totales y 6,7B activos. El paquete actúa como sidecar: contiene 486 tensores del tronco cuantizados con calibración Hessiana más un `draft_lm_head_k3.safetensors` opcional, y depende de los expertos enrutados MXFP4 y las capas BF16 del checkpoint oficial.

Su relevancia es práctica: con 4,68 GiB de pesos cuantizados permite ejecutar el modelo completo, incluida la visión Pixtral Vision y decodificación especulativa MTP, en una o dos RTX 5090 (SM120) usando el runtime vLLM-Moet. El autor reporta 747,9 tok/s con C=1 en configuración de 2× RTX 5090 con TP=2 y 100 % en GPU, o 366,9 tok/s en 1× RTX 5090 con descarga híbrida a RAM, con una divergencia KL de 0,0067–0,0081 frente al checkpoint BF16 oficial sobre 4.782 tokens de validación.

La ficha describe una publicación comunitaria con 0 descargas y 0 likes: no dispone de model card de Mistral para el modelo base ni de resultados de benchmarks públicos comparables, por lo que varios campos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tronco de texto con expertos enrutados MXFP4 + torre de visión Pixtral Vision de 30 capas y patch merger); soporta decodificacion especulativa MTP |
| Parametros totales | 95,2 B (segun la model card; recuento sin verificar) |
| Parametros activos | 6,7 B (segun la model card; recuento sin verificar) |
| Longitud de contexto | No disponible como valor nominal; el autor reporta NIAH PASS hasta 252K en FP8 KV, 268,7K con trellis-kv y 1M con Cold-RAM UVA en 1× RTX 5090 |
| Tipos de cuantizacion | EXL3 MUL1 con K=7 bpw (tronco de texto), K=6 bpw (Pixtral Vision, lm_head y MTP), K=3 bpw (draft lm_head opcional); expertos enrutados en MXFP4 nativo y capas BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (paquete sidecar de 4,68 GiB con draft head; 486 tensores de tronco + `draft_lm_head_k3.safetensors`) |

## Arquitectura y entrenamiento

El paquete cuantiza solo una parte del modelo base: el checkpoint oficial `mistralai/NemoChonk-Nano-95B-A7B-Preview` aporta los expertos enrutados en MXFP4 nativo (46,22 GiB), las capas BF16 (gate del MoE, `routed_expert_down/up`, normas, convoluciones, beta/decay) y los embeddings. Sobre esa base, thepiratelab aplica cuantización EXL3 MUL1 con asignación de bits por bloques alineados a 128×128, de modo que el pack es idéntico para TP=1 y TP=2. La calibración usa Hessianos exactos `H = X^T X` sobre 282 grupos de activaciones de entrada, capturados a partir de 150.375 tokens mixtos de texto e imagen y 73.728 parches de visión Pixtral del checkpoint BF16 oficial.

La asignación de bits es discriminatoria: 264 lineales del tronco de texto (incluyendo GDP, DSA con indexador, expertos compartidos y FFN densos) van a K=7 bpw con error proxy medio de 0,000015; 222 lineales de Pixtral Vision, `lm_head` objetivo y MTP denso van a K=6 bpw con error proxy medio de 0,000024; y el `draft_lm_head_k3.safetensors` opcional (289 MiB) usa K=3 bpw con coseno de 0,9871 y error proxy de 0,00357, pensado para MTP con rechazo de muestreo matemáticamente sin pérdida respecto a la distribución del token objetivo. No se documentan datos de entrenamiento adicionales ni etapas de RLHF o DPO: es un trabajo de cuantización y postprocesado, no un fine-tuning con datos nuevos.

## Capacidades

- Generación de texto y razonamiento en un MoE de 95,2B con 6,7B activos.
- Comprensión de imagen con Pixtral Vision (30 capas, patch merger y adaptador), incluido OCR: el autor reporta PASS en OCR con Pixtral Vision.
- Tool calling al estilo Mistral: el autor reporta PASS en la prueba de tool calling de Mistral.
- Decodificación especulativa MTP con draft head K=3 opcional, detectada automáticamente por los launchers `nemochonk-nano-r6`.
- Razonamiento matemático medido: GSM8K-100 con 98–99 aciertos frente a 99 del BF16 oficial.
- Contexto largo con NIAH: 3/3 en FP8 hasta 252K, PASS en 268,7K con `trellis-kv` V2 y PASS en 1M con Cold-RAM UVA.
- Multimodalidad texto+imagen en el mismo forward pass.

## Casos de uso

- Inferencia local de un MoE de 95B en dos RTX 5090: el pack de 4,68 GiB más los expertos MXFP4 permite servir el modelo al 100 % en GPU con TP=2 a 747,9 tok/s C=1 (600 W OC) o 698,2 tok/s (400 W stock), y 1.253,2 tok/s con concurrencia C=8.
- Despliegue en una única RTX 5090 con modo híbrido MoET: con 32 GB de VRAM y al menos 64 GB de RAM AVX-512, el runtime descarga expertos a RAM por UVA y sostiene 366,9 tok/s (600 W OC) o 348,5 tok/s (400 W stock), lo que permite ofrecer el modelo a un usuario individual en una estación de trabajo.
- Procesamiento documental con OCR y visión: la torre Pixtral Vision está incluida en el pack (K=6 bpw) y el autor reporta PASS en OCR, por lo que se puede usar para extracción de texto de facturas, formularios o capturas en pipelines por lotes.
- Atención al cliente con contexto largo: los 293K de VRAM FP8, 546K con `trellis-kv` V2 y 1,38M en Cold-RAM UVA, con NIAH PASS hasta 268,7K y 1M respectivamente, permiten conversaciones multi-turno con historiales muy extensos o análisis de corpus completos.
- Agentes con tool calling: el runtime vLLM-Moet y la compatibilidad declarada con tool calling de Mistral permiten construir agentes que invocan funciones y encadenan varios pasos en un bucle autónomo.
- Razonamiento matemático y verificación en producción: GSM8K-100 en 98–99 sobre 100 con 1.329 tok/s agregados a C=8 en 2× 5090 es suficiente para resolución de problemas en línea con latencia interactiva.
- Servicio de alto rendimiento con vLLM-Moet: el prefilling en frío alcanza 17,5K tok/s con contexto de 48K en 2× RTX 5090, adecuado para resúmenes y RAG sobre documentos largos.
- Evaluación comparativa de cuantizaciones: con divergencia KL de 0,0067–0,0081 y acuerdo top-1 del 97,2–97,5 % frente al BF16 oficial sobre 4.782 tokens, el pack sirve como referencia reproducible para medir el impacto de EXL3 y de `trellis-kv` V2 en un MoE grande.

## Benchmarks y rendimiento

| Metrica | BF16 oficial (4× 5090) | Este pack (2× / 1× 5090) |
|---|---:|---:|
| Divergencia KL (4.782 tokens de validacion) | 0,00000 (ref.) | 0,00670–0,00679 (FP8 KV) / 0,00808 (trellis-kv V2 4 bits) |
| Acuerdo top-1 | 100,0 % | 97,22–97,53 % (FP8 KV) / 97,16 % (trellis-kv V2) |
| GSM8K-100 | 99 / 100 (99,0 %) | 98–99 / 100 |
| NIAH (531K en VRAM / 1M en Cold-RAM) | PASS | 3/3 FP8 hasta 252K PASS; 268,7K trellis-kv PASS; 1M Cold-RAM PASS |
| OCR Pixtral Vision y tool calling Mistral | PASS | PASS |
| AA Intelligence Index v5.0.2 (modelo base) | 35,7 | No disponible de forma independiente |

## Requisitos de hardware

- VRAM para el pack cuantizado: 4,68 GiB de sidecar más los expertos MXFP4 nativos (46,22 GiB) y las capas BF16; en 2× RTX 5090 (64 GB, TP=2) el autor reporta 293K de VRAM con FP8 KV y 546K con `trellis-kv` V2.
- Configuración de 2× RTX 5090 (SM120): 747,9 tok/s C=1 a 600 W OC y 698,2 tok/s a 400 W stock, 1.253,2 tok/s a C=8 y prefilling en frío de 17,5K tok/s a 48K.
- Configuración de 1× RTX 5090 (32 GB) + ≥64 GB de RAM AVX-512 en modo MoET híbrido: 366,9 tok/s a 600 W OC, 348,5 tok/s (mejor 374,3) a 400 W stock; 531K de VRAM GPU con 336,3 tok/s y Cold-RAM UVA de 1,09M con 1M NIAH PASS.
- GPU recomendadas: RTX 5090 (SM120) exclusivamente, según los tags `sm120` y `rtx-5090`; no hay datos de compatibilidad con A100, H100 u otras generaciones.
- No cabe en GPU de consumo de gama media: requiere SM120 y al menos 32 GB de VRAM en configuración híbrida.
- Opciones de despliegue: vLLM-Moet (`ghcr.io/kacper-daftcode/vllm-moet:nemochonk-nano-r6`), con 135 cubins SASS directos `cubit` SM120 (`ol1_k6`, `fe2r48`, `fe2`, `k7_splitk`) y kernels de draft `fe2_k3_m{8,16}_k3072_sk1_wk8` a 102,7 µs por llamada en TP=2, con −100 MiB de VRAM frente a k4.
- No disponible: requisitos para vLLM estándar, llama.cpp, Ollama o TGI, así como latencia p95 y consumo térmico detallado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-EXL3-Trunk-d7v6 (este pack) | 95,2 B totales / 6,7 B activos | NIAH PASS hasta 268,7K (trellis-kv) y 1M (Cold-RAM) | GSM8K-100: 98–99; KL 0,0067–0,0081 frente al base | Apache 2.0 | Hugging Face, 0 descargas; requiere vLLM-Moet y SM120 |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (modelo base) | 95,2 B totales / 6,7 B activos | No disponible en la informacion proporcionada | AA Intelligence Index v5.0.2 = 35,7; GSM8K-100 = 99 | Apache 2.0 | Hugging Face, checkpoint oficial BF16 |
| Otras cuantizaciones del mismo base | No disponible | No disponible | No disponible | Apache 2.0 | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- El paquete es un sidecar, no un modelo autocontenido: requiere descargar y montar `mistralai/NemoChonk-Nano-95B-A7B-Preview` (expertos MXFP4 y capas BF16) junto al pack.
- Depende del runtime vLLM-Moet y de cubins SASS específicos de SM120; no funciona con vLLM estándar ni con GPU de generaciones anteriores salvo que se añadan kernels equivalentes.
- Divergencia no nula frente al BF16 oficial: KL de 0,0067–0,0081 y acuerdo top-1 del 97,2–97,5 %, lo que puede alterar decisiones de generación en tareas sensibles.
- El draft head K=3 es opcional y puede no estar presente en todos los despliegues; los recuentos de parámetros no están verificados.
- La licencia Apache 2.0 del pack no sustituye a la del modelo base; conviene comprobar la del checkpoint de Mistral AI antes de un uso comercial.
- Modelo publicado hace pocos días (18–21 de diciembre de 2026) con 0 descargas y 0 likes: no hay validación independiente de los números reportados por el autor.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera de los escenarios medidos (OCR, tool calling, GSM8K, NIAH).
- Riesgo de alucinación no cuantificado: no hay evaluación de veracidad ni de tasas de falsos positivos en tareas abiertas.
- El modo Cold-RAM UVA (hasta 1M de contexto) requiere ≥64 GB de RAM AVX-512 y tiene un throughput muy inferior al modo 100 % GPU.

## Enlaces

- Hugging Face: https://huggingface.co/thepiratelab/NemoChonk-Nano-95B-A7B-EXL3-Trunk-d7v6
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime vLLM-Moet: https://github.com/kacper-daftcode/vLLM-Moet
- Receta 2× RTX 5090: https://github.com/kacper-daftcode/vLLM-Moet/blob/main/recipes/nemochonk-nano-2x5090.md
- Receta 1× RTX 5090: https://github.com/kacper-daftcode/vLLM-Moet/blob/main/recipes/nemochonk-nano-1x5090.md
- Imagen de contenedor: ghcr.io/kacper-daftcode/vllm-moet:nemochonk-nano-r6
