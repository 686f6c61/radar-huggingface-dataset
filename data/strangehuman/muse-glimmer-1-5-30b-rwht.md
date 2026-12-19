# strangehuman/Muse-Glimmer-1.5-30B-RWHT

## Resumen

Muse-Glimmer-1.5-30B-RWHT es una coleccion de tres checkpoints cuantizados de forma estricta (bit-packed) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario strangehuman. La cuantizacion es post-entrenamiento (no QAT ni reentrenamiento completo) y se aplica capa por capa en una unica GPU Tesla T4 de 16 GB. El objetivo es reducir el peso de un modelo de 30B con 52 capas de decodificador de texto hasta ficheros de entre 10,15 GB y 13,50 GB, manteniendo una perplejidad controlada en WikiText-2 y en un conjunto de codigo/tool-calling.

La relevancia tecnica reside en la combinacion de rotacion Walsh-Hadamard aleatoria por bloques (RWHT, block=256), GPTQ y cuantizacion gaussiana Lloyd-Max, en lugar de rejillas uniformes, aplicada a los MLP SwiGLU (20,73B de parametros, ~83% de los pesos de texto no-embedding). Se ofrecen tres variantes: 3-bit pura (lloyd3), 2-bit con residual de bajo rango LQER y 1,58-bit ternaria con LQER. Todas eliminan la torre de vision del modelo base y comparten atencion a 4,25 bpw y embeddings/lm_head en int8.

El modelo esta orientado a generacion de texto en un formato propietario de safetensors empaquetado, con licencia Apache 2.0 y sin datos publicados de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MLP SwiGLU, GQA 32:2, 52 capas de texto, hidden_size=6656, intermediate_size=19968 |
| Parametros totales | 30B (modelo base); pesos de texto no-embedding cuantizados: atencion 4,43B + MLP 20,73B + embeddings/lm_head 2,69B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit Lloyd-Max puro (lloyd3, 3,00 bpw), 2-bit Lloyd-Max + LQER r=32 (lloyd2, 2,00 bpw), 1,58-bit ternaria + LQER r=32 (ternary, 1,60 bpw); atencion en lloyd4 (4,25 bpw), embeddings y lm_head en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en uint8 (bit-packed), con loader propio modeling_glimmer_compressed.py y pack_format.py |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer decoder-only de 52 capas de texto con hidden_size 6656 e intermediate_size 19968, GQA con relacion 32:2 y MLP SwiGLU. Los checkpoints publicados eliminan la torre de vision y cuantizan selectivamente: la atencion (4,43B) usa lloyd4 (Lloyd-Max gaussiano de 16 niveles, 4,25 bpw con escalas FP16 de grupo 64), rotacion Walsh-Hadamard aleatoria por bloques de 256 (RWHT) y GPTQ con actorder=False; los embeddings y lm_head (2,69B) se almacenan en int8 simetrico por fila con escalas FP16.

Los MLP SwiGLU (20,73B) se comprimen con tres recetas distintas. La variante 3-bit usa Lloyd-Max gaussiano de 8 niveles puro (3,00 bpw, solo escalas FP16 de grupo 64) con RWHT y GPTQ, sin residual ni pasos de recuperacion. La variante 2-bit usa Lloyd-Max de 4 niveles (2,00 bpw) con RWHT, GPTQ, residual de bajo rango LQER (rank=32, loftq_iters=2) y recuperacion por capa con AdamW (30 pasos, lr=5e-4). La variante 1,58-bit usa ternario {-1, 0, +1} con umbral L2-optimo, empaquetado estricto de 5 trits por byte (1,60 bpw), escala FP16 de grupo 64, RWHT, GPTQ, LQER r=32 y recuperacion AdamW identica. La calibracion emplea Salesforce/wikitext:train y Salesforce/xlam-function-calling-60k:train[0:400] con 16 x 512 tokens.

La justificacion tecnica de Lloyd-Max gaussiano frente a rejillas uniformes es que, tras la rotacion Walsh-Hadamard, los pesos siguen una distribucion gaussiana de media cero y las rejillas uniformes desperdician niveles en las colas; los centroides Lloyd-Max se colocan sobre el cuerpo de la distribucion. Se valido previamente en Qwen/Qwen3-1.7B con resultados de JSON valido y tool-call pass muy superiores a RTN y a cuantizacion uniforme asimetrica.

