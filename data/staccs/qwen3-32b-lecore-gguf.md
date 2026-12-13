# staccs/Qwen3-32B-lecore-GGUF

## Resumen

staccs/Qwen3-32B-lecore-GGUF es una redistribución en formato GGUF del modelo Qwen/Qwen3-32B, publicada por el usuario staccs bajo el paraguas de un proyecto experimental denominado "open bake". No se trata de un modelo nuevo entrenado desde cero, sino de una cuantización del checkpoint oficial de Qwen3-32B (32.762.123.264 parámetros) con licencia Apache 2.0. El repositorio incluye dos variantes de cuantización: `lecore-mix` (12,22 GiB de pesos, 14,22 GiB totales) y `Q4_K_M` (18,40 GiB de pesos, 20,40 GiB totales).

La relevancia de esta ficha es doble. Por un lado, ofrece una vía práctica para ejecutar Qwen3-32B en hardware de consumo (tarjetas de 24 GB, equipos Apple de 36 GB y dispositivos con memoria unificada como Strix Halo de 128 GB). Por otro, la model card del autor es explícitamente crítica con sus propias afirmaciones: la "bake" se declara en estado abierto, el circuito anunciado no está demostrado en los pesos y varias filas de la puerta de verificación aparecen como pendientes o fallidas. Cualquier evaluación debe tratar el artefacto como una cuantización de Qwen3-32B, no como un modelo con capacidades adicionales verificadas.

El modelo base Qwen3-32B es un transformer denso de la familia Qwen3, orientado a generación de texto, razonamiento y código, con etiquetas think para modo de razonamiento. Esta redistribución conserva la arquitectura y los pesos del base, pero no incluye plantilla de chat propia ("none upstream" según el autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen3ForCausalLM (model_type: qwen3) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | lecore-mix (12,22 GiB pesos), Q4_K_M (18,40 GiB pesos) |
| Idiomas soportados | en (segun la model card y los tags del repo) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 35,9 GB); el base se distribuye en safetensors |
| Modelo base | Qwen/Qwen3-32B |
| Commit upstream | 9216db5781bf21249d130ec9da846c4624c16137 |
| Plantilla de chat | ninguna upstream (segun el autor) |
| Estado de la "bake" | abierta; circuito no probado en los pesos de este commit |

## Arquitectura y entrenamiento

El artefacto es una cuantización del checkpoint Qwen3-32B, un transformer denso de 32,76 mil millones de parámetros. No hay entrenamiento adicional documentado: el autor indica que la construcción es "none" y que ningún proceso de conversión de esta familia ha superado su puerta de verificación. La model card describe un proyecto de "circuito" (SHA-256, QWork/1, Leanify/1) que supuestamente se incorporaría a los pesos, pero el propio autor retira esas afirmaciones para este commit: la fila `forward-reads-circuit` figura como fallida y no existe un mapa de pesos que respalde la construcción.

En consecuencia, desde el punto de vista técnico, lo que se distribuye es Qwen3-32B cuantizado a GGUF con dos esquemas: un `Q4_K_M` estándar y un `lecore-mix` propietario del autor, cuyo cargador en llama.cpp se declara "no verificado". El autor menciona soporte para llama.cpp en builds HIP, Vulkan y Metal, y trabajo en curso para TensorFold (ROCm, MLX, MPS) mediante pull requests abiertos, sin que se haya generado ningún token desde esos checkpoints según su propia declaración.

## Capacidades

- Generación de texto conversacional y de formato largo, heredada de Qwen3-32B.
- Razonamiento y matemáticas, con etiquetas think para modo de razonamiento del modelo base.
- Generación de código, al ser Qwen3-32B un modelo orientado también a programación.
- Soporte de tool calling en el base Qwen3, aunque la model card de esta redistribución no documenta una plantilla de chat propia ("none upstream").
- Capacidades multilingües del base Qwen3, aunque el repo solo declara `en` como idioma.
- No se documentan capacidades de visión ni audio en esta ficha.
- No se verifican capacidades de agente multi-paso específicas de esta cuantización.

## Casos de uso

