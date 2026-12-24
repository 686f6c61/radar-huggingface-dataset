# YichengXia/Loom-YAM-v4-60M-E51M-A86M-N20B

## Resumen

Loom-YAM-v4-60M-E51M-A86M-N20B es un modelo de lenguaje compacto de 59,78 millones de parametros entrenables desarrollado por YichengXia. Se trata de una arquitectura hibrida de transformer con recurrencia por bloques (Chunkwise-Recurrent Hybrid Transformer) que combina un tronco de Mamba-3 MIMO con atencion Joint-Softmax sin sink, embeddings de valor con compuerta por capa, una cola de atencion cruzada global YOCO con KV compartida, RoPE parcial (25% RoPE / 75% NoPE) con extension YaRN y una tabla externa de n-gramas (Engram) respaldada en disco mediante mmap.

Su relevancia radica en que, con un presupuesto de preentrenamiento de solo 1,206 mil millones de tokens (4.600 pasos en una unica TPU v6e-1), alcanza un 100% de exito en recuperacion de passkey zero-shot (NIAH) hasta 7.958 tokens, con una extrapolacion YaRN de 4x. Ademas, establece una nueva frontera de Pareto en cache KV de bajo consumo de VRAM: 2,0 KiB/token en BF16 (1,0 KiB/token en FP8), lo que supone 11,2 veces menos cache que SmolLM2-135M y un Copy-1024 BPB de 0,013, 34 veces inferior al de SmolLM2-135M.

El modelo esta orientado a generacion de texto en ingles y su principal innovacion es lograr una recuperacion literal de largo alcance (verbatim recall) con un consumo de VRAM minimo, lo que lo hace adecuado para entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chunkwise-Recurrent Hybrid Transformer (Mamba-3 MIMO + Sinkless Joint-Softmax Attention, YOCO Global Cross-Attention Coda, External Engram) |
| Parametros totales | 59,78M entrenables en `model.safetensors` (~120 MB en BF16) |
| Parametros activos | 85,86M equivalentes por token (A86M) en computo activo; 51,39M residentes en VRAM (E51M) |
| Longitud de contexto | 2.048 tokens nativos; extrapolacion zero-shot a 4.096 / 8.192+ con YaRN + mscale |
| Tipos de cuantizacion | BF16, FP8 (cache KV); NF4_G32 para la tabla Engram externa |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria custom, PyTorch) |

Datos adicionales de la arquitectura:

| Parametro | Valor |
|---|---|
| Vocabulario | 8.192 tokens (tokenizador byte-level alineado con Qwen4) |
| Cache KV global | 2,0 KiB/token (BF16) / 1,0 KiB/token (FP8); 16 MiB totales a 8.192 tokens |
| Tabla Engram externa | 20,48B parametros congelados (NF4_G32 2/3-gram) + embedding donante FP16 de 508,6M, respaldada en disco por mmap |
| Presupuesto de preentrenamiento | 1,206B tokens (4.600 pasos x 262.144 tokens/paso) |
| Modo de contexto largo por defecto | YaRN + mscale (2.048 nativo a 4.096 / 8.192+) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que combina un tronco de Mamba-3 MIMO (recurrencia con estado) con atencion Joint-Softmax sin sink, ejecutado en K = 3 bloques de tronco en bucle (7 bloques de ejecucion en total) mas 3 capas de cola YOCO. La atencion cruzada global YOCO comparte la cache KV entre capas (4 grupos MQA con n_kv_heads = 1 y d_h = 128), lo que reduce drasticamente el consumo de memoria. Se anaden embeddings de valor con compuerta por capa y una tabla Engram externa de n-gramas (2/3-gram) de 20,48B parametros congelados, almacenada en disco y accedida por mmap con paginacion bajo demanda, lo que supone 0 GiB de VRAM para la tabla.

El posicionamiento usa RoPE parcial (25% RoPE / 75% NoPE) con extension YaRN y mscale (beta_fast=32, beta_slow=1, sqrt(1/t) = 0,1 ln s + 1), que permite extrapolar de 2.048 a 8.192+ tokens sin reentrenamiento. El entrenamiento se realizo sobre 1,206B tokens en 4.600 pasos con una mezcla de datasets: FinePDFs-Edu (30%), ClimbMix (25%), Stack-v2-Edu (25%), FineMath-4+ (15%) y Project Gutenberg (5%). No se menciona el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto en ingles con recuperacion literal de largo alcance (verbatim recall) hasta 8.192 tokens.
- Razonamiento de contexto largo: 100% de exito en recuperacion de passkey zero-shot (NIAH) hasta 7.958 tokens.
- Recuperacion asociativa multi-consulta (MQAR) con hasta 256 pares clave-valor.
- Capacidad de copia exacta de secuencias largas (Copy-1024 con BPB de 0,013).
- Extrapolacion de contexto mediante YaRN + mscale sin reentrenamiento.
- Bajo consumo de cache KV (2,0 KiB/token en BF16, 1,0 KiB/token en FP8).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: tabla Engram externa respaldada en disco (0 GiB VRAM), modo de contexto largo dinamico.

