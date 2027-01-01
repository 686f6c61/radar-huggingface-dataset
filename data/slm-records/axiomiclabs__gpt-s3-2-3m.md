# SLM-Records/AxiomicLabs__GPT-S3.2-3M

## Resumen

GPT-S3.2-3M es un modelo de lenguaje de 2.973.666 parametros (aproximadamente 3M) desarrollado por Axiomic Labs y distribuido a traves del repositorio SLM-Records en Hugging Face. Es la tercera iteracion de la arquitectura GPT-S3, reentrenada desde cero con 26.000 millones de tokens sobre una mezcla actualizada basada principalmente en un subconjunto filtrado de DCLM-X. Resuelve un problema de investigacion muy concreto: explorar arquitecturas hibridas de atencion lineal y atencion completa en el regimen de modelos ultrapequenos (<3M parametros), un rango donde cada componente arquitectonico pesa mucho en el rendimiento final.

La arquitectura combina 6 capas de Gated DeltaNet-2 (GDN-2), un mecanismo de atencion lineal con decaimiento completo de rango completo, y 2 capas de GQA con compuerta (capas 4 y 8), con un flujo residual basado en Full Attention Residuals (17 puntos de agregacion softmax aprendidos en profundidad). El contexto es de 1.024 tokens y el tokenizador es un BPE byte-level propio con division de digitos y vocabulario de 4.096 tokens.

Su relevancia actual es doble: por un lado, ofrece una referencia reproducible y de licencia Apache 2.0 para estudiar atencion lineal hibrida con RoPE parcial y Muon como optimizador en modelos de menos de 3M de parametros; por otro, lidera la categoria <3M del Open SLM Leaderboard de AxiomicLabs con un Indice Interno de 9,07, superando a sus predecesores GPT-S3.1-3M (7,83) y GPT-S3-3M (6,22).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 6 capas Gated DeltaNet-2 (atencion lineal) + 2 capas gated GQA, con Full Attention Residuals |
| Parametros totales | 2.973.666 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

Especificaciones adicionales:

| Parametro | Valor |
|---|---|
| Vocabulario | 4.096 tokens (BPE byte-level con division de digitos) |
| Dimension oculta | 144 |
| Numero de capas | 8 (6 GDN-2 + 2 gated GQA) |
| Cabezas GDN-2 | 3 x 48 |
| Cabezas de atencion | 3 query / 1 KV, head_dim 48 |
| Dimension rotatoria (RoPE parcial) | 24 de 48 |
| RoPE theta | 10.000 |
| Intermedio SwiGLU | 352 (2,44x) |
| Normalizacion | RMSNorm con upcast a float32 |
| Tokens de entrenamiento | 26B |
| Optimizador | Muon |
| Descargas / likes en el Hub | 0 / 0 |

## Arquitectura y entrenamiento

El modelo sigue el esquema GPT-S3 de Axiomic Labs: un transformer hibrido de 8 capas que alterna bloques de Gated DeltaNet-2 (atencion lineal) con bloques de atencion completa con compuerta, dispuestos como [GDN-2, GDN-2, GDN-2, gated GQA] x 2. Cada bloque GDN-2 usa 3 cabezas de dimension 48 con compuertas de borrado (`b`) y escritura (`w`) por canal, proyecciones de decaimiento y de compuerta de salida de rango completo, una convolucion causal corta de kernel 4, y q/k normalizados con L2. Las dos capas de atencion (4 y 8) usan GQA 3:1 con QK-norm y compuerta de salida sigmoide. La codificacion de posicion es RoPE parcial sobre 24 de las 48 dimensiones de atencion (las capas GDN-2 no la necesitan). El flujo residual es la innovacion mas distintiva: Full Attention Residuals con 17 agregaciones softmax aprendidas en profundidad, que reparten la contribucion de cada capa al estado residual. El feed-forward es SwiGLU con intermedio 352 (2,44x) y los embeddings estan atados al LM head.