## Capacidades

- Generacion de texto autoregresiva en modo greedy mediante generate_greedy.
- Razonamiento y generacion de codigo (evaluado en perplejidad sobre xlam-function-calling-60k).
- Soporte de tool calling y function calling, evidenciado por el uso de xlam-function-calling-60k como conjunto de calibracion y de evaluacion.
- Capacidades de agente multi-paso inferidas del conjunto de evaluacion de codigo/agente.
- Capacidades multilingues: no disponible.
- Vision: no soportada (la torre de vision se elimina en estos checkpoints).
- Modo thinking: no disponible.

## Casos de uso

- Despliegue en GPU de gama media: la variante 3-bit ocupa 13,50 GB en disco y 12,37 GB de VRAM con las 52 capas empaquetadas precargadas, lo que permite ejecutar un modelo de 30B en una T4 de 16 GB o en una RTX 4090.
- Inferencia en hardware con menos de 12 GB: la variante 2-bit (11,18 GB en disco, 10,04 GB de VRAM) y la 1,58-bit (10,15 GB en disco, ~8,78 GB de VRAM) permiten streaming capa a capa con preload=False.
- Prototipado de agentes y tool calling en local: el modelo conserva la capacidad de function calling del base, evaluada en perplejidad sobre xlam-function-calling-60k, y puede servir para validar pipelines de agentes sin depender de APIs externas.
- Generacion de codigo asistida en entornos con restricciones de memoria: la variante 3-bit mantiene delta de perplejidad de +0,12 en codigo/agente frente al base, adecuada para autocompletado y generacion de funciones.
- Investigacion en cuantizacion extrema: las tres variantes sirven como referencia reproducible de RWHT + GPTQ + Lloyd-Max + LQER con verificacion SHA256 y roundtrip de empaquetado con error maximo 0,00e+00.
- Evaluacion comparativa de metodos de cuantizacion: los checkpoints permiten medir el impacto de Lloyd-Max gaussiano frente a rejillas uniformes en un modelo de 30B, con la tabla de Qwen3-1.7B como linea base.
- Fine-tuning ligero o adaptacion con LoRA sobre pesos cuantizados: el loader PyTorch incluido permite cargar los pesos empaquetados y aplicar adaptadores, aunque requiere desarrollo propio del kernel.

## Benchmarks y rendimiento

| Variante | Tamano en disco | Shards | Tensores | WikiText-2 PPL | Delta Wiki | Code/Agent PPL | Delta Code | VRAM T4 (preload) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base BF16/FP16 (texto+vision) | 59,55 GB | 12 | 1.436 | 5,2670 | — | 1,6889 | — | — |
| 3-bit (lloyd3 puro) | 13,50 GB | 8 | 1.461 | 5,7979 | +0,53 | 1,8044 | +0,12 | 12,37 GB |
| 2-bit (lloyd2 + LQER r=32) | 11,18 GB | 7 | 1.929 | 7,7037 | +2,44 | 2,2098 | +0,52 | 10,04 GB |
| 1,58-bit (ternary + LQER r=32) | 10,15 GB | 6 | 1.929 | 12,1217 | +6,85 | 2,8665 | +1,18 | ~8,78 GB |

Evaluacion en WikiText-2 (wikitext-2-raw-v1, split validation, seqlen=1024, 8 chunks) y en codigo/agente (Salesforce/xlam-function-calling-60k, filas held-out 2000+, seqlen=1024, 8 chunks). La variante 1,58-bit se midio en una ejecucion previa con la misma receta (12,4672 / 2,9227 PPL).

Comparativa de metodos en Qwen/Qwen3-1.7B (solo MLP):

