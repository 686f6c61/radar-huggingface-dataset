# SergiioB/Qwen4-35B-A3B-XeBit3

## Resumen

Qwen4-35B-A3B-XeBit3 es una cuantización de 3 bits del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario SergiioB bajo licencia Apache 2.0. Se trata de un checkpoint de tipo Mixture of Experts (MoE) con 256 expertos enrutados y top-8 activación, pensado específicamente para su ejecución nativa en GPUs Intel Arc Xe2 (Battlemage) mediante el runtime propio del autor, xe-serve. El modelo base combina capas de atención lineal Gated DeltaNet con capas de atención dispersa QSA en una arquitectura híbrida de 40 capas.

La relevancia de esta ficha radica en que es una cuantización "day-0" de un modelo recién publicado, con un esquema de compresión agresivo (3 bits para los expertos MoE y 4 bits para las proyecciones sensibles) que busca minimizar el uso de VRAM en tarjetas Intel Arc de 24-32 GB. El checkpoint ocupa 16,24 GiB en safetensors, a los que se suma una tabla n-gram de 20,80 GB que reside en RAM del host, lo que permite mantener la huella de VRAM en el rango de 10-18 GiB.

El modelo se distribuye en tres niveles de fidelidad (XeBit4, XeBit3.6m y XeBit3), siendo esta la variante de menor huella de VRAM. Está empaquetado en formato safetensors con cuantización GPTQ-G16 y rotación Hadamard, y requiere el runtime xe-serve para su correcta interpretación, ya que el empaquetado int32 de los pesos de baja precisión hace que el contador de parámetros del Hub no refleje el tamaño lógico real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 de atención lineal Gated DeltaNet + 10 de atención dispersa QSA), 256 expertos top-8, Hyper-Connections de 4 flujos, cabeza MTP híbrida de 1 capa |
| Parametros totales | 35B lógicos (5.343.028.387 elementos en safetensors por empaquetado int32; el modelo base declara 35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos por token, según nomenclatura del modelo base) |
| Longitud de contexto | Hasta 128K (benchmarking 0K-128K en curso según el autor) |
| Tipos de cuantizacion | GPTQ-G16 (group_size=16), XeBit3: 3 bits en expertos MoE (gate_up y down) y MTP MoE; 4 bits en GDN, QSA, shared expert y lm_head_draft; 16 bits en HC en disco (INT8 VNNI en runtime por defecto) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (5 shards) + tabla n-gram en formato binario ngram_int8_row128.bin |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas que alterna 30 capas de atención lineal Gated DeltaNet con 10 capas de atención dispersa QSA (una cada cuatro capas). Incorpora un MoE de 256 expertos con activación top-8, con moe_intermediate_size=512 y shared_expert_intermediate_size=512. Además, incluye Hyper-Connections de 4 flujos (hc_count=4, hc_lowrank=256), una tabla PLE n-gram en la capa 1 y una cabeza MTP (Multi-Token Prediction) híbrida nativa de 1 capa con convención grouped_2048 y pos_shift=1.

La cuantización XeBit3 aplica GPTQ-G16 con rotación Hadamard automática sin permutación (HadAutoNoPerm, had_block=128, had_seed=101) y verificación fail-closed del hash de signos de Hadamard para K en {256, 512, 2048, 4096, 8192}. La asignación de bits es compacta: los 256 expertos enrutados y los pesos MTP MoE se comprimen a 3 bits, mientras que las proyecciones sensibles (Gated DeltaNet, QSA, shared expert) se mantienen a 4 bits y las Hyper-Connections a 16 bits en disco. En tiempo de carga, xe-serve cuantiza las proyecciones HC y lm_head a INT8 VNNI por filas por defecto. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 128K tokens.
- Capacidades de código, respaldadas por los benchmarks de perplejidad sobre código reportados por el autor (Code PPL de 2,4182 frente a 2,1167 del BF16).
- Decodificación especulativa nativa mediante la cabeza MTP (opciones --mtp-k 1 y --mtp-k 2).
- Servicio compatible con OpenAI con batching continuo (--serve --max-concurrent 8).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en GPUs Intel Arc de 24-32 GB: el checkpoint está diseñado para caber en tarjetas Arc Pro B70 con una huella de VRAM de 10-18 GiB, gracias a la tabla n-gram residente en RAM del host (se recomiendan 32 GB de RAM, 64 GB para mayor comodidad).
- Despliegue en configuraciones multi-GPU: soporta escalado con --tp 2 en dos tarjetas Arc Pro B70, lo que permite repartir el modelo y aumentar el throughput.
- Servicio de API compatible con OpenAI: mediante xe-serve con --serve y batching continuo, se puede exponer el modelo como endpoint para aplicaciones existentes que consuman la API de OpenAI.
- Generación de código asistida: los benchmarks de perplejidad sobre código (Code PPL 2,4182) sugieren un comportamiento razonable en tareas de programación, adecuado para autocompletado y generación en entornos de desarrollo.
- Procesamiento de contexto largo: con ventana de hasta 128K tokens, es adecuado para tareas de resumen de documentos extensos, análisis de repositorios de código o conversaciones con historial prolongado, siempre que la KV cache quepa en la VRAM disponible.
- Aceleración de la decodificación en producción: el uso de decodificación especulativa MTP (--mtp-k 1 o 2) permite aumentar el throughput en tok/s, útil en servicios con alta concurrencia.
- Experimentación e investigación en cuantización: el checkpoint incluye un manifiesto SHA-256 de 1.702 tensores y una evaluación de retención de calidad (KL, PPL, Top-1) frente a BF16, lo que facilita estudios reproducibles sobre compresión de MoE.

