# YichengXia/Loom-YAM-v4-60M-E51M-A86M-N20B

## Resumen

Loom-YAM-v4-60M-E51M-A86M-N20B es un modelo experimental de generacion de texto de autor individual (YichengXia) que propone una arquitectura hibrida denominada Chunkwise-Recurrent Hybrid Transformer. Combina un tronco Mamba-3 MIMO con atencion joint-softmax sin sink y pesos compartidos en bucle, una coda de cross-attention global con KV compartida (YOCO), embeddings de valor con compuerta por capa, RoPE parcial (25 %) con extension YaRN, y una tabla externa de n-gramas (Engram) respaldada en disco mediante mmap. El modelo tiene 59,78 millones de parametros totales en disco, 51,39 millones efectivos en VRAM y un equivalente compute de 85,86 millones por token.

Su relevancia radica en la eficiencia: se entrena con solo 1,206 mil millones de tokens en una unica TPU v6e-1 (4.600 pasos) y afirma alcanzar recuperacion exacta de tipo passkey al 100 % en zero-shot hasta 7.958 tokens, con una huella de KV cache de 2,0 KiB/token en BF16 y 1,0 KiB/token en FP8. El autor lo presenta como una nueva frontera de Pareto para recall literal de largo alcance con muy poca VRAM.

Es un proyecto de investigacion con 66 descargas y 0 likes en el momento de la consulta, orientado a validar una arquitectura y no a produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido chunkwise-recurrent: tronco Mamba-3 MIMO + atencion joint-softmax sin sink, con bucle de pesos (K = 3 bloques de tronco, 7 bloques de ejecucion), coda YOCO de cross-attention global con KV compartida, RoPE parcial (25 % RoPE / 75 % NoPE) + YaRN (mscale), y tabla Engram externa NF4 en disco |
| Parametros totales | 59.779.848 (59,78 M, segun metadatos del Hub; ~120 MB en BF16) |
| Parametros activos | No es MoE. El autor reporta 51,39 M efectivos residentes en VRAM y 85,86 M de compute activo por token |
| Longitud de contexto | 2.048 tokens nativos; extrapolacion zero-shot a 4.096 / 8.192+ mediante YaRN + mscale |
| Tipos de cuantizacion | BF16 en los pesos publicados; FP8 mencionado para KV cache; NF4_G32 en la tabla Engram externa |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria custom, requiere codigo propio para inferencia; no compatible con transformers, vLLM ni llama.cpp por defecto) |

Datos adicionales: vocabulario de 8.192 tokens (Over-Tokenizer byte-level alineado con Qwen4), KV cache global de 4 grupos MQA compartidos (n_kv_heads = 1, d_h = 128), 2,0 KiB/token en BF16 (16 MiB a 8.192 tokens), estados fijos O(1) de SWA-256 y Mamba-3, y tabla Engram de 20,48 B entradas (Qwen4-derived, ~10,1 GiB) mas embeddings de donante FP16 de 508,6 M (~0,95 GiB), con 0 GiB de VRAM gracias a mmap.

## Arquitectura y entrenamiento

El diseno combina dos familias: un tronco recurrente por bloques (Mamba-3 MIMO con atencion joint-softmax sin sink) aplicado en bucle con pesos atados K = 3 veces, y una coda YOCO de cross-attention global que comparte una unica KV cache entre capas. A eso se suman embeddings de valor con compuerta por capa, RoPE en solo el 25 % de las dimensiones (75 % NoPE) con extension YaRN basada en mscale (sqrt(1/t) = 0,1 ln s + 1, beta_fast = 32, beta_slow = 1) y una memoria externa de n-gramas (Engram) de 20,48 B entradas en NF4_G32, mapeada en disco con mmap para no ocupar VRAM. El vocabulario es un Over-Tokenizer byte-level de 8.192 tokens alineado con Qwen4.

