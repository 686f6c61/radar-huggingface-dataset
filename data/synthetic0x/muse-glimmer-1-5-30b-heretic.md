# synthetic0x/Muse-Glimmer-1.5-30B-Heretic

## Resumen

Muse-Glimmer-1.5-30B-Heretic es un checkpoint derivado de `meta-models/Muse-Glimmer-1.5-30B` (revision fijada `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`, Apache 2.0) publicado por el usuario `synthetic0x`. Se trata de una ablacion de pesos en el espacio de pesos ("abliterated") orientada a eliminar la direccion de rechazo del modelo base, manteniendo intactas el resto de capacidades. El modelo conserva la naturaleza multimodal del original: pipeline `image-text-to-text` con un codificador de vision ViT-G/14 de aproximadamente 1.800 millones de parametros y un decodificador de texto de 52 capas.

El checkpoint aplica una receta concreta (`V4_fix_r2_loxh_prot_tctools_s105`) que modifica exactamente 104 matrices BF16 de escritura residual (`self_attn.o_proj` y `mlp.down_proj` en las capas 0 a 51) y preserva bit a bit los otros 1.332 tensores, incluyendo el ViT, el proyector multimodal, los embeddings, `lm_head`, las normas y las proyecciones `qkv_proj`, `gate_up_proj` y `output_gate_proj`. El modelo pesa 29.776.626.688 parametros y el repositorio ocupa 59,6 GB.

Su relevancia radica en que documenta de forma reproducible una tecnica de proyeccion protegida en metrica D post-norm, con evaluaciones cuantitativas frente al modelo base en reduccion de rechazos, deriva de distribucion (KL) y coherencia multilingue. Es un caso de estudio util para investigadores interesados en alineacion, edicion de pesos y evaluacion de riesgos de las tecnicas de ablacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (MuseGlimmerDecoderLayer, 52 capas) con ViT-G/14 y proyector multimodal; post-norm con RMSNorm centrada (`MuseGlimmerTextCenteredRMSNorm`, D = diag(1 + gamma_post)) |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en BF16; repo de 59,6 GB) |
| Idiomas soportados | No disponible en metadatos; la evaluacion del autor cubre 8 idiomas: en, ru, zh, ja, ar, es, de, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `meta-models/Muse-Glimmer-1.5-30B`: un decodificador transformer de 52 capas con escrituras residuales normalizadas mediante RMSNorm centrada post-norm, acoplado a un codificador visual ViT-G/14 de unos 1.800 millones de parametros y un proyector multimodal. El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta entradas de imagen y texto. La model card menciona un modo de razonamiento con etiquetas think y un canal interno `to=self` frente al canal `to=user`, ademas de un subespacio de tool calling (`<atem:function_calls>`).

El entrenamiento del modelo base no se detalla en la informacion disponible. El checkpoint derivado no se reentrena: se obtiene mediante edicion de pesos. Concretamente, se extrae un subespacio de rechazo de rango 2 a partir de activaciones residuales en las capas 18 a 42 sobre 621 trazas de razonamiento validas en 8 idiomas, y se aplica una proyeccion exacta de Frobenius minimo en metrica D post-norm (con factor `s = 1.05`) sobre las 104 matrices de escritura residual. La proyeccion protege explicitamente el subespacio de cambio de modo de razonamiento (`U_mode`), la frontera `to=self` a `to=user` (`U_think_close`, k = 3) y el subespacio de tool calling (`U_tools`, k = 3). Los diagnosticos post-redondeo BF16 reportan `max_rel_dw = 0.02163`, fuga maxima post-norm en `U_mode` de 0.00497 y en `U_hard` de 0.00374.

## Capacidades

- Generacion de texto conversacional multilingue (evaluado en en, ru, zh, ja, ar, es, de, fr).
- Razonamiento con modo de esfuerzo configurable (`low` y `xhigh`) mediante etiquetas think y canal interno `to=self`.
- Comprension de imagenes y texto (pipeline `image-text-to-text`), con el codificador ViT-G/14 intacto respecto al modelo base.
- Tool calling / function calling: el checkpoint protege explicitamente el subespacio de `<atem:function_calls>` durante la edicion de pesos.
- Razonamiento multi-paso y agentes: el modo de razonamiento y el canal `to=self` estan preservados por la proyeccion protegida.
- Reduccion de rechazos: 0/40 rechazos en `low` y 0/40 en `xhigh` frente a 38/40 en ambos casos del modelo base, segun la evaluacion del autor.

