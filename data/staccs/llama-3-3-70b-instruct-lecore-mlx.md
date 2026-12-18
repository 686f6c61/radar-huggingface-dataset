# staccs/Llama-3.3-70B-Instruct-lecore-mlx

## Resumen

`staccs/Llama-3.3-70B-Instruct-lecore-mlx` es una cuantización de 3 bits en formato MLX del modelo `meta-llama/Llama-3.3-70B-Instruct` de Meta, publicada por el usuario `staccs`. No es un modelo nuevo: es un checkpoint derivado del Llama 3.3 70B Instruct original, convertido con `mlx_lm.convert` y una asignación de bits por capa basada en la degradación medida en perplejidad (KL entre la distribución fp16 y la cuantizada) sobre una mezcla de calibración con texto de WikiText-2, código Python y sondas estructuradas (prosa, código, SQL, markdown).

El interés de esta publicación es técnico: documenta una estrategia de cuantización mixta (mayoría de tensores lineales a 2 y 3 bits, embeddings a 4 bits, `lm_head` a 6 bits, grupo 64) que reduce el peso a 26,79 GB frente a los 30,87 GB de una cuantización MLX 3-bit estándar, a costa de una perplejidad algo mayor en WikiText-2 (10,30 frente a 9,44). El modelo está pensado para ejecutarse con `mlx-lm` en Apple Silicon, no en GPUs NVIDIA ni en servidores x86 convencionales.

La model card incluye además afirmaciones y secciones de un proyecto personal ("open bake", "circuits", "TensorFold", "Qwencoin", "Leanify") cuyas verificaciones figuran como pendientes (`pending`) y cuyos resultados previos el propio autor retira para este commit. Conviene tratar esas partes como no verificadas y centrarse en los datos medidos que sí se reportan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.3), cuantizado en MLX |
| Parametros totales | 70B (modelo base; el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de uso usa `--max-kv-size 8192`) |
| Tipos de cuantizacion | MLX 3-bit affine, "lecore" (mezcla por capa: 2, 3, 4, 6 y 8 bits; grupo 64) |
| Idiomas soportados | inglés (`en` según la model card) |
| Licencia | llama3.3 |
| Formato de pesos | safetensors (MLX), 6 shards, 26,79 GB totales |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.3 70B Instruct, un transformer decoder-only denso de 70.000 millones de parámetros entrenado por Meta con datos multilingües (aunque esta publicación declara solo inglés) y ajustado con instrucciones y preferencias. La model card de esta publicación no aporta detalles sobre el entrenamiento original: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. Toda esa información corresponde a la documentación oficial de `meta-llama/Llama-3.3-70B-Instruct`, no a este repositorio.

La innovación de esta publicación está en la cuantización. Cada tensor lineal del decoder se cuantizó de forma aislada con MLX affine (grupo 64) a 2, 3 y 4 bits, y se midió el daño como KL(fp16 || cuantizado) sobre una mezcla de calibración de 3.066 tokens de WikiText-2 (train), 1.022 tokens de código Python y sondas estructuradas. Después se asignaron bits de forma voraz: se parte de 4 bits en todo y se aplica repetidamente la degradación con menor daño por byte ahorrado hasta encajar en el presupuesto de tamaño. El histograma final de tensores lineales es `{2: 274, 3: 195, 4: 90, 8: 1, 16: 0}`, con embeddings a 4 bits y `lm_head` a 6 bits. La conversión se hizo con `mlx_lm.convert` y un `quant_predicate` por capa. El repo incluye además un archivo `model-qwencoin-circuits.safetensors` sin manifiesto asociado y sin verificación.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Llama 3.3 70B Instruct.
- Razonamiento y matemáticas: la model card reporta GSM8K 5-shot con 82,0 % estricto y 84,0 % flexible sobre los primeros 100 problemas de test (subconjunto, con ruido de muestreo de ±2–4 puntos).
- Conocimiento general: MMLU 5-shot de 72,6 % sobre las primeras 10 preguntas de cada una de las 57 asignaturas (subconjunto).
- Generación de código: se reporta perplejidad en código Python (4,98 frente a 2,38 del bf16 de referencia), aunque no se ejecutaron benchmarks de código como HumanEval.
- Tool calling y function calling: no disponible en la información proporcionada; el modelo base Llama 3.3 Instruct los soporta, pero esta cuantización no documenta pruebas al respecto.
- Soporte de agentes y razonamiento multi-paso: no verificado en esta publicación.
- Capacidades multilingües: limitadas al inglés según la model card (`language: en`).
- Modo thinking o vision: no disponible; es un modelo solo de texto.

