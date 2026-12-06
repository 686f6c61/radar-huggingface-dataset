# TensorFold/Inkling-2-Mini-TFQ-2.00

## Resumen

Inkling-2-Mini-TFQ-2.00 es una versión cuantizada del modelo thinkingmachines/Inkling-2-Mini, un Mixture-of-Experts (MoE) de 26.400 millones de parámetros con núcleo "looped" (tres pasadas sobre las capas L06..L17) desarrollado por Thinking Machines. Esta variante la publica TensorFold aplicando su formato propietario TFQ (TensorFold Quantization) en precisión TFP6 a 2,00 bits por peso, lo que reduce el checkpoint a 9,37 GiB en su núcleo y 9,96 GiB incluyendo la cabeza MTP opcional. El resultado es un modelo multimodal (image-text-to-text) que cabe en una GPU de 12 GB o en un Mac de 16 GB de memoria unificada, algo imposible con el checkpoint original.

La relevancia de esta ficha radica en que la cuantización a 2 bits suele degradar severamente la calidad, y aquí el autor reporta métricas de fidelidad medibles: KL de 0,070282 frente al modelo original, Top-1 del 92,62 % y Top-5 del 99,60 % sobre 102.350 predicciones held-out, con cero paradas prematuras en 46.262 tokens generados. Es un caso de estudio de cuantización agresiva con evaluación rigurosa, más que un modelo nuevo.

