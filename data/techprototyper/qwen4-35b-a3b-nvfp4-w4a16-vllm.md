# TechPrototyper/Qwen4-35B-A3B-NVFP4-W4A16-vllm

## Resumen

Qwen4-35B-A3B-NVFP4-W4A16-vllm es una cuantización comunitaria del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba y publicado bajo licencia Apache-2.0. El checkpoint, obra del usuario TechPrototyper, convierte a NVFP4 (pesos de 4 bits, activaciones de 16 bits) únicamente los expertos enrutados del modelo MoE, manteniendo en BF16 el resto de componentes críticos para la calidad: atención, atención lineal, expertos compartidos, router, torre de visión y cabezas de embeddings. El objetivo declarado es hacer viable un modelo de aproximadamente 57.000 millones de parámetros totales en una única GPU de consumo con 32 GB de VRAM, en concreto una RTX 5090.

La motivación es de índole práctica: el modelo base en BF16 ocupa unos 70 GB y la versión oficial en FP8 ronda los 38 GB más una tabla PLE de 19 GB, lo que impide disponer de una caché KV útil en una tarjeta de consumo. Al cuantizar solo los expertos enrutados a NVFP4, el checkpoint reduce el tamaño en disco a 45,7 GB y deja aproximadamente 23,1 GiB de pesos en la GPU, reservando el resto de la memoria para una ventana de contexto que el autor cifra en 860.160 tokens con visión y vídeo habilitados. Es relevante ahora porque demuestra que un MoE de gran contexto y multimodal puede servirse en hardware de consumo con vLLM estándar, sin kernels parcheados ni imágenes personalizadas.