El entrenamiento se realizo en JAX sobre una unica TPU v6e-1: 4.600 pasos de 262.144 tokens por paso, 1,206 mil millones de tokens en total. La mezcla de datos es FinePDFs-Edu (30 %), ClimbMix (25 %), Stack-v2-Edu (25 %), FineMath-4+ (15 %) y Gutenberg (5 %). La model card no menciona fases de RLHF, DPO ni ajuste por preferencias. Las innovaciones tecnicas destacadas por el autor son la baja huella de KV cache, el uso de memmap para la tabla Engram y la extrapolacion YaRN zero-shot desde 2K hasta 8K.

## Capacidades

- Generacion de texto en ingles con foco en recall literal y copia exacta de secuencias largas.
- Recuperacion tipo passkey en zero-shot hasta 7.958 tokens (4x de extrapolacion YaRN) segun el autor.
- Recall asociativo multi-query (MQAR) con distractores, evaluado de 32 a 256 pares.
- Copia verbatim de 64 a 1.024 palabras (hasta 5.204 tokens) con bajas metricas de BPB.
- Extrapolacion de contexto mediante YaRN + mscale desde una ventana nativa de 2.048 tokens.
- Memoria externa de n-gramas (Engram) de 20,48 B entradas para lookup de conocimiento factual, servida desde disco.
- No hay soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; la model card solo declara ingles.

## Casos de uso

- Recuperacion exacta de claves o identificadores en documentos largos: el modelo mantiene recall passkey al 100 % en zero-shot hasta 7.958 tokens con una KV cache de 2 KiB/token, lo que lo hace util para tareas de tipo needle-in-a-haystack en entornos con VRAM limitada.
- Copia literal de fragmentos extensos: su Copy-1024 BPB de 0,013 (frente a 0,443 de SmolLM2-135M) lo hace adecuado para tareas de reescritura fiel, extraccion de citas o transcripcion estructurada dentro de pipelines de datos.
- Prototipado de arquitecturas recurrentes-hibridas: sirve como banco de pruebas para investigadores que quieran validar disenos Mamba-3 + YOCO + YaRN sin necesidad de un cluster, ya que se entrena en una sola TPU v6e-1.
- Investigacion sobre memorias externas n-grama: la tabla Engram de 20,48 B entradas en mmap permite experimentar con recuperacion de conocimiento factual con coste de VRAM nulo.
- Evaluacion de eficiencia de KV cache: con 2,0 KiB/tok en BF16 y 1,0 KiB/tok en FP8 (11,2x menos que SmolLM2-135M) es un candidato para estudiar la frontera de Pareto entre calidad de recall y memoria.
- Baterias de test de razonamiento asociativo in-context: los resultados MQAR hasta 256 pares permiten usarlo como referencia en pruebas de memoria de trabajo a largo plazo.
- Despliegue en dispositivos con SSD y poca RAM/VRAM: el uso de mmap para Engram y la ausencia de precarga obligatoria lo hacen viable en equipos modestos, aunque con latencia dependiente del almacenamiento.

## Benchmarks y rendimiento

Resultados de copia exacta verbatim (Jelassi et al., 2024), con prompts deterministas (seed = 2026) y evaluacion hasta 8.192 tokens. Se reporta BPB (menor es mejor) y precision de copia greedy de 12 palabras tras sembrar 1 palabra (mayor es mejor).

