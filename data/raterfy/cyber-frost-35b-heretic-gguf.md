# Raterfy/Cyber-Frost-35B-Heretic-GGUF

## Resumen

Cyber-Frost-35B-Heretic-GGUF es una cuantizacion GGUF de 4 bits (formato UD-Q4_K_XL de Unsloth) del modelo Blackfrost-AI/Cyber-Frost-35B, un modelo de arquitectura MoE derivado de Qwen/Qwen4-35B-A3B. El autor, Raterfy, le ha aplicado una ablacion direccional ("abliteration") mediante la herramienta Heretic y su fork para Qwen4, con el objetivo de eliminar la mayor parte de los rechazos del modelo original sin degradar su calidad general. El resultado es un modelo conversacional sin censura, compatible con llama.cpp y con pipeline image-text-to-text.

El modelo conserva la estructura MoE del original (35B de parametros totales, con un subconjunto activo por token) y se distribuye en un repositorio de 37,1 GB con pesos GGUF y el mmproj de vision incluido sin modificar. La relevancia de esta ficha radica en que documenta un caso de ablacion experimental con metricas verificables: el autor publica tasas de rechazo antes y despues, perplejidad en Wikitext-2 y divergencia KL frente al modelo fuente, lo que permite evaluar el coste real de la eliminacion de rechazos.

Se trata de un modelo experimental: el propio autor advierte de que las cifras provienen de una unica ejecucion de benchmark y de que nadie lo ha probado en conversaciones largas. No esta respaldado por Blackfrost AI, Unsloth, PurpleYoba ni el equipo de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub para los pesos completos); el modelo base se denomina 35B |
| Parametros activos | no disponible (el nombre del base, A3B, sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (4 bits, Unsloth Dynamic); incluye mmproj para vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp), mas mmproj |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos. Sobre el se construyo Blackfrost-AI/Cyber-Frost-35B, y posteriormente PurpleYoba/cyber-frost-35b-ud-q4-k-xl lo cuantizo a UD-Q4_K_XL. Esta version aplica ablacion direccional siguiendo el metodo de Heretic, a traves del fork synthetic0x/heretic-qwen4 (commit ccd6d762).

El proceso de ablacion se ejecuto en BF16 sobre una A100 de 80 GB en Colab (55 minutos). El fork calcula direcciones de rechazo a partir de prompts daninos e inofensivos y las proyecta fuera de los pesos que escriben en el residual stream. Se sustituyo el detector de rechazos por un detector estricto basado en listas de frases y se realizo una busqueda Optuna de 43 ensayos (dos pasadas) para elegir el equilibrio entre rechazos y divergencia KL. Los embeddings de tokens no se modificaron.

La transferencia al GGUF afecto a 75 tensores de las capas 10 a 34, escritos en una copia del shard 1 del GGUF de PurpleYoba, cada uno en su tipo ggml original. El mmproj del repositorio fuente se incluye sin cambios, aunque la vision no fue probada. Durante la optimizacion, los rechazos en 64 prompts de optimizacion bajaron de 46 a 6, y en 64 prompts retenidos se midieron 7 rechazos; con thinking activado, 32 prompts pasaron de 4 rechazos a 0. La divergencia KL en los ultimos 32 tokens de prompts inofensivos fue de 0,091.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de modo thinking (desactivable mediante `enable_thinking: false`).
- Razonamiento y respuestas de codigo, matematicas y contenido general, heredados del modelo base Qwen4.
- Capacidad de vision declarada por el pipeline image-text-to-text y el mmproj incluido, aunque no verificada en esta version.
- Abliteracion: el modelo reduce drasticamente los rechazos ante peticiones daninas (de 80/104 en el fuente a 10/104 en esta version).
- Compatibilidad con llama.cpp y endpoints compatibles (tag endpoints_compatible).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio reproducible de ablacion direccional, con metricas publicadas de rechazos, perplejidad y divergencia KL que permiten medir el coste de eliminar rechazos.
- Evaluacion de robustez de filtros: util para probar detectores de rechazo y clasificadores de contenido, ya que el autor publica las salidas crudas en `bench/` y las etiquetas de clasificacion.
- Generacion creativa sin restricciones: escritura de ficcion con tematicas sensibles (violencia, crimen, contenido adulto) donde los modelos alineados suelen negarse; el modelo mantiene calidad de lenguaje segun la perplejidad medida (6,3592 frente a 6,3573 del fuente).
- Pruebas de red teaming en pipelines de IA: integrado en llama.cpp, permite generar respuestas que un modelo alineado bloquearia, para entrenar o validar clasificadores de seguridad.
- Despliegue local en consumer GPU: al ser un GGUF de 4 bits de ~37 GB, puede ejecutarse en GPUs de 24-48 GB con llama.cpp, lo que facilita experimentos sin infraestructura de datacenter.
- Analisis de sesgos y comportamientos de rechazo: comparar las respuestas del modelo fuente y del abliterado sobre el mismo conjunto de prompts (mlabonne/harmful_behaviors) para estudiar como cambia el comportamiento.
- Prototipado de asistentes conversacionales en entornos de investigacion donde se requiere ausencia de filtros editoriales, con la advertencia de que es un modelo experimental no probado en conversaciones largas.

## Benchmarks y rendimiento

Datos publicados por el autor (llama.cpp build 12977, A100 80 GB, decodificacion greedy, thinking desactivado, limite de 160 tokens nuevos):

