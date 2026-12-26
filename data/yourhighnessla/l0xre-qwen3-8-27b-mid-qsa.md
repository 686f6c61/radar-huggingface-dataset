# YourHighnessLA/L0xRE-Qwen3.8-27B-Mid-QSA

## Resumen

L0xRE-Qwen3.8-27B-Mid-QSA es una cuantización GGUF de 16 GB-tier (cuerpo y cabeza en aproximadamente 12,10 GiB de GPU, fichero total de 15.543.324.704 bytes) del modelo Qwen3.8-27B, publicada por el usuario YourHighnessLA. Se distribuye junto con un borrador especulativo DFlash2 en Q4_K_M (n_max=7) y un proyector de visión Q8_0 cargado bajo demanda, lo que permite ejecutar tanto modalidad de texto como multimodal en tarjetas de 16 GB de VRAM.

El paquete está diseñado para el runtime L0xRE-NEXT (v0.2.0 RC1 o superior, recomendándose v0.2.1) y declara una ventana de contexto de 256K. Su interés práctico radica en combinar decodificación especulativa con cuantización agresiva para alcanzar velocidades de prompt de 2.760 t/s en RTX 4090 y 3.809 t/s en RTX 5090 con prompts de 90K tokens, manteniendo el pico de memoria por debajo de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8) con proyector de visión multimodal; detalle interno no disponible |
| Parametros totales | 8.509.509.136 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K (según etiqueta 256k-context) |
| Tipos de cuantizacion | GGUF cuantizado (perfil "Mid-QSA", cuerpo y cabeza ~12,10 GiB); borrador DFlash2 en Q4_K_M; proyector de visión en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La ficha no aporta detalles sobre el entrenamiento del modelo base Qwen3.8-27B (número de tokens, composición del dataset, RLHF/DPO): esos datos no están disponibles en la información proporcionada. Se indica que la arquitectura es densa (no MoE) y que el paquete incluye un componente de visión mediante un proyector MMProj cuantizado en Q8_0.

La innovación propia del paquete reside en el runtime L0xRE-NEXT: decodificación especulativa con el borrador Qwen3.8-27B-DFlash2-Q4_K_M (n_max=7), lo que multiplica la velocidad de decodificación en prompts largos (hasta 2,5x respecto a v0.2.0 tras un prompt de 20K tokens en RTX 4090, y 2,9x en RTX 5090). La cuantización "Mid-QSA" comprime el modelo base a un perfil que cabe en el cuerpo+cabeza de ~12,10 GiB de VRAM.

## Capacidades

- Generación de texto conversacional multi-turno, con contexto declarado de 256K tokens.
- Razonamiento y generación de código (el autor reporta mediciones separadas para prompts de tipo ensayo y de tipo código).
- Modalidad de visión: el paquete incluye el proyector mmproj-Qwen3.8-27B-Q8_0.gguf, cargado bajo demanda.
- Compatible con endpoints y motores que consuman GGUF (tags endpoints_compatible, conversacional).
- Soporte de tool calling / function calling: no disponible (no confirmado en la información).
- Capacidades multilingües: no disponible.
- Modo "thinking": no disponible.
- Carga en pipeline conversacional (`conversational`).

## Casos de uso

- Análisis de documentos largos: con 256K de contexto y ~2.760 t/s de prompt en RTX 4090, el modelo puede ingerir contratos, informes o expedientes completos y responder preguntas sobre ellos con la mayor parte del proceso concentrado en la fase de prompt.
- Asistentes de código en local: el usuario puede generar y revisar código sin salida a la nube; el autor reporta ~205 t/s de decodificación en prompts de código en RTX 4090 y hasta 288 t/s en RTX 5090.
- Despliegue en estaciones de trabajo con una sola GPU de 16 GB: el pico reportado en configuraciones de 16 GB (15.668 MiB tras prompt de 20K) permite ejecutarlo en RTX 4090, RTX 4080 o RTX 5090 sin slicing manual.
- Procesamiento batch offline de textos largos: la velocidad de prompt (miles de t/s) hace viable pre-computar resúmenes o embeddings derivados de grandes volúmenes de texto.
- Aplicaciones con imágenes: uso del proyector Q8_0 cargado bajo demanda para describir o consultar imágenes en tareas de tipo VQA; requiere runtime L0xRE-NEXT.
- Prototipado de agentes conversacionales: la combinación de contexto largo y endpoints compatibles con GGUF permite integrarlo en frameworks de chat con state persistente; el soporte de tool calling no está confirmado.