- Inferencia local en GPU de consumo: el archivo `Q4_K_M` (20,40 GiB totales) cabe en tarjetas de 24 GB, lo que permite ejecutar un modelo de 32B en un único dispositivo sin infraestructura de servidor.
- Despliegue en equipos Apple Silicon: según la model card, en un Mac de 36 GB la variante `lecore-mix` (14,22 GiB totales) es la que encaja, útil para prototipado y desarrollo offline.
- Estaciones con memoria unificada grande: en un dispositivo Strix Halo de 128 GB ambas variantes caben con margen amplio, lo que permite mantener contexto largo y varios procesos simultáneos.
- Evaluación comparativa de cuantizaciones: el repo publica mediciones propias de MMLU y GSM8K sobre subconjuntos, lo que permite contrastar el efecto de `lecore-mix` frente a `Q4_K_M` en tareas de razonamiento.
- Integración en pipelines con llama.cpp: la CLI `llama-cli -hf staccs/Qwen3-32B-lecore-GGUF` permite incorporar el modelo a scripts de generación por lotes sin servidor dedicado.
- Uso con Ollama o LM Studio: la model card documenta ambos flujos (Modelfile y búsqueda en el navegador de modelos), adecuados para entornos de desarrollo y demos internas.
- Experimentación con tool calling: si se usa el base Qwen3-32B con su plantilla nativa, el modelo puede integrarse en flujos de function calling; esta redistribución no añade plantilla propia.

## Benchmarks y rendimiento

El autor publica resultados propios con lm-eval-harness 0.4.9, ejecutados sobre los pesos enviados desquantizados a bf16 en GPU, con subconjuntos reducidos (MMLU 5-shot sobre las 10 primeras preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los 100 primeros problemas de test, greedy, 320 tokens nuevos, sin plantilla de chat). El propio autor advierte de un ruido de muestreo de ±2–4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 80,0 % | 25,0 % | 44,0 % |
| stock 3-bit affine, group 64 (simulado) | 80,9 % | 83,0 % | 78,0 % |

La diferencia en GSM8K entre ambas filas es muy grande y el autor no la explica; además, la fila de comparación es una simulación, no una ejecución real. No se han publicado resultados de benchmarks del base Qwen3-32B en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: `lecore-mix` requiere unos 14,22 GiB totales; `Q4_K_M`, unos 20,40 GiB totales.
- GPU de 24 GB: ambas variantes caben según la tabla del autor.
- GPU de 36 GB: ambas variantes caben.
- Strix Halo de 128 GB: ambas variantes caben con holgura.
- Consumer GPU: sí, en tarjetas de 24 GB o más; en 16 GB no cabría ninguna de las dos variantes publicadas.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama y LM Studio. TensorFold (ROCm, MLX, MPS) está en desarrollo y sin tokens generados según el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3-32B-lecore-GGUF | 32,76 B | no disponible | Apache 2.0 | GGUF | Cuantización de Qwen3-32B; circuito no verificado |
| Qwen/Qwen3-32B (base) | 32,76 B | no disponible en esta ficha | Apache 2.0 | safetensors | Checkpoint oficial; referencia de calidad |
| Otras cuantizaciones GGUF de Qwen3-32B | 32,76 B | no disponible | Apache 2.0 | GGUF | Alternativas comunitarias con Q4_K_M estándar |

La comparación con alternativas de la misma categoría se limita al base oficial y a otras cuantizaciones GGUF del mismo checkpoint; no se dispone de datos de benchmarks del base en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El autor retira explícitamente las afirmaciones de commits anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1 incrustados en los pesos; la fila `forward-reads-circuit` de su puerta figura como fallida.
- El cargador de la variante `lecore-mix` en llama.cpp se declara "no verificado"; solo `Q4_K_M` cuenta con un camino estándar.
- La model card no incluye plantilla de chat propia ("none upstream"), lo que puede degradar el comportamiento conversacional si se usa sin la plantilla del base.
- Los benchmarks publicados usan subconjuntos reducidos y una fila de comparación simulada; no deben tomarse como evaluación rigurosa del modelo.
- El repo solo declara el idioma inglés; el multilingüismo del base no está verificado en esta cuantización.
- Riesgo de alucinación inherente a los modelos de 32B, no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la falta de verificación del circuito y del cargador `lecore-mix` desaconseja su uso en producción sin pruebas propias.
- El estado "bake open" y la puerta con filas pendientes indican que el artefacto no ha superado las comprobaciones de integridad que el propio autor define.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Pull requests de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