| Metodo | MLP bpw | Wiki PPL | Code PPL | JSON valido | Tool-call pass (24) |
|---|---:|---:|---:|---:|---:|
| fp16_dense | 16,00 | 15,01 | 2,49 | 100,0% | 95,8% (23/24) |
| rtn_2bit_g64 | 2,50 | 3.964 | 614 | 0,0% | 0,0% (0/24) |
| rtn_ternary_g128 | 1,71 | 2,94M | 155M | 0,0% | 0,0% (0/24) |
| rwht_gptq_2bit_g64_agent (uniforme asim.) | 2,50 | 45,71 | 6,94 | 4,2% | 0,0% (0/24) |
| rwht_gptq_ternary_g64 | 1,84 | 36,41 | 6,28 | 62,5% | 41,7% (10/24) |
| rwht_gptq_lloyd2_g64 | 2,25 | 23,60 | 3,89 | 87,5% | 79,2% (19/24) |
| rwht_gptq_lloyd2_lqer10_rec | 2,36 | 30,49 | 4,13 | 95,8% | 91,7% (22/24) |
| rwht_gptq_lloyd3 (puro) | 3,25 | 16,78 | 2,74 | 95,8% | 91,7% (22/24) |

## Requisitos de hardware

- VRAM estimada en inferencia: 12,37 GB (3-bit), 10,04 GB (2-bit) y ~8,78 GB (1,58-bit) con las 52 capas empaquetadas precargadas y lm_head int8 en GPU.
- GPU recomendadas: Tesla T4 16 GB (hardware usado para la cuantizacion y las mediciones), RTX 4090 24 GB, A100 40/80 GB, H100.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y en tarjetas de 12 GB para la variante 2-bit con preload=False; la 1,58-bit cabe en ~9 GB.
- Opciones de despliegue: loader PyTorch propio (modeling_glimmer_compressed.py) con torch, transformers >= 5.24 (con muse_glimmer) y safetensors. No compatible directamente con AutoModelForCausalLM.from_pretrained, llama.cpp, vLLM ni TGI sin converter/kernel dedicado.
- Latencia y throughput: no disponibles; el loader de referencia prioriza exactitud sobre throughput de decodificacion (desempaquetado sin fusionar).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-RWHT 3-bit | 30B (base) | no disponible | Wiki PPL 5,7979; Code PPL 1,8044 | Apache 2.0 | Hugging Face, formato propietario |
| Muse-Glimmer-1.5-30B base BF16 | 30B | no disponible | Wiki PPL 5,2670; Code PPL 1,6889 | no disponible | Hugging Face (meta-models) |
| Qwen3-1.7B cuantizado (referencia de metodo) | 1,7B | no disponible | Wiki PPL 16,78 (lloyd3 puro) | no disponible | Hugging Face |
| Alternativas de 30B cuantizadas en GGUF (p. ej. formatos 2-4 bit) | 30B | no disponible | no disponible | depende del modelo | llama.cpp / Ollama |

No se dispone de datos de benchmarks de modelos comparables de 30B en la informacion proporcionada; la comparativa se limita al modelo base y a la validacion del metodo en Qwen3-1.7B.

## Limitaciones y advertencias

- Formato propietario: los pesos son safetensors uint8 bit-packed que requieren modeling_glimmer_compressed.py y pack_format.py; no funcionan con AutoModelForCausalLM.from_pretrained ni con llama.cpp sin un converter o kernel dedicado.
- Desempaquetado de referencia sin fusionar: el loader PyTorch prioriza exactitud y claridad sobre throughput maximo de decodificacion.
- Degradacion de calidad: la variante 1,58-bit incrementa la perplejidad de WikiText-2 en +6,85 y la de codigo/agente en +1,18; la 2-bit en +2,44 y +0,52; solo la 3-bit mantiene deltas bajos (+0,53 y +0,12).
- Sin vision: la torre de vision del modelo base se elimina en estos checkpoints.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Sesgos y alucinacion: no hay informacion especifica en la model card; aplican los riesgos habituales del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base meta-models/Muse-Glimmer-1.5-30B no publica licencia en la informacion disponible, por lo que conviene verificar la cadena de licencias antes de produccion.
- Contexto no disponible: no se especifica la longitud maxima de contexto del modelo base.
- Repositorio sin descargas ni likes en el momento de la consulta (0/0), lo que reduce la evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/strangehuman/Muse-Glimmer-1.5-30B-RWHT
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de evaluacion WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset de evaluacion/calibracion xlam-function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Modelo de referencia del metodo: https://huggingface.co/Qwen/Qwen3-1.7B
