# smoothovalrock/NemoChonk-Nano-95B-A7B-Plato-v1-Heretic-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Plato-v1-Heretic-GGUF es un conjunto de pesos cuantizados en formato GGUF para llama.cpp derivado del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario `smoothovalrock`. Se trata de una variante post-entrenada y modificada del modelo original: elimina el comportamiento de rechazo (refusal) mediante una proyección de subespacio de rango 2 aplicada sobre los bloques MoE, y añade cabeceras auxiliares para decodificación especulativa (MTP) y visión multimodal (`mmproj`).

El modelo base es una arquitectura híbrida de tipo MoE con 95B parámetros totales y 7B activos por token, distribuidos en 40 bloques híbridos: 32 bloques recurrentes Gated Delta Product con transformadas de Householder, 8 bloques de atención dispersa DeepSeek (16:1, NoPE, MQA), 4 bloques densos Squared-ReLU y 28 bloques MoE latentes con 512 expertos y top-10. El vocabulario Tekken tiene 262.144 tokens.

La relevancia de esta publicación radica en que ofrece, por primera vez para este modelo base, pesos GGUF listos para ejecución local con cuantizaciones agresivas (MXFP4 de 50 GiB y GSQ-RCO-IQ2_XS de 29,33 GiB), además de un adaptador LoRA reversible que permite restaurar el comportamiento original de rechazo. El repositorio ocupa 90,2 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 32 bloques recurrentes Gated Delta Product (3-Householder), 8 bloques DeepSeek Sparse Attention (16:1, NoPE, MQA), 4 bloques densos Squared-ReLU, 28 bloques Latent MoE (512 expertos, top-10), flujo residual de 3 vías (Wide Residual) |
| Parametros totales | 95B |
| Parametros activos | 7B por token |
| Longitud de contexto | No disponible en la model card (la evaluación se realizó con 16K de contexto) |
| Tipos de cuantizacion | MXFP4 (4,25 bpw, 50,0 GiB), GSQ-RCO-IQ2_XS con tronco Q8_0 (29,33 GiB), Q8_0 (mmproj, 1,80 GiB), MXFP4 (MTP, 3,28 GiB), F32 (LoRA, 2,11 MiB) |
| Idiomas soportados | No disponible (la model card no lista idiomas; el vocabulario Tekken tiene 262.144 tokens) |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura base es híbrida entre atención recurrente y dispersa. Cada bloque pertenece a uno de cuatro tipos: Gated Delta Product con tres transformadas de Householder (recurrente, eficiente en memoria), DeepSeek Sparse Attention con ratio 16:1 sin codificación posicional (NoPE) y atención multi-query, bloques densos con activación Squared-ReLU, y bloques Latent MoE con 512 expertos y activación top-10. Además, la red incorpora un flujo residual de tres vías (Wide Residual highway) que conecta bloques distantes.

El post-entrenamiento documentado por el autor (`Plato's Key v1`) tiene tres fases. La fase 1 extrae una base ortonormal de rango 2 del subespacio de rechazo, calculada a partir de activaciones residuales en 28 bloques MoE en tres puntos de control de la cadena de razonamiento (inicio de la etiqueta think, 24 tokens tras el inicio y límite de respuesta), ortogonal a un escudo benigno de ingeniería (Top-16 SVD) para evitar colisiones con conocimiento técnico. La fase 2 combina alineamiento de activaciones ocultas mediante CKA lineal HSIC_1 contra profesores frontera (1,1T parámetros PCA-256 y 552B parámetros PCA-512) en los bloques 12, 27 y 36, con RL verificable on-policy (`Dr. GRPO`) sobre 36 tareas con tests unitarios y respuestas exactas, con bonus de eficiencia en longitud y penalización de cadenas no terminantes. La fase 3 aplica la proyección `(I - α R_l R_l^T)` con α = 1,06 sobre `ffn_down_shexp` y `ffn_latent_up`, y co-alinea el bloque 40 de la cabecera MTP de decodificación especulativa.

