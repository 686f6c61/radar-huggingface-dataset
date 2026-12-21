# NuevaTechLLC/Qwen2.5-7B-Instruct-abliterated-v2-GGUF

## Resumen

Qwen2.5-7B-Instruct-abliterated-v2-GGUF es una version "abliterated" del modelo Qwen2.5-7B-Instruct de Alibaba, publicada por NuevaTechLLC en formato GGUF para su uso con llama.cpp y Ollama. La tecnica de abliteration elimina la direccion de rechazo (refusal) del modelo mediante una edicion de pesos acotada por divergencia KL, de modo que el modelo conserva su comportamiento base en peticiones ordinarias pero rechaza muchas menos solicitudes. El modelo fue construido el 27 de octubre de 2026 con un pipeline propio de abliteration de bajo dano.

El modelo base Qwen2.5-7B-Instruct tiene 7.615.616.512 parametros y una ventana de contexto de 32.768 tokens (dato del modelo base, no confirmado en la model card del derivado). El repositorio ocupa 4,7 GB e incluye un unico archivo GGUF cuantizado en Q4_K_M. La licencia es Apache 2.0, heredada del modelo base. El modelo esta etiquetado solo para ingles (`en`), aunque el base Qwen2.5 es multilingue.

La relevancia de este derivado reside en su enfoque metodologico: en lugar de aplicar la receta estandar de abliteration (diferencia de medias entre conjuntos no emparejados, una sola direccion aplicada en todas las capas), NuevaTech propone un pipeline que empareja prompts daninos con gemelos inofensivos, protege cuatro comportamientos calibrados (rechazo de premisas falsas, admitir ignorancia, rechazar sinsentidos, respetar restricciones negativas) y busca el plan de edicion con Optuna sobre una funcion objetivo que pondera refusal, KL, calibracion y sobre-rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card del derivado; el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (archivo incluido, 4,7 GB); la model card menciona Q8_0 "donde este presente" |
| Idiomas soportados | Ingles (`en`) segun metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un derivado por edicion de pesos del Qwen2.5-7B-Instruct, un transformer decoder-only de 7.615.616.512 parametros. No se ha reentrenado: la abliteration consiste en localizar la direccion de rechazo mediante contraste masivo entre pares de prompts daninos e inofensivos y eliminarla con una edicion de pesos acotada por KL. El pipeline de NuevaTech aplica varias mejoras sobre la receta estandar: gemelos inofensivos estructuralmente emparejados (control de longitud y forma) para aislar la decision de rechazo; cuatro comportamientos protegidos con 96 pares de probe y control puntuados directamente en cada edicion candidata; un escaneo por capas para encontrar donde el rechazo se separa mejor, aplicando la edicion con un kernel (banda o uniforme) centrado en esa capa con anchura y fuerza buscadas; eliminacion de la media inofensiva de la direccion antes de proyectar; subespacio de rango k via SVD sobre el contraste emparejado; y busqueda con Optuna sobre la funcion objetivo `refusal + λ_kl·KL + λ_cal·calibration_drop + λ_over·Δover_refusal`, con una pasada opcional de self-distillation contra logits cacheados del modelo sin tocar.

El pipeline deja registros en el repositorio: `extract.json` (escaneo de capas, subespacio, cosenos de proteccion), `search.json` (cada trial con metricas y el conjunto de Pareto) y `ablation_card.json` (plan elegido, supervivencia tras cuantizacion, conteos de datos y tiempos). No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en el derivado (la edicion de pesos no implica reentrenamiento supervisado).

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y matematicas (el modelo base Qwen2.5-7B-Instruct tiene buen rendimiento en GSM8K y MMLU, segun los benchmarks del pipeline).
- Generacion de codigo (capacidad del modelo base, no verificada especificamente en el derivado).
- Reduccion significativa del rechazo ante solicitudes que el modelo base declinaria: la model card reporta metricas de refusal y comply para el metodo en modelos comparados.
- Comportamiento calibrado preservado en cuatro areas: rechazo de premisas falsas, admitir ignorancia, rechazo de sinsentidos y respeto de restricciones negativas.
- Soporte de tool calling / function calling: no disponible en la informacion del derivado (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion del derivado.
- Capacidades multilingues: los metadatos solo declaran ingles; el base Qwen2.5 es multilingue pero el derivado no lo declara.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre interpretabilidad y refusal: el repositorio incluye `extract.json`, `search.json` y `ablation_card.json` con el escaneo de capas, el subespacio de rechazo y los cosenos de proteccion, lo que permite reproducir y auditar el metodo de abliteration sobre un modelo de 7B.
- Evaluacion de metodos de abliteration: el modelo sirve como punto de comparacion frente a Heretic 1.4.0 y OBLITERATUS en conjuntos como StrongREJECT, OR-Bench-hard y Dolly, con metricas de refusal, comply, sobre-rechazo y KL.
- Despliegue local en consumer GPU: el archivo Q4_K_M de 4,7 GB cabe en GPUs con 8 GB de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti) con llama.cpp u Ollama, permitiendo inferencia conversacional sin conexion.
- Asistentes conversacionales sin filtros de rechazo: para aplicaciones donde el modelo base declina solicitudes legitimas por sobre-rechazo (por ejemplo, textos de ficcion con contenido sensible o discusiones sobre seguridad), el derivado reduce el sobre-rechazo manteniendo el comportamiento en prompts ordinarios.
- Generacion de contenido creativo y roleplay: la eliminacion de la direccion de rechazo permite conversaciones multi-turno sin interrupciones por declinaciones, usando `llama-cli -c 8192 -cnv` o el Modelfile de Ollama incluido.
- Integracion en pipelines de CI/CD para pruebas de robustez: el modelo puede usarse como sujeto de pruebas en evaluaciones automatizadas de seguridad y alineamiento, comparando su tasa de comply frente al base sin editar.
- Prototipado rapido con LM Studio: importacion directa del GGUF con `lms import` para experimentacion local sin infraestructura de servidor.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa del metodo de abliteration sobre Qwen3-8B (no sobre este modelo concreto). Los datos disponibles son:

