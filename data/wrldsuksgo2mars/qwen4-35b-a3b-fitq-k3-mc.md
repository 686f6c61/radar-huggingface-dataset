# wrldsuksgo2mars/Qwen4-35B-A3B-FITQ-K3-MC

## Resumen

Qwen4-35B-A3B-FITQ-K3-MC es una cuantización de 3 bits del modelo Qwen4-35B-A3B, publicada por el usuario wrldsuksgo2mars. Se trata de un empaquetado experimental que aplica la técnica FITQ (codebook de cuantización) sobre la arquitectura MoE del modelo base, con un diseño "multi-core" que ofrece tres vistas del mismo checkpoint (original en BF16, k8-compact y k6-compact) compartiendo el mismo calibrado y los mismos expertos enrutados K3.

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 30.760.905.363 parámetros totales según los safetensors del repositorio, e incorpora innovaciones arquitectónicas como gated DeltaNet, hyper-connections, una tabla PLE (per-layer embedding) y un módulo MTP (multi-token prediction). El paquete cuantizado ocupa 44,7 GB en el repositorio y declara licencia Apache-2.0.

La relevancia de esta ficha es doble: por un lado documenta un formato de cuantización poco habitual (FITQ con layout MC de cuteafd, no el contenedor propio de FITQ), y por otro advierte de que el motor de inferencia aún no soporta oficialmente estos paquetes Qwen4 MC. Es, por tanto, un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con gated DeltaNet, hyper-connections, tabla PLE y módulo MTP |
| Parametros totales | 30.760.905.363 (según safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (FITQ K3 en expertos enrutados); núcleo seleccionable en BF16, K8 o K6 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout MC de cuteafd, requiere `exl3-codebook-fitq`) |

## Arquitectura y entrenamiento