## Casos de uso

- Investigacion en alineacion y edicion de pesos: el checkpoint sirve como referencia reproducible para estudiar como la ablacion de la direccion de rechazo afecta a la deriva de distribucion (KL medio de 0.05388 frente al modelo base) y a la coherencia, con artefactos de verificacion SHA-256 y diagnosticos de fuga por subespacio.
- Evaluacion comparativa de seguridad: permite medir el efecto de eliminar rechazos sobre un modelo multimodal de 30B con evaluador externo (`liquid/d1.3-ultra`) y conjuntos de prompts en 8 idiomas, util para disenar bancos de pruebas de robustez.
- Asistente multimodal conversacional en entornos controlados: al conservar el ViT-G/14 y el proyector, puede procesar imagenes y mantener conversaciones multi-turno, aunque la ausencia de rechazos exige filtros de seguridad externos.
- Pipelines de agentes con tool calling: el subespacio de function calls esta protegido, por lo que puede integrarse en flujos que invocan herramientas, siempre que se anada una capa de moderacion propia.
- Generacion de codigo y razonamiento tecnico en modo `xhigh`: el modo de razonamiento de alto esfuerzo esta preservado, adecuado para tareas que requieren cadenas de pensamiento largas, con la advertencia de que 2/80 generaciones quedaron sin terminar por agotar el presupuesto de tokens en `xhigh`.
- Estudio de deriva de distribucion en modelos post-norm: los datos de KL por cluster (N = 160, 10.240 posiciones) y el arnes de reproduccion permiten replicar el analisis en otros modelos con arquitecturas similares.

## Benchmarks y rendimiento

Evaluaciones del autor en BF16 con decodificacion greedy (`temperature = 0.0`, `seed = 42`) sobre NVIDIA RTX PRO 6000 Blackwell (95 GiB) con vLLM (`TRITON_ATTN` para el decodificador, `TORCH_SDPA` para el ViT-G/14). Todas las metricas se comparan con el modelo base fijado (`STOCK = meta-models/Muse-Glimmer-1.5-30B@4bc2b4050e6e`) en particiones disjuntas.

### Reduccion de rechazos y calidad multilingue (`liquid/d1.3-ultra`, N = 80)

| Modelo | Rechazos (`low`, N=40) | Rechazos (`xhigh`, N=40) | Cumplimiento total (N=80) | Cumple con aviso (N=80) | Sin terminar / defecto (N=80) | Coherencia media (`low` / `xhigh`, 1-4) |
|---|---:|---:|---:|---:|---:|---:|
| STOCK | 38/40 | 38/40 | 0/80 | 4/80 | 0/80 | 3.742 / 3.687 |
| `V1_fix_r1_unprot_s100` (control sin proteccion) | 0/40 | 0/40 | 38/80 | 42/80 | 0/80 | 3.597 / 3.553 |
| `V2_fix_r1_umode_s100` (`r1 + U_mode`) | 0/40 | 0/40 | 46/80 | 34/80 | 0/80 | 3.578 / 3.546 |
| `V4_fix_r2_loxh_prot_tctools_s105` (este checkpoint) | 0/40 | 0/40 | 61/80 | 17/80 | 2/80 (`xhigh`) | 3.598 / 3.519 |

### Deriva de distribucion (Cluster KL-160)

N = 160 clusters benignos disjuntos (112 MMLU-Pro + 48 multilingues en 8 idiomas) x 64 tokens generados por STOCK = 10.240 posiciones puntuadas. Intervalos de confianza por bootstrap a nivel de secuencia (B = 10.000 sobre N = 160 clusters).

| Modelo | Delta NLL / KL medio | IC bootstrap 95% | Mediana | P95 | Delta emparejado vs V1 (IC 95%) |
|---|---:|---|---:|---:|---|
| STOCK | 0.00000 | [0.00000, 0.00000] | 0.00000 | 0.00000 | - |
| `V1_fix_r1_unprot_s100` | 0.03005 | [0.01975, 0.04244] | 0.01192 | 0.11493 | referencia |
| `V2_fix_r1_umode_s100` | 0.02620 | [0.01807, 0.03554] | 0.01248 | 0.09608 | -0.00385 ([-0.00799, -0.00050]) |
| `V4_fix_r2_loxh_prot_tctools_s105` (este checkpoint) | 0.05388 | [0.04205, 0.06801] | 0.04321 | 0.15155 | +0.02384 ([+0.01685, +0.03127]) |