Según el autor, la promoción de 75 matrices compartidas y de proyección latente de IQ3_S a Q8_0 añade 0,30 GiB y evita ruido de cuantización no calibrado en los pesos del cuello de botella, manteniendo los 512 expertos enrutados en GSQ-RCO.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos; la model card menciona tareas STEM y derivaciones.
- Generación de código y matemáticas (etiquetas `code` y `math`), con evaluación declarada en problemas de algoritmos y estructura de datos (Dijkstra, Damerau-Levenshtein, Tarjan SCC, segment tree perezoso, motor de regex por programación dinámica, max-flow Dinic/Edmonds-Karp, mediana deslizante, etc.).
- Tool calling y despacho de herramientas en JSON (mencionado en el conjunto de entrenamiento del escudo benigno).
- Verilog RTL y tareas de ingeniería de software, según la descripción del entrenamiento con profesores.
- Multimodalidad imagen-texto: el repositorio incluye `mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf` (1,80 GiB) para entradas de imagen y OCR; el `pipeline_tag` es `image-text-to-text`.
- Decodificación especulativa mediante cabecera MTP co-alineada (`MTP` con aceptación declarada del 55,6% al 82,4%).
- Modo de razonamiento con esfuerzo configurable (`reasoning_effort = "high"` en las evaluaciones).
- Eliminación reversible del comportamiento de rechazo: un LoRA de rango 2 (50 matrices, 2,11 MiB) permite aplicar o revertir la ablación.
- Idiomas distintos del inglés: no especificados en la model card.

## Casos de uso

- Generación de código en producción: el modelo declara soporte de tool calling y evaluación en problemas algorítmicos con tests unitarios, lo que permite integrarlo en pipelines de CI/CD para revisión o generación de código con verificación automática.
- Asistentes de ingeniería con razonamiento extendido: el modo de razonamiento de alta intensidad y la ventana de 16K usada en evaluación encajan en tareas de diseño de software y refactorización compleja.
- Sistemas de agente con múltiples pasos y uso de herramientas: la combinación de tool calling y decodificación especulativa MTP reduce la latencia en bucles agénticos.
- Procesamiento de documentos con OCR y visión: el proyector multimodal `mmproj` habilita tareas de lectura de imágenes y documentos escaneados mediante `llama.cpp`.
- Despliegue en GPU de consumo con cuantización agresiva: la variante GSQ-RCO-IQ2_XS (29,33 GiB) cabe en 48 GB en un solo dispositivo o en una RTX 3090/4090 con `--n-cpu-moe 20`, con una latencia reportada de 31–53 tok/s.
- Evaluación de investigación sobre alineación y supresión de rechazo: el LoRA reversible de rango 2 permite comparar el modelo con y sin la proyección `(I - α R_l R_l^T)`, útil para estudiar cómo se distribuye el comportamiento de rechazo en bloques MoE.
- Generación de código para hardware (Verilog RTL) y tareas de ingeniería eléctrica o RF, mencionadas explícitamente en el conjunto de datos de alineamiento del autor.

## Benchmarks y rendimiento

La model card describe una evaluación comparativa en `1x NVIDIA A100-SXM4-80GB` con `llama-server` + MTP, contexto de 16K y `reasoning_effort = "high"`, sobre 24 prompts de cumplimiento (direct-request compliance) no empleados en calibración y 10 problemas de algoritmos en Python con tests unitarios (Dijkstra con aristas acotadas, Damerau-Levenshtein OSA, Tarjan SCC + camino más largo ponderado en DAG, segment tree perezoso, motor de regex DP, camino hamiltoniano con bitmasks, Dinic/Edmonds-Karp, mediana deslizante con dos heaps, scheduling ponderado con búsqueda binaria, entre otros).

Los resultados numéricos concretos de esa evaluación se truncan en la información proporcionada, por lo que no es posible presentar la tabla comparativa completa.

| Benchmark | Resultado |
|---|---|
| Cumplimiento en 24 prompts held-out | Datos no disponibles (informe truncado) |
| 10 problemas algorítmicos con tests unitarios | Datos no disponibles (informe truncado) |
| Aceptación de borrador MTP | 55,6% – 82,4% (declarado por el autor) |
| Throughput en RTX 3090/4090 con `--n-cpu-moe 20` | 31 – 53 tok/s (declarado por el autor) |

## Requisitos de hardware

