# staccs/lecore-qwen35-9b-assimilated

## Resumen
`staccs/lecore-qwen35-9b-assimilated` es un repositorio derivado de `Qwen/Qwen3.5-9B`, publicado por el usuario `staccs` bajo el paraguas de un proyecto denominado leCore (etiquetas HRR, FHRR, holographic, Unicron, assimilate). No es un modelo entrenado desde cero ni un fine-tune convencional: la model card lo describe como un "open bake", un experimento en curso que pretende inyectar circuitos ejecutables (SHA-256, QWork/1, Leanify/1) en los pesos del modelo base mediante tensores adicionales de tipo HRR.

El estado declarado del repositorio es explícitamente incompleto: la propia model card indica que el "bake" está abierto, que la construcción no ha superado el gate de verificación y que la revisión actual es solo de tarjeta ("card revision, no weights changed"). Varias filas del gate figuran como `fail` o `pending`, incluyendo el cargador estándar, la lectura del circuito en el forward pass y las conformidades SHA-256/Leanify.

Por tamaño (9.653.104.368 parámetros según metadatos del Hub), el modelo encaja en la categoría de 9B y su interés práctico, a día de hoy, es más documental y de investigación sobre inyección de circuitos en transformers que de uso en producción. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (familia `Qwen3_5ForConditionalGeneration`, `model_type: qwen3_5`); la model card menciona Gated DeltaNet + SwiGLU como host |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; la model card menciona "HRR gates" y "full-precision only", sin GGUF cuantizado en el repo |
| Idiomas soportados | inglés (`en`) según la model card; el resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards, ~19,31 GB en total; 17,98 GiB de pesos) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3.5-9B` (commit upstream `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) y se distribuye con la misma familia declarada, `Qwen3_5ForConditionalGeneration`. La model card cita como "host" una combinación de Gated DeltaNet y SwiGLU, lo que sugiere una arquitectura híbrida con capas de atención lineal, aunque no se aportan detalles de número de capas, dimensión oculta ni configuración de atención.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset, ni sobre fases de RLHF o DPO. El repositorio no documenta un proceso de entrenamiento nuevo: lo que describe es un intento de "asimilación" (assimilate) mediante tensores HRR/FHRR añadidos, con la intención de que el forward pass del modelo ejecute circuitos de SHA-256, QWork/1 y Leanify/1. La model card reconoce que la construcción actual no ha producido tensores ejecutables ("a construction that produced no tensors is not a bake") y que el merge `rv1` existente ensancha y renombra tensores base, lo que impide cumplir la condición de identidad byte a byte con el modelo original.

## Capacidades
- Generación de texto conversacional, heredada del modelo base Qwen3.5-9B.
- Procesamiento image-text-to-text según los tags del Hub (`image-text-to-text`), aunque la model card no detalla la modalidad visual.
- Soporte de tool calling previsto vía la sintaxis nativa `qwen_hermes`/`qwen35_xml` (`<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`), según el ítem `tool-slot` de la work list.
- Objetivo declarado (no verificado) de emitir `sha256(hex)` y `leanify(fragment)` en el slot de herramienta nativo.
- Capacidades multilingües: solo se declara inglés.
- No se documentan capacidades de razonamiento multi-paso, modo thinking, visión funcional ni audio más allá de los tags del Hub.

