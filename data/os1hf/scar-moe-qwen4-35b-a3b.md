# OS1HF/SCAR-MoE-Qwen4-35B-A3B

## Resumen

SCAR-MoE-Qwen4-35B-A3B es un conjunto de adaptadores quirúrgicos de bajo impacto ("surgical adapters") y un gobernador epistémico denominado Token-Zero, publicados por el investigador independiente Hasan Hafedh Obaid (OS1HF) sobre el modelo base congelado Qwen/Qwen4-35B-A3B, un Mixture-of-Experts disperso. El repositorio no contiene pesos completos del modelo, sino artefactos de adaptación: un adaptador causal co-bloqueado de 4,73 M de parámetros entrenables localizado en 640 "salas" de bajo impacto auditadas entre las capas 20 y 39, un adaptador crítico de tipo pooled-critic para detección de consultas con premisa falsa o fuera de distribución, un fichero de configuración del gobernador epistémico y un atlas de anatomía MoE de 40 × 256 (10.240 expertos) en formato safetensors.

La propuesta técnica se centra en tres ideas: selección auditable de sitios quirúrgicos mediante un marco de tomografía en espacio de pesos (W-EMG) combinado con telemetría en vivo, injerto modular de capacidades con bloqueo montado (LockableAim) y un relé latente condicional (Latent Relay) para razonamiento multi-salto. La relevancia actual reside en que aborda dos problemas abiertos en modelos MoE: la interferencia entre expertos al modificar pesos y la detección de consultas no respondibles sin fuga de datos fuera de distribución.

El repositorio ocupa 0,1 GB, está etiquetado como text-generation, declara únicamente inglés como idioma y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts disperso (modelo base Qwen/Qwen4-35B-A3B); adaptadores tipo LoRA quirúrgico y critic sobre el base congelado |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina Qwen4-35B-A3B (35B en el nombre) |
| Parametros activos | No disponible (el modelo base es MoE con nomenclatura A3B, ~3B activos segun el nombre) |
| Longitud de contexto | No disponible; el gobernador usa max_prompt_tokens=2048 |
| Tipos de cuantizacion | No disponible (resultados verificados en BF16) |
| Idiomas soportados | Ingles (declarado); evaluaciones incluyen arabe estandar moderno y codigo fuente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (atlas moe_anatomy_atlas.safetensors) y directorios de adaptador (adapter_causal/, adapter_critic/) + epistemic_governor.json |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso con 40 capas y 256 expertos por capa (10.240 expertos en total), según el atlas incluido. Sobre ese base congelado, SCAR-MoE añade un adaptador causal (`adapter_causal/`) con 4,73 M de parámetros entrenables confinados a 640 salas de bajo impacto (32 de 256 expertos en las capas 20–39) más un mecanismo LockableAim, y un adaptador crítico (`adapter_critic/`) de tipo pooled-critic orientado a detectar premisas falsas, consultas no respondibles y entradas fuera de distribución. El gobernador epistémico (`epistemic_governor.json`) emplea una fusión `ecdf_noisy_or` calibrada exclusivamente con prompts bien formulados dentro de distribución, con umbrales `tau_escalate=0.8185` y `tau_halt=0.9630`, y `max_prompt_tokens=2048` para preservar la cola de la distribución.

La selección de expertos a modificar se realiza mediante el marco W-EMG (tomografía en espacio de pesos) combinado con telemetría en vivo, lo que permite vetar expertos que el criterio en vivo inglés eliminaría pero que son especialistas en otros dominios. Los datos de calibración citados son 4.096 tokens de Wikipedia en inglés, evaluados sobre 4.096 tokens contiguos de inglés, árabe estándar moderno y código fuente (Python, C++ y TypeScript). No se especifican el número total de tokens de entrenamiento del adaptador ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con el modelo base Qwen4-35B-A3B.
- Razonamiento causal: mejora en Corr2Cause de 51,1% (base) a 67,8% con el SCAR Organ.
- Razonamiento multi-salto mediante Latent Relay condicional, con escalado por profundidad en ProofWriter (Depth-5: 94,4% con relé forzado frente a 38,9% con PlainLoRA r=11).
- Detección de premisas falsas y consultas no respondibles mediante el gobernador epistémico Token-Zero y el adaptador crítico.
- Enrutamiento con abstención controlada: el gobernador a ciegas escala el 96,0% de las consultas y no produce falsas abstenciones.
- Inspección de pesos sin inferencia (`scar.inspect_organ`) para leer especialización de expertos.
- Bloqueo montado con integridad verificada: paridad exacta de predicciones (64/64) y `max |Δlogit| = 0.0` cuando los gates están bloqueados.
- Soporte multilingüe indirecto: el modelo base conserva especialistas en árabe y CJK, aunque el adaptador declara solo inglés.

## Casos de uso

