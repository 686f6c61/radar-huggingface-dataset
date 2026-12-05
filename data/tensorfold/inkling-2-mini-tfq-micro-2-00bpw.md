# TensorFold/Inkling-2-Mini-TFQ-Micro-2.00bpw

## Resumen

Inkling-2-Mini-TFQ-Micro-2.00bpw es un checkpoint cuantizado del modelo thinkingmachines/Inkling-2-Mini, un Mixture-of-Experts (MoE) de 26.400 millones de parámetros con núcleo transformer "loopeado" de tres pasadas. Lo publica TensorFold, autor especializado en su propio formato de cuantización TFQ (TensorFold Quantization), y aplica aquí su variante TFP6 con activaciones int8 (tfp6_a8) a un ratio de 2,00 bits por peso. El resultado es una versión del modelo que ocupa 9,37 GiB en su núcleo MoE (9,96 GiB con la cabeza MTP opcional), lo que permite ejecutarlo en una GPU de 12 GB o en un Mac de 16 GB de memoria unificada.

El modelo base resuelve tareas multimodales de imagen-texto a texto (pipeline image-text-to-text), con especial énfasis en código y conversación. La arquitectura combina 24 capas físicas que ejecutan 48 visitas lógicas al transformer (las capas L06..L17 se repiten tres veces), 128 expertos enrutados por capa, dimensión oculta H=2304, dimensión intermedia I=1152 y un vocabulario activo de 200.058 tokens. Incluye torre de visión y una cabeza nativa de decodificación especulativa MTP.

