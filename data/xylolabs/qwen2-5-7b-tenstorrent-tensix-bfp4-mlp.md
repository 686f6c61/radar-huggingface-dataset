# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B de Alibaba Qwen, adaptada por Xylolabs para su ejecucion sobre las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura transformer densa del original (7.615.616.512 parametros) pero sustituye parte de los pesos por formatos de bloque en coma flotante (BFP4 y BFP8) compatibles con el ecosistema tt-metal/ttnn. El objetivo no es otro que permitir inferencia de un LLM de 7B en hardware de Tenstorrent, que no usa CUDA y requiere pesos empaquetados en el layout de tiles propio de Tensix.

La relevancia de esta ficha radica en que es un ejemplo poco comun de cuantizacion hardware-especifica: no busca servir en GPUs convencionales, sino en aceleradores Tensix. El repositorio empaqueta dos variantes (bfp4 y bfp8) con tamanos de 6,262 GB y 9,114 GB respectivamente, y aporta metricas de divergencia KL frente a BF16 (0,05152 para BFP4 y 0,00133 para BFP8) sobre 8.184 posiciones de texto en ingles y coreano.

Es importante subrayar que se trata del modelo preentrenado base, no de una version instruida: continua texto y no sigue instrucciones de chat. Su licencia es Apache 2.0, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), pesos cuantizados en BFP4/BFP8 para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B, no confirmada en la model card) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | en (segun metadatos; la evaluacion KL incluye texto coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetados para tt-metal/ttnn) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer denso con atencion por cabezas y capas MLP convencionales. Xylolabs no reentrena el modelo: aplica cuantizacion de bloque en coma flotante (block floating point) sobre los pesos y los empaqueta en el layout de tiles de Tensix. En la variante BFP4, las matrices MLP usan bfloat4_b y la atencion bfloat8_b, mientras que el resto de pesos permanece en bf16; en BFP8, atencion y MLP usan bfloat8_b y el resto bf16. El repositorio incluye scripts (`pack_tensix.py`, `verify_grid.py`) para empaquetar y verificar la conversion, y la ejecucion sobre Tensix requiere tt-metal v0.81.1 y la opcion `--use_hf_rope`.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre fases de RLHF o DPO; esos datos corresponden al modelo base Qwen2.5-7B y no se detallan aqui. La innovacion tecnica destacable es la propia cuantizacion BFP hardware-especifica, que reduce el peso del modelo de ~15 GB en bf16 a 6,262 GB (BFP4) o 9,114 GB (BFP8), con una divergencia KL medida frente a BF16 sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano.

## Capacidades

- Generacion de texto autoregresiva (modelo preentrenado, no instruido).
- Continuacion de texto y modelado de lenguaje.
- Capacidades multilingues limitadas segun metadatos (en), aunque la evaluacion KL incluye coreano.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No hay evidencia en la model card de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de vision, audio ni multimodalidad.
- No hay evidencia de soporte de agentes o razonamiento multi-paso.
- Inferencia sobre NPU Tensix mediante tt-metal/ttnn y tt-transformers.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar un LLM de 7B en NPU Tensix usando tt-metal v0.81.1 y tt-transformers, sin depender de GPUs CUDA.
- Investigacion en cuantizacion hardware-especifica: comparar la divergencia KL de BFP4 (0,05152) frente a BFP8 (0,00133) para estudiar el impacto de la precision en el rendimiento del modelo.
- Generacion de texto en entornos de bajo consumo: la variante BFP4 ocupa 6,262 GB empaquetados, lo que facilita su carga en memoria DRAM de dispositivos Tensix con recursos limitados.
- Prototipado de pipelines de generacion de texto: usar el modelo como base para experimentos de continuacion de texto y evaluacion de calidad tras la cuantizacion.
- Validacion de toolchain: emplear los scripts `pack_tensix.py` y `verify_grid.py` para verificar el empaquetado y la conversion de pesos en flujos de trabajo de Tenstorrent.
- Benchmarking de precision: medir la degradacion de calidad (KL) en tareas de modelado de lenguaje en ingles y coreano para decidir entre BFP4 y BFP8 segun el presupuesto de memoria.

## Benchmarks y rendimiento

| Variante | Formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 6,262 | 0,05152 |
| Xylolabs BFP8 | Atencion y MLP bfloat8_b; resto bf16 | 9,114 | 0,00133 |

La KL se calcula sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el modelo esta pensado para NPU Tensix; el tamano empaquetado es de 6,262 GB (BFP4) y 9,114 GB (BFP8).
- GPU recomendadas: no disponible; el modelo no esta orientado a GPUs convencionales.
- Compatibilidad con GPU de consumo: no confirmada en la model card.
- Opciones de despliegue: tt-metal v0.81.1 con `--use_hf_rope`, tt-transformers, ttnn y scripts de empaquetado propios (`pack_tensix.py`, `verify_grid.py`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP | 7.615.616.512 | no disponible | BFP4/BFP8 para Tensix | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B (base) | 7.615.616.512 | no disponible en esta ficha | bf16 original | apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-7B (GPTQ, AWQ, GGUF) | 7.615.616.512 | no disponible | 4/8 bits para GPU/CPU | apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se dispone de datos de rendimiento de alternativas especificas para Tensix en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo preentrenado: no sigue instrucciones ni mantiene conversaciones de chat de forma fiable.
- La cuantizacion BFP4 introduce una divergencia KL de 0,05152 frente a BF16, superior a la de BFP8 (0,00133); puede degradar la calidad en tareas sensibles.
- El modelo esta disenado para hardware Tensix; no se garantiza su funcionamiento en GPUs convencionales ni en CPU.
- Requiere tt-metal v0.81.1 y la opcion `--use_hf_rope`; versiones distintas pueden no ser compatibles.
- Los metadatos indican solo ingles como idioma soportado, aunque la evaluacion KL incluye coreano.
- Riesgo de alucinacion inherente a los modelos de lenguaje preentrenados.
- Licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base y el aviso NOTICE.
- No hay informacion sobre sesgos especificos ni sobre el dataset de entrenamiento en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
