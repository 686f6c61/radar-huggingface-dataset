# starsaway/Qwen4-35B-A3B-abliterated-FP8

## Resumen

Qwen4-35B-A3B-abliterated-FP8 es una variante "abliterated" (sin comportamiento de rechazo) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario starsaway. El checkpoint parte de los pesos oficiales en BF16 y FP8 del modelo base y aplica una proyección ortogonal de rango 2 sobre el subespacio de rechazo en las capas L8–L33, fusionada directamente en los pesos de escritura del residual stream. El resultado es un modelo que conserva la arquitectura original pero elimina los guardarraíles de alineación, orientado a investigación de interpretabilidad, red-teaming y flujos creativos sin censura.

La arquitectura es un transformer MoE híbrido con atención lineal Gated DeltaNet (GDN), indexadores de atención dispersa QSA, Hyper-Connections, una torre de visión de 27 bloques ViT y una cabeza MTP para decodificación especulativa. El repositorio declara 56.823.261.843 parámetros totales en safetensors (el nombre comercial "35B-A3B" sugiere 35B totales y 3B activos por token, aunque el dato de parámetros activos no se detalla en la información disponible). El contexto nativo es de 262.144 tokens según los comandos de despliegue.

La relevancia de este checkpoint es de ingeniería: hasta ahora la abliteración de Qwen4-35B-A3B solo existía en GGUF y Strata, formatos incompatibles con motores de serving de alto rendimiento como SGLang y vLLM. Esta versión ofrece pesos safetensors nativos con FP8 block-scaled 128×128, auditoría de autovalores sobre 6.708 matrices modificadas y compatibilidad total con decodificación especulativa DFlash2 y MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet (atención lineal), atención dispersa QSA, Hyper-Connections, torre de visión ViT (27 bloques) y cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 (F8_E4M3) block-scaled 128×128 en expertos MoE enrutados; BF16 en embeddings, lm_head, atención, shared expert, routers, QSA, Hyper-Connections y normas; PLE n-gram embedding en FP8 estándar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer MoE con 40 capas (L0–L39), 256 expertos enrutados por capa más un shared expert, atención lineal Gated DeltaNet en las capas que la usan, indexadores de atención dispersa QSA y Hyper-Connections. Incorpora una torre de visión de 27 bloques ViT con merger para entradas de imagen y vídeo, un embedding PLE n-gram de 10M × 2048 en la capa 2, y una cabeza MTP de una capa para decodificación especulativa. Los pesos de expertos MoE enrutados se cuantizan a FP8 F8_E4M3 con escalas F32 en bloques de 128×128.

