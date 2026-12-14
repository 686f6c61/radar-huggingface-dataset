# SharkQuant/Swift-Qwen4-35B-A3B-SoloSpec

## Resumen

Swift-Qwen4-35B-A3B-SoloSpec es un adaptador LoRA junto con una cabeza de reordenación (LiteTree) diseñados para decodificación especulativa autoinducida sobre el modelo base `ukisai/Swift-Qwen4-35B-A3B`, un modelo MoE de arquitectura híbrida (atención lineal Gated DeltaNet + atención completa QSA). Lo desarrolla SharkQuant y se apoya en el marco SoloSpec de NVlabs. El objetivo no es generar texto de forma autónoma, sino acelerar la inferencia del modelo base prediciendo bloques de tokens candidatos que el modelo grande verifica después.

El adaptador se entrena sobre las proyecciones de atención (`self_attn` y `linear_attn`) con rango 128 y alpha 256, y opera en modo de atención bidireccional por bloques de 16 tokens, compartiendo el enrutamiento top-8 de expertos MoE dentro de cada bloque. La cabeza LiteTree (profundidad 15, K=20, rank 256, 8 nodos) reordena el árbol de candidatos para mejorar la tasa de aceptación.

Es relevante porque aborda uno de los cuellos de botella prácticos de los MoE grandes: el coste de decodificación autoregresiva token a token. Al reutilizar el propio modelo como borrador (self-speculative), evita mantener un modelo draft separado y aprovecha la estructura de expertos del base. El repositorio ocupa 0,5 GB y contiene únicamente los pesos del adaptador y de la cabeza, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE híbrido (30 capas Gated DeltaNet linear_attention + 10 capas QSA full_attention) + cabeza LiteTree de reordenación |
| Parametros totales | no disponible (el adaptador LoRA y la cabeza; el base tiene 35B según nomenclatura) |
| Parametros activos | 8 expertos activos de 256 por capa MoE (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el base se entrena con expertos Q4 congelados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT), `.pt` y safetensors para la cabeza LiteTree |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `ukisai/Swift-Qwen4-35B-A3B`, un modelo de 40 capas con arquitectura híbrida: 30 capas de atención lineal Gated DeltaNet y 10 capas de atención completa QSA, con 256 expertos MoE y 8 activos por token, más una tabla PLE (hashed n-gram) en la capa 2. Los objetivos LoRA son `self_attn.{q,k,v,o}_proj` y `linear_attn.{in_proj_qkv,in_proj_z,in_proj_b,in_proj_a,out_proj}`, con rango 128 y alpha 256. El borrador opera con atención bidireccional en bloques de 16 tokens, enrutamiento MoE top-8 compartido por bloque y `ple_input_ids` explícitos (pending en la fila 0, carry top-1 o `<|fim_pad|>` en las siguientes). Durante el entrenamiento se congelan los expertos Q4 y la PLE en CPU, y se ejecuta en una única A100 de 40 GB.

El entrenamiento consta de dos fases: 80 pasos con `nvidia/Nemotron-Post-Training-Dataset-v2` (code/math/chat/stem) y 40 pasos con una mezcla de 20 % del mismo dataset, 40 % Nemotron-Cascade-2 no-code (SFT+RL) y 40 % Nemotron-Cascade-2 code (SFT+RL), con `think_prob=0.5`. En total 120 pasos y 480 bloques (4 bloques por paso). La cabeza LiteTree se entrena aparte durante 239 pasos con 56 de validación, alcanzando su mejor época en la 37 con un `val_al` de 2,1607. El pipeline se basa en NVlabs/SoloSpec.

## Capacidades

- Decodificación especulativa autoinducida: genera bloques candidatos de 16 tokens que el modelo base verifica, reduciendo el número de pasos autoregresivos.
- Reordenación de árbol de candidatos mediante la cabeza LiteTree (8 nodos, profundidad 15) para aumentar la longitud media aceptada.
- Soporte de modo borrador bidireccional con enrutamiento MoE compartido por bloque.
- Integración con el ecosistema PEFT (carga como adaptador LoRA sobre el base).
- Compatibilidad con prompts de código, matemáticas, razonamiento, QA, STEM y escritura (categorías evaluadas en SPEED-Bench).
- No es un modelo generativo autónomo: requiere el base `ukisai/Swift-Qwen4-35B-A3B` para funcionar.
- Capacidades multilingües, tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Aceleración de inferencia en producción: desplegar el base con este adaptador para reducir la latencia de decodificación en servicios de chat o generación de código, aprovechando la verificación por bloques de 16 tokens.
- Servidores de código asistido: en pipelines de autocompletado o generación de parches, el borrador propone bloques que el modelo grande valida, manteniendo la calidad del base con menor coste por token.
- Razonamiento multi-paso con modo think: la mezcla de entrenamiento incluye `think_prob=0.5`, por lo que el adaptador está expuesto a trayectorias de razonamiento y puede usarse en asistentes que alternan razonamiento explícito y respuesta directa.
- Evaluación de decodificación especulativa: como referencia reproducible para comparar estrategias de draft (chain, stock tree, LiteTree) sobre SPEED-Bench con 6 categorías.
- Investigación en decodificación con MoE: estudiar el efecto del enrutamiento compartido por bloque y del carry top-1 en la tasa de aceptación.
- Despliegue en una sola GPU de 40 GB: el entrenamiento se hizo en una A100-40GB, lo que indica que el adaptador y la cabeza pueden convivir con el base cuantizado en entornos de un solo acelerador.
- Fine-tuning ligero sobre el base: al ser un adaptador PEFT, puede combinarse con otros adaptadores o servir de plantilla para nuevos dominios.