## Benchmarks y rendimiento

Evaluación de retención de calidad a 40 capas frente a la referencia BF16 (WT2 PPL = 7,3107; Code PPL = 2,1167):

| Nivel | Tamano safetensors | WT2 Mean KL (menor es mejor) | WT2 PPL | WT2 Top-1 | Code Mean KL | Code PPL | Code Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | — | — | 7,3107 | 100% | — | 2,1167 | 100% |
| XeBit4 | 20,08 GiB | 0,0708 | 7,3060 | 88,65% | 0,1375 | 2,2096 | 91,54% |
| XeBit3.6m | 17,49 GiB | 0,1225 | 7,3968 | 86,74% | 0,2036 | 2,3081 | 89,92% |
| XeBit3 (este repo) | 16,24 GiB | 0,1525 | 7,4219 | 84,69% | 0,2573 | 2,4182 | 89,53% |

Rendimiento en vivo (instantánea temprana day-0, Intel Arc Pro B70 de 32 GB, 230 W, muestreo T=1,0, top_p=0,95, top_k=20, prompt de código de 256 tokens, prefill en frío de 8K con --prefill-chunk 2048):

| Configuración | Throughput |
|---|---:|
| 2× B70 con --tp 2 y --mtp-k 1 | 182,8 tok/s |
| Prefill en frío de 8K | 5.794 tok/s |

El autor indica que las curvas completas de contexto 0K-128K y nuevas optimizaciones de kernels están en desarrollo.

## Requisitos de hardware

- VRAM estimada: 10-18 GiB en GPU, según el autor, gracias a que la tabla n-gram de 20,80 GB reside en RAM del host.
- GPU recomendadas: Intel Arc Pro B70 (32 GB, bmg_g31); soporte de 1× o 2× B70 con --tp 2.
- Cabe en GPU de consumo: no disponible para GPUs de consumo; el diseño está orientado a tarjetas Intel Arc de 24-32 GB.
- RAM del host: 32 GB recomendados como mínimo, 64 GB para mayor comodidad.
- Almacenamiento: 35,62 GiB (38,25 GB) en disco en total (safetensors + tabla n-gram).
- Opciones de despliegue: xe-serve (runtime propio del autor, con soporte de servidor compatible con OpenAI, batching continuo y decodificación especulativa MTP). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 182,8 tok/s con 2× B70 y --mtp-k 1; 5.794 tok/s en prefill en frío de 8K (mediciones tempranas sujetas a optimización).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XeBit3 (este repo) | 35B lógicos (A3B) | hasta 128K | 3/4 bits GPTQ-G16 | Apache 2.0 | Hugging Face, requiere xe-serve |
| Qwen4-35B-A3B-XeBit3.6m | 35B lógicos (A3B) | hasta 128K | mixta (3,6 bits efectivos) | Apache 2.0 | Hugging Face, requiere xe-serve |
| Qwen4-35B-A3B-XeBit4 | 35B lógicos (A3B) | hasta 128K | 4 bits GPTQ-G16 | Apache 2.0 | Hugging Face, requiere xe-serve |
| Qwen/Qwen4-35B-A3B (BF16) | 35B lógicos (A3B) | hasta 128K | BF16 | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores o familias en la documentación proporcionada.

## Limitaciones y advertencias

- El contador de parámetros del Hub no refleja el tamaño lógico real: el empaquetado int32 de XeBit3 hace que aparezcan 5.343.028.387 elementos en safetensors, cuando el modelo contiene los pesos completos de 35B-A3B.
- Requiere el runtime xe-serve para su correcta interpretación; no es un checkpoint estándar compatible con vLLM, llama.cpp, Ollama o TGI.
- Dependencia de hardware Intel Xe2 (Battlemage): el soporte nativo de kernels está orientado a GPUs Intel Arc; no se documenta compatibilidad con otras arquitecturas.
- La tabla n-gram de 20,80 GB debe residir en RAM del host; sin suficiente RAM (32 GB mínimo, 64 GB recomendado) el modelo no funcionará correctamente.
- Pérdida de calidad medible frente a BF16: WT2 Top-1 cae al 84,69% y Code Top-1 al 89,53%, con incremento de KL y PPL respecto a la referencia.
- Los benchmarks de rendimiento son una instantánea day-0 y están sujetos a cambios por optimizaciones en curso; las curvas completas de contexto 0K-128K no están publicadas.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar un comportamiento multilingüe sin datos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el runtime deben verificarse por separado.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que indica una validación comunitaria aún inexistente.

## Enlaces

- [Hugging Face: SergiioB/Qwen4-35B-A3B-XeBit3](https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3)
- [Hugging Face: SergiioB/Qwen4-35B-A3B-XeBit4](https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4)
- [Hugging Face: SergiioB/Qwen4-35B-A3B-XeBit3.6m](https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3.6m)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Repositorio xe-serve](https://github.com/SergiioB/xe-serve)
- [Repositorio intel-arc-pro-b70-inference-cookbook](https://github.com/SergiioB/intel-arc-pro-b70-inference-cookbook)