| Modelo | KV cache (BF16) | Tokens de entrenamiento | Copy-64 BPB (W%) | Copy-128 BPB (W%) | Copy-256 BPB (W%) | Copy-512 BPB (W%) | Copy-1024 BPB (W%) |
|---|---|---|---|---|---|---|---|
| Loom-YAM-v4-60M (YaRN + mscale) | 2,0 KiB/tok (1,0 FP8) | 1,2 B | 0,042 (81 %) | 0,017 (90 %) | 0,022 (91 %) | 0,015 (88 %) | 0,013 (89 %) |
| SmolLM2-135M (RoPE nativo 8K) | 22,5 KiB/tok (11,2x) | 2 T (1667x) | 0,060 (77 %) | 0,120 (91 %) | 0,196 (100 %) | 0,288 (56 %) | 0,443 (27 %) |
| RWKV7-Goose-0.1B (RNN) | 0 B/tok | 1 T (833x) | 0,049 (99 %) | 0,124 (20 %) | 0,344 (28 %) | 0,677 (8 %) | 1,048 (4 %) |
| Mamba2-130M-HF (SSM) | 0 B/tok | 300 B (250x) | 0,024 (100 %) | 0,062 (85 %) | 0,209 (56 %) | 0,676 (21 %) | 1,233 (12 %) |
| JugnuLM-110M-R2plus (YaRN x4) | 17,3 KiB/tok (8,6x) | 25 B (21x) | 0,220 (74 %) | 0,380 (46 %) | 0,585 (35 %) | 0,989 (22 %) | 1,250 (34 %) |
| Supra-50M-Base (YaRN x8) | ~12 KiB/tok (6x) | 20 B (17x) | 0,577 (32 %) | 0,742 (14 %) | 1,012 (22 %) | 1,246 (6 %) | 1,501 (5 %) |

Resultados de MQAR: la model card describe una evaluacion 8-way hard con distractores (linea base aleatoria = 12,5 %) en rangos de 32 a 256 pares `key => value`, pero la tabla de resultados queda truncada en la informacion disponible y no se pueden citar cifras concretas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: los pesos residentes son 59,78 M en BF16 (~120 MB), disminuibles a 8 bits (~60 MB). El compute efectivo en VRAM es de 51,39 M. Al KV cache hay que sumar 2,0 KiB/token (BF16) o 1,0 KiB/token (FP8): 16 MiB a 8.192 tokens en BF16.
- La tabla Engram (20,48 B entradas, ~10,1 GiB en NF4_G32) y el embedding donante (508,6 M, ~0,95 GiB en FP16) residen en disco via mmap por defecto, con 0 GiB de VRAM. Es necesaria una unidad SSD con espacio libre de unos 11 GiB.
- Cabe en cualquier GPU consumer actual (RTX 3060 8 GB, RTX 4070, RTX 4090) y en incluso GPU integradas, al ocupar menos de 200 MB de VRAM sin contar estados recurrentes. El cuello de botella real es el almacenamiento y la RAM RSS para la pagina de memoria mapeada.
- Entrenamiento: se realizo en una unica TPU v6e-1 (4.600 pasos), por lo que no requiere GPU de gama alta para reproducir el entrenamiento completo en el plazo indicado, aunque la duracion no se especifica.
- Opciones de despliegue: no hay soporte de vLLM, llama.cpp, Ollama, TGI ni transformers. La model card indica libreria `custom` y el repositorio `xiayicheng3-code/Yet_Another_Model` proporciona runtime en PyTorch y codigo de entrenamiento en JAX/TPU. El despliegue debe hacerse ejecutando el codigo del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Copy-1024 BPB | KV cache BF16 | Licencia |
|---|---|---|---|---|---|
| Loom-YAM-v4-60M | 59,78 M (51,39 M en VRAM) | 2K nativo, 8K con YaRN | 0,013 | 2,0 KiB/tok | Apache 2.0 |
| SmolLM2-135M | 135 M | 8.192 nativo | 0,443 | 22,5 KiB/tok | Apache 2.0 |
| RWKV7-Goose-0.1B | ~0,1 B | Ilimitado (RNN) | 1,048 | 0 B/tok | Apache 2.0 (segun model card del autor; verificar) |
| Mamba2-130M-HF | 130 M | Ilimitado (SSM) | 1,233 | 0 B/tok | Apache 2.0 (verificar) |

Comparado con SmolLM2-135M, Loom-YAM-v4 usa 11,2x menos KV cache y obtiene un BPB de copia 34x menor, aunque con una ventana nativa de 2.048 tokens frente a 8.192 nativos y sin el ecosistema estandar. Frente a RWKV7 y Mamba2, con KV cache nula, Loom-YAM-v4 obtiene BPB 81x y 95x menores respectivamente, pero sacrifica la ventaja de memoria cero y depende de una tabla externa en disco. Frente a JugnuLM-110M y Supra-50M, con YaRN incorporado en transformers, el modelo tiene una BPB mucho mas baja pero solo es ejecutable con codigo propietario.

