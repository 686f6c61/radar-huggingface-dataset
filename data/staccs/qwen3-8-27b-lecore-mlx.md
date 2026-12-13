# staccs/Qwen3.8-27B-lecore-mlx

## Resumen

Qwen3.8-27B-lecore-mlx es una cuantización del modelo Qwen/Qwen3.8-27B publicada por el usuario staccs en Hugging Face. Se distribuye en formato MLX safetensors para inferencia en Apple Silicon mediante la librería mlx-lm, con un tamaño de pesos de aproximadamente 15,45 GB y 26.895.993.856 parámetros totales según el recuento real de safetensors. La licencia declarada es Apache 2.0 y el único idioma indicado en los metadatos es inglés.

El interés técnico de esta ficha reside en su metodología de cuantización: el autor mide el daño de cada tensor lineal por separado mediante la divergencia KL entre la distribución fp16 y la cuantizada sobre un conjunto de calibración, y asigna bits de forma codiciosa. Sin embargo, la propia model card reconoce que, con el presupuesto de tamaño elegido, el asignador mantuvo todos los tensores lineales a 4 bits, por lo que el resultado práctico es una cuantización uniforme de 4 bits con grupo 64, embeddings a 4 bits y lm_head a 6 bits, y no una mezcla de precisión real.

La model card incluye además secciones de estado ("gate") que declaran fallos en la carga estándar y la ausencia de un mapa de pesos para un checkpoint intermedio, así como la retirada de afirmaciones de versiones anteriores. Estos avisos son relevantes para cualquiera que evalúe el repositorio: conviene tratar el artefacto como una cuantización experimental de Qwen3.8-27B y verificar la carga antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; config declara Qwen3_5ForConditionalGeneration) |
| Parámetros totales | 26.895.993.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | MLX affine 4 bits, grupo 64 (embeddings 4 bits, lm_head 6 bits); el tag del repo indica "3-bit" pero la model card lo corrige a 4 bits uniforme |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3 archivos, ~14,39 GiB de pesos, ~15,45 GB totales |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, de la familia Qwen3.5, con 26,9 mil millones de parámetros. La configuración del repositorio declara la clase Qwen3_5ForConditionalGeneration, mientras que la receta de conversión empleada por el autor nombra Qwen3_5ForCausalLM; esta discrepancia se refleja en el estado "stock-loader: fail" de la tabla de gate de la model card. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovación documentada está en el proceso de cuantización. Cada tensor lineal del decodificador se cuantiza de forma aislada a 2, 3 y 4 bits con grupo 64, y el daño se mide como KL(fp16 || cuantizado) sobre una mezcla de calibración de 3.066 tokens de WikiText-2 de entrenamiento, 1.022 tokens de código Python y una sonda estructurada con prosa, código, SQL y markdown. La asignación de bits es codiciosa: se parte de 4 bits en todos los tensores y se aplica la degradación con menor daño por byte ahorrado hasta ajustar el presupuesto. La conversión se realizó con mlx_lm.convert y un quant_predicate por capa. El histograma de bits de los tensores lineales resultó en 496 tensores a 4 bits y ninguno a 2, 3, 8 o 16 bits.

## Capacidades

- Generación de texto conversacional en inglés, según el pipeline declarado text-generation y la plantilla de chat incluida.
- Razonamiento y matemáticas: los resultados de GSM8K en subconjunto (91,0 % estricto) indican capacidad de resolución de problemas aritméticos de varios pasos.
- Conocimiento general y respuesta a preguntas: MMLU 5-shot del 84,9 % en subconjunto de 10 preguntas por asignatura.
- Generación de código: la model card reporta perplejidad sobre código Python y usa código en la calibración, aunque no se publican resultados de HumanEval ni de otras pruebas de código.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el formato MLX y los ~15,45 GB de pesos permiten ejecutar el modelo con mlx-lm en equipos de 24 GB o más de memoria unificada, útil para prototipado y experimentación sin GPU dedicada.
- Evaluación de técnicas de cuantización: el repositorio documenta la metodología de asignación de bits y las métricas de perplejidad, por lo que sirve como referencia para comparar cuantizaciones uniformes frente a mixtas sobre el mismo modelo base.
- Generación de texto en inglés con contexto conversacional: la plantilla de chat incluida permite desplegar asistentes de texto en inglés para tareas de redacción y resumen, siempre que se valide la calidad tras la cuantización.
- Resolución de problemas matemáticos de varios pasos: el rendimiento en GSM8K en subconjunto sugiere uso en asistentes educativos o de cálculo, con verificación humana de los resultados.
- Respuesta a preguntas sobre conocimiento general: el resultado de MMLU permite emplearlo en sistemas de FAQ o consulta documental en inglés, con control de alucinaciones.
- Análisis y generación de código Python: la perplejidad medida sobre código (2,7038 en la versión cuantizada) respalda su uso como asistente de programación en entornos locales, aunque sin datos de benchmarks específicos de código.
- Investigación sobre cuantización en MLX: el desglose de archivos, el histograma de bits y las métricas de perplejidad facilitan reproducir experimentos de compresión en Apple Silicon.

