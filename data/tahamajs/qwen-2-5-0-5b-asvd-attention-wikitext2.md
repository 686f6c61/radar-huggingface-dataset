# tahamajs/qwen-2.5-0.5b-asvd-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-asvd-attention-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atencion del decoder (75 %) por el operador `asvd_attention` (`ASVDAttention`) de la libreria NeuralOps, un mecanismo de atencion ASVD con descomposicion matricial de bajo rango factorizada, GQA, RoPE y LoRA. Las 6 capas restantes (indices 3, 7, 11, 15, 19 y 23) conservan la atencion softmax GQA original de Qwen2 como anclas de enrutamiento contextual, configurando una topologia hibrida 3:1.

Tras el transplante quirurgico, el modelo se sometio a una destilacion de conocimiento en dos etapas sobre representaciones ocultas con WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`) como corpus de destilacion. El resultado es un modelo de 483,7 millones de parametros (494M segun la model card) que reduce la perplejidad en WikiText-2 de 254.182,30 en zero-shot tras la cirugia a 77,30 tras la destilacion, frente a los 15,38 del profesor original.

Su relevancia es experimental y metodologica: sirve como banco de pruebas reproducible de "attention surgery" y destilacion de modelos compactos, no como un modelo listo para produccion. La licencia MIT y el formato de pesos estandar (safetensors, FP16) facilitan su inspeccion y reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only hibrido: 18/24 capas con `asvd_attention` (ASVD, SVD de bajo rango factorizado) y 6/24 capas con atencion GQA softmax nativa de Qwen2 |
| Parametros totales | 483.756.928 (metadatos del Hub); 494M segun la model card |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita; evaluado a longitud de secuencia 512 |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | MIT |
| Formato de pesos | Safetensors, FP16 completo (922,76 MB) mas adaptador; tamano del repo 1,1 GB |

Datos adicionales de arquitectura: dimension oculta D=896, 24 capas, H_q=14 cabezas de consulta, H_kv=2 cabezas KV, d_h=64, RoPE con theta=1.000.000, despacho de kernel en tres niveles (CUDA / Triton / PyTorch). Libreria: `neuralops`.

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica un transplante deterministico con ratio `hybrid_3_1`: las capas `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` usan `asvd_attention` envuelto en `QwenAttentionAdapter`, mientras que `[3, 7, 11, 15, 19, 23]` mantienen la atencion GQA softmax preentrenada para preservar el enrutamiento global y la recuperacion de contexto. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con una unica `o_proj` y expansion de cabezas KV de 2 a 14, evitando el colapso por proyecciones no inicializadas.

El operador `ASVDAttention` combina proyecciones factorizadas de bajo rango (coste O(B·N·r·(d + d_all))) con puntuacion de atencion O(B·H·N^2·d_k), soporte de GQA, RoPE y LoRA. La destilacion se realizo en dos etapas con cacheado offline de representaciones en una NVIDIA GeForce RTX 3090 de 24 GB (0 MB de VRAM del profesor en GPU):

- **Etapa 1 (30 % del presupuesto, 124 pasos):** alineacion de subespacio con backbone congelado; solo se entrenan modulos de atencion (`self_attn`) y normalizaciones de capa, con embeddings, MLP y `lm_head` congelados. AdamW (lr=2,0e-4, weight decay=0,01, gradient clipping=1,0), pesos maestros FP32 con AMP FP16 y `GradScaler`, objetivo MSE por capa sobre estados ocultos mas 0,25·(1 − coseno).
- **Etapa 2:** no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva causal en ingles, heredada de Qwen2.5-0.5B.
- Razonamiento basico y generacion de codigo de escala pequena (capacidades del modelo base, no verificadas tras la cirugia).
- Conversacion multi-turno: el pipeline declarado es `text-generation` y las etiquetas incluyen `conversational`.
- Soporte de tool calling / function calling: no disponible (no se declara en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en atencion subcuadratica: el modelo permite medir el impacto real de sustituir atencion softmax por un operador ASVD de bajo rango en un decoder pequeno, comparando perplejidad antes y despues de la destilacion con un protocolo reproducible sobre WikiText-2.
- Banco de pruebas de destilacion de conocimiento: la telemetria publicada (PPL zero-shot 254.182,30 frente a 77,30 post-destilacion) sirve de linea base para experimentos de alineacion de subespacios con backbone congelado en GPUs de consumo.
- Desarrollo de kernels CUDA/Triton: el despacho en tres niveles (CUDA / Triton / PyTorch) permite validar implementaciones de atencion factorizada contra una referencia funcional en un modelo de 0,5B que cabe en una RTX 3090.
- Prototipado de modelos compactos en ingles: al ocupar 1,1 GB en FP16 y estar bajo licencia MIT, es adecuado para experimentos academicos de generacion de texto en entornos con VRAM limitada, siempre que se acepte su calidad degradada.
- Estudio de topologias hibridas: la configuracion 3:1 (18 capas ASVD y 6 anclas GQA) permite analizar que capas requieren atencion softmax completa para mantener la recuperacion de contexto en modelos pequenos.
- Docencia y divulgacion: ilustra de forma concreta el flujo completo de cirugia de atencion, destilacion en dos etapas y evaluacion con perplejidad, con artefactos y codigo abiertos en NeuralOps.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados, `verified: false`), medidos en WikiText-2 (`wikitext-2-raw-v1`, split de validacion) con longitud de secuencia 512, batch size 8 y acumulacion de gradiente 4 sobre una RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia con atencion GQA softmax exacta |
| Perplejidad del estudiante zero-shot pre-KD | 254.182,30 | Inmediatamente tras el transplante de 18/24 capas |
| Perplejidad del estudiante post-KD | 77,30 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto de perplejidad | -254.105,00 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplejidad | 99,97 % | Recuperacion desde el pico zero-shot |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB para pesos (922,76 MB) mas overhead de activaciones y cache KV; el modelo cabe holgadamente en cualquier GPU de 4 GB o superior.
- GPU recomendadas: el autor valido el entrenamiento de destilacion en una NVIDIA GeForce RTX 3090 de 24 GB; para inferencia bastan GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 2-4 GB de VRAM.
- Opciones de despliegue: la libreria declarada es `neuralops`, que implementa el operador `asvd_attention`; el uso con vLLM, llama.cpp, Ollama o TGI no esta documentado y requeriria portar el operador personalizado, ya que las capas transplantadas no son atencion Qwen2 estandar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-asvd-attention-wikitext2` | 483,7M (494M segun model card) | No disponible (evaluado a 512) | 77,30 (post-KD, no verificado) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 tokens (modelo base) | 15,38 | Apache 2.0 | Hugging Face, ecosistema estandar (Transformers, vLLM, llama.cpp) |
| Otros checkpoints de NeuralOps Attention Zoo | No disponible | No disponible | No disponible | MIT (segun repositorio) | Hugging Face |