El entrenamiento se realizo desde cero con la infraestructura TrainWork y 26.000 millones de tokens, sobre una mezcla dominada por un subconjunto filtrado de DCLM-X. No se menciona el uso de RLHF, DPO ni decodificacion especulativa en la informacion disponible. El desglose de parametros muestra que el 33% (1.216.512) corresponde a los MLP SwiGLU, un 20% a los embeddings (589.824, con LM head atado), un 34% (1.007.730) a los seis bloques GDN-2 y un 5% (152.256) a los dos bloques de GQA, mientras que las Full Attention Residuals apenas ocupan 4.896 parametros (17 puntos de agregacion).

## Capacidades

- Generacion de texto autoregresiva en ingles, con ventana de contexto de 1.024 tokens.
- Razonamiento basico de tipo pregunta-respuesta y tareas de sentido comun simples (HellaSwag, ARC, PIQA en la evaluacion interna).
- Aritmetica elemental limitada, evaluada en ArithMark-4; el tokenizador BPE con division de digitos esta disenado especificamente para representar numeros con mas fidelidad.
- Atencion lineal eficiente mediante Gated DeltaNet-2, lo que reduce el coste de secuencias largas frente a atencion densa.
- Capacidad multilingue: no disponible; solo ingles declarado.
- Tool calling / function calling: no disponible.
- Modo de razonamiento o thinking: no disponible.
- Vision, audio u otras modalidades: no disponibles.
- No se documenta soporte de agentes ni de razonamiento multi-paso.

## Casos de uso

- Investigacion academica sobre arquitecturas hibridas: el modelo sirve como banco de pruebas de 3M de parametros para estudiar el impacto de GDN-2, Full Attention Residuals y Muon en ablaciones reproducibles, con licencia Apache 2.0 y checkpoint publico.
- Docencia y demostraciones de atencion lineal: su reducido tamano permite entrenar y hacer fine-tuning en una sola GPU de consumo, lo que facilita explicar y visualizar el decaimiento de las compuertas y la agregacion residual.
- Pruebas de pipeline en entornos CI: al ocupar apenas megabytes, puede incluirse en tests de integracion de librerias de transformadores (custom_code, configuraciones propias) para validar cargas de modelos y scripts de inferencia sin costes de GPU grandes.
- Prototipado de tokenizadores: el BPE byte-level con division de digitos (vocabulario 4.096) permite experimentar con tokenizacion numerica y su efecto en tareas aritmeticas antes de escalar a modelos mayores.
- Evaluacion comparativa de modelos ultrapequenos: util para generar baselines reproducibles en lideres de comparacion como el Open SLM Leaderboard de AxiomicLabs y contrastar metodologias de evaluacion en la categoria <3M.
- Aprendizaje de optimizacion con Muon: el checkpoint y la configuracion publican un ejemplo concreto de entrenamiento from-scratch con Muon sobre 26B tokens, util para replicar recetas de optimizacion a baja escala.
- Generacion de texto corta en entornos embebidos: con 1.024 tokens de contexto y 3M de parametros, es viable en dispositivos con recursos muy limitados para tareas de completado de frases o clasificacion textual simple.

## Benchmarks y rendimiento

Resultados de evaluacion interna publicados en la model card:

| Modelo | Parametros | Int Index | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-4 |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| GPT-S3.2-3M | 2,97M | 9,07 | 28,45% | 37,75% | 23,12% | 61,43% | 24,30% |
| GPT-S3.1-3M | 2,97M | 7,83 | 28,25% | 38,09% | 22,61% | 59,19% | 24,53% |
| GPT-S3-3M | 2,97M | 6,22 | 27,71% | 34,55% | 23,12% | 57,13% | 25,34% |

