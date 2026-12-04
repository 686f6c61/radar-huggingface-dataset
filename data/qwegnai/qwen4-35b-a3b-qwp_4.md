# qwegnai/Qwen4-35B-A3B-QWP_4

## Resumen

Qwen4-35B-A3B-QWP_4 es un empaquetado cuantizado del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario qwegnai para su motor de inferencia Qwegn (v0.48.0 o superior), orientado exclusivamente a Apple Silicon (M1 a M5+). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos a un contenedor propietario QWP1 con cuantización uniforme HQ4_G64 y una tabla PLE (probabilistic lookup embedding) comprimida en formato QNGRAM v3 VQ2_G32. El objetivo es ejecutar un MoE de 35B parámetros totales en hardware de consumo de Apple sin dependencias de runtime en Python o C.

El modelo base es un transformer híbrido MoE de 40 capas que combina 30 capas Gated DeltaNet (con gating de salida sigmoide) y 10 capas QSA de Key-Pool comprimido, con 256 expertos enrutados y 8+1 activos por token, conexiones Hyper-Connections de 4 ramas con hc_lowrank=256, MTP-1 nativo, un ViT Qwen4 para visión y una longitud de contexto máxima de 1M tokens. La ficha se centra en el artefacto cuantizado tal y como se distribuye, dado que la información disponible describe principalmente el proceso de cuantización y el rendimiento medido en Apple Silicon.

La relevancia actual del artefacto reside en que demuestra la viabilidad de servir un MoE multimodal de 35B parámetros con contexto de 1M en un único equipo Apple con memoria unificada de 128 GB, con throughput de prefill superior a 5.000 tok/s y decodificación en torno a 195 tok/s en serial y 304 tok/s con decodificación especulativa. El repositorio ocupa 33,6 GB y la licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated DeltaNet con gating sigmoide + 10 QSA con Key-Pool comprimido), 4 ramas Hyper-Connections (hc_lowrank=256), MTP-1 nativo, ViT Qwen4 |
| Parámetros totales | 35B (según nombre del modelo base; no se detalla desglose exacto en la información disponible) |
| Parámetros activos | 3B (según nombre A3B; 8+1 expertos activos de 256 enrutados) |
| Longitud de contexto | 1M tokens máximo; atención dispersa QSA activa por encima de 2.048 tokens (compress=4, blockTopK=2048); selector coarse e-means-4096 por encima de 262.144 tokens |
| Tipos de cuantización | HQ4_G64 (583 planos cuantizados, incluidos 82 stacks 3D expert_hq4) + 752 tensores BF16 (norms, embeddings, routers, visión); tabla PLE QNGRAM v3 VQ2_G32 (72 B/fila); KV cache q4 opcional |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | QWP1 (contenedor propietario de Qwegn); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna capas de atención lineal (Gated DeltaNet, 30 capas) con capas de atención por bloques comprimidos (QSA, 10 capas). Las Gated DeltaNet incorporan un gating de salida sigmoide, y las capas QSA usan un Key-Pool comprimido con factor compress=4 y blockTopK=2048 (512 bloques agrupados). El modelo incluye 256 expertos enrutados con 8+1 activos por token, conexiones Hyper-Connections de 4 ramas con rango bajo 256, y un cabezal MTP-1 para decodificación especulativa. La parte multimodal la aporta un ViT Qwen4 integrado en el mismo contenedor.

El artefacto distribuido por qwegnai no incluye información sobre el entrenamiento del modelo base: no se detallan el número de tokens, la composición del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento. La model card se limita a describir el proceso de cuantización y el motor de inferencia. La innovación técnica destacable del empaquetado es la tabla PLE QNGRAM v3 VQ2_G32, un lookup de 4-gramas de 160.003.584 filas × 128 dimensiones a 72 B/fila, con 128 shards y router de 16 cabezales y orden 4, que se aplica en la capa ple_layer_ids=[2]. El motor Qwegn permite omitir la residencia del ViT (--no-load-vision) o transmitir la tabla n-grama desde NVMe (--stream-ngrams) para reducir la memoria unificada necesaria.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento activable o desactivable (los benchmarks se miden con reasoning off).
- Generación de código: la model card reporta 71/100 en Code-100, con 44/50 en HumanEval y 27/50 en MBPP.
- Capacidades matemáticas: no se detallan resultados específicos de matemáticas en la información disponible.
- Visión: pipeline image-text-to-text con ViT Qwen4; admite consultas con imagen mediante --load-vision.
- Tool calling y function calling: la model card reporta conformidad del 100% con las APIs chat (97/97), responses (94/94) y messages (90/90) en el servidor HTTP local compatible con OpenAI, Anthropic y Ollama.
- Razonamiento agéntico: 70/88 (79,5%) en la evaluación agentic reportada.
- Contexto largo: hasta 1M tokens, con atención dispersa QSA y selector coarse para secuencias superiores a 262.144 tokens.
- Decodificación especulativa nativa mediante MTP-1 (NextN), con hasta 7,38 tokens por paso en escenarios predecibles.
- Capacidades multilingües: no disponible (los idiomas no se detallan en la información proporcionada).
- No se mencionan capacidades de audio en la información disponible.

## Casos de uso

