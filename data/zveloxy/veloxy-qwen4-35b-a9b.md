# zveloxy/Veloxy-Qwen4-35B-A9B

## Resumen

Veloxy-Qwen4-35B-A9B es un modelo derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario zveloxy bajo el paraguas técnico que el autor denomina VeloxyForge. Se trata de una modificación quirúrgica sobre los pesos del modelo base que no implica reentrenamiento: el autor incrementa el número de expertos activos por token de 8 a 56 (sobre 256 expertos enrutados más 1 compartido) y aplica una abliteración multi-stream orientada a eliminar el comportamiento de rechazo, además de un ajuste de temperatura del router (alpha=1.45) y un alineado de varianza por capa (mean rho de 1.1800).

El modelo conserva la arquitectura MoE del base (etiquetada como qwen4_moe) y se distribuye en safetensors con un total real de 56.823.261.843 parámetros según los metadatos del repositorio, pese a que el nombre comercial haga referencia a 35B. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, aunque la model card no detalla la torre visual ni el rango de contexto.

La relevancia de esta ficha es doble: por un lado documenta una técnica poco habitual de "active-expert upscaling" sin entrenamiento, y por otro advierte de que se trata de una publicación con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados, lo que exige cautela antes de cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo qwen4_moe, con 256 expertos enrutados y 1 compartido; 4 streams de Hyper-Connection residual |
| Parámetros totales | 56.823.261.843 (según safetensors del repo) |
| Parámetros activos | 9,05B en el tronco activo; aproximadamente 10,85B incluyendo MTP (según model card) |
| Longitud de contexto | No disponible (el ejemplo de uso sugiere 32768 tokens con llama.cpp, pero no se especifica el máximo del modelo) |
| Tipos de cuantización | Pesos publicados en BF16 lossless; el autor referencia una variante GGUF i1-Q4_K_M en el ejemplo de llama.cpp (repositorio GGUF no verificado en la información disponible) |
| Idiomas soportados | Inglés (en) y turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 113,7 GB); GGUF mencionado en el ejemplo de uso |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos. La intervención del autor no consiste en un fine-tuning clásico sino en una reconfiguración de los pesos existentes: eleva el número de expertos activos por token de 8 a 56 sobre un total de 256 enrutados, lo que multiplica por siete la capacidad activa por forward pass sin añadir parámetros nuevos. Para evitar que el router se sature, el autor incrusta una temperatura alpha de 1.45 directamente en mlp.gate.weight, de modo que los expertos principales dominan la mezcla y los secundarios aportan contexto sin diluir la señal.

Adicionalmente, aplica un alineado de varianza por capa (mean rho de 1.1800) sobre las proyecciones down_proj de los expertos en BF16, con el objetivo de mantener calibradas las magnitudes residuales de los 4 streams de Hyper-Connection. La model card reporta que la NLL de calibración baja de 1,10253 (stock k=8) a 1,06339 con la configuración seleccionada (k=56, alpha=1.45). Sobre esa base se aplica una abliteración "biprojected" que extrae el subespacio de rechazo en los 4 streams y en dos modos de razonamiento (apagado y alto) usando 128 pares de prompts contrastivos en inglés y turco, proyecta las 16 direcciones SVD principales de activaciones harmless antes de una ortogonalización QR de rango 2, y aplica gamma=1.0 en las capas L8 a L33 con un taper de 0.60 en L6, L7 y L34, preservando la norma de Frobenius por experto en FP32 y guardando de nuevo en BF16. No se documentan tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO, porque no las hay: es una transformación de pesos.

## Capacidades

- Generación de texto y razonamiento en inglés y turco, con modo de razonamiento configurable (reasoning_effort apagado o alto) heredado del base.
- Procesamiento image-text-to-text según el pipeline declarado, aunque la model card no detalla la torre visual ni resolución de imagen soportada.
- Capacidad de código y matemáticas reforzada por el incremento de expertos activos, según la justificación del autor (sin benchmarks que lo verifiquen).
- Comportamiento "uncensored" y "abliterated": el autor declara haber eliminado el subespacio de rechazo en los 4 streams de Hyper-Connection.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Etiquetas think: la model card menciona modos de razonamiento, pero no detalla el formato exacto de las etiquetas.

## Casos de uso