## Casos de uso

- Recuperacion de informacion en documentos largos: el modelo puede localizar y extraer pasajes exactos en contextos de hasta 8.192 tokens con un 100% de exito en passkey retrieval, lo que lo hace adecuado para busqueda y extraccion verbatim en corpus extensos con recursos de VRAM minimos.
- Sistemas de memoria en agentes con restricciones de VRAM: su cache KV de 2,0 KiB/token (16 MiB a 8.192 tokens) permite mantener conversaciones o estados de contexto largo en GPUs de gama baja o incluso en entornos embebidos.
- Procesamiento de documentos legales o tecnicos con citas literales: la capacidad de copia exacta (Copy-1024 BPB de 0,013) permite reproducir fragmentos textuales sin parafrasear, util para extraccion de clausulas o referencias.
- Prototipado e investigacion de arquitecturas hibridas: el modelo sirve como referencia reproducible para estudiar la combinacion de Mamba-3, atencion YOCO y Engram externa con un presupuesto de entrenamiento de solo 1,2B tokens.
- Despliegue en dispositivos con memoria limitada: con 59,78M parametros y la tabla Engram en disco (0 GiB VRAM), puede ejecutarse en hardware con poca memoria dedicada, usando mmap para la tabla de n-gramas.
- Evaluacion de extrapolacion de contexto: su configuracion YaRN + mscale permite probar tecnicas de extension de contexto de 2.048 a 8.192+ tokens en un modelo pequeno y de bajo coste.
- Generacion de texto en ingles en pipelines de bajo presupuesto: con un entrenamiento de 1,2B tokens, es adecuado para tareas de generacion basica donde el coste computacional es critico.

## Benchmarks y rendimiento

### Copia literal exacta (Jelassi et al., 2024; 64 a 1.024 palabras, hasta 5.204 tokens)

Se reporta Copy BPB (menor es mejor) y precision de copia greedy de 12 palabras con semilla de 1 palabra (%):

| Modelo | Cache KV (BF16) | Tokens de entrenamiento | Copy-64 BPB (W%) | Copy-128 BPB (W%) | Copy-256 BPB (W%) | Copy-512 BPB (W%) | Copy-1024 BPB (W%) |
|---|---|---|---|---|---|---|---|
| Loom-YAM-v4-60M (YaRN+mscale) | 2,0 KiB/tok (1,0 FP8) | 1,2B | 0,042 (81%) | 0,017 (90%) | 0,022 (91%) | 0,015 (88%) | 0,013 (89%) |
| SmolLM2-135M (nativo 8K) | 22,5 KiB/tok (11,2x) | 2T (1.667x) | 0,060 (77%) | 0,120 (91%) | 0,196 (100%) | 0,288 (56%) | 0,443 (27%) |
| RWKV7-Goose-0.1B (RNN) | 0 B/tok | 1T (833x) | 0,049 (99%) | 0,124 (20%) | 0,344 (28%) | 0,677 (8%) | 1,048 (4%) |
| Mamba2-130M-HF (SSM) | 0 B/tok | 300B (250x) | 0,024 (100%) | 0,062 (85%) | 0,209 (56%) | 0,676 (21%) | 1,233 (12%) |
| JugnuLM-110M-R2plus (YaRN x4) | 17,3 KiB/tok (8,6x) | 25B (21x) | 0,220 (74%) | 0,380 (46%) | 0,585 (35%) | 0,989 (22%) | 1,250 (34%) |
| Supra-50M-Base (YaRN x8) | ~12 KiB/tok (6x) | 20B (17x) | 0,577 (32%) | 0,742 (14%) | 1,012 (22%) | 1,246 (6%) | 1,501 (5%) |

### Recuperacion asociativa multi-consulta (MQAR; 32 a 256 pares clave-valor aleatorios)

Se reporta MC/EM greedy con 8 distractores en contexto (azar = 12,5%):

| Modelo | Cache KV | Tokens de entrenamiento | MQAR-32 | MQAR-64 | MQAR-128 | MQAR-256 |
|---|---|---|---|---|---|---|
| SmolLM2-135M | 22,5 KiB/tok | 2T | 96,7 / 63,3 | 86,7 / 53,3 | 86,7 / 36,7 | 90,0 / 40,0 |
| Loom-YAM-v4-60M | 2,0 KiB/tok | 1,2B | 53,3 / 23,3 | 43,3 / 26,7 | 56,7 / 23,3 | 70,0 / 26,7 (2o global) |
| RWKV7-Goose-0.1B | 0 B/tok | 1T | 86,7 / 43,3 | 73,3 / 36,7 | 60,0 / 10,0 | 60,0 / 10,0 |
| Mamba2-130M-HF | 0 B/tok | 300B | 86,7 / 43,3 | 66,7 / 23,3 | 53,3 / 10,0 | 56,7 / 10,0 |
| JugnuLM-110M-R2plus | 17,3 KiB/tok | 25B | 80,0 / 33,3 | 53,3 / 36,7 | 73,3 / 40,0 | 56,7 / 20,0 |
| Supra-50M-Base | ~12 KiB/tok | 20B | 40,0 / 23,3 | 26,7 / 0,0 | 20,0 / 10,0 | 26,7 / 10,0 |