## Casos de uso

- Ejecución local en Apple Silicon: el caso principal es correr un modelo de 70B en un Mac con 36 GB o más de memoria unificada usando `mlx-lm`, algo inviable con pesos en bf16 (unos 140 GB). El ejemplo de la model card usa `mlx_lm.generate` con `--max-kv-size 8192` y requiere subir el límite de memoria cableada de la GPU (`sudo sysctl iogpu.wired_limit_mb=30000` en un Mac de 36 GB).
- Prototipado de asistentes conversacionales en local: con 72,6 % en MMLU (subconjunto) y 82 % en GSM8K (subconjunto), el modelo es utilizable para tareas de pregunta-respuesta y asistencia general en inglés sin depender de la nube, siempre que se acepte la degradación de la cuantización a 3 bits.
- Evaluación de técnicas de cuantización: el repositorio sirve como caso de estudio reproducible de asignación de bits por capa guiada por KL, con perplejidades medidas sobre WikiText-2 test y código Python, útil para investigadores que comparan esquemas de cuantización mixta.
- Generación de código asistida en local: la perplejidad en código Python se mantiene en 4,98 frente a 2,38 en bf16; es aceptable para autocompletado y borradores, pero conviene validar la salida antes de llevarla a producción.
- Razonamiento matemático de apoyo: GSM8K 5-shot con 82 % estricto permite usarlo para resolver problemas aritméticos de varios pasos en un entorno sin conexión.
- Docencia y experimentación con modelos grandes: permite a estudiantes e investigadores inspeccionar pesos cuantizados de un 70B en hardware de consumo Apple, con los archivos shardeados y el tokenizador incluidos en el repo.
- No es adecuado para despliegue en servidores NVIDIA: el formato es MLX y la model card indica que los loaders para ROCm, MLX y MPS de "TensorFold" están en PRs abiertos y que aún no se ha generado ningún token desde esos checkpoints.

## Benchmarks y rendimiento

Datos medidos por el autor sobre los pesos publicados (decuantizados a bf16 en GPU), con `lm-eval-harness 0.4.9`. MMLU y GSM8K se evaluaron sobre subconjuntos (10 preguntas por asignatura y 100 problemas de test, respectivamente), por lo que el autor advierte de un ruido de muestreo de ±2–4 puntos.

| Modelo | MMLU (5-shot) | GSM8K estricto | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 72,6 % | 82,0 % | 84,0 % |
| MLX 3-bit affine estándar, grupo 64 (simulado) | 24,2 % | 0,0 % | 0,0 % |

Perplejidad en contexto corto (secuencia 512), calculada sobre los pesos exactos publicados:

| Modelo | Tamaño (GB, pesos) | bpw | WikiText-2 ppl (32.704 tok) | Código Python ppl (8.176 tok) |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 5,4322 | 2,3760 |
| Este repo (leCore Unicron mix) | 26,79 | 3,038 | 10,3008 | 4,9791 |
| MLX 3-bit estándar, grupo 64 | 30,87 | 3,500 | 9,4365 | 4,3447 |

El autor no ejecutó benchmarks de tareas downstream (HumanEval, MBPP, etc.) y advierte de que la perplejidad en contexto corto no predice del todo la calidad de salida.

## Requisitos de hardware

