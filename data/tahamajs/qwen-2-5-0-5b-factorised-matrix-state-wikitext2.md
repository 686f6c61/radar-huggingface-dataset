# tahamajs/qwen-2.5-0.5b-factorised-matrix-state-wikitext2

## Resumen

`qwen-2.5-0.5b-factorised-matrix-state-wikitext2` es un checkpoint experimental publicado por el usuario tahamajs (Hoosha AI) dentro del proyecto Attention Surgery Zoo. Parte del modelo base `Qwen/Qwen2.5-0.5B` (536 millones de parámetros de pesos en el Hub, 24 capas, D=896, 14 cabezas de consulta y 2 de clave/valor) y sustituye 18 de sus 24 bloques de atención por el operador `factorised_matrix_state` (atención lineal recurrente con estado matricial factorizado mediante SVD) de la librería NeuralOps, manteniendo 6 capas con la GQA softmax original como anclas (esquema híbrido 3:1). Tras la cirugía, el modelo se sometió a una destilación de conocimiento en dos etapas sobre WikiText-2.

El propósito no es tanto ofrecer un modelo listo para producción como servir de punto de comparación controlado entre arquitecturas de atención subcuadráticas y la atención softmax estándar. La relevancia radica en que documenta con cifras reproducibles el coste de la cirugía y la recuperación posible: la perplejidad en WikiText-2 pasa de 420.412,82 tras el trasplante en frío a 343,56 después de la destilación, frente a 15,38 del profesor original Qwen2.5-0.5B.