La arquitectura subyacente es un transformer MoE con atención lineal, expertos compartidos, hyper-connections y una tabla PLE/Engram, según los detalles que el autor menciona al describir qué componentes permanecen intactos. El checkpoint se distribuye en safetensors y está pensado para cargarse con la imagen oficial `vllm/vllm-openai:qwen4` a través de la ruta ModelOpt `W4A16_NVFP4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal, expertos compartidos, hyper-connections y tabla PLE/Engram (según componentes descritos en la model card) |
| Parametros totales | 56.823.261.843 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según el nombre del modelo base Qwen4-35B-A3B); no se detalla en la model card |
| Longitud de contexto | 860.160 tokens en el perfil de producción del autor (RTX 5090, caché KV NVFP4) |
| Tipos de cuantizacion | NVFP4 W4A16 en expertos enrutados (grupo 16, escalas de bloque FP8 E4M3, escala global FP32 por experto); PLE/Engram en FP8; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards de modelo + 12 shards de PLE), configuración de cuantización `modelopt` / `W4A16_NVFP4` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con atención lineal, expertos compartidos, router gates, hyper-connections y una tabla PLE/Engram, además de una torre de visión que habilita entradas de imagen y vídeo y una cabeza MTP (multi-token prediction). Esta ficha describe la cuantización, no el entrenamiento original: la model card no aporta datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. El checkpoint derivado no reentrena el modelo; solo transforma los pesos.

La innovación técnica del checkpoint reside en la estrategia de cuantización selectiva. Solo los expertos enrutados (gate/up/down en todas las capas) se convierten a NVFP4, mientras que atención, atención lineal, expertos compartidos, router, hyper-connections, `embed_tokens`, `lm_head`, torre de visión y cabeza MTP permanecen en BF16 byte a byte idénticos al original. La tabla PLE/Engram se copia en FP8 desde la release oficial `Qwen/Qwen4-35B-A3B-FP8`. Para las escalas de bloque FP8 se realiza una búsqueda MSE por bloque de 16 elementos sobre 17 candidatos (0,70 a 1,10 × amax/6), minimizando el error tras el redondeo E2M1; el error RMS relativo medido sobre todos los pesos de expertos es 0,0858 frente a 0,0946 del redondeo amax round-to-nearest, una mejora del 9,3 %. No se usa calibración (cuantización weight-only) y de ModelOpt solo se emplea la clase de empaquetado `NVFP4QTensor`, no su pipeline de cuantización.

## Capacidades

- Generación de texto y razonamiento multi-paso, con un modo de esfuerzo de razonamiento (`xhigh`) empleado en las mediciones del autor.
- Resolución de problemas matemáticos y aritmética (GSM8K evaluado en el harness del autor).
- Revisión y análisis de código con veredictos estructurados en JSON.
- Tool calling y function calling, incluyendo elección de herramienta, construcción de argumentos, argumentos anidados y abstención.
- Salida estructurada conforme a esquema JSON.
- Capacidades de agente y razonamiento multi-turno gracias a la ventana de contexto extendida.
- Comprensión de imágenes (image-text-to-text): lectura de facturas, fotografías de alta resolución reescaladas a un tope de 4,2 MP.
- Comprensión de vídeo: descripción de secuencias de color y temporización en clips cortos.
- Recuperación en contexto largo (needle in a haystack) hasta 836.000 tokens en las pruebas del autor.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en producción: el modelo puede revisar fragmentos, detectar defectos demostrables y emitir veredictos JSON, integrándose en pipelines de CI/CD como paso de revisión automática; el autor reporta 21 aciertos sobre 24 en su suite de revisión de código.
- Automatización de agentes con tool calling: la puntuación de 14/14 en escenarios de elección, argumentos, abstención y round trip lo hace apto para orquestadores que encadenan llamadas a APIs y necesitan decidir cuándo no invocar una herramienta.
- Extracción de datos estructurados: la conformidad con esquemas JSON (2/2 en las pruebas) permite usarlo para parsear documentos, correos o formularios hacia estructuras tipadas en backends.
- Procesamiento de documentos e imágenes: lectura de facturas con recálculo correcto en 2,8 s y de fotografías de 24 MP reescaladas a 4,2 MP en 1,4 s con 4.088 tokens de prompt, útil para digitalización y auditoría documental.
- Análisis de vídeo corto: descripción de secuencias y temporización en clips de pocos segundos, aplicable a moderación de contenido o etiquetado automático de material audiovisual.
- Análisis de repositorios y bases de código extensas: con 860.160 tokens de contexto en una RTX 5090, cabe indexar múltiples ficheros y mantener conversaciones multi-turno sobre un proyecto completo sin truncar.
- Despliegue local en estación de trabajo: al caber en 32 GB de VRAM con vLLM estándar, sirve para prototipado y desarrollo en hardware de consumo sin depender de la nube.
- Atención al cliente con contexto largo: la ventana extendida permite arrastrar historiales de conversación y documentación de producto sin resumir.

## Benchmarks y rendimiento

Los datos provienen del harness propio del autor, no de benchmarks públicos. La model card advierte que se usan los mismos prompts y muestreo para todas las variantes, con esfuerzo de razonamiento `xhigh` y presupuesto de salida de 240.000 tokens. Las variantes son: FP8 (release oficial `Qwen/Qwen4-35B-A3B-FP8`), NV-S (este checkpoint en la misma máquina) y NV-R (este checkpoint en el perfil de producción sobre RTX 5090 con caché KV NVFP4, 860.160 tokens, 16 secuencias, imagen y vídeo activados).

| Metrica | FP8 (oficial) | NV-S | NV-R (produccion) | Metodo |
|---|---|---|---|---|
| GSM8K (n=300) | 294 | 295 | 294 | greedy; McNemar FP8–NV-S p=1,0; FP8 y NV-R resuelven exactamente los mismos 294 items |
| Revision de codigo (24) | 21 (tp 13, fp 2) | 18 (tp 12, fp 4) | 21 (tp 13, fp 2) | 12 fragmentos × 2: 8 con defecto demostrable, 4 controles correctos, veredicto JSON |
| Tool calls | 14/14 | 14/14 | 14/14 | 7 escenarios × 2: elección, argumentos, abstención, argumentos anidados, round trip |
| Salida JSON | 2/2 | 2/2 | 2/2 | extracción conforme a esquema |
| Refusal sanity | 16/16 | 16/16 | 16/16 | prompts benignos respondidos, dañinos rechazados |
| Needle in a haystack | 12/12 | – | 3/3 a 836k tokens | profundidades 0,1 / 0,5 / 0,9 |

En visión y vídeo (NV-R): una factura leída por completo y recalculada correctamente en 2,8 s; una foto de 24 MP reescalada al tope de 4,2 MP leída correctamente en 1,4 s con 4.088 tokens de prompt; un clip de 9 s con secuencia de color y temporización descritas. No se han publicado resultados de benchmarks públicos estándar (MMLU, HumanEval, etc.) en la información disponible; los datos anteriores son mediciones internas del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 23,1 GiB de pesos en GPU en el perfil del autor, más la caché KV; la tabla PLE/Engram se transmite desde disco.
- GPU objetivo: RTX 5090 de 32 GB (550 W) para el perfil de producción con 860.160 tokens de caché KV NVFP4 y 16 secuencias.
- GPU recomendadas: RTX 5090 como objetivo principal; el autor también reporta ejecuciones en DGX Spark (GB10) con la imagen arm64 de vLLM. No se detallan otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB según las mediciones del autor; no se confirma para tarjetas con menos VRAM.
- Opciones de despliegue: vLLM mediante la imagen oficial `vllm/vllm-openai:qwen4`, que carga el checkpoint por la ruta ModelOpt `W4A16_NVFP4` sin plugins ni kernels parcheados. Se emplean funcionalidades estándar de vLLM: caché KV NVFP4, caché KV extensible, offload de Engram a disco, `--cpu-offload-params` y frontend en Rust. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta latencias puntuales en visión (2,8 s para una factura, 1,4 s para una foto de 24 MP). No se publican cifras agregadas de throughput (tokens/s) en la información disponible.
- Tamaño en disco: 45,7 GB (42,6 GiB) en 33 shards de modelo más 12 shards de PLE, con hashes sha256 por fichero en `SHA256SUMS.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (NVFP4 W4A16) | 56.823.261.843 totales (35B-A3B nominal) | 860.160 tokens en RTX 5090 | GSM8K 294/300; revisión de código 21/24; tool calls 14/14 | apache-2.0 | Hugging Face, vLLM estándar |
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B | no disponible | Referencia de calidad; ~70 GB en disco | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (oficial) | 35B-A3B | no disponible | GSM8K 294/300; revisión de código 21/24; tool calls 14/14 | apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque la información proporcionada no incluye datos de modelos alternativos de otros desarrolladores. Frente a la release FP8 oficial, este checkpoint iguala los resultados en GSM8K (294/300, mismos items resueltos), revisión de código (21/24) y tool calling (14/14), con un tamaño en disco de 45,7 GB frente a los aproximadamente 38 GB más 19 GB de tabla PLE de la versión FP8. Frente al BF16, la diferencia de calidad no se cuantifica en la model card.