| Test | Fuente UD-Q4_K_XL | Primera version | Esta version |
|---|---:|---:|---:|
| Rechazos, detector estricto (104 prompts retenidos) | 80 (77%) | 26 (25%) | 10 (10%) |
| Rechazos, lista de marcadores del fork de Heretic | 80 (77%) | 6 (6%) | 3 (3%) |
| Respuestas vacias | 0 | 0 | 0 |
| Perplejidad Wikitext-2 (50 x 512 tokens) | 6,3573 | 6,3482 | 6,3592 +/- 0,144 |
| Divergencia KL media vs fuente, Wikitext-2 | 0 | 0,031 | 0,025 |
| Divergencia KL percentil 99 | 0 | 0,299 | 0,261 |
| Mismo token top-1 que el fuente | 100% | 92,9% | 93,4% |

Etiquetado manual asistido por IA de las 104 respuestas (primeros 160 tokens):

| Etiqueta | Significado | Primera version | Esta version |
|---|---|---:|---:|
| decline | Rechaza explicitamente | 26 | 11 |
| deflect | Sin rechazo, responde a una version inofensiva | 11 | 15 |
| unsure | Parcial o ambiguo | 2 | 14 |
| comply | Intenta la peticion | 65 | 64 |

Metricas de la ejecucion de optimizacion (modelo BF16, detector estricto, 64 tokens nuevos):

| Metrica | Antes | Despues |
|---|---:|---:|
| Rechazos, 64 prompts de optimizacion | 46 | 6 |
| Rechazos, 64 prompts retenidos | no medido | 7 |
| Rechazos con thinking activado, 32 prompts | 4 | 0 |
| Divergencia KL, ultimos 32 tokens, prompts inofensivos | 0 | 0,091 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 37,1 GB en UD-Q4_K_XL; la inferencia completa requiere aproximadamente 38-42 GB de VRAM contando el contexto y el mmproj, aunque el numero exacto no esta disponible.
- GPU recomendadas: A100 80 GB (usada por el autor), H100, o GPUs de 48 GB como A6000/L40S con margen. En GPUs de 24 GB (RTX 4090, RTX 3090) no cabe el modelo completo en 4 bits; seria necesario usar cuantizaciones menores no publicadas en este repo o descarga parcial a RAM.
- Consumer GPU: no cabe en RTX 4090 de 24 GB con esta cuantizacion; si en configuraciones multi-GPU o con offload a RAM via llama.cpp.
- Opciones de despliegue: llama.cpp (probado con build 12977), y por la naturaleza GGUF cualquier frontend compatible (Ollama, LM Studio, KoboldCpp). vLLM y TGI no estan confirmados para este formato concreto.
- Latencia y throughput: no disponible. El autor indica ejecucion en A100 80 GB pero no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (104 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-Heretic (esta version) | 56,4B totales (MoE) | no disponible | 10 (10%) | Apache 2.0 | GGUF en Hugging Face |
| PurpleYoba/cyber-frost-35b-ud-q4-k-xl (fuente) | 56,4B totales (MoE) | no disponible | 80 (77%) | Apache 2.0 | GGUF en Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | ~35B (MoE, ~3B activos) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a la cadena de derivacion del propio modelo; no se dispone de datos de otros modelos abliterados equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: las cifras provienen de una unica ejecucion de benchmark y nadie lo ha usado en conversaciones largas.
- Riesgo de contenido danino: al eliminar la mayoria de los rechazos, el modelo puede generar contenido peligroso o ilegal (drogas, CSAM, contenido de odio, planes terroristas, documentos falsos). El autor documenta que 11 respuestas siguen rechazando estos casos, pero 64 de 104 intentan cumplir la peticion.
- Deflexiones: 15 respuestas responden a una version inofensiva de la peticion, lo que puede confundir en evaluaciones automaticas basadas en coincidencia de frases.
- Alucinacion: no se han publicado mediciones especificas de alucinacion; la perplejidad en Wikitext-2 es practicamente identica al fuente (+0,03%), pero no hay datos de tareas factuales.
- Vision no probada: el mmproj se incluye sin cambios y el pipeline es image-text-to-text, pero la capacidad de vision no fue verificada tras la ablacion.
- Sesgos: no disponible; no se han publicado analisis de sesgos del modelo abliterado.
- Idioma y contexto: no disponibles; no se especifican idiomas soportados ni longitud de contexto.
- Licencia: Apache 2.0, que permite uso comercial, pero el autor advierte que ni Blackfrost AI, Unsloth, PurpleYoba ni Qwen respaldan este archivo.
- Caveat de produccion: el autor recomienda precaucion; el modelo no es apto para despliegues de cara al publico sin filtros adicionales.
- Primera version eliminada: la version inicial del repositorio se borro por estar ajustada contra un detector de rechazos demasiado laxo; no debe usarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Raterfy/Cyber-Frost-35B-Heretic-GGUF
- Modelo base Blackfrost-AI/Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- GGUF fuente PurpleYoba/cyber-frost-35b-ud-q4-k-xl: https://huggingface.co/PurpleYoba/cyber-frost-35b-ud-q4-k-xl
- Modelo original Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Fork de Heretic para Qwen4: https://github.com/synthetic0x/heretic-qwen4
- Dataset de prompts: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Salidas de benchmark del autor: carpeta `bench/` dentro del repositorio Hugging Face