El modelo base combina atención, DeltaNet con compuerta, torre de visión, 128 expertos enrutados por capa y decodificación especulativa MTP nativa. La licencia Apache 2.0 permite uso comercial, aunque conviene verificar la licencia del checkpoint base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo looped (3 pasadas sobre L06..L17), atención + gated DeltaNet, torre de visión, cabeza MTP |
| Parametros totales | 1.927.460.352 (dato real de safetensors); el autor declara 26.4B para el modelo base |
| Parametros activos | no disponible (128 expertos enrutados por capa; activación exacta no publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 a 2,00 bpw (rango global 1,5–4,0 bpw); variantes A8 (Hadamard int8) y A16 (BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (TFQ, decodificación nativa a int8 sin LUT) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 24 capas físicas que ejecuta 48 visitas lógicas al transformer: las capas L06..L17 se recorren tres veces por token. Cada capa tiene 128 expertos enrutados, dimensión oculta H = 2304 e intermedia I = 1152, con vocabulario activo de 200.058 tokens y softcapping de logits final a 30,0. Incorpora atención estándar, gated DeltaNet, atención residual, torre de visión y una cabeza MTP para decodificación especulativa.

El proceso de cuantización de TensorFold es el elemento técnico diferencial. Calibra con el forward looped exacto de 48 visitas (diferencia máxima de 0,00000000 frente al modelo oficial), acumula Hessianos ponderados por w² de forma aditiva sobre las tres pasadas y aplica un MCKP templado global que asigna entre 1,5 y 4,0 bpw, con +0,10–0,24 bpw adicionales al núcleo looped. Las 9.216 matrices MoE (24 capas × 128 expertos × gate/up/down) se cuantizan con LDLQ-H en dos etapas y pulido de coordenadas en dos pasadas. Todo el resto del modelo (atención, DeltaNet, torre de visión, embeddings, lm_head, 3,59 GiB) permanece intacto. No hay información sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Generación de código, según los tags del modelo y los dominios de evaluación (chat, código, matemáticas, prosa, tool calls).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text, torre de visión).
- Tool calling y function calling, evaluado explícitamente como dominio held-out.
- Razonamiento multi-paso mediante el núcleo looped de tres pasadas.
- Decodificación especulativa nativa mediante la cabeza MTP opcional.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 12 GB: el núcleo de 9,37 GiB deja 2–2,6 GiB para KV cache, suficiente para asistentes conversacionales de contexto moderado en una RTX 4070 o RTX 3060 de 12 GB.
- Inferencia local en Apple Silicon de 16 GB: el checkpoint completo de 9,96 GiB reside íntegramente en memoria unificada, lo que permite prototipado offline sin servicios en la nube.
- Evaluación de pipelines de cuantización: sirve como referencia para comparar la degradación (KL 0,070282, Top-1 92,62 %) frente a las variantes 2.50, 3.00, 4.00 y 4.50 del mismo autor antes de elegir un tier en producción.
- Asistentes de código con tool calling en entornos con VRAM limitada: el modelo soporta function calling y fue evaluado en dominios de código y tool calls, por lo que puede integrarse en agentes de edición que invocan herramientas externas.
- Análisis de documentos con imagen: la torre de visión permite extraer información de capturas o diagramas combinándola con texto en un único pipeline image-text-to-text.
- Investigación sobre arquitecturas looped: al mantener intactas las capas no MoE y el bucle exacto, es útil para estudiar el efecto de la cuantización selectiva sobre componentes recurrentes frente a componentes densos.
- Despliegue en clústeres con ROCm o CUDA: los tags indican soporte para CUDA, ROCm y Apple Silicon, lo que facilita la portabilidad entre backends.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL modelo-texto (FP64, vocabulario 200.058) | 0,070282 |
| Top-1 | 92,62 % |
| Top-5 | 99,600 % |
| Delta de perplejidad (ΔPPL) | +4,686 % |
| Paradas prematuras | 0 de 46.262 (0,000 %) |
| Predicciones evaluadas | 102.350 (50 × 2.048, cinco dominios held-out) |
| Integridad de shards | 24/24 verificados XXH64 |

Comparativa interna de tiers TFQ del mismo modelo base:

| Tier | Núcleo / Total (con MTP) | KL | Top-1 | ΔPPL | Encaje |
|---|---:|---:|---:|---:|---|
| TFQ 2.00 | 9,37 / 9,96 GiB | 0,070282 | 92,62 % | +4,686 % | GPU 12 GB / Mac 16 GB |
| TFQ 2.50 | 10,79 / 11,38 GiB | 0,024393 | 95,44 % | +1,205 % | GPU 12–16 GB |
| TFQ 3.00 | 12,21 / 12,80 GiB | 0,014582 | 96,49 % | +0,497 % | GPU 16 GB / Mac 24 GB |
| TFQ 4.00 | 15,06 / 15,65 GiB | 0,004024 | 98,18 % | −0,079 % | GPU 24 GB |
| TFQ 4.50 | 16,48 / 17,08 GiB | 0,002631 | 98,56 % | +0,009 % | GPU 24 GB / Mac 24–32 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: 9,37 GiB para el núcleo; 9,96 GiB con la cabeza MTP.
- GPU de 12 GB: RTX 4070, RTX 3060 12 GB, con 2–2,6 GiB de margen para KV cache.
- GPU de 16 GB: RTX 5060 Ti, RTX 4060 Ti, RTX 4080, con unos 6 GiB de margen para contexto largo.
- Apple Silicon: 16 GB o 24 GB de memoria unificada, con el modelo 100 % residente.
- GPU de 24 GB: recomendable para los tiers superiores (TFQ 4.00 y 4.50).
- Despliegue: el autor no documenta backends concretos (vLLM, llama.cpp, Ollama, TGI) en la información disponible; el formato TFQ requiere el runtime TensorFold/TFQ.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-TFQ-2.00 | 1.927 M (safetensors); 26,4B base | no disponible | Apache 2.0 | Hugging Face, 0 descargas | 2,00 bpw, 9,37 GiB núcleo |
| Inkling-2-Mini-TFQ-2.50 | 26,4B base | no disponible | Apache 2.0 | Hugging Face | 2,50 bpw, KL 0,024393, 10,79 GiB |
| Inkling-2-Mini-TFQ-4.00 | 26,4B base | no disponible | Apache 2.0 | Hugging Face | 4,00 bpw, KL 0,004024, 15,06 GiB |
| thinkingmachines/Inkling-2-Mini | 26,4B | no disponible | no disponible | Hugging Face | Checkpoint original sin cuantizar |

No se dispone de datos de modelos de otros autores comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,00 bpw introduce una degradación medible: KL de 0,070282 y caída de Top-1 al 92,62 % frente al modelo original, con un aumento de perplejidad del 4,686 %.
- El recuento de parámetros en safetensors (1.927 millones) no coincide con los 26,4B declarados para el modelo base; conviene verificar la integridad antes de desplegar.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.
- Requiere el runtime TFQ de TensorFold; no es compatible directamente con vLLM, llama.cpp u Ollama según la información disponible.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos.
- El modelo base está marcado con `inference: false` en la model card, lo que puede indicar que la inferencia no está soportada de forma estándar en el ecosistema habitual.
- La licencia Apache 2.0 se aplica a esta cuantización, pero debe confirmarse la del checkpoint base original antes de uso comercial.
- La longitud de contexto no está publicada, lo que impide dimensionar el KV cache con precisión.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.00
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Variante TFQ 2.50: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.50
- Variante TFQ 3.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-3.00
- Variante TFQ 4.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.00
- Variante TFQ 4.50: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.50
- Inkling-2-Small (587B): https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-2.32
