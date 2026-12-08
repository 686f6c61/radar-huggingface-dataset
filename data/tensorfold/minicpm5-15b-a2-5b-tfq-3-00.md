# TensorFold/MiniCPM5-15B-A2.5B-TFQ-3.00

## Resumen

MiniCPM5-15B-A2.5B-TFQ-3.00 es una cuantizacion del modelo MiniCPM5-15B-A2.5B de OpenBMB, publicada por TensorFold bajo su formato propietario TFQ (TensorFold Quantization) en la variante TFP6 v6. Se trata de un checkpoint de tipo Mixture-of-Experts con 28 capas de decodificador (una densa y 27 MoE), 160 expertos enrutados con top-16 mas un experto compartido, atencion GQA con compuertas y un vocabulario de 130.560 tokens. El objetivo del modelo es reducir el peso del checkpoint original en BF16 (30,02 GB) hasta 7,89 GB, un 73,7 % menos, manteniendo los pesos no-MoE intactos en BF16.

La relevancia de esta ficha es practica: permite ejecutar un modelo MoE de gran tamano en GPUs de 10-12 GB de VRAM o en Macs de 16 GB, algo imposible con el BF16 original. La cuantizacion aplica 3,00 bits por peso de media a los expertos enrutados (rango 2,0-5,5 bpw) y protege los expertos compartidos a 6,0 bpw, mientras que embeddings, lm_head, la capa densa L00, las atenciones y los routers en FP32 permanecen sin tocar.