## Benchmarks y rendimiento

Datos medidos y publicados por el autor (runtime L0xRE-NEXT, velocidad de prompt/decode, no resultados de MMLU/HumanEval/GSM8K):

| GPU | Perfil | Decode ensayo/código (t/s) | Mejora vs v0.2.0 (prompt corto) | Mejora tras 20K tokens | Prompt 10K (t/s) | Pico de memoria (MiB) |
|---|---|---:|---:|---:|---:|---:|
| RTX 5090 | qwen38-mid | 173 / 288 | +35% / +32% | 2,9x | No medido | 16.060 |
| RTX 4090 | qwen38-mid | 118 / 205 | +6% / +6% | 2,5x | 2.760 | 15.870 |

Mediciones de velocidad de prompt con v0.2.0 (RTX 4090, 300 W): 2.760,3 / 2.738,3 t/s con prompts de texto real de 10K/90K; en RTX 5090: 3.809 t/s con prompt de 90K.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~12,10 GiB para cuerpo+cabeza del modelo; pico real medido de 15.668 MiB tras un prompt de 20K en configuración de 16 GB, dejando 716 MiB libres.
- GPU recomendadas: RTX 4090 (300 W) y RTX 5090 con el perfil `qwen38-mid`; el autor menciona también RTX 3060 (212 W) en sus mediciones comparativas, pero los resultados concretos para esa GPU no están detallados.
- Cabe en GPU de consumo de 16 GB (RTX 4080/4090 y gamas 50xx de 16 GB+); requiere runtime específico.
- Opciones de despliegue: runtime L0xRE-NEXT v0.2.0 RC1 o superior (v0.2.1 recomendado). No se indica soporte para vLLM, llama.cpp estándar, Ollama ni TGI.
- Latencia y throughput: decode 118/205 t/s (ensayo/código) en RTX 4090 y 173/288 t/s en RTX 5090; prompt 2.760 t/s (4090) y 3.809 t/s (5090) en 90K.
- Borrador especulativo: Qwen3.8-27B-DFlash2-Q4_K_M.gguf (1.143.006.816 bytes) + proyector Q8_0 (629.247.008 bytes); añaden ~1,7 GB adicionales al paquete.

## Comparativa con modelos similares

No se han publicado comparativas en la información proporcionada. El autor solo compara L0xRE-NEXT v0.2.1 frente a v0.2.0 (mejoras del 6-35% en prompt corto y 2,5x-2,9x tras 20K tokens). La comparación con otros modelos de la misma familia Qwen3.8-27B en otras cuantizaciones (Q4_K_M, Q5_K_M) o con modelos de tamaño equivalente no está disponible.

## Limitaciones y advertencias

- Requiere el runtime L0xRE-NEXT específico (v0.2.0 RC1+); no es directamente ejecutable en llama.cpp estándar ni en Ollama, vLLM o TGI.
- Caveat conocido del autor: issue abierto `T325`, sobre retención de contexto de imagen en conversaciones multi-turno recientes con Qwen3.8.
- El modelo base es denso con 8,5B parámetros según metadatos; el etiquetado "27B" del nombre comercial no coincide con el conteo del Hub, lo que puede deberse a convenciones internas del autor. Conviene tratarlo con cautela.
- Diferencia de 716 MiB libres tras respuestas de 20K en GPUs de 16 GB: cualquier proceso adicional (gestor de ventanas, otros modelos, KV cache extra) puede provocar OOM.
- No se especifican idiomas soportados: el rendimiento multilingüe no puede asumirse, especialmente en castellano.
- Riesgo de alucinación no cuantificado; no hay benchmark publicado de calidad.
- No se han publicado métricas de sesgo.
- Licencia Apache-2.0 permite uso comercial y redistribución con atribución y aviso de cambios; revisar términos del modelo base Qwen3.8 (su licencia específica no está indicada en la ficha).
- Carga de proyector de visión Q8_0 bajo demanda: el primer uso multimodal introduce un coste de carga adicional.
- El paquete incluye SHA256SUMS: verificar los hashes antes de usar, dado que el autor lo recomienda explícitamente.

## Enlaces

- Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Qwen3.8-27B-Mid-QSA
- Release L0xRE-NEXT v0.2.1: https://github.com/seanyourhighness/L0xRE-Runtime/releases/tag/l0xre-v0.2.1
- Repositorio L0xRE-Runtime: https://github.com/seanyourhighness/L0xRE-Runtime
- Issue T325 (mencionado en la ficha, sin URL directa): no disponible
