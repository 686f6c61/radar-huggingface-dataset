# staccs/lecore-303m-rerun

## Resumen

`staccs/lecore-303m-rerun` es un repositorio de investigación publicado por el usuario `staccs` bajo licencia MIT, etiquetado como modelo de generación de texto en inglés con arquitectura basada en atención con compuertas (gated attention) y un componente denominado HRR (probablemente *Holographic Reduced Representations* o similar, aunque el autor no lo desarrolla). El nombre sugiere un modelo de aproximadamente 303 millones de parámetros, pero el repositorio no contiene pesos en formato safetensors ni GGUF: solo aloja checkpoints intermedios en formato PyTorch (`final.pt` y `latest.pt`) de unos 1,42 GB cada uno, repartidos en dos conjuntos de ejecuciones (`runs303/` y `runs6b/`) con dos variantes de atención (`hrr/` y `softmax/`).

El estado del repositorio es explícitamente incompleto. La propia model card declara "Bake status: OPEN" y retira afirmaciones de versiones anteriores del documento, indicando que no hay un `config.json` que permita cargar el modelo con el loader estándar de Transformers ni metadatos GGUF de los que derivar la configuración. Todas las filas de la tabla de verificación ("gate") figuran como pendientes por el mismo error: ausencia de `config.json`. El autor indica que no se ha generado ningún token a partir de ningún checkpoint.

Por todo ello, el modelo no es actualmente utilizable para inferencia con herramientas estándar, y su relevancia es exclusivamente como artefacto de investigación sobre leyes de escalado y variantes de atención. No debe confundirse con un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención con compuertas (gated attention); variantes HRR y softmax |
| Parametros totales | ~303 M (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la card menciona "HRR gates" como tipo de cuantización, sin más detalle) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints de entrenamiento); sin safetensors ni GGUF |
| Biblioteca declarada | transformers |
| Tamaño del repositorio | 79,5 GB |
| Modelo base | `staccs/lecore-303m-rerun` (auto-referencia) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card etiqueta el modelo con `hrr`, `gated-attention`, `attention` y `scaling-laws`, lo que apunta a un experimento de investigación sobre mecanismos de atención alternativos al softmax estándar, comparando una variante HRR frente a una variante softmax. El repositorio contiene dos conjuntos de ejecuciones (`runs303/` y `runs6b/`), cada uno con un brazo `hrr/` y un brazo `softmax/`, y con checkpoints `final.pt` y `latest.pt` de aproximadamente 1,42 GB cada uno. El sufijo `6b` sugiere un presupuesto de cómputo o de tokens de entrenamiento de 6 mil millones, pero el autor no lo confirma.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo ajuste por refuerzo (RLHF/DPO) ni sobre innovaciones técnicas concretas más allá de la propia variante de atención. La model card retira explícitamente afirmaciones anteriores sobre "circuitos" SHA-256, QWork/1 o Leanify/1 incrustados en los pesos, y declara que la única fuente de verdad es la tabla de verificación, cuyas siete filas están pendientes por falta de `config.json`. Tampoco hay plantilla de chat (`chat template`) ni ranura nativa de herramientas (`tool slot`) detectada.

## Capacidades

- Generación de texto en inglés, según la etiqueta `pipeline_tag: text-generation`.
- Capacidad de razonamiento, código, matemáticas o visión: no disponible (no hay evidencia ni declaración al respecto).
- Soporte de tool calling / function calling: no disponible; la card indica que no se ha detectado ranura nativa de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo de razonamiento explícito (etiquetas think), visión o audio: no disponible.
- En la práctica, ninguna capacidad es verificable porque el repositorio no contiene pesos cargables con el loader estándar.

## Casos de uso

