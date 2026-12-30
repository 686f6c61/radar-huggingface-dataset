# pier0u/Muse-Glimmer-1.5-30B-oQ6h

## Resumen

Muse-Glimmer-1.5-30B-oQ6h es una cuantización de comunidad del modelo multimodal Muse-Glimmer-1.5-30B de Meta, realizada por el usuario pier0u con el cuantizador oQh en formato trellis v2 de oMLX. El paquete ocupa 25,27 GiB en 6 shards y contiene 2 416 tensores, construidos a partir de la fuente original en BF16 (59,58 GB, 12 shards), lo que reduce el peso a menos de la mitad.

La particularidad de este nivel de cuantización (nivel 6, oQ6h) es que no es un build puro de trellis, sino un híbrido: 144 módulos trellis-t6 (los bloques MLP de 48 capas, medidos a 6,0 bits por peso) conviven con 272 lineales cuantizadas en affine (los bloques de atención de esas 48 capas y las ocho lineales de las cuatro capas más sensibles: 47, 48, 50 y 51), además de `lm_head` y `embed_tokens` también en affine. Según la propia model card, el cuantizador aplicó su plan de respaldo basado en coste porque, a 6 bits, el trellis dejaba de ganar al esquema affine en número de bytes.

Es relevante ahora porque ilustra una tendencia práctica en el ecosistema: las cuantizaciones de comunidad que experimentan con niveles de precisión intermedios (entre 4 y 8 bits) para modelos de 30B en Apple Silicon, documentando exhaustivamente el compromiso entre fidelidad, tamaño y economía de bytes. El paquete es experimental y recién publicado (30 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone denso con atención con compuerta (gated-attention), cuantización trellis v2 híbrida trellis/affine |
| Parametros totales | No disponible (el recuento de parámetros está sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQh trellis v2 nivel 6 (6,5–6,7 bpw objetivo), rotaciones Hadamard, calibrado con imatrix; 144 módulos trellis-t6 y 272 lineales affine; grupo de 64; `lm_head` y `embed_tokens` en affine |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de la fuente) |
| Formato de pesos | MLX safetensors, bfloat16 para pesos no cuantizados y torre de visión; 6 shards, 2 416 tensores |

## Arquitectura y entrenamiento

Muse-Glimmer-1.5-30B es un modelo de visión-lenguaje (etiqueta de pipeline `image-text-to-text`) con un backbone denso de atención con compuerta. Incluye una torre de visión (ViT), un adaptador y una proyección que quedan excluidos de la cuantización trellis. La model card no detalla datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), por lo que esa información se considera no disponible.

En la cuantización realizada por pier0u, el plan oQh trellis v2 emplea rotaciones Hadamard e imatrix-calibración con el conjunto `oqe_code_multilingual` de oMLX (128 muestras × 512 tokens, adaptativo, semilla fija). Los módulos trellis conservan roles de productor específicos: `self_attn.{q,k,v}_proj` y `self_attn.gate_proj` leen la entrada pre-atención (rol "in", un vector de signo compartido); `self_attn.o_proj` y `mlp.down_proj` son "own"; `mlp.{gate,up}_proj` leen la residual post-atención (rol "post"). El build duró 13,7 horas en un Apple M2 Max de 96 GiB con macOS, y no es bit-reproducible respecto a los builds hermanos porque la búsqueda trellis en GPU no es determinista entre builds.

## Capacidades

- Generación de texto conversacional multilingüe (pipeline `conversational`), aunque los idiomas concretos no están detallados en la información disponible.
- Comprensión de imágenes y respuesta de texto sobre ellas (pipeline `image-text-to-text`, con torre de visión ViT).
- Razonamiento multi-turno en modelos de 30B con atención densa; la ventana de contexto concreta no está indicada.
- Capacidades de tool calling y function calling: no se mencionan en la información disponible.
- Modo de razonamiento explícito (etiquetas think): no se menciona en la información disponible.
- Capacidades de audio: no disponibles.
- Cuantización híbrida trellis/affine con calibración específica para código y multilingüe (conjunto `oqe_code_multilingual`), lo que sugiere optimización para esos dominios.

## Casos de uso

