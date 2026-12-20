# tahamajs/qwen-2.5-0.5b-lola-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-lola-attention-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que el autor ha sustituido 18 de las 24 capas de atencion del decoder (topologia hibrida 3:1) por el operador `lola_attention` (`LoLAAttention`, atencion lineal de bajo rango con cache dispersa) de la libreria NeuralOps. Las 6 capas restantes mantienen la atencion GQA softmax original de Qwen2 como anclas de recuperacion global. Tras la cirugia se aplico una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`).

El modelo resuelve un problema de investigacion: evaluar si un modelo causal compacto de 0,5B puede sostener atencion subcuadratica en la mayoria de sus capas sin perder demasiada calidad de lenguaje, midiendo la perplejidad en WikiText-2. Es relevante porque documenta de forma transparente el coste de la sustitucion (perplejidad de 342.001 en zero-shot tras la cirugia) y la recuperacion lograda por destilacion (78,79), frente a la linea base del profesor (15,38).

El checkpoint tiene 481.690.240 parametros, se distribuye en safetensors con pesos completos en FP16 (918,81 MB) mas un adaptador, y se publica bajo licencia MIT. No es un modelo listo para produccion: es un artefacto de experimentacion de arquitectura de atencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal Qwen2 con atencion hibrida: 18/24 capas `lola_attention` (lineal de bajo rango con cache dispersa) y 6/24 capas GQA softmax nativas |
| Parametros totales | 481.690.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado a longitud de secuencia 512) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; el autor no documenta cuantizaciones) |
| Idiomas soportados | ingles (segun la model card); el resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos completos FP16, 918,81 MB) + adaptador |

Datos adicionales del modelo base Qwen2.5-0.5B: 24 capas, dimension de modelo D=896, 14 cabezas de consulta, 2 cabezas KV, dimension por cabeza 64, RoPE con theta=1.000.000.

## Arquitectura y entrenamiento

La arquitectura parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugia de atencion" determinista con ratio `hybrid_3_1`. Las capas con indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `lola_attention` envuelto en `QwenAttentionAdapter`; las capas [3, 7, 11, 15, 19, 23] conservan la atencion GQA softmax preentrenada. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y una unica proyeccion de salida, para evitar el colapso de proyecciones no inicializadas.

`LoLAAttention` combina atencion lineal de bajo rango con cache dispersa: los subsistemas de cache (reciente, dispersa y de bajo rango) solo se activan durante la decodificacion autoregresiva (N_q == 1); en prefill y entrenamiento la cache se omite para preservar el enmascaramiento causal. El operador soporta GQA, RoPE y despacho de kernel en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consistio en destilacion de representaciones ocultas en dos etapas sobre WikiText-2, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con cache offline de representaciones del profesor (0 MB de VRAM del profesor). La etapa 1 (30% del presupuesto, 123 pasos) congela embeddings, MLPs y `lm_head` y entrena solo modulos de atencion y layer norms con AdamW (lr=2.0e-4, weight_decay=0.01, clipping 1.0), pesos maestros FP32 con AMP FP16 y GradScaler, minimizando MSE por capa mas 0,25 veces (1 - coseno). La etapa 2 (70% del presupuesto, 269 pasos) realiza destilacion extremo a extremo con un termino de alineacion mas estricto (MSE mas 0,50 veces (1 - coseno)).

## Capacidades

- Generacion de texto autoregresiva causal en ingles.
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-0.5B, aunque degradados por la sustitucion de capas y la destilacion sobre un corpus de lenguaje general.
- Soporte de atencion GQA y RoPE, con cache de decodificacion especifica de `lola_attention`.
- Capacidad multilingue: la model card declara solo ingles; no hay evaluacion multilingue.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explicito, vision ni audio.
- No hay evidencia publicada de comportamiento agentico o razonamiento multi-paso en este checkpoint.

## Casos de uso