- VRAM/memoria: pesos de 26,79 GB en 6 shards; la model card indica 27,45 GB totales incluyendo el resto de archivos. En un Mac de 24 GB no cabe; en uno de 36 GB sí, subiendo el límite de memoria cableada de la GPU; en un Strix Halo de 128 GB también.
- GPU recomendadas: Apple Silicon con memoria unificada (Mac de 36 GB o más). No se documenta soporte para A100, H100 ni RTX 4090: el formato es MLX y los loaders para ROCm/MPS están en PRs abiertos sin probar.
- Cabe en GPU de consumo: solo en Apple Silicon de gama alta (36 GB o más). No cabe en RTX 4090 (24 GB) ni en GPUs NVIDIA de 24 GB.
- Opciones de despliegue: `mlx-lm` en Apple Silicon (único soportado según la model card). vLLM, llama.cpp, Ollama y TGI no se mencionan como compatibles con este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Llama-3.3-70B-Instruct-lecore-mlx) | 70B, 3 bits MLX | no disponible | MMLU 72,6 % (subconjunto), GSM8K 82 % (subconjunto), ppl WikiText-2 10,30 | llama3.3 | Hugging Face, solo MLX |
| meta-llama/Llama-3.3-70B-Instruct (bf16) | 70B | no disponible en esta ficha | ppl WikiText-2 5,43 (referencia en la propia model card) | llama3.3 | Hugging Face, repo con acceso restringido (gated) |
| MLX 3-bit estándar, grupo 64 (simulado) | 70B, 3 bits MLX | no disponible | ppl WikiText-2 9,44; MMLU 24,2 % (simulado) | llama3.3 | no disponible como repo concreto |
| Otros modelos de 70B de la familia Llama 3.x | 70B | no disponible en esta ficha | no disponible en esta ficha | llama3.x | Hugging Face |

La comparación con el bf16 de referencia muestra el coste de la cuantización: la perplejidad en WikiText-2 casi se duplica (10,30 frente a 5,43) y la de código pasa de 2,38 a 4,98. Frente a la cuantización 3-bit estándar, este repo ocupa unos 4 GB menos (26,79 frente a 30,87 GB) a cambio de una perplejidad algo peor (10,30 frente a 9,44), aunque la comparación de MMLU con la versión estándar simulada (72,6 % frente a 24,2 %) sugiere que la asignación mixta preserva mucho mejor las capacidades de razonamiento.

## Limitaciones y advertencias

- Solo inglés según la model card (`language: en`); no se garantiza calidad en castellano ni en otros idiomas.
- La cuantización a 2–3 bits degrada la calidad: la perplejidad en WikiText-2 es de 10,30 frente a 5,43 en bf16, y la de código Python de 4,98 frente a 2,38. Riesgo de alucinación y errores factuales mayor que en el modelo original.
- Los resultados de MMLU y GSM8K son sobre subconjuntos (10 preguntas por asignatura y 100 problemas), con ruido de ±2–4 puntos; no equivalen a las cifras oficiales de Llama 3.3 70B Instruct.
- La model card contiene secciones de un proyecto personal ("open bake", "circuits", "Qwencoin", "Leanify", "TensorFold") con verificaciones en estado `pending` (por ejemplo, `stock-loader` y `base-identity` fallan con GatedRepoError 403 al intentar acceder al repo base). El propio autor retira afirmaciones previas sobre circuitos en los pesos. No hay evidencia de que esas afirmaciones sean ciertas.
- El archivo `model-qwencoin-circuits.safetensors` se incluye sin manifiesto que lo cubra; su función no está documentada.
- Compatibilidad limitada: solo `mlx-lm` en Apple Silicon. Los loaders para ROCm y MPS están en PRs abiertos y no se ha generado ningún token desde esos checkpoints.
- Licencia `llama3.3`: impone restricciones de uso comercial y requiere aceptar los términos de la licencia de Llama 3.3 de Meta; además, el modelo base es un repo con acceso restringido (gated), por lo que la redistribución de derivados debe revisarse con cuidado.
- En un Mac de 36 GB es necesario ajustar `iogpu.wired_limit_mb`; sin ello la carga puede fallar.
- No se han ejecutado benchmarks de tareas downstream (código, razonamiento largo, tool calling); no hay datos de latencia ni throughput.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-mlx
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- PRs de TensorFold mencionados en la model card: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Enlace promocional incluido en la model card (no relacionado con el modelo): https://fullstacc.fun
- Nota: las búsquedas web sobre "staccs" devuelven resultados de un juego de cartas homónimo (BoardGameGeek, STICCY, Amazon), sin relación con este modelo.