El modelo es una variante experimental del propio Qwen2.5-0.5B, por lo que la comparacion natural es contra su profesor: mismo tamano aproximado, pero una perplejidad 5 veces mayor (77,30 frente a 15,38) tras la destilacion. No se dispone de datos de otros modelos comparables de atencion subcuadratica en el mismo rango de tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad degradada: la perplejidad post-destilacion (77,30) es aproximadamente 5 veces la del profesor (15,38); no es apto para tareas de produccion que exijan la calidad de Qwen2.5-0.5B.
- El checkpoint zero-shot tras la cirugia tenia una perplejidad de 254.182,30, lo que indica que el transplante sin destilacion colapsa el modelo; cualquier uso requiere los pesos ya destilados.
- Sesgos conocidos: no disponibles; al derivar de Qwen2.5-0.5B y destilarse solo sobre WikiText-2 en ingles, hereda los sesgos del profesor y el sesgo de dominio del corpus de destilacion.
- Riesgo de alucinacion: no disponible de forma especifica; los modelos de 0,5B tienen alta propension a generar contenido incorrecto, agravada por la degradacion de perplejidad.
- Limitaciones de contexto e idioma: solo ingles declarado; la longitud de contexto efectiva no esta documentada y las evaluaciones se hicieron a 512 tokens.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene licencia Apache 2.0, cuyos terminos deben respetarse igualmente.
- Caveat de produccion: las 18 capas transplantadas usan un operador personalizado (`asvd_attention`) que no es compatible con los runtimes estandar; el despliegue exige la libreria NeuralOps o un port del operador.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) y proceden unicamente del autor.
- El modelo tiene 0 likes y 134 descargas en el Hub, lo que refleja una validacion comunitaria practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-asvd-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de `asvd_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/asvd_attention.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
