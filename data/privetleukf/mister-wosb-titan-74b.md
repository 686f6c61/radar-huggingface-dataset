# privetleukf/Mister-WOSB-Titan-74B

## Resumen

Mister-WOSB-Titan-74B es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por el usuario privetleukf bajo la marca WOSB INC. Emplea la arquitectura Qwen2MoeForCausalLM con seis expertos especializados de clase 14B y un total de 65.732.301.824 parámetros en pesos completos verificados mediante los metadatos del Hub, lo que el autor redondea a 66B únicos en precisión BF16. El modelo se presenta como el buque insignia de la supuesta corporación WOSB INC y combina, según su model card, expertos derivados de Qwen2.5-Coder-14B, DeepSeek-R1-Distill-Qwen-14B y Qwen2.5-14B-Instruct, además de un núcleo propio asociado a la "ecosistema WOSB OS".

Su relevancia actual es limitada pero técnicamente reseñable: se trata de un merge MoE de gran tamaño con ventana de contexto declarada de hasta 1M de tokens y licencia Apache 2.0, publicado el 29 de diciembre de 2026 y actualizado el mismo día. En el momento de redactar esta ficha el repositorio acumula 0 descargas y 0 likes, por lo que no existe validación comunitaria del comportamiento real del modelo. El tamaño del repositorio (131,5 GB) es coherente con pesos BF16 de 66B parámetros y se distribuye en formato safetensors para la librería transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2MoeForCausalLM (Mixture of Experts, transformer), top_k = 2, 6 expertos |
| Parámetros totales | 65.732.301.824 (66B según el autor) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (según la model card, atribuido al componente Qwen2.5-14B-Instruct / 1M) |
| Tipos de cuantización | no disponible (pesos publicados en BF16; se espera compatibilidad con cuantizaciones estándar de transformers/llama.cpp, no confirmada por el autor) |
| Idiomas soportados | ru, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts implementada mediante la clase Qwen2MoeForCausalLM de transformers, con seis expertos y enrutamiento top_k = 2. El autor declara seis expertos especializados de clase 14B que cubren programación y análisis de sistemas (Qwen2.5-Coder-14B), razonamiento paso a paso (DeepSeek-R1-Distill-Qwen-14B), análisis instructivo universal y contexto largo hasta 1M de tokens (Qwen2.5-14B-Instruct / 1M), y un núcleo propio llamado Mister WOSB vinculado a WOSB OS, WOSB CODE y el "protocolo Rolling Envelope".

No se proporciona información sobre el proceso de entrenamiento: no se indica número de tokens, composición del dataset, uso de RLHF, DPO, SFT ni técnicas de destilación o merge (p. ej. soup, SLERP, TIES). Tampoco se detalla el mecanismo de enrutamiento o si los expertos fueron inicializados a partir de checkpoints preentrenados y fusionados, aunque la denominación de los expertos sugiere un enfoque de model merging. Los únicos datos verificables son los metadatos del Hub y la model card; no hay paper ni documentación técnica complementaria.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con plantilla de chat aplicada mediante apply_chat_template.
- Razonamiento de varios pasos, presumiblemente vía el experto derivado de DeepSeek-R1-Distill-Qwen-14B (la model card no documenta un modo de razonamiento explícito ni etiquetas think).
- Generación de código y análisis de sistemas, presumiblemente vía el experto derivado de Qwen2.5-Coder-14B.
- Procesamiento de contexto largo de hasta 1M tokens, según el autor, atribuido al componente Qwen2.5-14B-Instruct / 1M.
- Análisis instructivo general y conversación multi-turno.
- Capacidades ligadas a la marca WOSB: WOSB OS, WOSB CODE y el "protocolo Rolling Envelope", sin documentación pública sobre su funcionamiento.
- Tool calling, function calling y uso como agente: no documentado en la información disponible.
- Visión, audio y multimodalidad: no documentado; el pipeline declarado es text-generation.

## Casos de uso