- Auditoría de modelos MoE en producción: el atlas de 10.240 expertos y la telemetría W-EMG permiten identificar qué expertos son críticos para dominios concretos antes de aplicar poda o ajuste fino, evitando la pérdida de especialistas dormidos (226 de 640 expertos rescatados en la evaluación).
- Sistemas de pregunta-respuesta con control de fiabilidad: el gobernador epistémico con AUROC 0,8323 en OOD y 0,9812 en SelfAware permite derivar a revisión humana consultas con premisa falsa o no respondibles antes de generar una respuesta.
- Razonamiento multi-salto en dominios verificables: el Latent Relay condicional mejora ProofWriter de 52,7% a 61,3% (64,2% en pool/test), adecuado para pipelines de deducción lógica sobre grafos de hechos.
- Ajuste fino quirúrgico de bajo impacto: el adaptador causal de 4,73 M de parámetros con 640 salas auditadas permite injertar capacidades sin degradar el resto del modelo (deriva de perplejidad de -0,62% en prosa limpia).
- Despliegue con interruptor de seguridad: LockableAim permite montar los adaptadores y desactivarlos con paridad exacta de logits, útil en entornos regulados donde se requiere revertir a comportamiento base sin recargar pesos.
- Evaluación de robustez multilingüe y de código: la ablación de borrado de expertos calibrada en inglés sirve para medir cuánto daño colateral sufren árabe y código fuente al modificar un MoE solo con datos ingleses.

## Benchmarks y rendimiento

| Benchmark | Base | PlainLoRA | SCAR-MoE | Notas |
|---|---|---|---|---|
| Corr2Cause (media 3 splits) | 51,1% | 71,4% (r=8, 4,79M) | 67,8% (4,73M) | PlainLoRA +3,6 pts en clasificación directa; SCAR mantiene localización en 640 salas |
| ProofWriter (N=150, batch=8) | 52,7% | 56,0% (r=11) | 61,3% (Forced Relay) | Depth-5: 94,4% SCAR vs 38,9% PlainLoRA; techo oráculo 72,0% |
| ProofWriter pool/test (15 fuentes) | 39,2% | 61,7% | 64,2% (Forced Relay) | — |
| ProofWriter blind governor (batch=1) | 48,0% | — | 47,3% (Out-of-Box) / 48,0% (Depth-Calibrated) | 96,0% escalado, 0 falsas abstenciones; techo oráculo 52,0% |
| OOD AUROC (FalseQA+SelfAware+SUM) | — | — | 0,8323 (ecdf_noisy_or) | SelfAware 0,9812 / 88,6% TPR@5%; entropía 0,6571 |
| Deriva de perplejidad tras borrado (inglés) | — | — | +0,03% (SCAR Hybrid) | Random +6,52%, Live-Only +0,20% |
| Deriva de perplejidad tras borrado (árabe) | — | — | +0,95% (SCAR Hybrid) | Random +32,26%, W-EMG-Only +11,48% |
| Deriva de perplejidad tras borrado (código) | — | — | +10,51% (SCAR Hybrid) | Live-Only +13,92%, W-EMG-Only +0,80% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen4-35B-A3B y de su cuantización.
- GPU recomendadas: no disponible; el modelo base de 35B en BF16 requiere aceleradores de gama alta (A100/H100) o cuantización para GPUs de consumo.
- Cabida en GPU de consumo: no disponible; el adaptador en sí ocupa 0,1 GB, pero la inferencia exige cargar el base.
- Opciones de despliegue: no se especifican; el repositorio contiene safetensors y adaptadores, compatible con frameworks estándar de PEFT/LoRA, aunque no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; solo se incluye una figura de latencia del gobernador epistémico sin cifras en el texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SCAR-MoE-Qwen4-35B-A3B | Adaptador 4,73M sobre base 35B MoE | No disponible | Corr2Cause 67,8%; ProofWriter 61,3% | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (~3B activos por nombre) | No disponible | Corr2Cause 51,1%; ProofWriter 52,7% | No disponible en la información | Hugging Face |
| PlainLoRA r=8/r=11 sobre el mismo base | 4,79M / ~6,6M | No disponible | Corr2Cause 71,4%; ProofWriter 56,0% | No disponible | Referencia interna del estudio |

No se dispone de datos de otros modelos comparables de la misma categoría fuera del estudio del autor.

## Limitaciones y advertencias

- El repositorio no incluye pesos completos: requiere descargar el modelo base Qwen/Qwen4-35B-A3B y aplicar los adaptadores; el tamaño de 0,1 GB corresponde solo a artefactos.
- Idioma declarado únicamente inglés; el soporte de árabe y código es una propiedad heredada del base, no una capacidad entrenada del adaptador.
- En Corr2Cause, PlainLoRA r=8 supera al SCAR Organ en 3,6 puntos (71,4% vs 67,8%); el adaptador prioriza localización y escalado multi-salto frente a clasificación directa.
- El gobernador a ciegas escala el 96,0% de las consultas en ProofWriter, lo que limita su utilidad práctica sin calibración por profundidad; la versión calibrada iguala al base (48,0%).
- El gobernador se calibra solo con prompts dentro de distribución; su comportamiento en dominios muy alejados no está validado más allá de los conjuntos OOD citados.
- Riesgo de alucinación no cuantificado en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base tiene su propia licencia no indicada aquí; verificar antes de producción.
- Repositorio con 0 descargas y 0 likes, creado en diciembre de 2026: sin validación externa de la comunidad.
- Los resultados provienen de un único autor y de conjuntos de evaluación pequeños (N=150 en ProofWriter, 4.096 tokens en ablaciones), sin replicación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/OS1HF/SCAR-MoE-Qwen4-35B-A3B
- Código y benchmarks: https://github.com/os1-research/SCAR-MoE
- Marco W-EMG (preprint 2026): https://github.com/os1-research/W-EMG
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