## Benchmarks y rendimiento

Resultados de perplejidad sobre los pesos enviados, desquantizados a bf16 en GPU (WikiText-2 test, 32.704 tokens; código Python, 8.176 tokens; secuencia 512):

| Modelo | Tamaño (GB, pesos) | bpw | WikiText-2 ppl | Python ppl |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 7,8880 | 2,5651 |
| Este repo (leCore Unicron mix) | 15,45 | 4,595 | 8,1249 | 2,7038 |
| MLX 3 bits estándar, grupo 64 | 11,77 | 3,500 | 9,2464 | 3,5006 |

Resultados de lm-eval-harness 0.4.9 sobre los pesos enviados desquantizados a bf16 (MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 asignaturas; GSM8K 5-shot sobre los primeros 100 problemas de test, greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de ±2–4 puntos:

| Modelo | MMLU (5-shot) | GSM8K estricto | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 84,9 % | 91,0 % | 89,0 % |
| MLX 3 bits estándar, grupo 64 (simulado) | 81,4 % | 60,0 % | 62,0 % |

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~15,45 GB de pesos más overhead de KV cache; la model card indica que encaja en equipos de 24 GB, 36 GB y 128 GB (Strix Halo).
- GPU recomendadas: Apple Silicon con MLX (M1/M2/M3/M4 y variantes Pro/Max/Ultra). No se documenta soporte para A100, H100 ni RTX 4090 en este formato.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 24 GB o superior; en un Mac de 36 GB puede requerir elevar el límite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=30000`.
- Opciones de despliegue: mlx-lm en Apple Silicon. Los loaders para TensorFold (ROCm, MLX, MPS) están en PRs abiertos y, según la model card, todavía no se ha generado ningún token desde esos checkpoints. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | MMLU (subconjunto) | GSM8K estricto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| staccs/Qwen3.8-27B-lecore-mlx | 26,9 B | no disponible | MLX 4 bits, grupo 64 | 84,9 % | 91,0 % | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3.8-27B (base bf16) | 26,9 B | no disponible | bf16 | no disponible | no disponible | Apache 2.0 (según repo derivado) | Hugging Face |
| MLX 3 bits estándar, grupo 64 (simulado) | 26,9 B | no disponible | MLX 3 bits | 81,4 % | 60,0 % | – | Referencia de comparación |

No se dispone de datos de benchmarks del modelo base en la información proporcionada, por lo que la comparación con alternativas de la misma categoría queda limitada a las variantes de cuantización reportadas por el autor.

## Limitaciones y advertencias

- La model card declara el estado "stock-loader: fail" porque la configuración declara Qwen3_5ForConditionalGeneration mientras la receta nombra Qwen3_5ForCausalLM; la carga con el cargador estándar puede fallar.
- El estado "base-identity" está pendiente: el checkpoint upstream es solo metadatos remotos y no hay bytes locales para comparar, por lo que no se verifica la identidad con el modelo base.
- El estado "forward-reads-circuit" falla: el checkpoint intermedio no tiene mapa de pesos y una construcción que no produjo tensores no puede validarse.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre; la model card retira las afirmaciones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 en los pesos.
- Aunque el tag del repositorio indica "3-bit", la model card corrige que la exportación es uniforme de 4 bits con grupo 64; la línea base justa es MLX 4 bits estándar, no 3 bits.
- Los benchmarks se han medido sobre subconjuntos (10 preguntas por asignatura en MMLU, 100 problemas en GSM8K), con ruido de muestreo estimado de ±2–4 puntos; no deben extrapolarse como resultados completos.
- La perplejidad de contexto corto no garantiza la calidad en contextos largos ni en usos específicos; se recomienda validar las salidas en el caso de uso propio.
- Idioma limitado al inglés según los metadatos; no se documentan capacidades multilingües.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser una cuantización de un modelo base, hereda los sesgos del modelo original.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias de estado del repositorio y la falta de verificación de identidad con el modelo base desaconsejan su uso en producción sin una validación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.8-27B-lecore-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