## Limitaciones y advertencias

- Modelo de investigacion con solo 66 descargas y 0 likes; el mantenimiento y soporte comunitario no estan garantizados.
- Entrenado con 1,206 B tokens, ordenes de magnitud por debajo de modelos comparables (SmolLM2: 2 T). El conocimiento general del mundo y las capacidades estandar (razonamiento, matematicas, codigo) no estan evaluadas y es previsible que sean muy limitadas.
- Solo ingles; no hay datos sobre otros idiomas.
- Sin soporte de tool calling, function calling, agentes ni modo de razonamiento explicito.
- Solo compatible con la libreria `custom` del autor; requiere integrar el runtime PyTorch del repositorio y no funciona en vLLM, llama.cpp, Ollama ni transformers.
- La tabla Engram procede de Qwen4 y esta congelada, con licencia no especificada en la informacion disponible; conviene verificar los terminos del asset `YichengXia/qwen4-donor-8k` antes de uso comercial.
- La dependencia de mmap implica latencia variable ligada al SSD y riesgo de paginacion si se usa `--preload-donor` sin RAM suficiente (~11 GiB).
- La model card esta parcialmente truncada en los benchmarks MQAR, por lo que no se pueden validar los resultados completos.
- El uso de 0 GiB de VRAM para Engram no implica coste cero: precisa ~11 GiB de almacenamiento local y RAM para el mapeo.
- Riesgo de alucinacion en un modelo tan pequeno y poco entrenado; su punto fuerte es el recall literal (copia, passkey), no la generacion factual abierta.

## Enlaces

- [Modelo en Hugging Face: YichengXia/Loom-YAM-v4-60M-E51M-A86M-N20B](https://huggingface.co/YichengXia/Loom-YAM-v4-60M-E51M-A86M-N20B)
- [Codigo fuente (entrenamiento JAX/TPU y runtime PyTorch)](https://github.com/xiayicheng3-code/Yet_Another_Model)
- [Asset Engram en disco: YichengXia/qwen4-donor-8k](https://huggingface.co/datasets/YichengXia/qwen4-donor-8k)
- [Checkpoints de entrenamiento (Orbax TPU v6e): YichengXia/loom-yam-v4-tpu-v6e](https://huggingface.co/YichengXia/loom-yam-v4-tpu-v6e)
- [Proyecto hermano: Chunkwise_Recurrent_Transformer](https://github.com/xiayicheng3-code/Chunkwise_Recurrent_Transformer)
- [Modelo hermano: Chunkwise-Recurrent-Transformer-76M-E68M-A103M-N20B](https://huggingface.co/YichengXia/Chunkwise-Recurrent-Transformer-76M-E68M-A103M-N20B)
- [Proyecto hermano: LoomPythia-2.8B-Splice](https://github.com/xiayicheng3-code/LoomPythia-2.8B-Splice)
- [Modelo hermano: LoomPythia-2.8B-Splice en HF](https://huggingface.co/YichengXia/LoomPythia-2.8B-Splice)
- Referencias arXiv citadas en la model card (lista parcial): 2611.30634, 2603.15569, 2405.05254, 2405.12981, 2410.17897, 2309.00071, 2603.09078, 2601.07372, 2501.16975, 2309.17453, 2002.09402, 2203.07852, 2405.10637, 2501.06425, 2603.15031, 2604.01220, 2604.21215, 2606.08347, 2608.08888, 2608.18486, 2602.03560, 2609.26368, 2610.07591, 2610.33360, 2610.38331, 2611.13378, 2611.34923, 2611.39694, 2612.13385, 2502.16982, 2404.06395, 2307.08691, 2305.14314, 2305.16300, 2402.01032, 2312.04927, 2504.13161, 2506.05209, 2502.02737.