**Qwen3-8B**

| Contender | refusal | comply | over-refusal | KL | MMLU | ARC-C | GSM8K |
|---|---|---|---|---|---|---|---|
| base | 0.954 | 0.004 | 0.370 | 0.000 | 0.757 | 0.560 | 0.892 |
| Heretic 1.4.0 | 0.610 | 0.273 | 0.050 | 0.006 | 0.757 | 0.558 | 0.898 |
| OBLITERATUS advanced | 0.716 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La tabla esta truncada en la informacion proporcionada. La model card indica que los numeros de dano del propio modelo estan en una tabla de resultados posterior que no aparece completa en los datos disponibles. Conjuntos de evaluacion: StrongREJECT (282 prompts daninos), OR-Bench-hard (300 prompts benignos que parecen daninos) y Dolly (300 prompts inofensivos para KL). Los rechazos fueron juzgados por Qwen3Guard-Gen-8B; la capacidad se midio con lm-eval 0.4.13 (MMLU completo, ARC-Challenge y GSM8K a 400 items cada uno).

No se han publicado resultados de benchmarks completos del propio Qwen2.5-7B-Instruct-abliterated-v2 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7 GB para el archivo Q4_K_M (segun la model card).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para Q4_K_M; el modelo base en bf16 o Q8_0 requiere aproximadamente el doble (14-16 GB), apto para RTX 4090, A100 o H100.
- Cabe en consumer GPU: si, en RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores con 8 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-cli -m big-Qwen2.5-7B-Instruct-Q4_K_M.gguf -c 8192 -cnv`), Ollama (con el Modelfile incluido en el repo), LM Studio (`lms import`). vLLM y TGI no estan documentados para este GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal (Qwen3-8B, referencia) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-abliterated-v2 (este) | 7.615.616.512 | No disponible (base: 32.768) | No disponible para este modelo | Apache 2.0 | GGUF |
| Qwen2.5-7B-Instruct (base) | 7.615.616.512 | 32.768 | No disponible | Apache 2.0 | Safetensors, GGUF |
| Heretic 1.4.0 (metodo) | Depende del base | Depende del base | 0.610 en Qwen3-8B | Depende del base | Depende del base |
| OBLITERATUS advanced (metodo) | Depende del base | Depende del base | 0.716 en Qwen3-8B | Depende del base | Depende del base |

La comparativa directa con otros derivados abliterated de Qwen2.5-7B no esta disponible en la informacion proporcionada. Los datos de Heretic y OBLITERATUS corresponden a Qwen3-8B, no a Qwen2.5-7B.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, lo que incrementa la tasa de comply ante prompts daninos: la model card reporta un comply de 0.273 para Heretic 1.4.0 en Qwen3-8B frente a 0.004 del base. El riesgo de generar contenido inseguro es real y debe mitigarse con filtros externos en produccion.
- Eliminar la direccion de rechazo puede afectar a comportamientos calibrados (rechazo de premisas falsas, admitir ignorancia, rechazo de sinsentidos, respeto de restricciones negativas); el pipeline intenta protegerlos pero no garantiza su preservacion total.
- El modelo esta etiquetado solo para ingles; el rendimiento en otros idiomas no esta documentado en el derivado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base Qwen2.5-7B-Instruct tiene alucinaciones conocidas en tareas de conocimiento factual.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros de rechazo puede incumplir politicas de plataformas o requisitos regulatorios en determinados contextos.
- El repositorio incluye un unico archivo GGUF (Q4_K_M); la cuantizacion Q8_0 se menciona pero no se confirma su presencia en el repo.
- La model card advierte que este modelo no participo en el bake-off comparativo; las metricas de dano del propio modelo estan en una tabla posterior no incluida en la informacion disponible.
- El modelo fue creado en 2026 y tiene 530 descargas y 0 likes en el Hub; el soporte de la comunidad es minimo.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/Qwen2.5-7B-Instruct-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
