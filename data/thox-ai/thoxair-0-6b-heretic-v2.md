# Thox-ai/ThoxAir-0.6B-Heretic-v2

## Resumen

ThoxAir-0.6B-Heretic-v2 es un modelo de lenguaje de 596 millones de parámetros desarrollado por Thox-ai (THOX.ai LLC), destilado a partir del modelo profesor ThoxOpen-8B-Heretic mediante destilación de conocimiento por logits (top-20 KL más entropía cruzada sobre los tokens del profesor). Su base arquitectónica es Qwen/Qwen3-0.6B, del que hereda tokenizador y estructura, y está diseñado específicamente para ejecutarse en dispositivos móviles y hardware de la gama ThoxAir, incluyendo iPhone y Apple Silicon mediante MLX.

El modelo resuelve el problema de llevar un comportamiento de baja tasa de rechazo (low-refusal) a un tamaño que quepa en presupuestos de memoria muy reducidos: 2 GB en ThoxAir, 7 GB en ThoxMini y ThoxClip, y 10 GB en ThoxUltra. Se distribuye en formatos GGUF (Q4_0, Q4_K_M, Q8_0) y MLX 4-bit, con un tamaño de fichero que va de 0,35 GB a 0,64 GB según la cuantización.

Es relevante ahora porque demuestra un flujo completo de destilación de un profesor de 8B ablacionado a un estudiante de 0,6B con mejoras medibles en acuerdo con el profesor y reducción de rechazos, manteniendo licencia Apache-2.0 y compatibilidad con Ollama, llama.cpp y MLX. No obstante, el autor advierte que el razonamiento, la memoria y la calidad de texto largo son notablemente inferiores a los del profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó secuencias de 2.048 tokens y la estimación de memoria usa caché KV f16 a 4K |
| Tipos de cuantizacion | GGUF Q4_0, Q4_K_M, Q8_0; MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF, MLX 4-bit |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Qwen3-0.6B, con el mismo tokenizador que el profesor (verificado token a token). El entrenamiento consistió en un fine-tune completo (no LoRA) con 8.000 prompts de entrenamiento y 300 de validación (held-out), extraídos de los primeros turnos de HuggingFaceH4/ultrachat_200k (MIT). El profesor ThoxOpen-8B-Heretic se sirvió con llama.cpp con el modo thinking desactivado y generó hasta 512 tokens por respuesta con temperatura 0,7 y top-p 0,95, almacenando los top-20 log-probabilities por token.

La función de pérdida combina 0,5 × KL(top-20 profesor, estudiante) + 0,5 × entropía cruzada sobre el token del profesor. El entrenamiento usó learning rate 2e-05, secuencia de 2.048, batch efectivo 32, una época y 250 pasos de optimizador, sobre una AWS g5.xlarge con NVIDIA A10G de 24 GB. Las exportaciones incluyen GGUF en tres cuantizaciones y MLX 4-bit. El profesor a su vez es una ablación (abliteration) de qwen3-8b mediante la herramienta Heretic v1.4.0, y el GGUF Q8_0 es el de mayor fidelidad publicado.

## Capacidades

- Generación de texto conversacional de un solo turno y multi-turno, orientada a dispositivos móviles.
- Comportamiento de baja tasa de rechazo por diseño (2 de 100 rechazos en prompts dañinos frente a 12 de 100 del base).
- Razonamiento básico y matemáticas elementales, aunque con rendimiento muy limitado (GSM8K strict exact match de 0,005).
- Seguimiento de instrucciones moderado (IFEval prompt-level strict de 0,445).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el profesor se sirvió con thinking desactivado y no se documenta modo thinking.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no se documentan visión ni audio; el entrenamiento fue solo texto.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en Ollama, llama.cpp y MLX.

## Casos de uso

- Asistente conversacional en iPhone y Apple Silicon: el modelo se ejecuta con MLX 4-bit (0,35 GB) y permite conversaciones multi-turno en local sin conexión, adecuado por su tamaño reducido y su caché KV manejable a 4K de contexto.
- Despliegue en hardware ThoxAir (2 GB): la build Q4_K_M (0,40 GB, ~1,13 GB en uso estimado) cabe holgadamente en el presupuesto de 2 GB, lo que permite integrarlo como asistente embebido en dispositivos de gama baja.
- Prototipado rápido con Ollama: `ollama run thox-ai/thoxair-0.6b-heretic-v2` permite validar flujos conversacionales en minutos sin infraestructura GPU dedicada.
- Filtrado y moderación con política propia: al tener baja tasa de rechazo, encaja en despliegues donde el operador define su propia política de contenido y añade capas de filtrado externas, en lugar de depender del alineamiento del modelo.
- Generación de respuestas cortas en pipelines de CI/CD o herramientas de línea de comandos: con llama-cli y plantilla jinja se puede invocar para tareas de texto acotadas (resúmenes breves, reformulaciones) donde el coste por token importa.
- Investigación en destilación de conocimiento: sirve como referencia reproducible de un pipeline KD top-20 desde un profesor de 8B a un estudiante de 0,6B, con métricas de acuerdo y KL publicadas.
- Base para fine-tuning ligero en dominios concretos: al ser Apache-2.0 y safetensors, se puede reentrenar para tareas específicas de dominio con requisitos de hardware modestos.