### Needle-in-a-Haystack (NIAH: recuperacion de passkey zero-shot, 5 profundidades 10%-90%, sin truncamiento)

La informacion proporcionada sobre esta tabla esta incompleta (se corta en la fila de 1.000 palabras). Los datos disponibles indican que Loom-YAM-v4-60M alcanza un 100% de exito en recuperacion de passkey zero-shot hasta 7.958 tokens (extrapolacion YaRN de 4x).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 59,78M parametros entrenables (~120 MB en BF16). La cache KV es de 2,0 KiB/token en BF16 (16 MiB a 8.192 tokens) o 1,0 KiB/token en FP8. La tabla Engram externa (20,48B parametros congelados, ~10,1 GiB) esta respaldada en disco por mmap y ocupa 0 GiB de VRAM por defecto; el embedding donante FP16 (508,6M, ~0,95 GiB) tambien esta en disco salvo que se active `--preload-donor`.
- GPU recomendadas: no se especifican GPU concretas en la informacion disponible. Por el tamano del modelo, cabe en cualquier GPU consumer moderna (por ejemplo, RTX 4090, RTX 3090 o inferiores) con amplio margen de VRAM.
- Cabe en GPU consumer: si, con margen amplio, dado que los pesos residentes en VRAM son de ~120 MB en BF16 mas la cache KV.
- Opciones de despliegue: el modelo usa la libreria `custom` de PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cache KV (BF16) | Licencia | Copy-1024 BPB (W%) | MQAR-256 (MC/EM) |
|---|---|---|---|---|---|---|
| Loom-YAM-v4-60M | 59,78M | 2.048 nativo / 8.192+ YaRN | 2,0 KiB/tok | Apache 2.0 | 0,013 (89%) | 70,0 / 26,7 |
| SmolLM2-135M | 135M | 8.192 nativo | 22,5 KiB/tok | Apache 2.0 | 0,443 (27%) | 90,0 / 40,0 |
| RWKV7-Goose-0.1B | ~0,1B | ilimitado (RNN) | 0 B/tok | no disponible | 1,048 (4%) | 60,0 / 10,0 |
| Mamba2-130M-HF | 130M | ilimitado (SSM) | 0 B/tok | no disponible | 1,233 (12%) | 56,7 / 10,0 |
| JugnuLM-110M-R2plus | 110M | 8K (YaRN x4) | 17,3 KiB/tok | no disponible | 1,250 (34%) | 56,7 / 20,0 |
| Supra-50M-Base | 50M | 8K (YaRN x8) | ~12 KiB/tok | no disponible | 1,501 (5%) | 26,7 / 10,0 |

Loom-YAM-v4-60M destaca en copia literal de largo alcance (Copy-1024 BPB de 0,013 frente a 0,443 de SmolLM2-135M) con una cache KV 11,2 veces menor, aunque SmolLM2-135M obtiene mejores resultados en MQAR-32/64/128 y en MQAR-256 (90,0/40,0 frente a 70,0/26,7).

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible; al entrenarse solo en ingles, puede presentar sesgos propios de los corpus utilizados (FinePDFs-Edu, ClimbMix, Stack-v2-Edu, FineMath, Gutenberg).
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion; con 1,2B tokens de entrenamiento, la cobertura de conocimiento factual es limitada.
- Limitaciones de contexto o idioma: solo soporta ingles; el contexto nativo es de 2.048 tokens y la extension a 8.192+ depende de YaRN + mscale (extrapolacion, no entrenamiento nativo). La tabla Engram externa requiere acceso al dataset `YichengXia/qwen4-donor-8k` y almacenamiento en disco (~10,1 GiB) con mmap.
- Restricciones de licencia para uso comercial: licencia Apache 2.0, que permite uso comercial con atribucion y sin garantias.
- Caveats para produccion: el modelo usa una libreria `custom` (no integrada en frameworks estandar como transformers, vLLM o llama.cpp), lo que puede complicar el despliegue. La tabla Engram en disco introduce dependencia de E/S y del dataset donante. El rendimiento en MQAR-32/64/128 es inferior al de SmolLM2-135M. No hay datos de tool calling, agentes ni benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/YichengXia/Loom-YAM-v4-60M-E51M-A86M-N20B
- Dataset donante Engram: https://huggingface.co/datasets/YichengXia/qwen4-donor-8k
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/HuggingFaceFW/finepdfs_edu_100BT-shuffled
  - https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
  - https://huggingface.co/datasets/common-pile/stackv2_edu_filtered
  - https://huggingface.co/datasets/HuggingFaceTB/finemath
  - https://huggingface.co/datasets/common-pile/project_gutenberg_filtered
