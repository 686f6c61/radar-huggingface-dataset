# tahamajs/qwen-2.5-0.5b-linformer-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-linformer-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` (494M parametros, 24 capas, dimension oculta 896, 14 cabezas de query y 2 de key/value con GQA) en el que se han sustituido quirurgicamente 18 de las 24 capas de atencion por el operador `linformer_attention` de la libreria NeuralOps, manteniendo las 6 capas restantes con atencion softmax GQA nativa de Qwen2. El objetivo es explorar atencion subcuadratica de complejidad lineal en modelos causales pequenos mediante "attention surgery" y destilacion de conocimiento posterior.

El autor aplica una topologia hibrida 3:1 (capas `[0,1,2,4,5,6,8,9,10,12,13,14,16,17,18,20,21,22]` con Linformer y `[3,7,11,15,19,23]` con GQA nativa como anclas de recuperacion contextual) y realiza una destilacion en dos etapas de representaciones ocultas sobre WikiText-2 (`wikitext-2-raw-v1`). El resultado publicado es una perplejidad de 900,43 en validacion, frente a 15,38 del profesor original: una degradacion severa que, no obstante, representa una recuperacion del 99,74% respecto al colapso inicial tras la cirugia (351.472,92 de perplejidad en zero-shot).

Es relevante como pieza de investigacion reproducible sobre eficiencia de atencion y como ejemplo de pipeline de destilacion offline con cache de representaciones, pero no como modelo listo para produccion: la brecha de perplejidad respecto al modelo base es de casi dos ordenes de magnitud. El repo ocupa 1,1 GB y se distribuye en safetensors con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) con 18/24 capas de atencion sustituidas por `LinformerAttention` (topologia hibrida 3:1) |
| Parametros totales | 486.998.656 (~487M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B soporta hasta 32K, pero este checkpoint no lo declara) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 928,94 MB, mas adapter) |
| Idiomas soportados | Ingles (`en` en la model card); multilingue no declarado |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adapter) |
| Libreria | neuralops |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Dataset de destilacion | Salesforce/wikitext (`wikitext-2-raw-v1`) |
| Descargas / likes | 129 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-11-10 / 2026-12-19 |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen2.5-0.5B` (24 bloques decoder, D=896, H_q=14, H_kv=2, d_h=64, RoPE con theta=1.000.000) y aplica una "cirugia de atencion" determinista: 18 capas pasan a usar `linformer_attention` (familia `linear` de NeuralOps, con soporte causal autoregresivo y manejo de GQA, dispatch de kernels CUDA/Triton/PyTorch en tres niveles) envueltas en `QwenAttentionAdapter`, mientras que las capas 3, 7, 11, 15, 19 y 23 conservan la atencion softmax GQA original como anclas de enrutamiento global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas, para evitar el colapso de proyecciones no inicializadas.

El entrenamiento consiste en una destilacion de representaciones ocultas en dos etapas ejecutada con la arquitectura de cache offline de representaciones de NeuralOps sobre una RTX 3090 de 24 GB (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 101 pasos) congela embeddings, MLPs y `lm_head` y entrena solo modulos de atencion y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, grad clipping 1.0, AMP FP16 con GradScaler), minimizando MSE por capa mas 0,25 veces (1 - coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70% del presupuesto, 25 pasos segun la informacion disponible, que aparece truncada) realiza destilacion end-to-end de representaciones. El protocolo se evalua a longitud de secuencia 512 con batch_size=8 y grad_accum=4.

## Capacidades

- Generacion de texto causal autoregresiva en ingles, con soporte conversacional declarado en los tags (`conversational`).
- Razonamiento y codigo: heredados estructuralmente del base Qwen2.5-0.5B, pero no verificados en este checkpoint; la perplejidad de 900,43 sugiere calidad muy degradada.
- Tool calling / function calling: no declarado en la model card; el base Qwen2.5 lo soporta, pero este checkpoint no lo garantiza tras la cirugia.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no declaradas; solo ingles en la model card.
- Modo thinking, vision o audio: no disponible.
- Atencion lineal/subcuadratica en 18 de 24 capas, con soporte causal y GQA mediante adapter.

## Casos de uso

- Investigacion sobre eficiencia de atencion: el checkpoint sirve como punto de partida reproducible para medir el impacto de sustituir atencion softmax por Linformer en modelos de 0,5B, comparando perplejidad pre y post destilacion con el profesor Qwen2.5-0.5B.
- Experimentos de destilacion de representaciones: el pipeline de dos etapas con cache offline de representaciones (0 MB de VRAM del profesor) es reutilizable en GPUs consumer de 24 GB para destilar otros modelos pequenos.
- Benchmarking de operadores NeuralOps: permite validar el rendimiento de `LinformerAttention` con dispatch CUDA/Triton/PyTorch y el adapter de GQA en un modelo real, no sintetico.
- Estudio de topologias hibridas: la configuracion 3:1 (18 capas lineales, 6 anclas GQA) se puede replicar con otras ratios para analizar el equilibrio entre coste computacional y recall de cabezas de induccion.
- Docencia y formacion: ejemplo didactico de "attention surgery" con herencia de pesos `q/k/v/o_proj` y expansion de cabezas KV, documentado paso a paso en la model card.
- Generacion de texto en ingles de baja exigencia: solo si se acepta la degradacion de perplejidad; no recomendado para tareas de produccion donde la fidelidad al base sea critica.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados por terceros):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia softmax GQA causal exacta |
| Perplejidad zero-shot del estudiante (pre-KD) | 351.472,92 | Tras transplantar 18/24 capas |
| Perplejidad post-KD del estudiante | 900,43 | Tras destilacion en dos etapas |
| Delta absoluto de perplejidad | -350.572,49 | Cambio logrado por la destilacion |
| Reduccion relativa de perplejidad | 99,74% | Recuperacion desde el pico post-cirugia |

Evaluado en WikiText-2 (`wikitext-2-raw-v1`, split validation) a longitud de secuencia 512, batch_size=8, grad_accum=4, sobre una NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB de pesos (928,94 MB) mas overhead de activaciones y cache KV; con contexto corto cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para inferencia; el entrenamiento de destilacion se realizo en una RTX 3090 de 24 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas; el modelo base de 0,5B es muy ligero.
- Opciones de despliegue: la libreria `neuralops` es la via nativa (con dispatch CUDA/Triton/PyTorch); al estar en safetensors con arquitectura Qwen2 modificada, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta garantizada y no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-linformer-attention-wikitext2` | ~487M | No disponible | 900,43 (post-KD) | MIT | Hugging Face, 129 descargas |
| `Qwen/Qwen2.5-0.5B` (profesor) | ~494M | Hasta 32K (segun Qwen) | 15,38 (referencia del autor) | Apache 2.0 (segun Qwen) | Hugging Face, ampliamente usado |
| `Qwen/Qwen2.5-1.5B` | ~1.540M | Hasta 32K (segun Qwen) | No disponible | Apache 2.0 (segun Qwen) | Hugging Face |
| Otros modelos 0,5B con atencion lineal | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa relevante es contra su propio profesor: el checkpoint experimental multiplica por casi 59 la perplejidad del base (900,43 frente a 15,38), por lo que no compite en calidad con Qwen2.5-0.5B original. Su interes es metodologico, no de rendimiento.