Advertencias sobre estas cifras: se trata de una evaluacion interna y propietaria (AxiomicLabs), no publicada con metodologia externa; el Indice Interno es una metrica compuesta definida por el autor. Los datos corresponden a la version GPT-S3.2-3M y a sus predecesores, no a modelos internacionales de referencia. No se aportan resultados de benchmarks estandar ampliamente usados (MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que no se puede comparar directamente con la literatura.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 2.973.666 parametros en safetensors (alrededor de 6MB en fp32, ~3MB en fp16/bf16), la inferencia cabe holgadamente en cualquier GPU moderna; no se han publicado cifras oficiales de memoria, latencia ni throughput.
- GPU recomendadas: cualquier GPU consumer sirve (GTX 1060 o superior, RTX 2060/3060/4090); tambien puede ejecutarse en CPU sin aceleracion o incluso en Raspberry Pi si la implementacion nativa de las operaciones GDN-2 lo permite.
- Cabe en GPU consumer: si, practicamente en todas (incluso iGPU con memoria compartida), aunque el rendimiento dependera de los kernels implementados para GDN-2 y Full Attention Residuals.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere custom_code, no se garantiza compatibilidad con vLLM, TGI, llama.cpp u Ollama, ya que la arquitectura es personalizada y no hay conversiones GGUF publicadas).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
| :-- | --: | --: | :-- | :-- | :-- |
| GPT-S3.2-3M | 2,97M | 1.024 | Int Index 9,07 (evaluacion interna AxiomicLabs) | Apache 2.0 | Hugging Face (SLM-Records) |
| GPT-S3.1-3M | 2,97M | no disponible | Int Index 7,83 (evaluacion interna AxiomicLabs) | no disponible | Hugging Face (AxiomicLabs) |
| GPT-S3-3M | 2,97M | no disponible | Int Index 6,22 (evaluacion interna AxiomicLabs) | no disponible | Hugging Face (AxiomicLabs) |

No se dispone en la informacion proporcionada de comparaciones frente a modelos ultrapequenos de otros autores (por ejemplo de la familia Pythia, SmolLM u otros modelos <10M); por tanto, la comparativa en rendimiento con alternativas externas se considera no disponible.

## Limitaciones y advertencias

- Tamano muy reducido (2,97M parametros): el conocimiento almacenado es minimo, la calidad de generacion es muy limitada y el nivel de alucinacion en preguntas factuales es alto; no es adecuado para tareas reales de produccion sin fine-tuning especifico.
- Contexto corto: 1.024 tokens, insuficiente para tareas de contexto largo, documentos extensos o agentes con memoria.
- Solo ingles: no se ha validado el comportamiento en castellano ni en otros idiomas; las etiquetas declaran exclusivamente `en`.
- Evaluacion interna no verificable: los datos de benchmark provienen de una metrica propia del desarrollador (Int Index) sin metodologia publica ni reproduccion independiente; los valores absolutos (HellaSwag 28,45%, PIQA 61,43%) son propios de un modelo de 3M y no deben compararse con los de modelos de 1B o superiores.
- Arquitectura personalizada: el modelo requiere `custom_code` para cargarse en transformers; puede no ser compatible con runtimes estandar (vLLM, TGI, llama.cpp, Ollama) ni tener conversiones a GGUF.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion sin restricciones relevantes, siempre que se mantengan los avisos de atribucion y licencia; no obstante, el codigo personalizado incluido debe revisarse por si contiene licencias adicionales no declaradas.
- Sesgos y seguridad: no se ofrece informacion sobre filtros de seguridad, sesgos conocidos ni evaluacion de toxicidad; no existe una version aliased ni politicas de uso responsable documentadas.
- Sin datos sobre cuantizacion: no hay cuantizaciones publicadas (GPTQ, AWQ, GGUF) ni instrucciones de conversion.

## Enlaces

- Ficha del modelo en Hugging Face: https://huggingface.co/SLM-Records/AxiomicLabs__GPT-S3.2-3M
- Dataset mencionado (DCLM-X): https://huggingface.co/datasets/AxiomicLabs/DCLM-X
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