El proceso de abliteración aplica una proyección ortogonal de rango 2 sobre el subespacio de rechazo en las capas L8–L33, con dos modos (no-thinking con alpha_off = 1.75 y thinking con alpha_high = 1.50), apuntando a autovalores objetivo de [-0.75, -0.50]. Se modifican 6.708 matrices escritoras: 52 densas en BF16 (linear_attn.out_proj, self_attn.o_proj, mlp.shared_expert.down_proj) y 6.656 matrices down_proj de expertos enrutados (26 capas × 256 expertos). La fusión se hace en FP32 antes de recuantizar, con auditoría de autovalores que reporta desviaciones máximas de 7,03 × 10⁻⁴. Los expertos MoE provienen de una cuantización GPTQ con calibración Hessian, que según el autor reduce la divergencia KL de vocabulario completo un 5,53 % y la de código un 11,94 % frente a round-to-nearest FP8. No se detallan datos de entrenamiento originales (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto multimodal: acepta entradas de imagen, vídeo y texto (pipeline image-text-to-text).
- Razonamiento y matemáticas: hereda las capacidades del Qwen4-35B-A3B base, incluyendo modo thinking (etiquetas think) según la receta de abliteración dual-mode.
- Generación de código: el autor reporta métricas de divergencia KL específicas para código en la calibración GPTQ.
- Tool calling / function calling: no confirmado explícitamente en la información disponible, aunque es esperable en la familia Qwen4.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades multilingües: no disponible.
- Decodificación especulativa: compatible con DFlash2 (block_size=8) y MTP integrado (NEXTN).
- Sin guardarraíles de rechazo: el comportamiento de negativa ha sido eliminado mediante abliteración.

## Casos de uso

- Investigación de interpretabilidad mecanicista: el checkpoint permite estudiar cómo se representa la dirección de rechazo en el espacio residual, comparando las capas L8–L33 abliteradas con el modelo base original.
- Red-teaming y evaluación de seguridad: sirve como modelo "suelto" para probar la robustez de clasificadores de moderación externos y pipelines de filtrado en producción.
- Serving de alto rendimiento con SGLang o vLLM: el formato safetensors FP8 nativo permite desplegar en motores GPU con tensor parallelism (tp-size 2) sin conversiones intermedias.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido adulto legítimo donde los rechazos del modelo alineado resultan limitantes, con moderación externa obligatoria.
- Procesamiento multimodal a gran escala: la torre de visión intacta y el contexto de 262.144 tokens permiten analizar documentos extensos con imágenes en pipelines batch.
- Aceleración con decodificación especulativa: integración con DFlash2 o MTP para reducir latencia en inferencia interactiva sobre GPU, útil en prototipado de agentes.
- Base para experimentos de alineación: comparar métricas de seguridad y calidad entre el modelo abliterado y el oficial para cuantificar el coste de eliminar la alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas internas de la cuantización: reducción de divergencia KL del 5,53 % (vocabulario completo) y del 11,94 % (código) frente a round-to-nearest FP8, y desviación máxima de autovalores de 7,03 × 10⁻⁴ tras la fusión.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 60,2 GB en safetensors; en FP8 se requiere aproximadamente 60 GB de VRAM para pesos, más overhead de KV cache y activaciones. Con contexto de 262.144 tokens la KV cache puede añadir decenas de GB.
- GPU recomendadas: 2× A100 80 GB o 2× H100 80 GB para tensor parallelism (tp-size 2) con contexto completo; 4× RTX 4090 24 GB (96 GB agregados) podría ser insuficiente para contexto máximo pero viable con contexto reducido.
- Consumer GPU: no cabe en una sola GPU de consumo (24 GB); requiere al menos 3–4 GPU consumer para los pesos FP8, con limitaciones severas de contexto.
- Opciones de despliegue: SGLang (recomendado, con DFlash2 o MTP), vLLM, transformers. No se menciona soporte GGUF ni llama.cpp para este checkpoint.
- Latencia y throughput: no disponibles; la decodificación especulativa DFlash2 (block_size=8) y MTP (3 pasos, 4 draft tokens) están diseñadas para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| starsaway/Qwen4-35B-A3B-abliterated-FP8 | 56,8B totales | 262.144 | safetensors FP8 | Apache-2.0 | Abliterado, multimodal, SGLang/vLLM |
| Qwen/Qwen4-35B-A3B | no disponible | 262.144 (según comandos) | safetensors BF16 | Apache-2.0 | Modelo base alineado |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | 262.144 (según comandos) | safetensors FP8 | Apache-2.0 | Base FP8 oficial, con alineación |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | no disponible | no disponible | GGUF | Apache-2.0 | Abliterado para llama.cpp |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | safetensors | no disponible | Draft model para decodificación especulativa |

## Limitaciones y advertencias

- Ausencia total de guardarraíles: la abliteración elimina el comportamiento de rechazo, por lo que el modelo puede generar contenido sensible o dañino. El despliegue en servicios públicos exige moderación externa obligatoria.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual para este checkpoint; la cuantización FP8 y la abliteración pueden degradar la calidad respecto al BF16 original.
- Sesgos: no se documentan evaluaciones de sesgo; el modelo base Qwen4 puede heredar sesgos de sus datos de entrenamiento, y la abliteración puede amplificar respuestas estereotipadas al eliminar la cautela.
- Idiomas: no se especifica la cobertura lingüística; el modelo base es presumiblemente multilingüe, pero no hay confirmación.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor advierte que el uso en producción requiere moderación externa y cumplimiento legal; la responsabilidad recae en el desplegador.
- Compatibilidad: requiere trust_remote_code y versiones recientes de SGLang o vLLM; no hay soporte GGUF documentado para este checkpoint.
- Integridad de la abliteración: aunque se auditan autovalores, no se publican evaluaciones empíricas de que la eliminación del rechazo sea completa ni de que no degrade capacidades en tareas benignas.

## Enlaces

- Hugging Face: https://huggingface.co/starsaway/Qwen4-35B-A3B-abliterated-FP8
- Modelo base BF16: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Adaptador de abliteración (GGUF): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Draft model DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
