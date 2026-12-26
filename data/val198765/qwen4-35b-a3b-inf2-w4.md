# Val198765/qwen4-35b-a3b-inf2-w4

## Resumen

`Val198765/qwen4-35b-a3b-inf2-w4` es un checkpoint derivado y empaquetado de forma experimental del modelo Qwen4-35B-A3B de Qwen/Alibaba Cloud. No se distribuye como un checkpoint estándar de Transformers o vLLM, sino como un contenedor propio en formato chunk-major con cuantización W4/FP8, generado por el script `pack_qwen4_w4.py` del repositorio del autor. El artefacto resultante ocupa 21,05 GB en disco y está pensado para cargarse exclusivamente con el loader y los kernels personalizados del proyecto `qwen4-inf2-bench`.

El modelo base es un MoE de 35B de parámetros totales con 3B activos (denominación A3B), lo que lo sitúa en la categoría de modelos grandes con activación dispersa orientados a inferencia eficiente. Este repositorio no redistribuye el checkpoint BF16 original, sino únicamente el núcleo empaquetado para dispositivo, con tensores sensibles (router, normas, experto compartido, proyecciones PLE, tensores pequeños GDN/QSA) mantenidos en BF16 y el resto cuantizado en W4 con escalas FP8.

Su relevancia es acotada: se trata de un artefacto de investigación sin evaluación de calidad publicada ni paridad de inferencia verificada de extremo a extremo, y con 0 descargas y 0 likes en el momento de la consulta. Resulta útil únicamente para quien quiera reproducir el pipeline de empaquetado o experimentar con los kernels del proyecto asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura del modelo base Qwen4-35B-A3B); detalles internos no disponibles |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4_G64_HYBRID_FP8E4M3_SYM_BF16 (lm_head y atención densa); W4_G64_SYM_BF16 (expertos enrutados); BF16 para tensores sensibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor propio chunk-major: `*.packed.u8`, `*.meta.bf16`, `*.bf16`, con `manifest.json` como tabla autoritativa de tensores |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35B de parámetros totales y 3B activos por token, según la denominación del propio nombre del checkpoint. La model card del derivado menciona componentes específicos del base: router, experto compartido, proyecciones PLE, tensores GDN/QSA, encoder de visión, cabeza MTP y una tabla n-gram/engram de 20B. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

El aporte técnico de este repositorio no es el entrenamiento, sino el empaquetado: un contenedor chunk-major con cuantización híbrida W4/FP8 generado por `pack_qwen4_w4.py`. Los tensores sensibles se conservan en BF16 para preservar precisión, mientras que `lm_head` y la atención densa usan `W4_G64_FP8E4M3_SYM_BF16` y los expertos enrutados `W4_G64_SYM_BF16`. El encoder de visión, la cabeza MTP y la tabla n-gram/engram de 20B no forman parte del núcleo empaquetado actual. La propia model card advierte de que la precisión algebraica del kernel frente a los pesos de-cuantizados no equivale a calidad del modelo.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no documentadas en este repositorio.
- Capacidad MoE con 3B de parámetros activos por token, orientada a inferencia con menor coste computacional que un modelo denso de 35B.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): el modelo base incluye encoder de visión y cabeza MTP según la model card, pero ninguno de esos artefactos está incluido en este checkpoint empaquetado.
- Carga mediante el loader y kernels personalizados del repositorio `qwen4-inf2-bench`; no es compatible con `AutoModelForCausalLM`, Transformers estándar ni vLLM.

## Casos de uso

- Reproducción del pipeline de empaquetado: usar el repositorio como referencia para generar contenedores chunk-major W4/FP8 a partir de checkpoints MoE en BF16, validando el `manifest.json` y el script `pack_qwen4_w4.py`.
- Desarrollo y depuración de kernels de cuantización: el contenedor sirve para probar kernels W4_G64 con escalas FP8 y BF16 frente a los pesos de-cuantizados, midiendo error relativo L2.
- Investigación sobre layouts chunk-major: evaluar el impacto del layout en el rendimiento de memoria y en la latencia de carga en GPU.
- Benchmarking de infraestructura de inferencia personalizada: comparar el rendimiento del loader propio frente a alternativas estándar, siempre que se verifique antes la paridad de inferencia.
- Estudio de estrategias de preservación de precisión: analizar qué tensores conviene mantener en BF16 (router, normas, experto compartido, proyecciones PLE) frente a los cuantizados.
- Base para experimentos de cuantización híbrida: partir de este formato para explorar variantes de cuantización en modelos MoE de gran tamaño con activación dispersa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño en disco del repositorio: 21,1 GB (salida empaquetada de 21,05 GB), lo que da una referencia directa del espacio de VRAM mínimo para cargar los pesos.
- VRAM estimada para inferencia: al menos ~21 GB solo para pesos; habría que añadir KV cache y buffers de activación, no cuantificados en la información disponible.
- GPU recomendadas: no disponible. Por tamaño de pesos, encajaría en GPUs con 24 GB o más (por ejemplo RTX 4090) si el loader y los kernels lo permiten, y en A100/H100 con holgura, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada; depende de los kernels personalizados del proyecto.
- Opciones de despliegue: únicamente el loader personalizado del repositorio `qwen4-inf2-bench`; no es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Val198765/qwen4-35b-a3b-inf2-w4 | 35B totales / 3B activos (según nombre) | no disponible | Apache-2.0 | Checkpoint empaquetado experimental, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (según nombre) | no disponible | Apache-2.0 | Checkpoint estándar en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible es con el modelo base Qwen4-35B-A3B: este derivado reduce el tamaño en disco a 21,05 GB mediante cuantización W4/FP8, pero pierde compatibilidad con el ecosistema estándar y no incluye el encoder de visión, la cabeza MTP ni la tabla n-gram/engram de 20B.

## Limitaciones y advertencias

- Artefacto experimental de investigación: la model card indica que la evaluación de calidad y la paridad de inferencia con pesos reales están pendientes o deben comprobarse en el repositorio antes de usarlo.
- No es un checkpoint estándar: no debe cargarse con `AutoModelForCausalLM` ni con vLLM, y requiere el loader y los kernels propios del proyecto.
- El `manifest.json` es la fuente autoritativa para el dtype y formato de cada tensor; no se debe inferir a partir de los nombres de fichero.
- No incluye el encoder de visión, la cabeza MTP ni la tabla n-gram/engram de 20B del modelo base, por lo que las capacidades asociadas a esos componentes no están disponibles en este paquete.
- La precisión algebraica del kernel frente a los pesos de-cuantizados no garantiza la calidad del modelo; no hay benchmarks publicados.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma o contexto: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar `LICENSE` y `NOTICE` al redistribuir, manteniendo la atribución al equipo de Qwen y Alibaba Cloud.
- Sin tracción en la comunidad (0 descargas, 0 likes) y actualizado pocos minutos después de su creación, lo que sugiere un artefacto sin validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Val198765/qwen4-35b-a3b-inf2-w4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de código, packer y loader: https://github.com/Val198765/qwen4-inf2-bench