- Asistencia de programación en inglés y ruso: el experto derivado de Qwen2.5-Coder-14B permitiría autocompletado, generación de tests y revisión de código en repositorios bilingües; sin embargo, la falta de benchmarks hace recomendable validar antes de integrarlo en producción.
- Análisis de documentos extensos: con una ventana declarada de hasta 1M tokens, el modelo podría resumir y responder preguntas sobre contratos, informes o bases de código completas, evitando técnicas de chunking y RAG.
- Razonamiento estructurado paso a paso: el experto de DeepSeek-R1-Distill-Qwen-14B apunta a tareas de matemáticas, depuración lógica y planificación de tareas, aunque la ausencia de datos de evaluación impide cuantificar su rendimiento.
- Chatbot conversacional en ruso e inglés: el pipeline text-generation y la plantilla de chat permiten desplegar un asistente multi-turno con transformers; los idiomas soportados son únicamente ru y en.
- Prototipado de herramientas internas sobre la marca WOSB: la model card menciona WOSB OS, WOSB CODE y el protocolo Rolling Envelope, por lo que el modelo está orientado a usuarios de ese ecosistema, aunque dichos componentes no están documentados públicamente.
- Experimentación con MoE en investigación: con 6 expertos, top_k = 2 y 66B parámetros totales en BF16, resulta útil como objeto de estudio de enrutamiento y merging de expertos, siempre que se disponga de hardware de gama alta.
- Evaluación comparativa de merges: como caso de uso académico, permite analizar cómo se comporta un merge de expertos heterogéneos (coder, razonador, instruct) frente a los modelos base originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, MT-Bench ni de ningún otro conjunto de evaluación, ni comparaciones con los modelos base citados (Qwen2.5-Coder-14B, DeepSeek-R1-Distill-Qwen-14B, Qwen2.5-14B-Instruct).

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 132 GB solo para pesos (65,73B parámetros × 2 bytes), más overhead de activaciones y KV cache; se necesitan al menos dos GPU de 80 GB (A100 80GB, H100 80GB) o una H200/B200 con suficiente memoria.
- Cuantización a 8 bits: unos 66 GB de pesos, viable en una A100/H100 de 80 GB con margen limitado.
- Cuantización a 4 bits: unos 33 GB de pesos, encaja en una RTX 4090 de 24 GB solo parcialmente (requiere offload a CPU) y en una A6000 de 48 GB o una RTX 6000 Ada sin problema.
- Consumer GPU: no cabe en GPUs de 16-24 GB sin cuantización agresiva y offloading; una RTX 4090 podría ejecutarlo a 4 bits con descarga de capas a RAM, a costa de latencia notable.
- Contexto de 1M tokens: el KV cache a esa longitud es inviable en configuraciones consumer y exigiría técnicas como attention lineal, paging o quantization del cache, no documentadas por el autor.
- Opciones de despliegue: transformers es la vía oficial documentada. No hay confirmación de soporte en vLLM, TGI, llama.cpp ni Ollama; la arquitectura Qwen2MoE suele ser compatible con vLLM y llama.cpp, pero requeriría generar cuantizaciones GGUF/AWQ desde los pesos BF16.
- Latencia y throughput: no disponibles; con top_k = 2 sobre 6 expertos el coste por token se acerca al de un modelo denso de ~14B activos si los expertos son de clase 14B, pero esto es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Benchmarks publicados |
|---|---|---|---|---|---|
| Mister-WOSB-Titan-74B | 65,73B (MoE, 6 expertos, top_k=2) | hasta 1M (declarado) | Apache 2.0 | ru, en | no disponibles |
| Qwen2.5-Coder-14B | 14B denso | no disponible en esta ficha | Apache 2.0 | multilingüe (incluye en) | sí (no detallados aquí) |
| DeepSeek-R1-Distill-Qwen-14B | 14B denso | no disponible en esta ficha | MIT/Apache según variante | en, zh | sí (no detallados aquí) |
| Qwen2.5-14B-Instruct | 14B denso | hasta 1M en la variante 1M | Apache 2.0 | multilingüe | sí (no detallados aquí) |

La comparativa se limita a los modelos base citados por el autor en la model card, ya que no se han publicado datos de rendimiento del modelo fusionado que permitan una comparación cuantitativa. En términos de disponibilidad, Mister-WOSB-Titan-74B tiene 0 descargas y 0 likes, frente a la amplia adopción comunitaria de los checkpoints Qwen y DeepSeek citados.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia pública de que la fusión de expertos preserve las capacidades de los modelos base; el rendimiento puede degradarse respecto a cada checkpoint original.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de evaluación y por la integración de pesos heterogéneos con enrutamiento top_k = 2.
- Idiomas limitados a ruso e inglés; no hay soporte declarado de castellano ni de otros idiomas.
- La ventana de 1M tokens es una afirmación del autor sin verificación; el coste computacional y de memoria del KV cache a esa longitud no está documentado.
- Capacidades de tool calling, agentes y modo de razonamiento no documentadas: no deben asumirse en producción.
- Repositorio con 0 descargas y 0 likes: no existe validación comunitaria, incidencias reportadas ni casos de uso verificados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo referencia componentes de terceros (Qwen2.5, DeepSeek-R1-Distill) cuyas condiciones de uso y atribución deben revisarse por separado.
- La marca "WOSB INC" y sus componentes (WOSB OS, WOSB CODE, protocolo Rolling Envelope) no tienen documentación pública verificable; la procedencia real de los pesos no puede confirmarse más allá de los metadatos del Hub.
- Tamaño de 131,5 GB en el repositorio: descarga e inferencia requieren infraestructura de gama alta, lo que limita su reproducibilidad.
- No se especifica el número de parámetros activos, dato crítico para estimar el coste real de inferencia en un MoE.

## Enlaces

- Hugging Face: https://huggingface.co/privetleukf/Mister-WOSB-Titan-74B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