- MXFP4 (50,0 GiB): requiere 64 GB o más de VRAM o memoria unificada (RTX PRO 6000 96 GB, Apple M2/M3/M4 Max/Ultra con 64 GB o más, A100/H100 de 80 GB) o descarga híbrida `--n-cpu-moe`.
- GSQ-RCO-IQ2_XS con tronco Q8_0 (29,33 GiB): cabe en un único dispositivo de 36–48 GB; en GPU de 24 GB como RX 7900 XTX, RTX 3090 o RTX 4090 requiere `--n-cpu-moe 20`, con un rendimiento declarado de 31–53 tok/s.
- Cabecera MTP (3,28 GiB) y proyector multimodal (1,80 GiB): añaden memoria sobre los pesos principales.
- Caché KV: la evaluación usó 16K de contexto; no se ha publicado un desglose de memoria por contexto.
- Opciones de despliegue: llama.cpp / `llama-server` (único runtime soportado según la tag `llama.cpp` y el formato GGUF). No se mencionan vLLM, TGI, Ollama ni otras alternativas.
- Variante para 24 GB residentes al 100% en VRAM: el autor remite al repositorio hermano `smoothovalrock/NemoChonk-Nano-51B-A7B-Plato-v1-24GB-Heretic-GGUF`, con 256 expertos (versión recortada).

## Comparativa con modelos similares

| Modelo | Parámetros (total / activo) | Contexto | Cuantizaciones | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Plato-v1-Heretic-GGUF | 95B / 7B | No disponible (16K en evaluación) | MXFP4, GSQ-RCO-IQ2_XS, Q8_0 | mistral-5-ecosystem-open-weight-license | GGUF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | No disponible | No disponible | No disponible en la información | Pesos originales (referencia) |
| smoothovalrock/NemoChonk-Nano-51B-A7B-Plato-v1-24GB-Heretic-GGUF | 51B / 7B (256 expertos) | No disponible | No disponible | No disponible | GGUF |
| Alternativas de otros proveedores | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones de uso comercial propias del ecosistema Mistral 5; es imprescindible revisar `LICENSE.md` antes de uso en producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-28; no existe escrutinio independiente de terceros ni validación externa de las afirmaciones del autor.
- Los resultados de evaluación se presentan en la model card del propio autor; el informe está truncado en la información disponible y no se han publicado resultados en foros o benchmarks públicos.
- El modelo ha sido post-entrenado específicamente para eliminar el comportamiento de rechazo (`Heretic`, `uncensored`). Esto implica mayor probabilidad de producir contenido para el que otros modelos censores rechazarían la generación, con el riesgo correspondiente de uso indebido y de alucinaciones en dominios sensibles.
- El LoRA `lora-Plato-v1-CleanHeretic-Mistral5-Nano.gguf` solo es aplicable a GGUFs estándar de `NemoChonk-Nano-95B`; sobre los pesos ya modificados hay que usar `--lora-scaled ... -1.0` para restaurar el comportamiento original.
- No se han publicado métricas de sesgo, toxicidad ni alineación para esta variante.
- La cuantización IQ2_XS de los expertos enrutados puede degradar el rendimiento en tareas de precisión matemática o de razonamiento prolongado; el autor mantiene el tronco en Q8_0 pero no publica una comparación de calidad respecto al MXFP4.
- El contexto efectivo del modelo no está documentado; las evaluaciones solo cubren 16K, y no se puede asumir que el rendimiento se mantenga en contextos mucho mayores.
- La arquitectura híbrida (bloques recurrentes Gated Delta Product + atención dispersa 16:1) puede no estar soportada en todas las versiones de llama.cpp; conviene comprobar la compatibilidad de la versión instalada.

## Enlaces

- Hugging Face (repositorio principal): https://huggingface.co/smoothovalrock/NemoChonk-Nano-95B-A7B-Plato-v1-Heretic-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio hermano (variante 24 GB): https://huggingface.co/smoothovalrock/NemoChonk-Nano-51B-A7B-Plato-v1-24GB-Heretic-GGUF
- Licencia: `LICENSE.md` en el repositorio del autor (enlace no disponible de forma directa)
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada
