# sumengts/Qwen4-35B-A3B-MXFP4

## Resumen

Qwen4-35B-A3B-MXFP4 es una versión cuantizada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario sumengts en Hugging Face. No es un modelo entrenado desde cero, sino una cuantización calibrada de alta calidad que comprime los pesos de los expertos MoE al formato MXFP4 (empaquetado E2M1 + exponentes UE8M0, con grupo de 32 elementos), manteniendo en BF16 los componentes más sensibles a la pérdida de precisión (atención, routers, embeddings y la torre de visión).

El modelo base es un MoE híbrido con pipeline image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. La cuantización emplea GPTQ guiado por Hessianos con refinado por descenso de coordenadas, calibrado con 1,57 millones de tokens de datos diversos (razonamiento matemático, código, instrucciones multilingües en inglés y chino, tool calling y prosa).

Su relevancia radica en que ofrece una recuperación prácticamente total de la calidad del modelo BF16 (99,9 %-102 % en los benchmarks publicados) reduciendo el tamaño del repositorio a 45,9 GB, lo que lo hace desplegable en hardware más modesto. La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial sin restricciones.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (256 expertos enrutados por capa + experto compartido, atención GDN/QSA, capa MTP) |
| Parametros totales | 56.823.261.843 (según safetensors; la nomenclatura indica 35B-A3B) |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere aproximadamente 3 B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (E2M1 + UE8M0, group_size=32) en expertos MoE; FP8 (e4m3) en tabla de embeddings PLE; BF16 en atención, routers, expertos compartidos, embeddings, lm_head, torre de visión y capa MTP |
| Idiomas soportados | no disponible (los datos de calibración incluyen inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, mxfp4-pack-quantized) |

## Arquitectura y entrenamiento

El modelo base, Qwen4-35B-A3B, es un transformer mixture-of-experts con 40 capas y 256 expertos enrutados por capa, más un experto compartido. Combina mecanismos de atención novedosos: GDN (gated delta net) y QSA, junto con hiper-conexiones y una capa MTP (multi-token prediction) que se conserva en BF16 para habilitar decodificación especulativa NEXTN. También incorpora una tabla de embeddings PLE de n-gramas en la capa 2, cuantizada a FP8 escalar, que puede descargarse de la GPU (`--ple-offload-embedding`).

Esta ficha corresponde a la cuantización, no a un entrenamiento propio. El método empleado es GPTQ secuencial capa a capa guiado por Hessianos, con ordenación de bloques por Hessian, búsqueda de exponentes E8M0 por bloque, propagación QDQ intra/inter-capa y refinado final por descenso de coordenadas sobre el Hessiano completo. La calibración usó 768 secuencias de 2.048 tokens (1,57 M de tokens) muestreadas de particiones de entrenamiento que cubren razonamiento matemático con cadena de pensamiento, código, instrucciones multi-turno en inglés y chino, tool calling y prosa. Los datos originales de preentrenamiento del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto e instrucciones multi-turno, con parser de razonamiento propio (`--reasoning-parser qwen4`) compatible con el modo thinking del modelo base.
- Razonamiento matemático: MATH-500 evaluado con thinking activado y hasta 16.384 tokens de salida.
- Generación de código: HumanEval pass@1 del 92,68 % en la variante cuantizada.
- Entrada multimodal imagen + texto (pipeline image-text-to-text), gracias a la torre de visión conservada en BF16.
- Tool calling / function calling nativo, con parser específico (`--tool-call-parser qwen4`) en SGLang y vLLM.
- Soporte de agentes y razonamiento multi-paso mediante la combinación de thinking mode y tool calling.
- Decodificación especulativa mediante la capa MTP retenida (NEXTN en SGLang, método "mtp" en vLLM).
- Competencia multilingüe al menos en inglés y chino (según los datos de calibración); la lista oficial de idiomas no está disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo soporta conversaciones multi-turno con tool calling nativo, lo que permite integrarlo en flujos donde consulta bases de datos, gestiona pedidos y escala tickets a agentes humanos.
- Generación de código en producción: con HumanEval pass@1 del 92,68 % y parsers de tool call en vLLM y SGLang, puede integrarse en pipelines de CI/CD para revisión automática de pull requests, generación de tests y refactoring asistido.
- Razonamiento matemático y científico: con thinking mode activado y hasta 16.384 tokens de salida, es adecuado para resolver problemas de nivel MATH-500 (83,6 %) en asistentes educativos o verificación de demostraciones.
- Agentes con uso de herramientas: la compatibilidad con `--enable-auto-tool-choice` y parsers específicos lo hace apto para frameworks de agentes (búsqueda web, ejecución de código, APIs) con razonamiento multi-paso.
- Análisis de documentos multimodal: al conservar la torre de visión en BF16, puede procesar capturas, gráficos y PDFs escaneados combinándolos con instrucciones en texto.
- Despliegue eficiente en una sola GPU de gama alta: con el repositorio en 45,9 GB y el formato MXFP4, la cuantización permite servir el modelo en hardware considerablemente menor que el necesario para el BF16 original, con recuperación de calidad del 99,9 % o superior.
- Servicios multilingües: los datos de calibración incluyen instrucciones en inglés y chino, útil para productos que atienden usuarios en ambos idiomas.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el modelo base en BF16 con esta cuantización:

| Benchmark | Qwen4-35B-A3B (BF16) | Qwen4-35B-A3B-MXFP4 | Recuperación |
|---|---:|---:|---:|
| WikiText-2 PPL (↓) | 7,2696 | 7,2612 | 100,12 % |
| GSM8K (↑) | 95,83 % | 95,75 % | 99,92 % |
| HumanEval pass@1 (↑) | 92,07 % | 92,68 % | 100,66 % |
| MATH-500 (↑) | 81,80 % | 83,60 % | 102,20 % |

Evaluados sobre las particiones completas de test con configuración idéntica (temperature=0, caché KV en FP8, PLE en FP8 escalar). MATH-500 se evaluó con thinking activado (max_tokens=16384); GSM8K y HumanEval sin thinking. No hay comparativas con modelos de otros fabricantes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 45,9 GB; considerando sobrecarga de caché KV, activaciones y la capa MTP, se recomienda una GPU con 64 GB de VRAM o más (o dos GPUs de 48 GB con paralelismo de tensores). No hay cifras oficiales de VRAM mínima.
- GPUs recomendadas: no disponible explícitamente; por el soporte de FP8 y MXFP4 (kernel Humming en SGLang), las más adecuadas son NVIDIA H100 o H200. Las generaciones anteriores (A100) no soportan FP8 nativo.
- Consumer GPU: no cabe íntegramente en una RTX 4090 (24 GB) ni en una RTX 5090 (32 GB) sin offloading; el offload de la tabla de embeddings PLE (`--ple-offload-embedding`) reduce algo la huella, pero el peso de 45,9 GB lo excluye de una sola consumer GPU.
- Opciones de despliegue: SGLang (con cuantización Humming, W4A8 dinámico opcional, decodificación especulativa NEXTN y backends FlashInfer para atención lineal) y vLLM (con decodificación especulativa MTP y parsers de tool call y razonamiento qwen4). Se enlazan el cookbook de SGLang y la receta de vLLM del modelo base.
- Latencia y throughput: no disponible; la capa MTP habilita decodificación especulativa con 3 pasos y 4 tokens borrador, lo que típicamente mejora la latencia de decodificación, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP4 (esta ficha) | 56,8 B totales (~3 B activos según nomenclatura) | MXFP4 + FP8 + BF16 | Apache 2.0 | Hugging Face (sumengts) |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B totales | BF16 | Apache 2.0 | Hugging Face (Qwen) |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con modelos de la misma categoría de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- No confundir el nombre comercial con la cifra real de parámetros: los safetensors suman 56.823.261.843, mientras que la nomenclatura "35B-A3B" sugiere 35 B totales y ~3 B activos; planificar la capacidad de despliegue con el tamaño real del repositorio (45,9 GB).
- La longitud de contexto no está documentada en la model card; verificarla en la ficha del modelo base antes de diseñar aplicaciones con documentos largos.
- El cuantizador es de terceros (sumengts), no la publicación oficial de Qwen: la calidad depende del proceso de calibración descrito, y el modelo tiene 0 descargas y 0 likes registrados, sin validación comunitaria amplia.
- Riesgo de alucinación inherente a modelos de lenguaje generativos; el modo thinking y temperature=0 mitigan pero no eliminan errores, especialmente en razonamiento largo.
- Sesgos: los datos de calibración proceden de particiones de entrenamiento del modelo base (inglés y chino principalmente); el rendimiento en otros idiomas puede ser inferior y no está documentado.
- La licencia Apache 2.0 no impone restricciones al uso comercial, pero conviene revisar los términos de uso del modelo base Qwen en su ficha oficial.
- Para despliegue en SGLang se requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio; auditar antes de usar en producción.
- La evaluación publicada se limita a WikiText-2, GSM8K, HumanEval y MATH-500; no hay benchmarks de capacidades multimodales (visión) ni de tool calling para esta cuantización.

## Enlaces

- Ficha del modelo cuantizado: https://huggingface.co/sumengts/Qwen4-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Receta de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
