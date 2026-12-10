# primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8-PLE-NVFP4

## Resumen

Qwen4-35B-A3B-mixed-NVFP4-FP8-PLE-NVFP4 es una compilación cuantizada del modelo Qwen4-35B-A3B desarrollada por primitive-ai. Se trata de una versión de precisión mixta que combina expertos en FP8 (capas 10-29) y NVFP4 (capas 0-9 y 30-39), junto con una tabla de embeddings n-gram cuantizada a NVFP4. El objetivo es reducir el peso del modelo de 113,6 GB en BF16 a 45,0 GB, permitiendo su despliegue en una única GPU de 96 GB con una ventana de contexto de 32.768 tokens.

El modelo base Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text) desarrollado por Qwen. Esta compilación mantiene intactos en BF16 los componentes críticos: atención, expertos compartidos, routers, hiper-conexiones, capa MTP, embeddings, LM head y codificador de visión. Solo los expertos enrutados y la tabla n-gram están cuantizados.

La relevancia de esta build radica en que permite servir un modelo MoE de 38.500 millones de parámetros totales en hardware de una sola tarjeta con un rendimiento medido de 962 tok/s a concurrencia 32 y 157,8 tok/s en flujo único, con una deriva de solo +12,67×10⁻³ nats por token respecto a BF16 y un 95,1% de acuerdo en top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capa MTP y codificador de visión |
| Parametros totales | 38.529.968.787 (38,5 B) |
| Parametros activos | No disponible (el nombre A3B sugiere ~3 B activos, dato no confirmado en la informacion) |
| Longitud de contexto | 32.768 tokens (configurado en los comandos de despliegue) |
| Tipos de cuantizacion | Mixta: FP8 (capas 10-29, escalas por canal, activaciones FP8 dinámicas por token) + NVFP4 (capas 0-9 y 30-39, E2M1 con escala E4M3 por cada 16 valores y escala global FP32, activaciones BF16) + tabla n-gram NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con atención transformer, hiper-conexiones, una capa MTP (multi-token prediction) para decodificación especulativa y un codificador de visión que habilita la modalidad image-text-to-text. Esta compilación de primitive-ai no reentrena el modelo, sino que aplica cuantización post-entrenamiento selectiva: los expertos enrutados de las capas 10-29 se almacenan en FP8 con escalas por canal y activaciones FP8 dinámicas por token, mientras que los de las capas 0-9 y 30-39 se almacenan en NVFP4 (formato E2M1 con una escala E4M3 por cada 16 valores y una escala global FP32) con activaciones en BF16. La tabla de embeddings n-gram de 20.000 millones de parámetros se cuantiza a NVFP4 a partir de la tabla BF16 original.

El resto de componentes permanece en BF16 y es byte-idéntico a la release original de Qwen: atención, expertos compartidos, routers, hiper-conexiones, capa MTP, embeddings, LM head y codificador de visión. La versión del 8 de diciembre de 2026 actualiza la capa MTP con los pesos revisados publicados por Qwen el 7 de diciembre (commit e45bb95), que mejoran la velocidad de generación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable (el parser `qwen4` separa el razonamiento de la respuesta).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de visión incluido en BF16.
- Tool calling y function calling nativo, con parser dedicado (`--tool-call-parser qwen4`) y auto-selección de herramientas en vLLM.
- Razonamiento multi-paso y soporte de agentes, con suites de evaluación específicas de tool calls (200 items) y abstención.
- Decodificación especulativa mediante la capa MTP con 3 tokens draft, que eleva la aceptación media de 2,5 a 2,8-2,9 tokens por paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de abstención (abstain) evaluado con una puntuación de 66,7, orientado a rechazar peticiones fuera de dominio.

## Casos de uso

- Asistencia conversacional multimodal: el modelo acepta entradas de imagen y texto, por lo que puede gestionar conversaciones multi-turno donde el usuario adjunta capturas, diagramas o documentos escaneados, con 32.768 tokens de contexto para mantener el historial.
- Agentes con tool calling en producción: el soporte nativo de function calling y el parser `qwen4` permiten integrarlo en orquestadores de agentes que necesiten invocar APIs, consultar bases de datos o ejecutar acciones multi-paso.
- Despliegue en una sola GPU de 96 GB: con 45,0 GB de pesos, cabe en una RTX PRO 6000 Blackwell y deja espacio para una caché KV de 3.957.167 tokens a ventana de 32.768, lo que habilita servir muchas sesiones concurrentes en una única tarjeta.
- Atención al cliente automatizada: los 962 tok/s a concurrencia 32 y la puntuación de abstención de 66,7 permiten gestionar picos de tráfico y derivar consultas fuera de alcance en lugar de alucinar respuestas.
- Generación de código asistida: el modelo conserva el conocimiento del base (92,4 en la suite de conocimiento) y puede integrarse en pipelines de CI/CD como revisor o generador de parches, con modo thinking para razonamiento sobre el código.
- Investigación y evaluación de cuantización: al publicar métricas de deriva (+12,67×10⁻³ nats/token), acuerdo top-1 (95,1%) y comparativas FP8 vs NVFP4, sirve como referencia para estudiar el impacto de la cuantización mixta en modelos MoE multimodales.
- Procesamiento de documentos con imagen: extracción y razonamiento sobre facturas, formularios o gráficos, combinando el codificador de visión con el contexto largo para documentos de varias páginas.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX PRO 6000 Blackwell (96 GB), con thinking activado, temperatura 0,6 / top_p 0,95 / top_k 20, ventana de 16.384 tokens:

| Metrica | Este build (mixto NVFP4/FP8) | Release BF16 |
|---|---|---|
| Deriva vs BF16 (nats/token) | +12,67×10⁻³ | referencia |
| Acuerdo top-1 | 95,1% | 100% |
| Conocimiento (suite 1.170 items) | 92,4 | 92,1 |
| Tool calls (suite 200 items) | 82,3 | 83,1 |
| Abstención | 66,7 | 66,7 |
| Throughput concurrencia 32 | 962 tok/s | 700 tok/s |
| Throughput flujo único | 157,8 tok/s | 139,0 tok/s |
| Tamano de pesos | 45,0 GB | 113,6 GB |
| Tokens en caché KV (96 GB, 32k) | 3.957.167 | 1.331.415 |

Con los pesos MTP actualizados del 7 de diciembre de 2026 y especulación de 3 tokens draft, el autor reporta 249→295 tok/s en flujo único y 2.509→2.871 tok/s a concurrencia 32. Bajo SGLang con el parche de la PR #41624, la puntuación de conocimiento es 91,6 frente a 92,4 en vLLM. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 45,0 GB de pesos más caché KV; el autor reporta 3.957.167 tokens de caché KV en una tarjeta de 96 GB con ventana de 32.768 y `--gpu-memory-utilization 0.92`.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la tarjeta de referencia validada. No se confirma compatibilidad con GPUs de 80 GB (A100/H100) ni con consumer de 24 GB.
- Cabe en consumer GPU: no confirmado; los 45,0 GB de pesos exceden la VRAM de una RTX 4090 (24 GB) sin offloading.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (soporte nativo de NVFP4 y tabla n-gram NVFP4); SGLang con la imagen `lmsysorg/sglang:qwen4` requiere montar `sglang/qwen4_exp.py` hasta que se fusione la PR #41624.
- Latencia y throughput: 157,8 tok/s en flujo único y 962 tok/s a concurrencia 32 sin MTP; con MTP de 3 tokens, 295 tok/s y 2.871 tok/s respectivamente.
- La tabla n-gram se mantiene por defecto en memoria de host (unos 11,5 GB) en la imagen de vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 38,5 B | 32.768 | BF16 | Apache 2.0 | Referencia; 113,6 GB, 700 tok/s a concurrencia 32 |
| Qwen4-35B-A3B-mixed-NVFP4-FP8-PLE-NVFP4 (este) | 38,5 B | 32.768 | Mixto NVFP4/FP8 + tabla n-gram NVFP4 | Apache 2.0 | 45,0 GB; 962 tok/s; deriva +12,67×10⁻³ nats |
| Qwen4-35B-A3B-mixed-NVFP4-FP8 | 38,5 B | 32.768 | Mixto NVFP4/FP8 + tabla n-gram FP8 | Apache 2.0 | Misma build con tabla FP8 de Qwen; compatible con SGLang sin parche |
| Qwen4-35B-A3B-NVFP4 | 38,5 B | 32.768 | NVFP4 + tabla FP8 | Apache 2.0 | Build NVFP4 con tabla FP8; carga en SGLang sin parche |

## Limitaciones y advertencias

- Deriva de cuantización: +12,67×10⁻³ nats por token respecto a BF16 y 95,1% de acuerdo top-1, lo que implica que aproximadamente 1 de cada 20 tokens generados difiere del modelo de referencia.
- Requiere la imagen específica `vllm/vllm-openai:qwen4`; no funciona con imágenes vLLM genéricas ni con versiones que no soporten `qwen4_moe` y compressed-tensors NVFP4.
- SGLang no carga el repo tal cual: necesita el parche de la PR #41624 o montar el archivo `sglang/qwen4_exp.py`, y aun así rinde ligeramente peor en conocimiento (91,6 vs 92,4).
- El repositorio se actualizó el 8 de diciembre de 2026 cambiando `rest-001.safetensors` (pesos MTP); descargas anteriores deben rehacerse para obtener la mejora de velocidad.
- La tabla n-gram de 20.000 millones de parámetros se mantiene en memoria de host (11,5 GB) por defecto, lo que añade requisitos de RAM al servidor.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe más allá de lo que herede del modelo base.
- Riesgo de alucinación inherente a modelos generativos; la suite de abstención puntúa 66,7, lo que indica que un tercio de los casos fuera de dominio no se rechazan correctamente.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de terceros conviene validar el comportamiento en el dominio concreto antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8-PLE-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build con tabla FP8: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8
- Build NVFP4 con tabla FP8: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4
- Commit de pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Pull request de SGLang para tablas n-gram NVFP4: https://github.com/sgl-project/sglang/pull/41624
- Sitio web del autor: https://primitive.com