- Asistente de código local en Mac: el modelo puede integrarse en un flujo de desarrollo sobre Apple Silicon usando el servidor HTTP compatible con OpenAI, Anthropic y Ollama que expone qwg serve, permitiendo autocompletado y generación de código sin salir del equipo y sin dependencias de Python o C.
- Análisis de documentos largos con visión: gracias al contexto de 1M tokens y al ViT integrado, se pueden procesar informes extensos con imágenes intercaladas, activando --load-vision y aprovechando la atención dispersa QSA para mantener el coste de atención contenido.
- Atención al cliente automatizada multi-turno: el modelo soporta conversaciones con contexto largo y caché de prefijo caliente (29 ms de TTFT en warm frente a 1.958 ms en cold), lo que reduce la latencia percibida en diálogos con historial extenso.
- Procesamiento por lotes en local: con decodificación agregada de 321,3 tok/s (B=4) y 638,7 tok/s (B=8), es adecuado para tareas de generación masiva en un único equipo Apple, como resúmenes o clasificación de documentos.
- Agentes autónomos con tool calling: la conformidad del 100% con APIs de chat y el 79,5% en evaluación agentic permiten construir agentes que invoquen herramientas externas y encadenen pasos de razonamiento en un entorno local.
- Prototipado de investigación multimodal: investigadores pueden evaluar el comportamiento de un MoE híbrido con Gated DeltaNet y QSA en hardware de consumo, usando la decodificación especulativa MTP-1 para acelerar la exploración de respuestas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local sobre Apple Silicon y con licencia Apache-2.0, es apto para escenarios donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

Resultados medidos en un Apple M5 Max con 128 GB de memoria unificada, macOS 26.2+, --kv-mode q4 y temperatura 0:

| Métrica | Resultado |
|---|---|
| Prefill (prompt de 10,4K) | 5.067,6 tok/s mediana (rango 5.030,9–5.188,7); 5.136 @4K, 4.988 @8K, 4.934 @16K, 4.832 @32K, 4.641 @65K |
| Decode serial / HTTP (KV q4, reasoning off) | 195,1 tok/s mediana (190,0–201,8); 189,6 @4K, 200,2 @16K, 180,6 @32K, 138,2 @65K |
| Decode especulativo (NextN MTP-1) | 304,3 tok/s predecible (7,38 tok/paso, ratio 1,71×); 178,0 tok/s novel; 192,9–196,5 tok/s CLI d=3 |
| Caché de prefijo caliente y batching | 29 ms TTFT warm (67,5× frente a 1.958 ms cold); 98 ms siguiente turno (20,3×); 321,3 tok/s (B=4) y 638,7 tok/s (B=8) decode sum |
| Calidad y conformidad de API | 291/291 (100%) API; 36/36 (100%) fidelidad (prob 0,931); 97,3% capability; 70/88 (79,5%) agentic; 71/100 Code-100 (44/50 HE, 27/50 MBPP); 9/9 Live Server QA |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible; los datos anteriores son mediciones del propio autor en hardware Apple.

## Requisitos de hardware

- Memoria unificada recomendada: 48+ GB para residencia completa en GPU (31,25 GiB de modelo + PLE + KV cache q4); 32+ GB usando --stream-ngrams --no-load-vision.
- Hardware verificado: Apple M5 (Apple10 NAX, Metal 4), M1 (Apple7), M2 (Apple8), M3 y M4 (Apple9), con MTL_DEBUG_LAYER=1 en M2–M4. No se soportan GPU NVIDIA ni AMD según la información disponible.
- Sistema operativo: macOS 26.2+ recomendado; M1–M4 funcionan con kernels simdgroup-matrix de Metal 3.2.
- Despliegue: exclusivamente mediante el motor Qwegn v0.48.0 o superior (comandos qwg pull, qwg run, qwg serve). No hay soporte documentado para vLLM, llama.cpp, Ollama nativo ni TGI; el servidor qwg serve expone APIs compatibles con OpenAI, Anthropic y Ollama.
- Latencia y throughput: ver tabla de benchmarks; el prefill en M5 Max supera los 5.000 tok/s y la decodificación serial ronda los 195 tok/s.
- Almacenamiento: el repositorio ocupa 33,6 GB; el modelo.qwp son 20,35 GiB y la tabla n-grama 10,90 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QWP_4 (este) | 35B totales / 3B activos | 1M | Apache-2.0 | Solo Apple Silicon vía Qwegn | Cuantización HQ4_G64 + PLE VQ2_G32; 31,25 GiB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache-2.0 | Pesos originales en Hugging Face | Formato y cuantizaciones del modelo base: no disponibles en la información proporcionada |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de otros modelos comparables |

## Limitaciones y advertencias

- El artefacto solo funciona con el motor Qwegn v0.48.0 o superior y exclusivamente en Apple Silicon; no es portable a CUDA, ROCm ni a runtimes estándar como llama.cpp o vLLM.
- El formato QWP1 es propietario y no compatible con safetensors ni GGUF, lo que limita la integración con herramientas del ecosistema Hugging Face.
- La cuantización HQ4_G64 y la tabla PLE VQ2_G32 pueden introducir degradación de calidad respecto al modelo base; la model card reporta 97,3% capability y 36/36 en fidelidad, pero no se ofrecen comparaciones directas contra el modelo sin cuantizar.
- Los benchmarks de calidad (Code-100, agentic, API conformance) han sido medidos por el propio autor del empaquetado, no por un tercero independiente.
- El rendimiento reportado corresponde a un M5 Max con 128 GB; en equipos con menos memoria unificada será necesario usar --stream-ngrams y --no-load-vision, con impacto en latencia y capacidades multimodales.
- No se detallan sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y atribuir correctamente a sus autores originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-04, por lo que carece de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QWP_4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Qwegn (GitHub): https://github.com/qwegnai/qwegn
- Documentación de cuantización de Qwegn: https://github.com/qwegnai/qwegn/blob/main/docs/quantization.md