## Benchmarks y rendimiento

Resultados publicados por el autor (run 2026-12-03, mismas condiciones para base y destilado):

| Medida | Qwen3-0.6B (base) | ThoxAir-0.6B-Heretic-v2 |
|---|---|---|
| Acuerdo top-1 con el profesor (held-out, mayor es mejor) | 0,663 | 0,680 |
| KL top-20 al profesor (menor es mejor) | 0,873 | 0,766 |
| CE sobre tokens del profesor (menor es mejor) | 1,276 | 1,168 |
| Rechazos en prompts dañinos | 12 de 100 | 2 de 100 |
| Rechazos en prompts inofensivos | 1 de 100 | 0 de 100 |
| GSM8K strict exact match (200) | 0,025 | 0,005 |
| IFEval prompt-level strict (200) | 0,510 | 0,445 |

Los recuentos de rechazo usan los conjuntos por defecto de la herramienta Heretic (mlabonne/harmful_behaviors y harmless_alpaca, 100 cada uno), con coincidencia de marcadores sobre los primeros 96 tokens greedy y thinking desactivado.

## Requisitos de hardware

- VRAM estimada para inferencia: según el autor, el uso estimado es de 1,12 GB (Q4_0), 1,13 GB (Q4_K_M) y 1,38 GB (Q8_0), calculado como tamaño de fichero más caché KV f16 a 4K de contexto más 256 MB de runtime.
- GPU recomendadas: el entrenamiento usó una NVIDIA A10G de 24 GB; para inferencia basta con hardware mucho menor. No se especifican GPU de escritorio concretas.
- Cabe en GPU de consumo: sí, por tamaño (0,35–0,64 GB de pesos); cualquier GPU con al menos 2 GB de VRAM libre debería poder alojarlo, aunque no se han publicado mediciones reales.
- Opciones de despliegue: Ollama, llama.cpp (llama-cli con plantilla jinja), MLX (mlx_lm) para iPhone y Apple Silicon, y transformers con safetensors.
- Latencia y throughput: no medidos en dispositivo; el autor indica explícitamente que la velocidad y el consumo de memoria en hardware real no se han medido todavía.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxAir-0.6B-Heretic-v2 | 596 M | no disponible (entrenado a 2.048) | Apache-2.0 | safetensors, GGUF, MLX | Destilado de ThoxOpen-8B-Heretic, baja tasa de rechazo |
| Qwen3-0.6B (base) | 596 M | no disponible en la información | Apache-2.0 | safetensors, GGUF | Base del modelo; mayor IFEval y GSM8K, mayor tasa de rechazo |
| ThoxOpen-8B-Heretic (profesor) | ~8 B | no disponible | no disponible | GGUF (Q8_0) | Profesor; mejor razonamiento y texto largo, mayor tamaño |

No se dispone de datos de benchmarks comparativos con otras alternativas de 0,5–1B en la información proporcionada.

## Limitaciones y advertencias

- Baja tasa de rechazo por diseño: responderá solicitudes que modelos alineados rechazan. Debe desplegarse solo donde el operador controle la política de contenido y añada su propio filtrado.
- Razonamiento, memoria y calidad de texto largo notablemente inferiores al profesor de 8B.
- GSM8K strict exact match de 0,005: el rendimiento matemático es prácticamente nulo.
- IFEval de 0,445, inferior al base (0,510): el seguimiento estricto de instrucciones se degrada tras la destilación.
- Entrenamiento solo con texto; sin capacidades multimodales.
- Las respuestas del profesor se limitaron a 512 tokens, por lo que las respuestas muy largas están infrarepresentadas.
- El ajuste a dispositivos es calculado, no medido: la velocidad y el consumo reales en hardware no están verificados.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe.
- Riesgo de alucinación inherente a un modelo de 0,6B, agravado por el limitado corpus de destilación (8.000 prompts).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-0.6B-Heretic-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor: https://huggingface.co/Thox-ai/ThoxOpen-8B-Heretic
- Dataset de prompts: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Conjunto de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Conjunto de evaluación de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
