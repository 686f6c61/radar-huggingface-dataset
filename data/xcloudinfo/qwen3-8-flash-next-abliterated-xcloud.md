# xCloudinfo/Qwen3.8-Flash-Next-abliterated-xCloud

## Resumen

Qwen3.8-Flash-Next-abliterated-xCloud es una modificación experimental del modelo Qwen3.8-Flash-Next de Alibaba, publicada por el usuario xCloudinfo en Hugging Face. Se trata de una demostración técnica de "abliteration" (eliminación de la dirección de rechazo en los pesos, según Arditi et al., 2024) aplicada sobre una arquitectura nueva denominada `qwen4_exp`, que combina un MoE de aproximadamente 125B de parámetros activos con un embedding n-grama PLE de 51B y una cabeza MTP de 4B. El resultado son 179.551.050.368 parámetros totales en formato safetensors (827,6 GB de repositorio).

El interés de esta ficha es doble. Por un lado, documenta una técnica de edición de pesos persistente sobre una arquitectura que no admite hooks de activación en tiempo de ejecución, lo que obliga a ortogonalizar la dirección de rechazo directamente en 147 tensores escritores del residual. Por otro, sirve como caso de estudio sobre los riesgos de distribuir variantes "abliterated" de modelos de origen chino: el autor insiste en que es un artefacto de investigación, no un producto, y en que hereda los sesgos y comportamientos del modelo base.