Se publica bajo licencia MIT, con pesos en safetensors (FP16 completo, aproximadamente 1023,15 MB) y una librería propia (`neuralops`) que no forma parte del ecosistema estándar de Transformers. A fecha de la consulta acumula 211 descargas y ningún "me gusta".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only Qwen2 híbrido: 18/24 capas con atención lineal recurrente de estado matricial factorizado (`factorised_matrix_state`, familia `svd`) y 6/24 capas con GQA softmax nativa (esquema `hybrid_3_1`) |
| Parametros totales | 536.396.668 (metadatos del Hub); el modelo base Qwen2.5-0.5B declara 494M con 24 capas, D=896, Hq=14, Hkv=2, dh=64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la evaluacion se realizo con secuencia de longitud 512 y RoPE con theta = 1.000.000 gestionado por adaptador |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (etiqueta `language: en` en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo, ~1023,15 MB) mas adaptador; el repositorio ocupa 1,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugia de atención" determinista sobre sus 24 bloques decodificadores. Los índices de capa 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21 y 22 se sustituyen por el operador `FactorisedMatrixState`, envolviendo en `QwenAttentionAdapter`. Los índices 3, 7, 11, 15, 19 y 23 conservan la atención GQA softmax preentrenada para mantener cabezas de inducción y recuperación contextual global. Cada capa trasplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador admite uso causal y no causal, gestión de GQA y despacho de kernels en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`) mediante la arquitectura de caché offline de representaciones de NeuralOps, ejecutada en una única NVIDIA GeForce RTX 3090 de 24 GB y sin VRAM ocupada por el profesor. La etapa 1 (30 % del presupuesto, 66 pasos) congela embeddings, MLP y `lm_head` y solo entrena módulos de atención y normalizaciones, con AdamW (lr=2,0e-4, weight decay 0,01), recorte de gradiente 1,0 y precisión mixta con `GradScaler`. La segunda etapa y el detalle completo de las funciones de pérdida no se recogen en la información disponible.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Atención de complejidad subcuadrática en el 75 % de las capas, orientada a reducir el coste computacional y de memoria frente a la softmax completa.
- Soporte de GQA y RoPE mediante adaptador, lo que permite reutilizar los tensores de proyección del modelo base.
- Compatibilidad con inferencia causal y no causal a nivel de operador (relevante para experimentos de arquitectura, no necesariamente para el pipeline de generación).
- Conocimiento de dominio limitado al corpus de destilación (WikiText-2) en esta fase experimental.
- Capacidades de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Benchmark de arquitecturas de atención: sirve como variante experimental en la Attention Surgery Zoo para medir perplejidad y coste computacional frente a GQA softmax y a otras topologías de la misma familia; su valor es comparativo, no de producto.
- Estudio de destilación tras trasplante quirúrgico: permite reproducir cómo una red destilada recupera (o no) calidad tras sustituir capas, con telemetría pública en `Hooshaai/neuralops-results`.
- Investigación en atención lineal y recurrentes: el operador `factorised_matrix_state` con soporte causal y GQA puede evaluarse como componente en prototipos de modelos compactos.
- Validación de integración con la librería `neuralops`: útil para desarrolladores que quieran probar el despacho de kernels CUDA/Triton/PyTorch en una RTX 3090 y verificar la serialización determinista de pesos.
- Experimentos de ablación sobre la proporción híbrida: la topología `hybrid_3_1` (18/24 capas trasplantadas) sirve de referencia para explorar ratios alternativos en modelos de 0,5B.
- Docencia y divulgación técnica: ilustra de forma cuantificada el impacto de la cirugia de atención (perplejidad de 420.412,82 a 343,56) en un caso controlado y reproducible.
- Generación de texto en inglés de baja criticidad: puede emplearse como modelo de pruebas en entornos de desarrollo, siempre asumiendo la calidad muy inferior al Qwen2.5-0.5B original.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card (split de validacion de WikiText-2 `wikitext-2-raw-v1`, secuencia 512, `batch_size=8`, `grad_accum=4`, RTX 3090 24 GB):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad del estudiante tras cirugia (cero-shot) | 420.412,82 | Inmediatamente tras trasplantar 18/24 capas |
| Perplejidad del estudiante tras destilacion (post-KD) | 343,56 | Verificada: no (`verified: false` en el model-index) |
| Delta absoluto de perplejidad | -420.069,27 | Cambio logrado con la destilacion |
| Reduccion relativa de perplejidad | 99,92 % | Recuperacion respecto al pico post-cirugia |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- El checkpoint se publica en FP16 completo: aproximadamente 1023,15 MB de pesos, mas adaptador y estados de inferencia auxiliares. Con 536 millones de parametros en FP16 se situa en torno a 1,1 GB solo de pesos.
- El autor documento el proceso de destilacion en una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM del profesor gracias a la cache offline de representaciones.
- Cabe en GPU de consumo: cualquier tarjeta con 2-3 GB o mas de VRAM libre deberia poder cargarlo en FP16 (por ejemplo RTX 3060 de 12 GB, RTX 4070, RTX 4090). No se proporcionan mediciones de latencia ni throughput.
- Opciones de despliegue: la libreria `neuralops` es la via directa; no hay variantes publicadas en GGUF ni soporte documentado para llama.cpp, Ollama, vLLM o TGI. El despacho de kernels incluye caminos CUDA, Triton y PyTorch.
- Requiere un adaptador `QwenAttentionAdapter` para las capas trasplantadas, por lo que no puede cargarse como un checkpoint Qwen2 estandar sin integrar la libreria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-factorised-matrix-state-wikitext2` | 536,4M (494M base) | no disponible (evaluado a 512) | 343,56 post-KD | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | no disponible en la informacion | 15,38 | Apache 2.0 (modelo base) | Hugging Face, Transformers |
| Otras variantes de Attention Surgery Zoo | no disponible | no disponible | no disponible | MIT | Leaderboard `Hooshaai/Attention-Zoo-Leaderboard` |

La diferencia de perplejidad entre profesor y estudiante (15,38 frente a 343,56) muestra que, pese a la recuperacion del 99,92 % respecto al estado post-cirugia, el modelo esta lejos de igualar al Qwen2.5-0.5B original. No hay datos publicados para comparar con otras alternativas subcuadraticas del mismo tamano.

## Limitaciones y advertencias

- Perplejidad muy elevada (343,56 frente a 15,38 del profesor): la calidad de generacion en ingles sera sustancialmente inferior a la del Qwen2.5-0.5B original; no esta pensado para uso en produccion.
- Metrica no verificada: el resultado del model-index aparece con `verified: false`; todos los datos proceden del propio autor.
- Sesgos: no se documenta analisis de sesgos; al destilarse sobre WikiText-2, el dominio y el estilo de texto quedan sesgados hacia ese corpus.
- Riesgo de alucinacion: alto de forma esperada por la degradacion de perplejidad; la destilacion de representaciones no garantiza coherencia factual.
- Idioma: etiqueta `language: en`; no hay garantias ni evaluacion en castellano u otros idiomas.
- Restricciones de licencia: MIT para el checkpoint, pero el modelo base Qwen2.5-0.5B puede tener condiciones propias (el autor enlaza la licencia en su repositorio de GitHub); conviene revisar ambas antes de un uso comercial.
- Dependencia de una libreria experimental (`neuralops`) con operadores personalizados (CUDA/Triton): no hay hoja de ruta de mantenimiento ni integracion con Transformers.
- Longitud de contexto no documentada: la evaluacion se limita a secuencias de 512 tokens; no se garantiza estabilidad para contextos largos.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ) ni resultados de benchmarks de tareas (razonamiento, codigo, matematicas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-factorised-matrix-state-wikitext2
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Operador `factorised_matrix_state`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/factorised_matrix_state.py
- Licencia MIT en el repositorio: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Leaderboard Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Resultados brutos: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Paper o blog tecnico: no disponible en la informacion proporcionada.
