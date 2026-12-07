# olnnn/Inkling-2-Mini-EMEANS

## Resumen

Inkling-2-Mini-EMEANS es una familia de cuantizaciones experimentales de precisión mixta en formato propietario `.emns` sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo mixture-of-experts (MoE) con 26.400 millones de parámetros totales y 5.400 millones activos por token. El autor, el usuario de Hugging Face olnnn, publica cuatro builds que van desde 5,89 GiB (2,27 bits por peso) hasta 9,20 GiB (3,04 bpw), todas diseñadas para ejecutarse íntegramente en una GPU de 12 GB sin derramar pesos a memoria del sistema.

La propuesta técnica es el códec de cuantización denominado e-means, que combina rotación Hadamard (WHT) por grupo de 128 elementos, codebooks `EM2D_K8_G128` y `EM2D_K16_G128`, y planos de reasignación de expertos calculados en la propia GPU. Las variantes EM-Q2_XXS y EM-Q2_S podan los expertos de 128 a 104 y los reasignan en tiempo de carga, mientras que EM-Q2_L y EM-Q3 conservan los 128 expertos completos. Todas incorporan un LoRA de recuperación de bucle entrenado con GRPO (`inkling2_grpo_v1`).

El modelo es relevante ahora porque demuestra que un MoE de 26B con capacidades de imagen y texto puede servirse a unos 47-48 tokens por segundo en tarjetas de gama media como la RX 6700 XT, algo imposible con cuantizaciones GGUF convencionales de 4 bits. El coste es la dependencia de un fork de llama.cpp (`llama.cpp-emeans`, versión `v0.2.0-emeans` o superior) y de un formato que ni LM Studio ni Ollama ni el llama.cpp oficial pueden leer de forma nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), modelo base Inkling-2-Mini |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 5.400 millones (5,4B) por token |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo de la model card) |
| Tipos de cuantizacion | EM-Q2_XXS (2,27 bpw), EM-Q2_S (2,52 bpw), EM-Q2_L (2,50 bpw), EM-Q3 (3,04 bpw); mmproj-Q4 para vision (4,0 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.emns` (formato propietario de e-means) + stub GGUF de metadatos + mmproj opcional |

## Arquitectura y entrenamiento

El modelo base es un MoE con 26,4B parámetros totales y 5,4B activos, lo que sitúa su coste computacional por token en el rango de un modelo denso de 5-6B. La model card no detalla la composición del dataset de entrenamiento del modelo base ni el número de tokens, y tampoco describe el proceso de alineación (RLHF/DPO) original de thinkingmachines. Lo que sí documenta el autor de la cuantización es la incorporación de un LoRA de recuperación de bucle entrenado con GRPO (identificado como `inkling2_grpo_v1`), que se fusiona en las cuatro builds publicadas; según la model card, recupera el bucle completo de 120 de 120 tareas en su suite interna.

La innovación técnica está en el códec e-means: rotación Hadamard (WHT) de la entrada por grupos de 128, codebooks bidimensionales de 8 y 16 bits con granularidad de grupo 128, y planos de reasignación de expertos que se resuelven en la GPU. Las variantes XXS y S podan el enrutado de 128 a 104 expertos y reasignan índices en el dispositivo; L y Q3 mantienen los 128. Los kernels HIP/CUDA se distribuyen como parche sobre el commit `b2236cb39` de llama.cpp y usan instrucciones WMMA. La decodificación se apoya en cuantización de caché KV (`-ctk q4_0 -ctv q4_0`) y flash attention.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 32.768 tokens.
- Procesamiento de imagen y texto (`image-text-to-text`): acepta entradas visuales mediante el codificador mmproj-Q4 opcional.
- Razonamiento de varios pasos y modo de pensamiento del modelo base (etiquetas think), aunque la model card no detalla su comportamiento tras la cuantización.
- Generación de código y matemáticas, presumiblemente heredadas del modelo base; no hay evaluación externa publicada que lo confirme.
- Servicio mediante API compatible con OpenAI (`/v1`) a través del `llama-server` parcheado, lo que habilita tool calling en la medida en que el cliente y la plantilla del modelo lo soporten.
- Integración con clientes de agentes y asistentes (Open WebUI, OpenCode, Cline, SillyTavern) mediante el endpoint estándar.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local en GPU de 12 GB: con EM-Q2_S (6,51 GiB) o EM-Q2_L (7,59 GiB) cabe entero en una RTX 3060 de 12 GB o RX 6700 XT, permitiendo un chatbot privado sin coste de API y con contexto de 32K para conversaciones largas.
- Análisis de documentos con imágenes en estación de trabajo: el mmproj-Q4 (0,16 GiB) añade entrada visual, útil para extraer información de capturas, diagramas o PDF escaneados sin enviar datos a la nube.
- Copiloto de código en IDE mediante Cline u OpenCode: el servidor expone API compatible con OpenAI en `http://127.0.0.1:<puerto>/v1`, de modo que el agente puede invocar el modelo para autocompletado, refactorización y explicación de código con latencia local.
- Prototipado de agentes multi-paso: la ventana de 32K y el soporte de tool calling permiten encadenar llamadas a funciones en flujos de automatización sin depender de proveedores externos.
- Evaluación de técnicas de cuantización extrema: investigadores pueden comparar las cuatro builds (2,27 a 3,04 bpw) sobre el mismo modelo base para estudiar la degradación por poda de expertos (104 frente a 128) y el efecto de los codebooks.
- Despliegue en hardware AMD consumer: los binarios ROCm/HIP permiten servir el modelo en tarjetas gfx1031 como la RX 6700 XT, un nicho poco cubierto por los runtimes de inferencia habituales.
- Inferencia por lotes de bajo coste en una sola GPU: con 47-48 tok/s de decodificación y sin derrame de pesos, es viable procesar colas de resúmenes o clasificaciones en un servidor modesto.

## Benchmarks y rendimiento

La model card solo publica suites internas de sanity check ejecutadas por el autor (una sola pasada en RX 6700 XT), no comparables entre filas ni con benchmarks estándar. Los benchmarks externos (HumanEval+, MBPP+ y KLD post-GRPO) están anunciados como pendientes.

| Build | bpw | Tamano (GiB) | Suite interna | Decodificacion |
|---|---|---:|---|---:|
| EM-Q2_XXS | 2,27 | 5,89 | 7/12 (suite de 12 tareas) | 48,5 tok/s |
| EM-Q2_S | 2,52 | 6,51 | 10/12 (suite de 12 tareas) | 48,1 tok/s |
| EM-Q2_L | 2,50 | 7,59 | 11/12 (suite de 12 tareas) | 48,3 tok/s |
| EM-Q3 | 3,04 | 9,20 | 10/13 (`ab_bench`, 13 tareas) | 47,6 tok/s |
| mmproj-Q4 | 4,0 | 0,16 | coseno 0,995 frente a F16 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: entre 5,89 GiB (EM-Q2_XXS) y 9,20 GiB (EM-Q3) de pesos, más el stub de metadatos (0,011 GiB) y, opcionalmente, 0,16 GiB del mmproj-Q4. La caché KV cuantizada a q4_0 añade consumo según el contexto configurado.
- GPU recomendadas: cualquier NVIDIA con soporte CUDA 12.4/12.8 (RTX 20/30/40/50, T4, L4, A100, H100) o AMD con ROCm/HIP (probado en RX 6700 XT, gfx1031).
- Cabe en GPU consumer de 12 GB (RTX 3060 12 GB, RX 6700 XT) y, según las etiquetas del repositorio, también en configuraciones de 8 GB para las builds más pequeñas.
- Despliegue: exclusivamente mediante `llama.cpp-emeans` (binarios `v0.5.0-emeans` para Windows/Linux con CUDA o ROCm, o compilación desde la rama `emeans-hip-cuda-v1`). No es compatible con LM Studio, Ollama ni llama.cpp oficial.
- Throughput medido: 47,6-48,5 tok/s de decodificación en RX 6700 XT con las cuatro builds, sin derrame de pesos.
- Latencia de prefill: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-EMEANS | 26,4B totales / 5,4B activos | 32.768 | `.emns` 2,27-3,04 bpw | Apache 2.0 | HF + fork llama.cpp-emeans |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / 5,4B activos | no disponible | pesos originales | Apache 2.0 | HF |
| Cuantizaciones GGUF convencionales del mismo base | 26,4B totales / 5,4B activos | segun runtime | Q2-Q4 GGUF | Apache 2.0 | llama.cpp oficial, Ollama, LM Studio |

La ventaja diferencial frente a GGUF de 2-3 bits es el tamano (5,89-9,20 GiB) con velocidad sostenida y sin derrame, a cambio de atarse a un runtime no estándar. No se dispone de datos de benchmarks para comparar calidad frente a las alternativas.

## Limitaciones y advertencias

- Formato propietario: `.emns` no lo lee LM Studio, Ollama ni llama.cpp oficial; requiere el fork `llama.cpp-emeans` en versión `v0.2.0-emeans` o superior (las builds Q2 no abren con `v0.1.1-emeans`).
- Las suites de evaluación son internas, de 12-13 tareas, con una sola pasada y no comparables entre builds; no hay validación con benchmarks estándar ni medición de KLD tras el GRPO.
- La poda de expertos de 128 a 104 en EM-Q2_XXS y EM-Q2_S introduce degradación estructural adicional a la cuantización; la propia model card reconoce 7/12 y 10/12 en su suite.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible, pero esperables y potencialmente amplificados por la cuantización de 2 bits.
- Idiomas soportados no declarados; el rendimiento fuera del inglés es incierto.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un fork no auditado externamente y de kernels personalizados implica revisar el parche antes de producción.
- El contexto máximo verificado en los comandos de ejemplo es 32.768 tokens con caché KV q4_0; ventanas mayores no están documentadas.
- No hay garantía de soporte a largo plazo del runtime ni de compatibilidad futura con versiones de llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olnnn/Inkling-2-Mini-EMEANS
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fork de llama.cpp con soporte e-means: https://github.com/olsn-bit/llama.cpp-emeans
- Releases del runtime (v0.5.0-emeans): https://github.com/olsn-bit/llama.cpp-emeans/releases/latest
- Parche de kernels HIP/CUDA: `patches/0001-ggml-cuda-add-e-means-.emns-HIP-CUDA-kernels-WMMA-pr.patch` (incluido en el repositorio del fork)