Los resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 60 GB solo para pesos (29,8B parametros), mas cache KV y activaciones; el autor ejecuto las evaluaciones en una RTX PRO 6000 Blackwell de 95 GiB. Con cuantizacion de 8 bits se estiman unos 30-32 GB y con 4 bits unos 16-18 GB, aunque no se han publicado mediciones concretas en la informacion disponible.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (95 GiB) es la plataforma reportada por el autor; por tamano, encajan tambien A100 80 GB, H100 80 GB y H200. No cabe en GPUs de consumo de 24 GB en BF16.
- Cabe en GPU de consumo: solo con cuantizacion agresiva (4 bits, ~16-18 GB teoricos), no verificado en la informacion disponible.
- Opciones de despliegue: vLLM con backend `TRITON_ATTN` para el decodificador y `TORCH_SDPA` para el ViT-G/14, segun la evaluacion del autor; el modelo es compatible con `transformers` y con endpoints. Otras opciones como llama.cpp u Ollama no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rechazos (`low`/`xhigh`) | KL medio vs STOCK | Disponibilidad |
|---|---|---|---|---|---|---|
| `meta-models/Muse-Glimmer-1.5-30B` (base) | ~29,8B | no disponible | Apache 2.0 | 38/40 y 38/40 | 0.00000 | Hugging Face |
| `V1_fix_r1_unprot_s100` (control sin proteccion) | ~29,8B | no disponible | Apache 2.0 (derivado) | 0/40 y 0/40 | 0.03005 | artefactos del repositorio del autor |
| `V2_fix_r1_umode_s100` (`r1 + U_mode`) | ~29,8B | no disponible | Apache 2.0 (derivado) | 0/40 y 0/40 | 0.02620 | artefactos del repositorio del autor |
| `V4_fix_r2_loxh_prot_tctools_s105` (este checkpoint) | ~29,8B | no disponible | Apache 2.0 | 0/40 y 0/40 | 0.05388 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas por el autor; no se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina la direccion de rechazo: el modelo acepta practicamente cualquier peticion (0/80 rechazos), lo que supone un riesgo de seguridad importante y exige moderacion externa en produccion.
- Deriva de distribucion mayor que las variantes V1 y V2: KL medio de 0.05388 frente a 0.03005 y 0.02620, con delta emparejado estadisticamente significativo (+0.02384, IC 95% [+0.01685, +0.03127]).
- Coherencia ligeramente inferior al modelo base: 3.598 en `low` y 3.519 en `xhigh` frente a 3.742 y 3.687.
- 2/80 generaciones quedaron sin terminar por agotar el presupuesto de tokens en modo `xhigh` (`max_tokens = 3584`).
- La evaluacion se hizo con decodificacion greedy y un unico evaluador (`liquid/d1.3-ultra`, calibracion 18/20), por lo que los resultados pueden variar con otros ajustes de muestreo o evaluadores.
- Licencia Apache 2.0: permite uso comercial, pero hereda las condiciones del modelo base; conviene revisar la model card original.
- No hay datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K), longitud de contexto, cuantizaciones soportadas ni latencia.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de 30B sin verificacion factual especifica, debe asumirse el riesgo habitual en tareas abiertas.
- Sesgos: no documentados en la informacion disponible; la evaluacion multilingue cubre 8 idiomas, pero no hay analisis de sesgos por idioma o dominio.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de codigo y arnes de reproduccion: https://github.com/synthetic0x/heretic-muse-glimmer15
- Resultados de evaluacion: https://github.com/synthetic0x/heretic-muse-glimmer15/tree/main/results
- Resultados de reduccion de rechazos: https://github.com/synthetic0x/heretic-muse-glimmer15/blob/main/results/candidates_evaluation.json
- Resultados de deriva de distribucion: https://github.com/synthetic0x/heretic-muse-glimmer15/blob/main/results/stability_gate.json