Conviene advertir de entrada de una discrepancia importante en los metadatos: la model card describe un modelo de 15B con 2,5B activos, pero el recuento real de parametros del safetensors es de 1.328.077.024 (1,33B). El autor no aclara esta diferencia en la informacion disponible, por lo que los datos de arquitectura deben tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE (28 capas: L00 densa + L01..L27 MoE), atencion GQA con compuertas |
| Parametros totales | 1.328.077.024 segun safetensors (la model card indica 15B; discrepancia no resuelta) |
| Parametros activos | 2,5B segun la model card (no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 v6 (int8 nativo con signo, zero-LUT, FLAG_A8_HADAMARD); 3,00 bpw de media en expertos enrutados (2,0-5,5 bpw), expertos compartidos a 6,0 bpw, pesos no-MoE en BF16 intactos |
| Idiomas soportados | no disponible (la calibracion incluye un 22 % multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con codec TFQ (27 shards MoE .tffp6 + 228 tensores BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con mezcla de expertos: 28 capas, de las cuales L00 es densa y L01 a L27 son MoE con 160 expertos enrutados (top-16) mas un experto compartido. La dimension oculta es H=2048 y la intermedia I=512, ambas multiplos exactos de 128, lo que evita relleno en el codec TFP6. La atencion es GQA con compuertas y el vocabulario es de 130.560 tokens. Los routers se conservan en FP32.

La cuantizacion de TensorFold aplica una asignacion de tasa por capa mediante SwiGLU-Jacobian MCKP (power=0,75, floor_frac=0,10), con refuerzo de +0,35 bpw en las capas extremas L01 y L27 y water-filling inverso de SNR en las capas internas. La calibracion usa 1.048.576 tokens diversos en cinco dominios (22 % multilingue, 22 % codigo, 18 % matematicas/CoT, 18 % chat/tool-calling, 20 % prosa FineWeb-Edu), deduplicados por SHA-256 y sin solapamiento con WikiText-2 ni con conjuntos de evaluacion. Se emplea propagacion cruzada A8 secuencial de L01 a L27 con LDLQ-H ponderado por w² en dos etapas. Los 27 shards MoE estan verificados con XXH64.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo base MiniCPM5.
- Codigo: el modelo base esta etiquetado como "coding" y la calibracion dedica un 22 % a codigo.
- Razonamiento y cadenas de pensamiento (18 % de la calibracion en matematicas/CoT).
- Tool calling y function calling (18 % de la calibracion en chat/tool-calling).
- Capacidades multilingues parciales (22 % de la calibracion en datos multilingues).
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo: con 7,89 GB de checkpoint, el modelo cabe en tarjetas de 10-12 GB (por ejemplo RTX 3060 12 GB o RTX 4070), lo que permite servir un MoE en hardware asequible.
- Inferencia local en Mac: el autor indica compatibilidad con Macs de 16 GB, util para prototipado y desarrollo sin GPU dedicada.
- Asistente de codigo en estaciones de trabajo: el modelo base esta orientado a coding y la cuantizacion preserva atenciones y routers en BF16, lo que ayuda a mantener calidad en tareas de completado y generacion de codigo.
- Chat multi-turno y atencion al cliente: el modelo base esta etiquetado como conversational; la ventana de contexto no esta documentada, por lo que debe validarse antes de produccion.
- Pipelines de tool calling y agentes: la calibracion incluye datos de function calling, lo que lo hace candidato para asistentes con llamadas a herramientas, aunque requiere evaluacion propia.
- Experimentacion con cuantizacion: util para investigadores que quieran comparar el codec TFQ frente a otras tecnicas (GGUF, AWQ, GPTQ) en un MoE real.
- Razonamiento matematico y CoT en entornos con VRAM limitada: el 18 % de datos de matematicas/CoT en calibracion sugiere soporte, pero sin benchmarks publicados no puede confirmarse.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (KL y Top-1 frente al BF16 gold), no benchmarks de tareas:

| Benchmark | Tokens evaluados | KL (gold \|\| cand) | Top-1 | PPL (gold → cand) | ΔPPL |
|---|---:|---:|---:|---:|---:|
| WikiText-2 64×4K | 262.080 | 0,053401 | 90,05 % | 8,8518 → 8,9985 | +1,658 % |
| WT2 16×2K | no disponible | 0,054287 | 89,93 % | no disponible | no disponible |
| 40×4K 5 dominios | no disponible | 0,026236 | 93,95 % | no disponible | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 7,89 GB de checkpoint; con overhead de contexto y activaciones, el autor apunta a 10-12 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080; en profesional, A100 o H100 sobran para este tamano.
- Cabe en GPU de consumo: si, en tarjetas de 10-12 GB; tambien en Mac de 16 GB.
- Opciones de despliegue: el codec TFQ es propietario y no es compatible con llama.cpp, Ollama, vLLM ni TGI de forma nativa; requiere el runtime TensorFold (github.com/ashhart/TensorFold). La model card marca `inference: false`, lo que sugiere que no es directamente cargable con transformers estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-TFQ-3.00 | 1,33B (safetensors) / 15B (card) | no disponible | Apache-2.0 | Hugging Face, runtime TFQ |
| openbmb/MiniCPM5-15B-A2.5B (BF16) | 15B / 2,5B activos | no disponible | Apache-2.0 | Hugging Face |
| TensorFold MiniCPM5-15B-A2.5B-TFQ-4.50 | idem | no disponible | Apache-2.0 | Hugging Face, 10,43 GB |
| TensorFold MiniCPM5-15B-A2.5B-TFQ-2.00 | idem | no disponible | Apache-2.0 | Hugging Face, 6,19 GB |

Frente al BF16 original, esta variante reduce el tamano un 73,7 % con un KL de 0,0534 en WikiText-2. Frente a TFQ 4.50, sacrifica calidad (KL 0,0126 → 0,0534) a cambio de 2,54 GB menos. No se dispone de comparacion con modelos de otros formatos (GGUF, AWQ) en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de parametros: el safetensors declara 1,33B pero la model card habla de 15B y 2,5B activos; no se aclara en la informacion disponible.
- Formato propietario: el codec TFQ no es compatible con el ecosistema estandar (llama.cpp, vLLM, TGI, Ollama); requiere el runtime de TensorFold.
- La model card marca `inference: false`, lo que indica que no se carga directamente con transformers.
- Perdida de calidad medible: KL de 0,0534 y Top-1 del 90,05 % en WikiText-2, con degradacion creciente en las variantes mas agresivas.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion puede amplificarlo en dominios poco representados en calibracion.
- Idiomas soportados no documentados; la calibracion incluye un 22 % multilingue pero no se especifican lenguas.
- Longitud de contexto no disponible; no debe asumirse ninguna ventana concreta en produccion.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del runtime TFQ.
- Sin benchmarks de tareas publicados: no hay evidencia de rendimiento en MMLU, HumanEval o GSM8K para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-3.00
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante TFQ 4.50: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-4.50
- Variante TFQ 4.00: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-4.00
- Variante TFQ 2.50: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.50
- Variante TFQ 2.00: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.00
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