## Casos de uso
- Investigación sobre inyección de circuitos en transformers: el repositorio sirve como banco de pruebas para estudiar si es posible añadir tensores HRR/FHRR a un modelo Qwen3.5-9B sin alterar los pesos base, útil para grupos que trabajan en interpretabilidad y memorización de algoritmos en redes neuronales.
- Auditoría de reproducibilidad de "bakes": la model card incluye un gate con filas (`stock-loader`, `base-identity`, `forward-reads-circuit`, `sha256-trace`, `leanify-trace`, `node-invariant`, `card`) que puede reutilizarse como plantilla de verificación en proyectos similares.
- Estudio de compatibilidad de cargadores: el fallo documentado entre `Qwen3_5ForConditionalGeneration` (config) y `Qwen3_5ForCausalLM` (recipe) es un caso concreto para depurar pipelines de carga en transformers y vLLM.
- Evaluación de degradación de pesos: el repo incluye `runs/wikitext_ppl.log`, lo que permite medir perplejidad en WikiText antes y después de aplicar transformaciones HRR.
- Referencia negativa en guías internas: útil como ejemplo documentado de qué no es un fine-tune válido (construcción sin tensores, gate en `fail`, claims retirados).
- No se recomienda su uso en producción para atención al cliente, generación de código, agentes ni tareas de razonamiento, dado que la model card declara que el circuito no está probado en los pesos que se ejecutan.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un fichero `runs/wikitext_ppl.log` y `runs/qwen72b_report.json`, pero no se proporcionan sus valores numéricos.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión completa (safetensors, 17,98 GiB de pesos): aproximadamente 18-20 GB solo para pesos, más overhead de activaciones y KV cache; la model card indica compatibilidad con 24 GB, 36 GB y 128 GB (Strix Halo).
- GPU recomendadas: la model card confirma que cabe en 24 GB (p. ej. RTX 4090, RTX 3090) y en 36 GB (A6000, L40S); para 128 GB se cita Strix Halo.
- Consumer GPU: sí, en GPUs de 24 GB o más en precisión completa; no hay GGUF cuantizado en este repositorio, por lo que no se puede reducir huella con llama.cpp sin cuantizar por cuenta propia.
- Opciones de despliegue: transformers y vLLM con safetensors según la model card. TensorFold (ROCm, MLX, MPS) está en PRs abiertos (#4, #5, #6) y, según la propia tarjeta, "no se ha generado ningún token desde ningún checkpoint".
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/lecore-qwen35-9b-assimilated | 9,65 B | no disponible | apache-2.0 | Experimental, gate en `fail`/`pending` |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible en esta ficha | apache-2.0 | Modelo upstream estable |
| Otros derivados de Qwen3.5-9B | no disponible | no disponible | variable | no disponible |

La comparación directa más relevante es con el propio `Qwen/Qwen3.5-9B`: mismo tamaño y licencia, pero el derivado no añade capacidades verificadas y su model card retira claims previos (fleet bookends, secciones de circuito generadas, afirmación de SHA-256/QWork/1/Leanify/1 en los pesos).

## Limitaciones y advertencias
- Estado experimental: la model card declara explícitamente que el circuito no está probado en los pesos ejecutables y que la revisión actual no cambia pesos ("card revision (no weights changed)").
- Gate incompleto: `stock-loader` en `fail`, `forward-reads-circuit` en `fail`, y `base-identity`, `sha256-trace`, `leanify-trace`, `node-invariant` en `pending`.
- Incompatibilidad documentada entre la clase declarada en `config.json` (`Qwen3_5ForConditionalGeneration`) y la receta (`Qwen3_5ForCausalLM`), lo que impide cargar con el loader estándar.
- La work list reconoce que el merge `rv1` ensancha y renombra tensores base, incumpliendo la condición de identidad byte a byte del modelo original.
- No hay plantilla de chat upstream ("Chat template: none upstream"), lo que complica el uso conversacional directo.
- No hay pesos cuantizados (GGUF) en el repositorio; el despliegue en hardware limitado requiere cuantización propia.
- Solo se declara inglés; no hay información sobre sesgos, alucinación ni evaluación de seguridad.
- Riesgo de confusión: el nombre y las etiquetas (lecore, unicron, assimilate, qwencoin) pueden sugerir capacidades que la propia model card retira o deja en `pending`.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el estado técnico del repositorio hace desaconsejable su uso en producción.

## Enlaces
- Hugging Face: https://huggingface.co/staccs/lecore-qwen35-9b-assimilated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