- Investigación sobre mecanismos de atención: el repositorio sirve como artefacto reproducible para estudiar el comportamiento de la variante HRR frente a softmax en un modelo de ~303 M de parámetros, siempre que el investigador reconstruya manualmente la configuración y las clases de capa.
- Estudio de leyes de escalado: la comparación entre `runs303/` y `runs6b/` permite analizar curvas de pérdida frente a presupuesto de cómputo o de tokens, si el autor publica las métricas de entrenamiento.
- Auditoría de reproducibilidad: la tabla de verificación y los hashes de commit (`960f3af…` y `57a1e3e…`) permiten trazar exactamente qué bytes se auditaron y qué comprobaciones fallaron.
- Desarrollo de loaders alternativos: el autor menciona TensorFold (ROCm, MLX, MPS) con PRs abiertos; el repositorio puede servir como caso de prueba para esos loaders.
- Docencia sobre buenas prácticas de publicación de modelos: es un ejemplo claro de repositorio con model card que documenta explícitamente la ausencia de pesos utilizables y retira afirmaciones no verificadas.
- No es adecuado para atención al cliente, generación de código en producción, agentes, RAG ni ninguna aplicación de usuario final, porque no hay pesos cargables ni configuración publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no hay pesos en formato safetensors ni GGUF, solo checkpoints `.pt` de ~1,42 GB cada uno. Como referencia orientativa, un modelo de ~303 M de parámetros en fp16 ocuparía del orden de 0,6 GB de pesos, pero no se puede confirmar sin `config.json`.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no verificable; el autor menciona soporte futuro para ROCm, MLX y MPS mediante TensorFold, sin que se haya generado ningún token todavía.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el loader estándar de Transformers falla con `ValueError: Missing config.json`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad de pesos | Estado |
|---|---|---|---|---|---|
| `staccs/lecore-303m-rerun` | ~303 M (según nombre) | No disponible | MIT | Solo `.pt` de entrenamiento; sin safetensors ni GGUF | Repositorio de investigación incompleto |
| Modelos de ~300 M de la familia GPT-2 / GPT-Neo | ~124–355 M | 1.024 tokens (típico) | MIT / Apache-2.0 | Safetensors y GGUF en Hugging Face | Listos para inferencia |
| Modelos de ~300 M tipo Pythia | ~160–410 M | 2.048 tokens (típico) | Apache-2.0 | Safetensors y GGUF | Listos para inferencia |

La comparación con modelos de tamaño similar solo es posible a nivel de parámetros y licencia, ya que no hay datos de rendimiento ni de contexto para `lecore-303m-rerun`. La diferencia principal es la disponibilidad: los modelos citados publican configuración y pesos cargables, mientras que este repositorio no.

## Limitaciones y advertencias

- No hay pesos cargables con el loader estándar: falta `config.json` y no hay metadatos GGUF de los que derivarlo.
- La model card retira afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1 incrustados en los pesos; no deben tomarse como vigentes.
- Todas las comprobaciones de la tabla de verificación están pendientes; el propio autor declara que no se ha generado ningún token a partir de ningún checkpoint.
- El tamaño del repositorio (79,5 GB) es desproporcionado respecto a los ocho checkpoints listados (~11,4 GB), lo que sugiere archivos adicionales no documentados; conviene auditar el contenido antes de descargarlo.
- El modelo solo declara inglés; no hay evidencia de capacidades multilingües.
- No hay plantilla de chat ni ranura de herramientas nativa, lo que impide su uso directo en pipelines conversacionales o de agentes.
- La licencia MIT permite uso comercial, pero la ausencia de pesos utilizables hace que esa permisividad sea teórica en el estado actual.
- El nombre del repositorio incluye la auto-referencia `base_model: staccs/lecore-303m-rerun`, lo que puede confundir a herramientas de trazabilidad de linaje.
- Riesgo de alucinación y sesgos: no evaluables sin pesos ni benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/lecore-303m-rerun
- Repositorio TensorFold (PRs abiertos mencionados en la card): https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio del autor (FullStacc Radio, mencionado en la card): https://fullstacc.fun
- Commit upstream citado: `960f3afbf76823a2b8bd4c288db9171a43775ed1`
- Commit de bake citado: `57a1e3e2c7fbb1396eb62530caeb561571ec39bb8bdae781101e38a9abdd88fb`