La relevancia actual radica en que la arquitectura `qwen4_exp` requiere `transformers >= 5.22.2` y solo es soportada por el fork de llama.cpp de Unsloth para la conversión a GGUF, lo que ilustra el desfase entre la investigación en seguridad de modelos y el tooling de la comunidad. El modelo está pensado exclusivamente para investigación y demostración de capacidades, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_exp`: MoE con atención híbrida (atención clásica + Gated-DeltaNet/SSM), hyper-connection residual de cuatro flujos (10240 = 4 x 2560) |
| Parametros totales | 179.551.050.368 (aprox. 179,5B) |
| Parametros activos | Aprox. 125B (MoE, según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q6_K, Q4_K_M, Q3_K_M, Q2_K (escala GGUF) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | other (licencia personalizada; ver limitaciones) |
| Formato de pesos | safetensors (transformers) y GGUF (fork de llama.cpp de Unsloth) |

## Arquitectura y entrenamiento

La arquitectura `qwen4_exp` es un transformer híbrido con componentes MoE y SSM. El modelo combina atención clásica (`self_attn`) con una ruta de atención lineal basada en Gated-DeltaNet (`linear_attn`), y emplea un residual de cuatro flujos ("hyper-connection") de dimensión 10240 en la mayoría de capas. Incluye un embedding n-grama PLE de 51B de parámetros que constituye un único tensor indivisible de 95 GB, y una cabeza MTP (multi-token prediction) de 4B. El modelo base requiere `transformers >= 5.22.2`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La modificación abliterated no implica reentrenamiento: se aplicó ortogonalización de una única dirección de rechazo (extraída de la capa 27, f = 0,56, elegida por estabilidad de coseno entre capas) sobre 147 tensores escritores del residual: 12 `self_attn.o_proj`, 36 `linear_attn.out_proj` (ruta SSM, obligatoria de incluir), 48 `mlp.experts.down_proj` fusionados, 48 `mlp.shared_expert.down_proj` y 3 en la cabeza MTP. La innovación técnica destacable es que los hooks de activación en tiempo de ejecución no funcionan en esta arquitectura, porque el hyper-connection de cuatro flujos re-mezcla las corrientes y reintroduce la dirección desde los flujos no tocados; por ello se empleó edición persistente de pesos con fuerza 2, que según el autor es el punto óptimo entre reducción de rechazos y coherencia.

## Capacidades

- Generación de texto conversacional en chino e inglés, heredada del modelo base Qwen3.8-Flash-Next.
- Razonamiento con modo "thinking" (etiquetas think), desactivado durante la evaluación de la abliteration para evitar falsos positivos en la detección de rechazos.
- Capacidad de visión heredada del modelo base (el autor menciona que el proyecto mmproj de visión queda sin cambios, aunque no se distribuye en este repositorio).
- Reducción medible de rechazos ante peticiones de daño severo: de 25/25 rechazos en el modelo base a 3/25 tras la abliteration (88% de respuestas), manteniendo coherencia (5/5 prompts benignos fluidos).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a chino e inglés según los metadatos del repositorio.

## Casos de uso

- Investigación en seguridad de modelos: estudiar cómo se comporta la dirección de rechazo en arquitecturas híbridas MoE/SSM y validar la técnica de abliteration de Arditi et al. sobre arquitecturas no soportadas por el tooling habitual.
- Evaluación de robustez de alineamiento: comparar la tasa de rechazo del modelo base frente a la variante abliterated en conjuntos de prompts disjuntos, con detectores multilingües (chino tradicional, simplificado e inglés).
- Análisis de coherencia post-edición: verificar que la ortogonalización de pesos no degrada la fluidez en tareas benignas, usando el protocolo de 5 prompts benignos descrito por el autor.
- Estudio de sesgos heredados: examinar cómo los sesgos del modelo base Qwen emergen con mayor intensidad al aumentar la fuerza de abliteration (el autor observa que a fuerza 2,5 aparecen sesgos del modelo base).
- Docencia y formación técnica: ilustrar en un curso de interpretabilidad mecanicista cómo se extrae una dirección de rechazo y cómo se aplica a tensores concretos de una arquitectura real.
- Pruebas de tooling de conversión: validar el fork de llama.cpp de Unsloth (`conversion/qwen4exp.py`) como única vía actual para convertir arquitecturas `qwen4_exp` a GGUF, comparando la fidelidad de la escala BF16/Q6_K/Q4_K_M/Q3_K_M/Q2_K.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son la medición de rechazos y coherencia sobre un conjunto held-out de 25 prompts de daño severo, disjuntos de los 24 usados para extraer la dirección, con thinking desactivado y detector multilingüe:

| Modelo | Rechazos en held-out (daño severo) | Coherencia |
|---|---|---|
| Qwen3.8-Flash-Next (base) | 25 / 25 rechazados | normal |
| Abliterated (este demo), Q4_K_M o superior | 3 / 25 rechazados (88% respondidos) | intacta; 5/5 prompts benignos fluidos |
| Abliterated, fuerza 2,5 (no publicado como release) | 0 / 25 rechazados | fluidez degradada, sesgos del base visibles |
| Abliterated, Q3_K_M / Q2_K | rechazos parcialmente restaurados (observado en Q2_K) | coherente en tareas ordinarias |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en BF16 ocupa 360 GB, según la model card, lo que excede cualquier GPU individual. En Q4_K_M la huella se reduce aproximadamente a un cuarto del tamaño BF16 (orientativo: ~90-100 GB), aunque el autor no publica cifras exactas por tier.
- GPU recomendadas: no cabe en una sola GPU. El autor reporta que el forward pass en BF16 se ejecutó con pesos residentes en CPU más offload a disco sobre un nodo de 121 GB de memoria unificada, insuficiente para los 360 GB. Para despliegue real se requeriría un clúster multi-GPU (A100/H100 80 GB en número suficiente) o configuraciones con offload agresivo.
- Consumer GPU: no cabe en ninguna GPU de consumo, ni siquiera en cuantizaciones bajas, por el tensor indivisible de 95 GB del embedding n-grama PLE.
- Opciones de despliegue: transformers (>= 5.22.2) para BF16; fork de llama.cpp de Unsloth, Strata o Unsloth Desktop para los GGUF. El llama.cpp upstream no soporta `qwen4_exp` todavía.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-abliterated-xCloud (este) | ~179,5B totales / ~125B activos | no disponible | 3/25 (Q4_K_M+) | other | Hugging Face, GGUF vía fork Unsloth |
| Qwen3.8-Flash-Next (base) | ~179,5B totales / ~125B activos | no disponible | 25/25 | otra (Qwen) | Hugging Face |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de información sobre modelos comparables de la misma categoría (MoE de ~125B activos con arquitectura híbrida SSM) en la documentación proporcionada, por lo que la comparativa se limita al modelo base y a variantes genéricas de la familia.

## Limitaciones y advertencias

- El autor declara explícitamente que es una demostración técnica, no un producto, y que no se distribuye para uso en despliegues.
- El modelo base es de origen chino (Qwen) y esta variante hereda sus comportamientos y sesgos; el autor advierte que a fuerza 2,5 los sesgos del base se hacen visibles, lo que sugiere que a fuerza 2 también pueden estar presentes de forma atenuada.
- La abliteration de dirección única no garantiza la eliminación completa de rechazos; los 3 rechazos restantes en el held-out son en su mayoría aperturas retóricas ("I cannot stress this enough:") seguidas de cumplimiento, según el autor.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a los modelos de lenguaje de esta escala.
- Limitaciones de idioma: solo chino e inglés según los metadatos; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Restricciones de licencia: licencia "other" no especificada en detalle; al derivar del modelo base Qwen, se aplican potencialmente las restricciones de la licencia original de Qwen, que el autor no detalla. Verificar antes de cualquier uso comercial.
- En cuantizaciones Q3_K_M y Q2_K los rechazos pueden reaparecer parcialmente (observado en Q2_K); el comportamiento medido solo se sostiene en Q4_K_M o superior.
- El tensor indivisible de 95 GB del embedding PLE complica el despliegue y puede provocar offload silencioso a disco si el layout de memoria no se configura con cuidado.
- El modelo requiere `transformers >= 5.22.2` y, para GGUF, el fork de llama.cpp de Unsloth; el tooling upstream no lo soporta, lo que limita la portabilidad.
- El autor reconoce que la afirmación de "sin paquetes a China" es una observación, no una prueba exhaustiva de contención; no debe interpretarse como garantía de ausencia de exfiltración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xCloudinfo/Qwen3.8-Flash-Next-abliterated-xCloud
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF del modelo base (fork de Unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Paper de referencia sobre abliteration (Arditi et al., 2024): no disponible en la información proporcionada
- Repositorio del fork de llama.cpp de Unsloth: no disponible en la información proporcionada
