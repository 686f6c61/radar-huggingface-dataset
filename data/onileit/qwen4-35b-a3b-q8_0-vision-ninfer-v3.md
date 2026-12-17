# OnileIT/Qwen4-35B-A3B-Q8_0-Vision-NInfer-v3

## Resumen

Qwen4-35B-A3B-Q8_0-Vision-NInfer-v3 es un artefacto de inferencia cuantizado en Q8_0 del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, publicado por el usuario OnileIT. El artefacto está empaquetado en el formato propietario `.ninfer` de NInfer v3 e incluye en un único fichero el modelo de texto, la torre de visión, el bloque MTP (multi-token prediction) y una tabla de n-gramas embebida.

Su relevancia radica en que es la única receta Qwen4 que soporta tensor parallelism mediante bancos de expertos en formato GGUF Q8_0, lo que permite servir el modelo en dos GPUs de 24 GB o más con un rendimiento medido de ~220 tokens/s en decodificación y ~8.000 tokens/s en prefill de 100K sobre 2× RTX 5090. El modelo base está bajo licencia Apache 2.0 y el artefacto ocupa 60,1 GB en disco, con 38,2 GiB de pesos residentes en memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con Gated DeltaNet, Vision tower y bloque MTP |
| Parametros totales | 35B (35.000 millones, segun nombre del modelo base) |
| Parametros activos | 3B (3.000 millones, segun nombre del modelo base) |
| Longitud de contexto | Hasta 512K tokens con vision y cache completo; 768K sin flags de cache host/disk; 1M carga pero falla el primer prefill de 16K con la torre residente |
| Tipos de cuantizacion | Q8_0 (expertos enrutados y compartidos, g32, escalas FP16), Q8 (attention, Gated DeltaNet, embeddings, g32), Q6 (output head, g64), BF16/FP32 (norms, routers, hyper-connections, GDN controls), FP8 E4M3 (tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer `.ninfer` (fichero unico autocontenido, 1177 objetos); el modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos, que incorpora capas de atención estándar junto con capas Gated DeltaNet (GDN), una variante de atención lineal con estado recurrente que reduce el coste de contexto largo. El artefacto añade una torre de visión propia del checkpoint (profundidad 27, hidden 1152, patch 16, `out_hidden_size` 2048, 335 tensores en BF16) y un bloque MTP para decodificación especulativa con draft de 2 tokens.

La cuantización se realiza con la receta `qwen3_8_flash_next_q8` directamente desde los safetensors BF16 oficiales. Los 164 matrices de expertos (enrutados y compartidos) se almacenan en bloques GGML Q8_0 con escala FP16 y grupo 32, en disposición expert-major para permitir tensor parallelism. La tabla de n-gramas embebida contiene 160.003.584 filas × 128 en FP8 E4M3 con escalas FP16 por fila. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo multimodal (image-text-to-text).
- Comprensión de imágenes mediante la torre de visión residente en dispositivo (verificado con una imagen generada: descripción de formas y colores en 0,3 s).
- Generación de código: HumanEval pass@1 de 86,6 en la configuración medida.
- Razonamiento matemático: GSM8K 5-shot de 85,0.
- Seguimiento de instrucciones: IFEval 0-shot strict de 57,7.
- Decodificación especulativa mediante bloque MTP con draft de 2 tokens y modo adaptativo (`--adaptive-mtp`).
- Soporte de tensor parallelism con transporte automático y reparto configurable (`--tensor-split`).
- Atención con contexto largo: pool KV de 524.288 tokens (4 slots × 131.072) con caché en disco opcional de 300 GiB.
- Prefill acelerado con kernel rápido, chunk de 8192 y cuBLAS.
- Compatible con endpoints (`endpoints_compatible`).
- Capacidades de tool calling y agentes: no disponibles explícitamente en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su pool KV de 524.288 tokens y su capacidad de prefill de ~8.000 tokens/s a 100K, lo que permite procesar historiales extensos sin penalización severa.
- Generación de código en producción: con HumanEval pass@1 de 86,6 y throughput de ~220 tokens/s en decodificación, es adecuado para asistentes de código en IDE o pipelines de CI/CD que requieran generación rápida de parches y tests.
- Análisis de documentos con imágenes: la torre de visión residente permite procesar capturas de pantalla, diagramas o documentos escaneados junto con texto, con respuesta verificada en 0,3 s para tareas simples.
- Razonamiento matemático asistido: GSM8K de 85,0 lo hace viable para tutores o validadores de problemas aritméticos en entornos educativos o de análisis financiero.
- Agentes multi-paso con prompts largos: el prefill de 100K a ~8.000 tokens/s y la decodificación especulativa con MTP reducen la latencia en flujos agénticos que acumulan contexto de herramientas y observaciones.
- Despliegue en infraestructura de 2× RTX 5090: el consumo de ~305 W por GPU en decodificación y 38,2 GiB de pesos residentes permiten servir el modelo en estaciones de trabajo con dos GPUs consumer de gama alta, sin necesidad de A100/H100.
- Procesamiento por lotes con caché en disco: el pool KV de 524.288 tokens y la caché en disco de 300 GiB con restauración permiten reutilizar contextos entre sesiones en cargas de trabajo repetitivas.

## Benchmarks y rendimiento

Calidad (lm-evaluation-harness, local-completions, greedy; 5-shot MMLU-Pro y GSM8K, 0-shot IFEval y HumanEval; 100 preguntas por asignatura de MMLU-Pro, 1.400 en total):

| Tarea | Qwen4-35B-A3B Q8_0 | Qwen3.8-27B IQ3_S |
|---|---:|---:|
| MMLU-Pro (5-shot) | 68,1 | 61,6 |
| GSM8K (5-shot, flexible) | 85,0 | 90,0 |
| IFEval (0-shot, instruction strict) | 57,7 | 58,9 |
| HumanEval (pass@1) | 86,6 | 70,7 |

Velocidad y energía (cada modelo en su mejor perfil, mismo nodo):

| Metrica | Qwen4-35B-A3B | Qwen3.8-27B | Delta |
|---|---:|---:|---:|
| Decode | 227 t/s | 191 t/s | +19% |
| Prefill 16K | 7.854 t/s | 4.559 t/s | +72% |
| Prefill 100K | 8.083 t/s | 4.302 t/s | +88% |
| Potencia en decode | 479 W | 891 W | −46% |
| Pool KV | 524.288 | 1.507.328 | −65% |
| Pesos residentes | 38,2 GiB | 12,7 GiB | 3,0× |

Medido en 2× RTX 5090 con tensor parallel, sin P2P, PCIe Gen5 x8, KV `rk8v4`, visión residente, MTP draft 2.

## Requisitos de hardware

- VRAM estimada: 38,2 GiB de pesos residentes con la torre de visión; 60,1 GB en disco.
- GPUs recomendadas: 2× RTX 5090 (verificado). El autor indica que se necesitan 2 GPUs de 24 GB o más en modo tensor parallel (`--devices 1,0 --tensor-parallel`).
- Cabe en consumer GPU: sí, en 2× RTX 5090 con CUDA 13.1 para `sm_120`.
- Opciones de despliegue: NInfer-all (no stock NInfer), verificado en `2026-12-03.2` (commit `799b3c74`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: load de 12–23 s; decode ~220 t/s (228 t/s mejor config); prefill 16K ~7,0–7,5k t/s; prefill 100K ~8,0k t/s; ~305 W por GPU en decode.
- Contexto: 512K pool sirve con visión y cache completo; 768K sirve sin flags de cache host/disk; 1M carga pero el primer prefill de 16K agota memoria con la torre residente.
- Requisito de visión: `--vision-residency resident` obligatorio; `cpu` y `overlay` son rechazados para esta familia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B Q8_0 (NInfer v3) | 35B totales / 3B activos | 512K (con visión) | 68,1 | 86,6 | Apache 2.0 | Artefacto NInfer en HF |
| Qwen3.8-27B IQ3_S | 27B (no disponible si MoE) | 1.507.328 tokens KV | 61,6 | 70,7 | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Apache 2.0 | HF safetensors |

El autor posiciona este artefacto como mejor opción para trabajo agéntico (prompts largos, código, tool calls) frente a Qwen3.8-27B por su mayor throughput de prompt, velocidad de generación y puntuaciones de conocimiento y código, a cambio de 3× más VRAM y la mitad de contexto. Para contextos de 1M tokens o cuando se necesita preservar VRAM, Qwen3.8-27B es la alternativa más segura.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad o alucinación; el modelo base no documenta tasas.
- Limitaciones de contexto: 1M tokens carga pero el primer prefill de 16K agota memoria con la torre de visión residente; el pool KV efectivo con visión es de 524.288 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el artefacto depende de NInfer-all (verificar licencia de la herramienta de inferencia).
- Caveat de producción: requiere NInfer-all (no stock NInfer); el formato `.ninfer` no es compatible con vLLM, llama.cpp, Ollama ni TGI. Requiere CUDA 13.1 para `sm_120` (RTX 5090).
- La torre de visión debe residir en dispositivo; los modos `cpu` y `overlay` se rechazan.
- El autor advierte que los benchmarks de chat endpoint pueden subestimar a Qwen3.8-27B porque el razonamiento consume el presupuesto de generación y `content` vuelve vacío; las comparativas se hicieron con `/v1/completions`.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- El modelo base Qwen4-35B-A3B no tiene información pública sobre dataset, tokens de entrenamiento ni método de alineación en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/OnileIT/Qwen4-35B-A3B-Q8_0-Vision-NInfer-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