- **Análisis de documentos con imágenes en Mac local**: el modelo acepta pares imagen-texto y genera respuestas conversacionales; con un paquete de 25,27 GiB cabe en Macs de 64–96 GiB sin salir del ecosistema Apple, útil para prototipos de VQA sobre facturas, capturas o diagramas.
- **Prototipado de asistentes visuales en investigación**: para validar arquitecturas de agentes multimodales en local con un modelo de 30B antes de escalar a infraestructura GPU, gracias a la integración nativa con MLX y Metal.
- **Evaluación de cuantización en Apple Silicon**: este paquete es en sí un experimento reproducible para medir si el trellis de 6 bits aporta ventajas frente a affine; sirve como banco de pruebas para metodologías de cuantización de precisión intermedia.
- **Generación y revisión de código en escritorio**: el calibrador imatrix incluye un conjunto de código multilingüe, lo que sugiere afinidad para tareas de programación; útil en entornos de desarrollo sin GPU dedicada donde se ejecuta oMLX.
- **Desarrollo de pipelines conversacionales multimodales offline**: al funcionar solo en Metal y sin dependencias de API externas, encaja en escenarios con requisitos de privacidad (documentos médicos, legales o internos) que no pueden salir del equipo.
- **Benchmark de latencia y memoria en oMLX**: el paquete está pensado para alimentar estudios de rendimiento de kernels trellis frente a affine en el silicio Apple, con 144 módulos trellis y 272 affine medibles por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 25,27 GiB de pesos en disco; en Apple Silicon se carga en memoria unificada, por lo que se recomienda al menos 32 GiB libres tras descontar el sistema, y 48–64 GiB para holgura con el contexto.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Max/Ultra) con Metal; el build de referencia se hizo en un M2 Max de 96 GiB. Los kernels trellis oQh son solo Metal, por lo que no hay soporte GPU NVIDIA ni AMD verificado.
- Cabe en GPU de consumo: sí, en Macs de 32 GiB o más; no es ejecutable en GPUs NVIDIA o AMD por la restricción de kernels.
- Opciones de despliegue: oMLX en un build posterior al 29 de diciembre de 2026 que incluya el registro de `muse_glimmer` para trellis v2 (PR #6999). Las versiones estables de oMLX hasta `v0.8.10.dev1` rechazan cargar el paquete. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible (los tiempos de carga y el banco de rendimiento se publicarán a posteriori según la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ6h (este) | 30B (sin verificar el recuento) | No disponible | oQ6h trellis v2 híbrida | Apache-2.0 | oMLX (Apple Silicon) |
| Muse-Glimmer-1.5-30B-oQ4h | 30B (sin verificar) | No disponible | trellis nivel 4 (asiento de fidelidad) | Apache-2.0 | oMLX (Apple Silicon) |
| Muse-Glimmer-1.5-30B-oQ4h-fp16 | 30B (sin verificar) | No disponible | nivel 4, pesos float16 + torre de visión float32 | Apache-2.0 | oMLX (Apple Silicon) |
| Muse-Glimmer-1.5-30B-oQ2.5h | 30B (sin verificar) | No disponible | trellis nivel 2,5 (asiento de velocidad) | Apache-2.0 | oMLX (Apple Silicon) |
| Muse-Glimmer-1.5-30B BF16 (fuente) | 30B (sin verificar) | No disponible | BF16 sin cuantizar (59,58 GB, 12 shards) | Apache-2.0 | mlx / múltiples |

Los cuatro hermanos de la familia pier0u comparten fuente, esquema y licencia, y se diferencian solo en el nivel de cuantización y la fidelidad. No se dispone de datos de benchmark comparativos en la información disponible.

## Limitaciones y advertencias

- **Solo funciona en Apple Silicon con Metal**: los kernels trellis oQh son exclusivamente Metal; no hay soporte ni verificación en otros runtimes, lo que limita su uso a equipos Mac.
- **Requiere un build específico de oMLX**: cualquier release estable hasta `v0.8.10.dev1` rechaza cargar el paquete; hace falta compilar desde main con fecha igual o posterior al 29 de diciembre de 2026 (commit `8a0fadacb0` del PR #6999). El head post-merge no se ha probado por separado.
- **Build híbrido no puro**: 272 de las lineales del decodificador son affine en lugar de trellis, porque a 6 bits el trellis no ganaba en bytes. Quien compare este paquete con los hermanos oQ4h debe tenerlo en cuenta.
- **Vision: mantener `activation_fp16_enabled` desactivado** salvo que el build contenga el PR #7097; en builds sin él, la recast a fp16 degenera las respuestas de imagen a U+FFFD (incidencia jundot/omlx#6967). La visión con el flag activado no se ha re-verificado y debe tratarse como no soportada.
- **No es un release oficial de Meta**: es una cuantización de comunidad, sin garantías de calidad ni soporte. Los códigos trellis no son idénticos bit a bit entre builds.
- **Contexto y número de parámetros sin verificar**: el recuento de parámetros está marcado como no verificado y la longitud de contexto no se indica; no debe inferirse del tamaño de pesos.
- **Riesgo de alucinación y sesgos**: no hay información publicada sobre sesgos del modelo base ni sobre su comportamiento en producción; aplican las advertencias habituales de los VLM de 30B.
- **Licencia**: Apache-2.0 heredada de la fuente, lo que permite uso comercial, pero conviene verificar la revisión exacta del repositorio fuente (`4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`).
- **Benchmarks pendientes**: el paquete se publica antes de su suite de rendimiento; no hay datos de latencia ni de calidad medidos.

## Enlaces

- https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ6h
- https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ4h
- https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ4h-fp16
- https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ2.5h
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- https://github.com/jundot/omlx/pull/6999
- https://github.com/jundot/omlx/pull/7097
- https://github.com/jundot/omlx/issues/6967