La relevancia de esta ficha está en que demuestra cuantización extrema con preservación funcional: según la model card, el checkpoint mantiene un KL de 0,070282 frente al modelo original en FP64 sobre 102.350 predicciones held-out, con un Top-1 del 92,62 % y cero paradas prematuras en 46.262 tokens de texto generado. Es, por tanto, una opción para desplegar un MoE multimodal de gran tamaño en hardware de consumo, a costa de una degradación medible pero acotada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo loopeado de 3 pasadas (24 capas físicas, 48 visitas lógicas); incluye torre de visión y cabeza MTP de decodificación especulativa |
| Parámetros totales | 1.927.460.352 (dato del repo safetensors); el modelo base se describe como 26,4B en la model card |
| Parámetros activos | No disponible (128 expertos enrutados por capa, sin cifra de activación publicada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | TFQ TFP6 a 2,00 bpw con activaciones int8 (tfp6_a8); también soporta ejecución con activaciones BF16 (tfp6_a16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (24 shards MoE verificados con XXH64, más non-MoE y mtp.safetensors opcional) |

## Arquitectura y entrenamiento

El modelo base es un MoE con núcleo loopeado: 24 capas físicas que ejecutan 48 visitas al transformer, con las capas L06..L17 repetidas tres veces por token. Cada capa contiene 128 expertos enrutados, con dimensión oculta H=2304 e intermedia I=1152, vocabulario activo de 200.058 tokens y softcapping de logits finales a 30,0. Incorpora atención, componentes gated DeltaNet, attn_res, torre de visión, embeddings y lm_head, además de una cabeza MTP para decodificación especulativa. El checkpoint original mezcla precisión nativa NVFP4 en las capas L00..L19 y MXFP8 en L20..L23.

El trabajo de TensorFold no reentrena el modelo, sino que cuantiza únicamente las 9.216 matrices MoE enrutadas (24 capas × 128 expertos × {gate, up, down}) mediante calibración consciente del bucle de tres pasadas: acumula hessianos ponderados por w² y sensibilidades del jacobiano del SwiGLU con softcapping a lo largo de las tres pasadas de L06..L17, de modo que el núcleo loopeado recibe mayor asignación de bits (+0,10 a +0,24 bpw sobre preámbulo y cola). Emplea una asignación global de presupuesto MCKP templado, cuantización Hessiana en dos etapas (LDLQ-H) y pulido por coordenadas en dos pasadas. Todo el resto de componentes (atención, DeltaNet, visión, embeddings, lm_head y MTP) permanece intacto respecto al original. El formato TFP6 decodifica directamente a int8 sin tablas de consulta (zero-LUT), lo que permite ejecución puramente ALU.

## Capacidades

- Generación de texto y conversación multiturno, con etiquetas think para razonamiento explícito según la model card.
- Generación de código: el modelo base está etiquetado como "coding" y evaluado en el dominio de código.
- Razonamiento matemático: dominio de matemáticas incluido en la evaluación held-out.
- Procesamiento multimodal imagen-texto a texto mediante torre de visión.
- Tool calling y uso de herramientas: la evaluación incluye un dominio específico de "tool calling".
- Decodificación especulativa nativa mediante la cabeza MTP opcional, que acelera la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución en Apple Silicon, CUDA y ROCm según las etiquetas del repositorio.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en un IDE o CLI de desarrollo sobre una GPU de 12 GB, aprovechando su especialización en código y su ventana de contexto (no publicada) para autocompletar y revisar fragmentos dentro de un mismo proyecto.
- Atención al cliente automatizada: su naturaleza conversacional y su soporte de tool calling permiten construir agentes que consulten APIs de pedidos o bases de conocimiento y respondan en varios turnos, ejecutándose en hardware de consumo sin depender de la nube.
- Análisis de documentos con imágenes: gracias a la torre de visión y al pipeline image-text-to-text, puede extraer información de capturas, diagramas o formularios y resumirla o estructurarla en JSON.
- Agentes de razonamiento multi-paso: las etiquetas think y la cabeza MTP permiten cadenas de razonamiento con generación especulativa, útiles en tareas de planificación o resolución de problemas matemáticos en entornos con recursos limitados.
- Despliegue en estaciones de trabajo Apple Silicon: con 9,37 GiB de núcleo residente en memoria unificada, encaja en Macs de 16 GB para prototipado y demos internas sin GPU dedicada.
- Evaluación e investigación de cuantización: sirve como referencia práctica para estudiar la degradación a 2,00 bpw frente a las variantes Compact, Balanced, Pro y Ultra del mismo autor, comparando KL, Top-1 y perplejidad.
- Procesamiento por lotes en servidores modestos: al caber en una RTX 4070 o 3060 de 12 GB, permite tareas de generación y clasificación por lotes con coste de infraestructura bajo.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí ofrece métricas de fidelidad de la cuantización frente al modelo original en FP64, sobre 50 secuencias de 2.048 tokens (102.350 predicciones, incluidas 46.262 de texto del asistente) en cinco dominios held-out (chat, código, matemáticas, prosa y tool calling):

| Métrica | Micro (2,00 bpw) | Compact (2,50 bpw) | Balanced (3,00 bpw) | Pro (4,00 bpw) | Ultra (4,50 bpw) |
|---|---:|---:|---:|---:|---:|
| KL modelo-texto | 0,070282 | 0,024393 | 0,014582 | 0,004024 | 0,002631 |
| Top-1 | 92,62 % | 95,44 % | 96,49 % | 98,18 % | 98,56 % |
| Top-5 | 99,600 % | 99,922 % | 99,963 % | 99,998 % | 99,998 % |
| ΔPPL | +4,686 % | +1,205 % | +0,497 % | −0,079 % | +0,009 % |
| Paradas prematuras | 0 | 0 | 0 | 0 | 0 |
| Huella núcleo / total | 9,37 / 9,96 GiB | 10,79 / 11,38 GiB | 12,21 / 12,80 GiB | 15,06 / 15,65 GiB | 16,48 / 17,08 GiB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9,37 GiB para el núcleo sin MTP; 9,96 GiB incluyendo mtp.safetensors (0,59 GiB).
- GPU de 12 GB: RTX 4070, RTX 3060 12 GB; quedan aproximadamente 2–2,6 GiB para caché KV.
- GPU de 16 GB: RTX 5060 Ti, RTX 4060 Ti, RTX 4080; unos 6 GiB de margen para contexto largo.
- Apple Silicon: Mac de 16 GB o 24 GB, con el modelo residente en memoria unificada.
- GPU de 24 GB: RTX 4090 y similares, con amplio margen para contexto y lotes mayores.
- Opciones de despliegue: el repositorio declara compatibilidad con CUDA, ROCm y Apple Silicon; no se especifican frameworks concretos (vLLM, llama.cpp, Ollama, TGI) en la información disponible. El formato TFQ requiere el runtime TensorFold/TFQ, por lo que no es directamente compatible con GGUF ni con motores que solo lean safetensors estándar.
- Latencia y throughput: no disponibles. La cabeza MTP permite decodificación especulativa, lo que reduce el coste por token respecto a decodificación autoregresiva pura, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Hardware mínimo |
|---|---|---|---|---|---|
| Inkling-2-Mini TFQ Micro (este) | 26,4B (MoE, núcleo loopeado) | No disponible | TFQ TFP6 2,00 bpw, safetensors | Apache 2.0 | 12 GB GPU / 16 GB Mac |
| Inkling-2-Mini TFQ Balanced | 26,4B (MoE) | No disponible | TFQ 3,00 bpw | Apache 2.0 | 16 GB GPU / 24 GB Mac |
| Inkling-2-Mini TFQ Ultra | 26,4B (MoE) | No disponible | TFQ 4,50 bpw | Apache 2.0 | 24 GB GPU / 24–32 GB Mac |
| thinkingmachines/Inkling-2-Mini (original) | 26,4B (MoE) | No disponible | NVFP4/MXFP8 nativo | Apache 2.0 | No disponible |

No se dispone de datos de benchmarks de tareas ni de modelos de terceros comparables en la información proporcionada; la comparación se limita a las variantes del mismo autor y al checkpoint original.

## Limitaciones y advertencias

- La cuantización a 2,00 bpw introduce degradación medible: KL de 0,070282 y pérdida de perplejidad del +4,686 % frente al original; el Top-1 baja al 92,62 %, unos 6,8 puntos por debajo de la variante Ultra.
- Riesgo de alucinación inherente al modelo base, no evaluado en la información disponible; la cuantización puede agravarlo en dominios poco representados en la calibración.
- Idiomas soportados no especificados; no hay garantía de rendimiento multilingüe más allá de lo que herede el modelo base.
- Longitud de contexto no publicada; el margen de VRAM para caché KV varía entre 2 y 6 GiB según la GPU, lo que condiciona el contexto efectivo.
- El formato TFQ requiere el runtime TensorFold/TFQ; no es un GGUF ni un safetensors estándar, así que no se puede cargar con llama.cpp, Ollama o vLLM sin soporte específico.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales antes de producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de las métricas declaradas.
- Las métricas de fidelidad proceden del propio autor; no se han replicado de forma independiente en la información disponible.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Micro-2.00bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Compact (2,50 bpw): https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Compact-2.50bpw
- Variante Balanced (3,00 bpw): https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Balanced-3.00bpw
- Variante Pro (4,00 bpw): https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Pro-4.00bpw
- Variante Ultra (4,50 bpw): https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Ultra-4.50bpw
- Inkling-2-Small (587B) cuantizado: https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-Compact-2.32bpw
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