## Benchmarks y rendimiento

Evaluación cualitativa sobre `nvidia/SPEED-Bench` (subconjunto retenido de 6 categorías), con `max_new_tokens=24`, `block_len=16` y `n_nodes=8`:

| Metrica | Valor |
|---|---|
| mean_chain_al | 1,585 |
| mean_stock_tree_al | 1,6167 |
| mean_litetree_al | 1,75 |
| litetree_exact_ar_match_rate | 0,3333 |
| litetree_val_replay_al | 2,1607 |
| stock_val_replay_al | 1,8393 |

Desglose por categoría (longitud media aceptada):

| Categoria | chain_al | stock_tree_al | litetree_al | exact_litetree |
|---|---|---|---|---|
| coding | 1,7143 | 1,6 | 2,0 | true |
| math | 1,4118 | 1,5 | 1,5 | false |
| reasoning | 1,4118 | 1,5 | 1,5 | false |
| qa | 1,8462 | 2,0 | 2,0 | true |
| stem | 1,4118 | 1,5 | 1,5 | false |
| writing | 1,7143 | 1,6 | 2,0 | false |

Métricas de entrenamiento: fase 1 (`el` 0,518, `ce` 2,1714, `al` 2,15) y fase 2 (`el` 0,7246, `ce` 3,3011, `al` 1,65). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador y la cabeza ocupan 0,5 GB; requieren el base `ukisai/Swift-Qwen4-35B-A3B` cargado.
- Entrenamiento realizado en una única A100 de 40 GB con expertos Q4 y PLE en CPU.
- VRAM de inferencia: no disponible de forma explícita; depende de la cuantización del base (35B con 8 expertos activos).
- GPU recomendadas: A100 40/80 GB, H100; en consumer, posible con cuantización agresiva del base, pero no confirmado.
- Opciones de despliegue: PEFT (carga del adaptador), con el marco SoloSpec de NVlabs para la decodificación especulativa. vLLM, llama.cpp, Ollama o TGI no están confirmados.
- Latencia y throughput: no disponibles; la métrica `al` (longitud aceptada) es el indicador indirecto de ganancia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-SoloSpec | LoRA + LiteTree para decodificación especulativa | adaptador sobre base 35B MoE | no disponible | no disponible | Hugging Face (SharkQuant) |
| SoloSpec (NVlabs) | Marco de decodificación especulativa | no disponible | no disponible | no disponible | GitHub NVlabs |
| Swift-Qwen4-35B-A3B (base) | MoE híbrido | 35B (8 activos) | no disponible | no disponible | Hugging Face (ukisai) |

No se dispone de datos de rendimiento de los comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el base `ukisai/Swift-Qwen4-35B-A3B` no genera texto.
- Licencia no especificada: no se puede confirmar el uso comercial; hay que verificar la del base y la del marco SoloSpec.
- Evaluación limitada: SPEED-Bench cualitativo con solo 24 tokens generados y 6 prompts; no hay benchmarks estándar.
- `litetree_exact_ar_match_rate` de 0,3333: en dos tercios de los casos la salida no coincide exactamente con la decodificación autoregresiva.
- En math, reasoning y stem la ganancia de LiteTree sobre stock tree es nula (1,5 en ambos).
- Idiomas y sesgos: no disponibles; el entrenamiento usa Nemotron (code/math/chat/stem), lo que puede desequilibrar hacia dominios técnicos.
- Riesgo de alucinación: heredado del base; el borrador no corrige la calidad, solo acelera.
- Restricciones de producción: requiere integración con SoloSpec y gestión de `ple_input_ids` y enrutamiento compartido; no es plug-and-play en servidores estándar.

## Enlaces

- Hugging Face: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-SoloSpec
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- SoloSpec (NVlabs): https://github.com/NVlabs/SoloSpec
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- SPEED-Bench: https://huggingface.co/datasets/nvidia/SPEED-Bench
