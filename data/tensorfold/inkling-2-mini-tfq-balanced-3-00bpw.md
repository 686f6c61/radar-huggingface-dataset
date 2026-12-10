# TensorFold/Inkling-2-Mini-TFQ-Balanced-3.00bpw

## Resumen

Inkling-2-Mini TFQ 3.00 es una cuantización del modelo base thinkingmachines/Inkling-2-Mini, un Mixture-of-Experts (MoE) de 26.400 millones de parámetros con núcleo en bucle ("looped transformer") desarrollado por Thinking Machines. Esta versión la publica TensorFold aplicando su formato propietario TFQ (TensorFold Quantization) en variante TFP6 a 3,00 bits por peso, con decodificación nativa a int8 con signo sin tablas de consulta (zero-LUT). El objetivo es claro: hacer que un MoE multimodal de 26B quepa y funcione en una GPU de 16 GB o en un Mac de 24 GB de memoria unificada, manteniendo una fidelidad alta respecto al checkpoint original.

El modelo resuelve el problema clásico de los MoE grandes: el coste de memoria. Frente a cuantizaciones genéricas, TFQ aplica una calibración consciente del bucle de tres pasadas del núcleo, de modo que las capas que se ejecutan repetidamente (L06..L17) reciben más bits que las de preámbulo y cola. El resultado son 12,21 GiB de núcleo (12,80 GiB con la cabeza MTP opcional) y una divergencia KL de 0,014582 frente al modelo original en texto de modelo, con un Top-1 del 96,49%.

Es relevante ahora porque combina tres tendencias: MoE con decodificación especulativa nativa (MTP), arquitecturas con bucles de capas para reutilizar parámetros, y formatos de cuantización de bajo nivel de bits orientados a hardware de consumo. La licencia Apache 2.0 y el soporte declarado para CUDA, ROCm y Apple Silicon lo hacen atractivo para despliegues locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con núcleo en bucle (looped transformer), 24 capas físicas ejecutando 48 visitas de transformer, 128 expertos enrutados por capa, H=2304, I=1152, torre de visión, cabeza MTP de decodificación especulativa |
| Parametros totales | 1.927.460.352 en safetensors del repo (el modelo base se describe como 26.4B; el recuento del artefacto cuantizado no coincide con esa cifra y no se detalla la discrepancia) |
| Parametros activos | no disponible (128 expertos enrutados por capa, sin dato de expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 a 3.00 bpw (variantes tfp6_a8 con activaciones int8 + Hadamard 128x128, y tfp6_a16 con activaciones BF16); familia completa en 2.00, 2.50, 3.00, 4.00 y 4.50 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (TFQ, 24 shards verificados XXH64) + mtp.safetensors opcional |

## Arquitectura y entrenamiento

El modelo base es un MoE con un núcleo en bucle: 24 capas físicas que ejecutan 48 visitas lógicas de transformer, con las capas L06 a L17 repetidas tres veces por token. Cada capa contiene 128 expertos enrutados con dimensión oculta H=2304 e intermedia I=1152, vocabulario activo de 200.058 tokens y softcapping de logits finales a 30,0. Incluye torre de visión (pipeline image-text-to-text) y una cabeza MTP (multi-token prediction) para decodificación especulativa nativa. El checkpoint original mezcla capas L00..L19 en NVFP4 nativo y L20..L23 en MXFP8 nativo.

El trabajo de TensorFold no reentrena: cuantiza los 9.216 matrices MoE enrutadas (24 capas × 128 expertos × {gate, up, down}) directamente desde el checkpoint oficial. La calibración ejecuta la pasada completa de 48 visitas (con diferencia máxima absoluta de 0,00000000 frente al forward oficial de Inkling2LoopForCausalLM) y acumula Hessianos aditivos ponderados por w² y sensibilidades del jacobiano del SwiGLU con softcapping en las tres pasadas del núcleo, de modo que las capas en bucle reciben entre 0,10 y 0,24 bpw adicionales. La asignación de bits usa un MCKP global temperado con LDLQ-H en dos etapas y pulido de coordenadas en dos pasadas. Todo lo que no es MoE (atención, DeltaNet con compuertas, attn_res, torre de visión, embeddings, lm_head, 3,59 GiB) se mantiene verbatim del upstream.

## Capacidades

- Generación de texto conversacional y de prosa en inglés (los dominios evaluados son chat, código, matemáticas, prosa y tool calls).
- Generación de código, según los tags del modelo y el dominio de evaluación "coding".
- Razonamiento matemático (dominio "math" en la evaluación de fidelidad).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, torre de visión incluida y no cuantizada).
- Tool calling / function calling (dominio "tool calls" evaluado explícitamente).
- Decodificación especulativa nativa mediante cabeza MTP opcional.
- Ejecución de activaciones en int8 con transformada de Hadamard 128x128 (tfp6_a8) o en BF16 (tfp6_a16).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con 12,21 GiB de núcleo cabe en una RTX 4080/5080 de 16 GB dejando 3,2–3,8 GiB para caché KV, suficiente para sesiones multi-turno de longitud moderada sin salir del hardware doméstico.
- Generación de código en estación de trabajo: el modelo conserva el 96,49% de Top-1 frente al original en texto de modelo, lo que permite usarlo como autocompletado y generación de funciones en entornos con GPU única, integrándolo en flujos de edición asistida.
- Automatización con tool calling: al mantener fidelidad alta en el dominio de llamadas a herramientas, puede orquestar APIs y ejecutar flujos multi-paso en pipelines de agentes locales.
- Procesamiento de documentos con imagen: la torre de visión se mantiene intacta, de modo que puede extraer y razonar sobre capturas, diagramas o formularios en aplicaciones de digitalización.
- Despliegue en Apple Silicon: con 12,80 GiB incluyendo MTP, reside por completo en memoria unificada de un Mac de 24 GB, útil para desarrollo y demos sin GPU dedicada.
- Servicio de inferencia de bajo coste: en una RTX 3090/4090 con 24 GB quedan más de 11 GiB para caché KV, lo que permite servir peticiones concurrentes de contexto largo con un solo acelerador.
- Investigación sobre cuantización: las cinco variantes (2,00 a 4,50 bpw) con métricas KL y Top-1 publicadas permiten estudiar el compromiso entre bits y fidelidad en arquitecturas con bucles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados son métricas de fidelidad de cuantización frente al modelo original, sobre 50 secuencias de 2.048 tokens (102.350 predicciones, incluidas 46.262 de texto de modelo) y log-probabilidades FP64 sobre el vocabulario completo de 200.058 tokens.