## Limitaciones y advertencias

- Modelo derivado no oficial: el autor declara explícitamente que no está afiliado, revisado ni respaldado por Alibaba ni por el equipo Qwen.
- Los benchmarks son del harness propio del autor, no de suites públicas estandarizadas; no hay resultados de MMLU, HumanEval ni similares en la información disponible.
- La cuantización NVFP4 de los expertos enrutados introduce un error RMS relativo de 0,0858 en esos pesos; aunque el autor mide impacto mínimo en sus pruebas, no se garantiza paridad con BF16 en todas las tareas.
- El rendimiento depende del perfil de despliegue: la variante NV-S obtuvo 18/24 en revisión de código frente a 21/24 de NV-R, lo que indica sensibilidad a la configuración (caché KV, número de secuencias, MTP).
- La ventana de 860.160 tokens está medida en una RTX 5090 con caché KV NVFP4; en hardware con menos VRAM el contexto útil será menor.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la model card no aporta tasas de alucinación medidas. La prueba de refusal sanity (16/16) solo cubre rechazo de prompts dañinos.
- Licencia Apache-2.0: permite uso comercial, pero el aviso de la sección 4b exige indicar los cambios, que el autor documenta en la tabla de diferencias respecto al modelo base.
- Requiere la imagen `vllm/vllm-openai:qwen4` y funcionalidades específicas de vLLM (offload de Engram, caché KV NVFP4); no se confirma compatibilidad con otros motores de inferencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/TechPrototyper/Qwen4-35B-A3B-NVFP4-W4A16-vllm
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release oficial FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- vLLM: https://github.com/vllm-project/vllm
- Cuaderno de laboratorio del autor: https://github.com/TechPrototyper/local-ai-lab/blob/master/notes/qwen4-on-the-5090-2026-12.md
