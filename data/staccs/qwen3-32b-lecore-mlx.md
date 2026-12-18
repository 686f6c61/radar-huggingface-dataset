# staccs/Qwen3-32B-lecore-mlx

## Resumen

`staccs/Qwen3-32B-lecore-mlx` es una cuantización de 3 bits en formato MLX del modelo base `Qwen/Qwen3-32B`, publicada por el usuario `staccs` bajo el marco que el propio autor denomina "open bake". No es un modelo entrenado desde cero ni un ajuste fino: es un checkpoint derivado del Qwen3-32B original, convertido con `mlx_lm.convert` y una política de cuantización por capa (`quant_predicate`) orientada a Apple Silicon.

La relevancia de esta ficha es limitada y conviene ser explícito: el repositorio se presenta como un experimento abierto con verificación incompleta. La propia model card declara que la carga completa con el loader estándar no se ha ejecutado (`stock-loader: pending`), que la comprobación de que el forward pass lee el circuito falla (`forward-reads-circuit: fail`) y que no existen manifiestos de conformidad SHA-256, Leanify ni de invariantes de nodo. El autor retira explícitamente afirmaciones de versiones anteriores de la card.

El interés técnico está en el método de asignación de bits: cuantización afín MLX con grupo de 64, medida de daño por KL entre la distribución fp16 y la cuantizada sobre un mix de calibración, y asignación voraz de bits con histograma final de 177 tensores lineales a 2 bits, 190 a 3 bits y 81 a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia `Qwen3ForCausalLM` (`model_type: qwen3`) |
| Parametros totales | No disponible en la información proporcionada (el recuento del Hub está marcado como no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | MLX 3-bit afín (grupo 64); histograma real de tensores lineales: 2 bits (177), 3 bits (190), 4 bits (81), 8 bits (0); embeddings a 4 bits y `lm_head` a 6 bits |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3 ficheros, 12,10 GiB de pesos; 14,10 GiB totales con overhead |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del Qwen3-32B original: un transformer decoder-only de la familia `Qwen3ForCausalLM`. No hay entrenamiento adicional documentado en esta información; el proceso descrito es exclusivamente de cuantización post-entrenamiento (PTQ).

El procedimiento de cuantización se documenta con detalle y es el principal aporte técnico del repositorio. Primero, cada tensor lineal del decoder se cuantiza de forma aislada con cuantización afín MLX (grupo 64) a 2, 3 y 4 bits, y se mide el daño como divergencia KL entre la distribución fp16 y la cuantizada sobre el siguiente token, usando un conjunto de calibración de 3.066 tokens de WikiText-2 (split de train), 1.022 tokens de código Python y una sonda estructurada propia que cubre prosa, código, SQL y Markdown. Después, los bits se asignan de forma voraz: se parte de 4 bits en todas las capas y se aplica repetidamente la degradación con menor daño medido por byte ahorrado hasta encajar en el presupuesto de tamaño. La conversión se realiza con `mlx_lm.convert` y un `quant_predicate` por capa. El resultado declarado es de 3,173 bits por peso efectivos (bpw), frente a 3,500 del MLX 3-bit estándar con grupo 64.

## Capacidades

- Generación de texto en inglés, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y matemáticas heredados del Qwen3-32B base, aunque las métricas publicadas en esta card son parciales.
- Generación de código: la card reporta perplejidad sobre código Python, lo que indica evaluación en ese dominio, no necesariamente capacidades específicas de tool calling.
- Conversacional multi-turno: el pipeline declarado es `text-generation` y la card incluye etiquetas de conversacional.
- Capacidades de agente, tool calling y function calling: no documentadas en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el repositorio es exclusivamente de texto.
- Modo de razonamiento extendido: no documentado en esta información.

## Casos de uso

- Inferencia local en Apple Silicon: es el caso de uso principal y el único soportado de forma explícita. Con 12,10 GiB de pesos en safetensors MLX, el modelo cabe en Macs de 24 GB, 36 GB y en equipos de 128 GB como Strix Halo, y se ejecuta con `mlx-lm` mediante `mlx_lm.generate`.
- Evaluación de técnicas de cuantización: el repositorio publica perplejidad exacta sobre los pesos enviados, comparada con la referencia bf16 y con el MLX 3-bit estándar, lo que lo convierte en un caso de estudio para quien investiga asignación no uniforme de bits.
- Experimentación con cuantización de precisión mixta: el histograma por capa (2/3/4 bits) y el método de selección voraz sirven como referencia reproducible para diseñar esquemas propios con `quant_predicate`.
- Prototipado de asistentes conversacionales en local: la presencia de plantilla de chat y de un modelo base de 32B permite probar flujos conversacionales sin salida a la nube, siempre que el equipo tenga memoria suficiente.
- Benchmarking de perplejidad en código: la card reporta perplejidad sobre una porción de código Python distinta de la de calibración, útil como punto de comparación para pipelines de evaluación de modelos cuantizados.
- Docencia y divulgación sobre cuantización: el repositorio documenta el procedimiento completo (calibración, métrica de daño, presupuesto de bytes) y es un ejemplo didáctico de PTQ con presupuesto de tamaño.

## Benchmarks y rendimiento

La model card publica perplejidad medida sobre los pesos exactos enviados (tensores MLX dequantizados con `mx.dequantize` y ejecutados en bf16 sobre GPU), con secuencia de 512 tokens:

| Modelo | Tamano (GB, pesos) | bpw | WikiText-2 ppl (32704 tok) | Python-code ppl (8176 tok) |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 9,7287 | 3,5031 |
| Este repo (leCore Unicron mix) | 13,00 | 3,173 | 13,4162 | 4,5586 |
| MLX 3-bit estándar, grupo 64 | 14,33 | 3,500 | 39,0780 | 7,4644 |

Resultados de lm-eval-harness 0.4.9 sobre los pesos enviados dequantizados a bf16:

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 80,0 % | – | – |

Advertencias del propio autor: MMLU se ejecutó sobre las primeras 10 preguntas de cada una de las 57 asignaturas y GSM8K sobre los primeros 100 problemas de test, por lo que cabe esperar un ruido de muestreo de ±2 a ±4 puntos. No se ejecutaron benchmarks de tareas downstream. La perplejidad de contexto corto no predice por sí sola la calidad de salida.

## Requisitos de hardware

- VRAM/memoria unificada: 12,10 GiB de pesos, 14,10 GiB totales según la tabla del autor. Cabe en equipos de 24 GB, 36 GB y 128 GB (Strix Halo) según la propia card.
- GPU recomendadas: Apple Silicon con MLX es el único backend declarado operativo. La card indica que TensorFold (ROCm, MLX, MPS) está "coming", con loaders en pull requests abiertos (#4, #5, #6) y sin que se haya generado ningún token desde ningún checkpoint.
- En un Mac de 36 GB puede ser necesario elevar el límite de memoria cableada de la GPU, por ejemplo con `sudo sysctl iogpu.wired_limit_mb=30000`.
- Opciones de despliegue: `mlx-lm` en Apple Silicon. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta información.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen3-32B-lecore-mlx | No disponible (base Qwen3-32B) | No disponible | WikiText-2 ppl 13,4162; MMLU 80,0 % (subconjunto) | Apache 2.0 | Hugging Face, solo MLX |
| Qwen/Qwen3-32B (bf16) | 32B (base) | No disponible en esta información | WikiText-2 ppl 9,7287 (referencia de la card) | Apache 2.0 | Hugging Face |
| MLX 3-bit estándar de Qwen3-32B | 32B (base) | No disponible | WikiText-2 ppl 39,0780; Python ppl 7,4644 | Apache 2.0 | Conversión local con `mlx_lm.convert` |

La comparación relevante es interna al propio repositorio: frente a la cuantización MLX 3-bit estándar, este checkpoint reduce la perplejidad en WikiText-2 de 39,08 a 13,42 con un tamaño de pesos menor (13,00 GB frente a 14,33 GB), a costa de una asignación no uniforme de bits por capa. Frente a la referencia bf16, la degradación es de 9,73 a 13,42 en WikiText-2 y de 3,50 a 4,56 en código Python.

## Limitaciones y advertencias

- Estado de verificación incompleto: la card declara `stock-loader: pending`, `base-identity: pending`, `forward-reads-circuit: fail`, y ausencia de los manifiestos `SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json` y `NODE-CONFORMANCE.json`. Solo la fila `card` está en `pass`.
- El autor retira explícitamente las afirmaciones de versiones previas de la card sobre circuitos SHA-256, QWork/1 o Leanify/1 presentes en los pesos.
- Existe un fichero `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, lo que introduce ambigüedad sobre el contenido real del repositorio.
- Los benchmarks son subconjuntos pequeños (10 preguntas por asignatura en MMLU, 100 problemas en GSM8K) y el propio autor advierte de ±2 a ±4 puntos de ruido de muestreo.
- No hay benchmarks de tareas downstream; la perplejidad de contexto corto no garantiza calidad en usos reales.
- Idioma: la card declara únicamente inglés. No hay evidencia de rendimiento en castellano.
- Licencia Apache 2.0, permisiva para uso comercial, pero las advertencias anteriores sobre verificación incompleta deberían tenerse en cuenta antes de un despliegue en producción.
- Soporte de backend restringido a MLX en Apple Silicon; los loaders para ROCm y MPS están en pull requests sin validar.
- La cuantización agresiva (177 tensores lineales a 2 bits) implica riesgo de degradación en tareas sensibles a precisión numérica, como matemáticas o código complejo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Pull requests de TensorFold citados en la card: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Enlaces promocionales incluidos en la card (no relacionados con el modelo): https://fullstacc.fun , https://fullstacc.fun/embed , https://fullstacc.fun/stream
- Los resultados de búsqueda web devueltos corresponden a un juego de cartas llamado STACCS y no guardan relación con este modelo; se descartan como fuentes.