| Metrica | TFQ 2.00 | TFQ 2.50 | TFQ 3.00 (este) | TFQ 4.00 | TFQ 4.50 |
|---|---|---|---|---|---|
| Núcleo / total con MTP | 9,37 / 9,96 GiB | 10,79 / 11,38 GiB | 12,21 / 12,80 GiB | 15,06 / 15,65 GiB | 16,48 / 17,08 GiB |
| KL modelo-texto | 0,070282 | 0,024393 | 0,014582 | 0,004024 | 0,002631 |
| Top-1 | 92,62% | 95,44% | 96,49% | 98,18% | 98,56% |
| Top-5 | 99,600% | 99,922% | 99,963% | 99,998% | 99,998% |
| Delta de perplejidad | +4,686% | +1,205% | +0,497% | -0,079% | +0,009% |
| Paradas prematuras | 0 | 0 | 0/46.262 (0,000%) | 0 | 0 |

## Requisitos de hardware

- VRAM de inferencia: 12,21 GiB de núcleo sin MTP; 12,80 GiB con la cabeza MTP (0,59 GiB).
- GPU de 16 GB (RTX 5080, 4080, 5060 Ti 16 GB): cabe con 3,2–3,8 GiB de margen para caché KV.
- GPU de 24 GB (RTX 3090, 4090): margen superior a 11 GiB para contexto largo y MTP.
- Apple Silicon: residente al 100% en memoria unificada de 24 GB o más (32 GB recomendable con MTP y contexto largo).
- Cabe en GPU de consumo: sí, desde 16 GB en la variante de 3,00 bpw; las variantes 2,00 y 2,50 caben en 12 GB.
- Opciones de despliegue: el repo declara soporte para CUDA, ROCm y Apple Silicon; no se especifican frameworks concretos (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini TFQ 3.00 (este) | 26,4B MoE (base) | no disponible | Apache 2.0 | Hugging Face, 24 descargas | 12,21 GiB núcleo, Top-1 96,49% |
| Inkling-2-Mini (original) | 26,4B MoE | no disponible | no disponible | Hugging Face | Referencia de fidelidad; requiere mucho más espacio |
| Inkling-2-Mini TFQ 4.50 | 26,4B MoE (base) | no disponible | Apache 2.0 | Hugging Face | 16,48 GiB núcleo, Top-1 98,56%, requiere 24 GB |
| Inkling-2-Small (587B) | 587B | no disponible | no disponible | Hugging Face | Escala muy superior, no apta para hardware de consumo |

No se dispone de datos de benchmarks estándar que permitan comparar rendimiento de tarea con modelos de otros autores; la comparación disponible es interna a la familia TFQ y al checkpoint original.

## Limitaciones y advertencias

- El recuento de parámetros del artefacto safetensors (1.927.460.352) no concuerda con la descripción de 26,4B del modelo base; conviene verificar la integridad y el inventario de shards antes de desplegar.
- La cuantización introduce pérdida: con 3,00 bpw el delta de perplejidad es +0,497% y el Top-1 baja al 96,49%, por lo que tareas sensibles a la fidelidad exacta (matemáticas complejas, código crítico) pueden degradarse respecto al original.
- El modelo card no documenta sesgos, idiomas soportados ni comportamiento en dominios fuera de los cinco evaluados; el riesgo de alucinación no está cuantificado.
- La longitud de contexto no se especifica, lo que impide planificar despliegues de contexto largo con garantías.
- Solo se han publicado métricas de fidelidad de cuantización, no de capacidad (MMLU, HumanEval, GSM8K); no se puede afirmar su rendimiento absoluto en tareas.
- El formato TFQ TFP6 es propietario de TensorFold: requiere su toolchain (tfq3-inspect, repos TensorFold/TFQ) y no es directamente compatible con runners estándar de safetensors sin soporte específico.
- El número de descargas (24) y likes (0) indica adopción muy temprana; no hay evidencia de comunidad que valide el comportamiento en producción.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base thinkingmachines/Inkling-2-Mini por si imponen condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Balanced-3.00bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Variante TFQ 2.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.00
- Variante TFQ 2.50: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.50
- Variante TFQ 4.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.00
- Variante TFQ 4.50: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.50
- Inkling-2-Small (587B): https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-2.32