El modelo base combina atención con gated DeltaNet (un mecanismo recurrente con compuertas), hyper-connections entre capas, una tabla de embeddings por capa (PLE) y un módulo de predicción multi-token (MTP). La cuantización preserva en BF16 el módulo MTP completo (incluidos sus expertos enrutados), el router, la compuerta del experto compartido, los embeddings, la tabla PLE, la torre de visión, los tensores recurrentes de gated DeltaNet (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`), las normas y las hyper-connections. Solo se cuantizan las proyecciones del núcleo: `in_proj_qkv`, `in_proj_z` y `out_proj` de DeltaNet; `q_proj`, `k_proj`, `v_proj`, `o_proj` e `index_qk_proj` de atención; el MLP del experto compartido; y la cabeza de vocabulario.

El calibrado se realizó con 1.898.399 tokens en total: 1.426 prompts agénticos (1.135.459 tokens), 250 filas estándar (512.000 tokens) y 126 ventanas de contexto largo (250.940 tokens). Se usaron activaciones BF16 originales del modelo fuente para calcular las matrices de Hessian (productos FP32 sobre hasta 128 filas, suma externa en FP64, almacenamiento FP32 y verificación de congruencia de Hadamard en FP64). El encoder fue GPTQModel (commit `fd7a373`), con semilla 787 y `sigma_reg` 0.025. La recuperación de filas enrutadas mantiene el top-8 natural, rellena desde los rangos 9-16 del router y, si falta, usa observaciones de identidad XTX; en esta ejecución 183 proyecciones de experto usaron filas candidatas y 42 necesitaron identidad. El error NMSE retenido del peor módulo muestreado fue 1,32e-02 para K3 (límite 0,02), 3,39e-04 para K6 y 7,58e-05 para K8.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un LLM generalista; la cuantización busca preservar estas capacidades con pérdida controlada (NMSE K3 por debajo de 0,02).
- Código y matemáticas: el panel de calibrado incluye código fuente real y matemáticas resueltas, lo que sugiere énfasis en estas áreas, aunque no se documentan benchmarks.
- Tool calling / function calling: el calibrado incluye esquemas de llamadas a funciones, lo que indica soporte previsto para este uso.
- Razonamiento agéntico multi-paso: los prompts de calibrado se renderizaron con "high reasoning effort" y "thinking preserved", lo que apunta a un modo de razonamiento extendido con etiquetas think.
- Capacidades multilingües: el panel incluye texto multilingüe, pero no se especifican los idiomas soportados.
- Visión: la torre de visión se preserva en BF16, por lo que el modelo mantiene capacidad multimodal de entrada de imagen.
- Contexto largo: se calibraron 126 ventanas de contexto largo, lo que sugiere soporte para secuencias extensas, aunque la longitud exacta no se indica.
- Predicción multi-token: el módulo MTP se conserva en BF16, lo que puede habilitar decodificación especulativa.

## Casos de uso

- Investigación en cuantización: el paquete permite comparar las tres vistas (BF16, K8, K6) del mismo calibrado para estudiar el impacto de la anchura del codebook en la calidad, gracias a que comparten corpus, Hessians y selecciones enrutadas.
- Evaluación de formatos FITQ: sirve para validar decodificadores FITQ en motores experimentales antes de adoptarlos en producción, dado que el paquete declara la feature `exl3-codebook-fitq`.
- Despliegue con restricciones de memoria: la vista k6-compact (35,98 GiB de payload) reduce el peso del núcleo frente a la original (38,22 GiB), útil en entornos donde cada gibibyte cuenta.
- Reproducción de pipelines agénticos: al haberse calibrado con prompts agénticos y esquemas de function calling, es adecuado para probar agentes que encadenan herramientas en entornos de laboratorio.
- Análisis multimodal: la torre de visión intacta permite experimentar con tareas imagen-texto sin recuantizar esa parte.
- Estudio de contexto largo: las ventanas de calibrado permiten evaluar la degradación de calidad en documentos extensos con las distintas vistas del núcleo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de cuantización:

| Metrica | K3 | K6 | K8 |
|---|---|---|---|
| NMSE retenido, peor modulo muestreado | 1,32e-02 | 3,39e-04 | 7,58e-05 |
| Limite declarado | 0,02 | 0,001 | 0,0001 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 44,7 GB; la vista original declara 38,22 GiB de payload indexado, k8-compact 36,43 GiB y k6-compact 35,98 GiB. A esto hay que sumar la caché KV y los tensores no cuantizados (MTP, router, embeddings, visión), por lo que se recomienda al menos 48 GB de VRAM para la vista original.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para margen holgado; A6000 48 GB o L40S 48 GB como mínimo práctico.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en una sola tarjeta; requeriría partición en múltiples GPU o descarga a CPU.
- Opciones de despliegue: el paquete usa la librería `cuteafd` (no vLLM, llama.cpp ni Ollama) y requiere un motor con decodificación FITQ (`exl3-codebook-fitq`). La model card indica que el soporte de motores para paquetes Qwen4 MC "se está añadiendo" y que la comprobación del cargador del motor aún no se ha ejecutado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-K3-MC | 30,76B totales | no disponible | 3 bits FITQ + nucleo BF16/K8/K6 | Apache-2.0 | HF, requiere cuteafd |
| Qwen4-35B-A3B (base) | 30,76B totales | no disponible | BF16 | Apache-2.0 | HF oficial |
| Qwen4-35B-A3B-FP8 | no disponible | no disponible | FP8 | Apache-2.0 | HF oficial |

La comparativa con alternativas de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Soporte de motor incompleto: la model card reconoce que la comprobación del cargador del motor no se ha ejecutado y que el soporte para paquetes Qwen4 MC está en desarrollo; no es un artefacto listo para producción.
- Pérdida de calidad: aunque el NMSE K3 (1,32e-02) está por debajo del límite de 0,02, es dos órdenes de magnitud peor que K8 (7,58e-05), lo que puede manifestarse en tareas sensibles.
- Sesgos: no se documentan sesgos conocidos del modelo base ni de la cuantización; no disponible.
- Alucinación: sin benchmarks publicados no puede estimarse el riesgo de alucinación; se recomienda validación propia.
- Idiomas: no se especifican los idiomas soportados; el calibrado incluye texto multilingüe pero sin detalle.
- Contexto: la longitud máxima de contexto no se indica en la información disponible.
- Licencia: Apache-2.0 permite uso comercial, pero el formato MC de cuteafd y la dependencia de un motor con decodificación FITQ pueden limitar la portabilidad.
- Reproducibilidad: el paquete depende de revisiones concretas del modelo base (`c93e56b`), del tokenizador `tokenizer-compat` y del encoder GPTQModel; cambios en esos artefactos pueden romper la reproducibilidad.
- Cero adopción: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ-K3-MC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8 (fuente de la escala PLE): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Dataset de calibrado: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Encoder GPTQModel: https://github.com/ModelCloud/GPTQModel
- Licencia: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ-K3-MC/blob/main/LICENSE