- Experimentación con técnicas de upscaling de expertos activos: investigadores pueden reproducir el barrido k x alpha de la model card y medir el impacto real en calidad frente al base k=8, usando la NLL de calibración como métrica de partida.
- Investigación sobre abliteración multi-stream: el modelo sirve como caso de estudio para evaluar si la proyección del subespacio de rechazo en los 4 streams de Hyper-Connection preserva capacidades generales, comparando con el Qwen4-35B-A3B original.
- Evaluación de modelos en turco e inglés: el soporte bilingüe declarado permite probar tareas de generación y razonamiento en ambos idiomas, aunque sin garantías de calidad fuera de esos dos idiomas.
- Prototipado de asistentes conversacionales sin filtros de rechazo: en entornos controlados de investigación donde se necesite estudiar el comportamiento del modelo ante prompts que el base rechazaría, con la advertencia de que la licencia Apache 2.0 no exime de responsabilidad sobre el contenido generado.
- Pruebas de despliegue con llama.cpp: el autor proporciona un comando de llama-server con --jinja, -ngl 99 y --ctx-size 32768, útil para validar el modelo en infraestructura local antes de invertir en GPUs de datacenter.
- Docencia y divulgación técnica: como ejemplo didáctico de cómo se manipulan routers MoE, temperaturas y proyecciones de pesos sin reentrenar, comparando la tabla de calibración con el comportamiento observado.
- Análisis de multimodalidad heredada: si se confirma el pipeline image-text-to-text, podría emplearse para probar si el upscaling de expertos afecta a la alineación visión-lenguaje del base, aunque no hay documentación al respecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una tabla de calibración interna con NLL sobre un conjunto no especificado:

| Configuración | NLL de calibración | Mean rho |
|---|---|---|
| Stock k=8 | 1,10253 | no aplica |
| k=56, alpha=1.45 (seleccionada) | 1,06339 | 1,1800 |
| k=24, alpha=1.00 | 1,05091 | 1,1800 |
| k=32, alpha=1.15 | 1,05185 | 1,1800 |
| k=48, alpha=1.30 | 1,06212 | 1,1800 |

Estos valores son métricas de calibración del propio autor, no benchmarks estándar (MMLU, HumanEval, GSM8K), y no son comparables con resultados publicados de otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB de pesos, por lo que se necesitan al menos 120 GB de VRAM sumando overhead de activaciones y caché KV; no cabe en ninguna GPU consumer.
- VRAM estimada en cuantización Q4_K_M (según el ejemplo del autor): del orden de 30 a 35 GB, viable en una RTX 4090 de 24 GB solo con offloading parcial o en una RTX 5090 de 32 GB con margen ajustado.
- GPU recomendadas: A100 80 GB (una unidad no basta en BF16; se requiere multi-GPU o cuantización), H100 80 GB en par, o configuraciones multi-GPU con NVLink para BF16.
- Cabe en consumer GPU: solo en cuantizaciones agresivas (Q4 o inferiores) y con contexto reducido; en BF16 no.
- Opciones de despliegue: llama.cpp (versión b13032 o superior según el autor, con --jinja y -ngl 99), y previsiblemente vLLM y TGI si soportan la arquitectura qwen4_moe, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponibles. Con 56 expertos activos por token, el coste computacional por forward pass es sustancialmente mayor que el del base con 8 expertos, lo que reduce el throughput esperado.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Veloxy-Qwen4-35B-A9B | 56,8B | 9,05B (10,85B con MTP) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la información | 3B (según nombre) | no disponible | Apache 2.0 (heredada) | Hugging Face, oficial |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de benchmarks ni de otros modelos comparables de la misma categoría, por lo que la comparación cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso real ni validación por parte de la comunidad.
- Ausencia total de benchmarks estándar: la única métrica es la NLL de calibración del propio autor, insuficiente para evaluar calidad en tareas reales.
- El upscaling de expertos activos de 8 a 56 sin reentrenamiento puede degradar la coherencia del router y aumentar el coste computacional sin mejoras proporcionales; el propio barrido muestra que k=24 con alpha=1.00 obtiene mejor NLL (1,05091) que la configuración seleccionada (1,06339).
- La abliteración elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o ilegal; la licencia Apache 2.0 no exime de las obligaciones legales del usuario.
- Idiomas limitados a inglés y turco; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación no cuantificado; al no haber evaluación independiente, no puede descartarse que la manipulación de pesos haya afectado a la fidelidad factual.
- El pipeline image-text-to-text no está respaldado por documentación sobre la torre visual, resolución o alineación multimodal; su funcionamiento real es incierto.
- El repositorio GGUF referenciado en el ejemplo de uso no aparece verificado en la información disponible; el comando de llama.cpp podría no funcionar tal cual.
- La fecha de creación (2026-12-06) y la actualización (2026-12-06) son coherentes entre sí, pero el modelo base Qwen4-35B-A3B no se ha podido verificar en la información proporcionada.
- Tamaño del repo de 113,7 GB: requiere almacenamiento considerable y descarga lenta; además, el total de parámetros (56,8B) no coincide con el nombre comercial (35B), lo que puede confundir en la planificación de recursos.

## Enlaces

- Hugging Face: https://huggingface.co/zveloxy/Veloxy-Qwen4-35B-A9B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GGUF mencionado en el ejemplo de uso: https://huggingface.co/zveloxy/Veloxy-Qwen4-35B-A9B-GGUF (no verificado en la información disponible)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