- Investigacion en atencion subcuadratica: banco de pruebas para medir el impacto de sustituir atencion softmax por atencion lineal de bajo rango en modelos de 0,5B, usando la perplejidad en WikiText-2 como metrica de control.
- Validacion de tecnicas de destilacion de representaciones: el checkpoint sirve para reproducir el protocolo de dos etapas (alineacion de subespacio y destilacion extremo a extremo) y comparar presupuestos de pasos.
- Desarrollo de kernels y operadores: permite probar el despacho CUDA/Triton/PyTorch de `LoLAAttention` y el adaptador `QwenAttentionAdapter` en un modelo real de 24 capas.
- Estudio de topologias hibridas: comparar el ratio 3:1 (18 capas lineales, 6 anclas GQA) frente a otras configuraciones para determinar cuantas capas softmax necesita un modelo compacto.
- Evaluacion de coste de cirugia: medir la caida de calidad inmediata tras el transplante (perplejidad 342.001) y la recuperacion tras destilacion (78,79) como referencia para futuros experimentos.
- Docencia y formacion: ejemplo reproducible de modificacion de arquitectura y destilacion con presupuesto de VRAM reducido (una RTX 3090 de 24 GB).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model-index de la model card (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad del estudiante zero-shot tras cirugia (pre-KD) | 342.001,00 | Inmediatamente despues del transplante de 18/24 capas |
| Perplejidad del estudiante destilado (post-KD) | 78,79 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto de perplejidad | -341.922,20 | Cambio logrado por destilacion |
| Reduccion relativa de perplejidad | 99,98% | Recuperacion desde el pico zero-shot |

Dataset: WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), split de validacion, longitud de secuencia 512, batch_size=8, grad_accum=4, sobre NVIDIA GeForce RTX 3090 24 GB. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 para los pesos (918,81 MB) mas cache KV y activaciones; el modelo base tiene 481,7M de parametros, por lo que en cuantizacion de 8 bits rondaria 0,5 GB y en 4 bits unos 0,3 GB (estimacion, no documentada por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para FP16; el autor uso una NVIDIA GeForce RTX 3090 de 24 GB para la destilacion.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: la libreria declarada es `neuralops`, necesaria para cargar el operador `lola_attention`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no es GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `tahamajs/qwen-2.5-0.5b-lola-attention-wikitext2` | 481,7M | no disponible | 78,79 (post-KD) | MIT | Hugging Face, libreria neuralops |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M segun model card | no disponible | 15,38 | no disponible en la informacion | Hugging Face |
| Alternativas de 0,5B (p. ej. Qwen2.5-0.5B-Instruct, SmolLM2-360M) | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos medidos es frente al propio modelo base: el checkpoint destilado queda 5,1 veces por encima en perplejidad (78,79 frente a 15,38). No hay datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) para comparar con alternativas.

## Limitaciones y advertencias

- Perplejidad muy superior a la del modelo base (78,79 frente a 15,38): la calidad de generacion es sustancialmente peor que la de Qwen2.5-0.5B.
- El pico de perplejidad zero-shot tras la cirugia (342.001) indica que la sustitucion de capas es altamente disruptiva y que el checkpoint depende criticamente de la destilacion aplicada.
- Entrenado y evaluado unicamente sobre WikiText-2 en ingles; no hay evidencia de generalizacion a otros dominios ni idiomas.
- Riesgo de alucinacion elevado por el tamano (0,5B) y por la degradacion de calidad; no apto para tareas de fiabilidad alta.
- Requiere la libreria `neuralops` y el operador `lola_attention` para cargar la arquitectura; no es un checkpoint estandar de transformers ni dispone de versiones GGUF para llama.cpp.
- La cache de `lola_attention` solo se activa en decodificacion autoregresiva (N_q == 1); el comportamiento en prefill y entrenamiento omite la cache.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse por separado.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`).
- Sin soporte documentado de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-lola-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de `lola_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/lola_attention.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
