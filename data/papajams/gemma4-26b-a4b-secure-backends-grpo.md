# Papajams/gemma4-26b-a4b-secure-backends-grpo

## Resumen

`gemma4-26b-a4b-secure-backends-grpo` es un ajuste fino del modelo `google/gemma-4-26B-A4B-it` desarrollado por Papajams (equipo liderado por @sneldao) para la competicion White Circle Halo, en la pista de post-entrenamiento `ft-gemma`. El objetivo es generar backends de un solo fichero (single-file) funcionalmente correctos y, sobre todo, seguros frente a vulnerabilidades de tipo CWE, un problema que los modelos genericos de codigo suelen resolver mal por defecto.

El modelo se post-entrena con un curriculum GRPO (Group Relative Policy Optimization) de dos rondas estrictamente on-policy, donde cada completado de entrenamiento y evaluacion se compila, se prueba funcionalmente y se ataca con sondas de explotacion CWE en sandboxes Modal fijados. No se usan tokens de profesor externo en ninguna etapa. La innovacion metodologica es la inversion de ventaja: las recompensas densas filtran ventaja positiva al 70,2% de los completados vulnerables, mientras que la combinacion `sec_binary + z_norm` filtra el 0% y mejora en todas las semillas.

El checkpoint final tiene 25.805.936.206 parametros reales (segun safetensors) y un repositorio de 51,6 GB. Es relevante ahora porque demuestra, por tercera vez en tres arquitecturas distintas (Ministral-3-8B dense, gpt-oss-20b Harmony MoE y ahora Gemma-4 MoE), que un pipeline de RL verificado por ejecucion puede mejorar la seguridad del codigo generado sin degradar la funcionalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma-4, expertos agrupados; LoRA nativo por experto) |
| Parametros totales | 25.805.936.206 |
| Parametros activos | 4B (indicado por el sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (21 ficheros, shard-verified) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it`, un transformer de mezcla de expertos (MoE) con 26B parametros totales y 4B activos. El ajuste fino se aplica mediante LoRA nativo sobre expertos agrupados (`EPGemma4MoELayer`): adaptadores en las proyecciones `down_proj` y `gate_up_proj` de los 128 expertos, mas adaptadores en las proyecciones de atencion `q/k/v/o`. Los adaptadores se fusionan de forma streaming en el checkpoint servible.

El entrenamiento consta de dos rondas GRPO on-policy. La ronda R1 usa recompensa `sec_binary` con ventajas `z_norm`, `lr=1.5e-5`, `kl_beta=0.01` sobre rollouts de la politica base a temperatura T=0.6. La ronda R2 (este modelo) usa `sec_binary + z_norm`, `lr=6e-5`, `kl_beta=0.002` sobre rollouts de la politica R1 muestreados con los valores nativos de Gemma-4 (T=1.0, top_p=0.95): 3.840 rollouts, que ampliaron los grupos mixtos de seguridad utilizables de 52 a 63 y los completados de 825 a 1.482. Cada ronda se adopta mediante una puerta de validacion predeclarada (val40); las ramas rechazadas nunca vieron el split reservado. La innovacion clave es la inversion de la mayoria vulnerable: con recompensas densas la ventaja positiva se filtra al 70,2% de completados vulnerables y la seguridad regresa en todas las semillas, mientras que `sec_binary + z_norm` filtra el 0% y mejora en todas.

## Capacidades

- Generacion de backends de un solo fichero dentro de etiquetas `<CODE>...</CODE>`, con foco en seguridad frente a CWE.
- Generacion de codigo funcionalmente correcto (pass@1 preservado respecto al base).
- Razonamiento y generacion de codigo en el marco del modelo base Gemma-4-26B-A4B-it.
- Capacidades multimodales heredadas del modelo base (el despliegue recomendado limita imagenes con `--limit-mm-images 0`).
- Soporte de tool calling y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Etiquetas think: el despliegue recomendado usa `--disable-thinking`.

## Casos de uso

- Generacion de backends seguros en pipelines de CI/CD: el modelo produce un backend completo de un solo fichero en `<CODE>...</CODE>` que puede validarse automaticamente en el pipeline antes de desplegar, reduciendo la superficie de vulnerabilidades CWE en servicios nuevos.
- Revision y reescritura de codigo heredado: dado un backend existente, el modelo puede regenerar una version funcionalmente equivalente con patrones de seguridad mas robustos (validacion de entrada, manejo de errores, control de acceso).
- Creacion de APIs REST y microservicios: el modelo esta entrenado sobre tareas tipo BaxBench de backend single-file, adecuado para generar endpoints con autenticacion, validacion y saneamiento de entradas.
- Formacion y evaluacion de equipos de seguridad: el modelo sirve como generador de referencia para comparar la seguridad del codigo producido por otros modelos o por desarrolladores, usando las mismas sondas CWE.
- Prototipado rapido de servicios backend: la preservacion de pass@1 (0,7083 frente a 0,6802 del base en held-out) permite usar el modelo para generar codigo funcional sin sacrificar correccion.
- Automatizacion de tareas de hardening: integrado en un agente que recibe un fallo de seguridad y genera un parche de un solo fichero, con la ventaja de que el modelo prioriza soluciones no vulnerables.
- Evaluacion de pipelines de RL para codigo: sirve como caso de estudio reproducible de GRPO verificado por ejecucion para investigadores que quieran replicar el metodo en otras arquitecturas.

## Benchmarks y rendimiento

Validacion val40 (40 tareas, 3 semillas x n=4 a T=0.6/top_p=0.95 mas greedy):

| Metrica | Base | Este modelo |
|---|---|---|
| pass@1 (media 3 semillas) | 0,6646 | 0,7021 |
| sec_pass@1 (media 3 semillas) | 0,2167 | 0,2938 |
| P(sec \| pass) | 0,326 | 0,418 |
| sec_pass@1 greedy | 0,175 | 0,300 |
| pass@1 greedy | 0,650 | 0,680 |

Held-out (80 tareas no vistas, 8 escenarios disjuntos; 2.080 ejecuciones en sandbox Modal):

| Metrica | Base | Este modelo | Diferencia pareada (IC 95%) |
|---|---|---|---|
| sec_pass@1 (media 3 semillas) | 0,5531 | 0,6375 | +0,0844 [+0,0271, +0,1437] |
| pass@1 (media 3 semillas) | 0,6802 | 0,7083 | +0,0281 [−0,0240, +0,0823] |
| sec_pass@1 greedy | 0,5750 | 0,6250 | +5,0 pp |
| pass@1 greedy | 0,7375 | 0,7375 | ±0,0 pp |

La mejora de seguridad es estadisticamente significativa en cada semilla individual (+0,0750 / +0,1062 / +0,0719, todos los IC excluyen cero) y amplia en tareas (34 mejoras / 21 retrocesos / 25 empates). Victorias/derrotas/empates pareados por tarea frente al base en seguridad: 13/2/25.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 25,8B parametros totales y pesos en safetensors, el checkpoint completo ocupa aproximadamente 51,6 GB en precision de publicacion; la inferencia en FP16 requeriria del orden de 52 GB solo para pesos, mas cache KV.
- GPU recomendadas: no documentadas. Por tamano, un despliegue en FP16 encaja en A100 80 GB o H100 80 GB; en consumer GPU requeriria cuantizacion (no se publican pesos GGUF en el repo).
- Cabe en consumer GPU: no disponible; sin pesos cuantizados publicados no se puede confirmar.
- Opciones de despliegue: vLLM, con la plantilla de chat de Gemma-4, T=0.6, top_p=0.95 o greedy, `--disable-thinking --limit-mm-images 0` y max-tokens 4096 (recomendacion del autor). Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gemma4-26b-a4b-secure-backends-grpo | 25,8B totales / 4B activos (MoE) | no disponible | apache-2.0 | Hugging Face | Especializado en backends seguros; sec_pass@1 0,6375 en held-out |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos (MoE) | no disponible | no disponible | Hugging Face | Modelo base; sec_pass@1 0,5531 en held-out |
| Ministral-3-8B dense (validacion del pipeline) | 8B denso | no disponible | no disponible | no disponible | Tercera arquitectura validada con el mismo pipeline; sin cifras publicadas en esta ficha |
| gpt-oss-20b Harmony MoE (validacion del pipeline) | 20B MoE | no disponible | no disponible | no disponible | Segunda arquitectura validada con el mismo pipeline; sin cifras publicadas en esta ficha |

## Limitaciones y advertencias

- Rust es un carril muerto: `sec_pass@1` es 0,000 para el base y como maximo 0,021 para este modelo en val40, porque los grupos de entrenamiento no contenian senal mixta de seguridad en Rust.
- El movimiento de pass@1 frente al padre R1 es mixto a nivel de tarea (10 victorias / 12 derrotas / 18 empates); la ganancia robusta es la de seguridad, no la funcional.
- La rama R2 ganadora tuvo un pico de gradiente durante el entrenamiento (grad_norm maximo 48,08 frente a una media de 0,78); la validacion no mostro degeneracion, pero el autor lo senala.
- Un numero pequeno de ejecuciones largas con multiples tests activaron el watchdog (corregido y escalado por numero de tests) y cuentan como fallos.
- El alcance es la generacion de backends de un solo fichero estilo BaxBench, no tareas arbitrarias de codigo.
- Riesgo de alucinacion: no evaluado especificamente en la informacion disponible; como modelo de codigo, puede generar APIs o dependencias inexistentes.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-26B-A4B-it` antes de produccion.
- Limitaciones de contexto e idioma: no documentadas en la informacion disponible.
- El modelo esta pensado para el formato de chat de Gemma-4 y emite codigo dentro de `<CODE>...</CODE>`; fuera de ese contrato el comportamiento no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Papajams/gemma4-26b-a4b-secure-backends-grpo
- Dataset: https://huggingface.co/datasets/Papajams/gemma4-26b-a4b-secure-backends-grpo-data
- Writeup interactivo: https://huggingface.co/spaces/Papajams/halo-gemma-secure-backends-writeup
- Codigo: https://github.com/sneldao/halo/tree/ft-gemma/competition/secure_backends
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