## Limitaciones y advertencias

- Degradacion severa de calidad: perplejidad de 900,43 frente a 15,38 del profesor; el modelo no es apto para tareas donde se espere la fidelidad del Qwen2.5-0.5B original.
- Riesgo alto de alucinacion y texto incoherente derivado de la destilacion incompleta; la etapa 2 de destilacion aparece truncada en la informacion disponible (25 pasos), lo que sugiere un entrenamiento parcial.
- Sesgos: no documentados en la model card; al entrenarse sobre WikiText-2 (texto enciclopedico en ingles), puede heredar sesgos del corpus y del profesor.
- Limitaciones de idioma: solo ingles declarado; no hay soporte multilingue verificado.
- Limitaciones de contexto: no se declara la longitud de contexto efectiva tras la cirugia; Linformer introduce proyecciones de longitud fija que pueden degradar el recall a contextos largos.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 segun Qwen) que conviene revisar antes de redistribuir.
- Caveat de produccion: la libreria `neuralops` es poco comun y el checkpoint no es compatible directamente con stacks estandar (vLLM, llama.cpp); requiere el adapter y el operador `LinformerAttention` para cargarse correctamente.
- Datos no verificados: las metricas son declaradas por el autor (`verified: false` en el model-index) y no han sido replicadas por terceros.
- Uso experimental: 0 likes y 129 descargas indican un artefacto de investigacion, no un modelo mantenido para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-linformer-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `LinformerAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/linformer_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
