# Omega-Factory/Qwen3.8-27B-Turbo-GGUF

## Resumen

Qwen3.8-27B-Turbo-GGUF es una compilación cuantizada y estructuralmente podada del modelo denso multimodal Qwen/Qwen3.8-27B, publicada por Omega-Factory. No es un modelo nuevo ni un fine-tuning: es una derivación que reduce el modelo base de 27.320.697.856 a 24.379.416.064 parámetros mediante la poda de capas feed-forward (2,94B parámetros eliminados) y posteriormente lo cuantiza en una escalera de precisión GGUF (Q8_0, Q4_K_M y Q2_K), con calibración imatrix y un proyector visual BF16 separado.

El objetivo es hacer viable en hardware de consumo un modelo que en su forma BF16 ocupa 54,66 GB y requiere ~58 GB de memoria. La variante recomendada Q4_K_M pesa 18,03 GB en disco y se mueve en una banda de referencia de 20-24 GB de VRAM, lo que la sitúa al alcance de GPUs como una RTX 4090 o una RTX 3090. El modelo conserva la ventana de contexto nativa de 262.144 tokens del base y mantiene la capacidad multimodal mediante el mmproj BF16.

La relevancia de esta ficha es doble: por un lado, ofrece una alternativa práctica para desplegar un modelo de ~24B con contexto largo en local; por otro, documenta de forma inusualmente transparente el coste de calidad de cada nivel de cuantización, incluyendo análisis McNemar por ítem. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense Vision-Language Hybrid (Qwen3_5ForConditionalGeneration) |
| Parametros totales | 24.379.416.064 (base original: 27.320.697.856; poda de -10,8%) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | GGUF Q8_0, Q4_K_M (recomendada), Q2_K; proyector visual BF16 (mmproj) |
| Idiomas soportados | en (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj BF16 separado para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3_5, concretamente la clase `Qwen3_5ForConditionalGeneration`, que combina un backbone de lenguaje con un codificador visual para dar soporte multimodal (vision-lenguaje). No es un modelo MoE: todos los parámetros están activos en cada token. La ventana de contexto nativa es de 262.144 tokens.

Omega-Factory no entrena el modelo desde cero ni aplica RLHF o DPO adicional. Su proceso es: (1) poda estructural de capas feed-forward del modelo denso base, eliminando 2,94B parámetros; (2) una fase de "healing" para recuperar calidad tras la poda; (3) cuantización GGUF con calibración imatrix para minimizar la degradación, especialmente en tareas matemáticas donde la v1 sin poda perdía 25,5 puntos en GSM8K a Q4_K_M. La revisión base utilizada es `37561816e66b5b9153b1b64c10968c18c1e6f4a0`. El autor advierte explícitamente que el campo `base_model_relation` del Hub solo admite `adapter`, `finetune`, `merge` o `quantized`, y que ninguno describe una poda, por lo que se usa `quantized` como valor más cercano.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento y matemáticas (evaluado en GSM8K, MATH-500 y ARC-Challenge en la model card).
- Capacidad multimodal vision-lenguaje mediante el proyector `Qwen3.8-27B-Turbo-mmproj-BF16.gguf`, ejecutable con `llama-mtmd-cli`.
- Contexto largo de hasta 262.144 tokens, apto para documentos extensos y conversaciones prolongadas.
- Inferencia local vía llama.cpp, llama-server, llama-cli y Ollama.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Asistente conversacional local: desplegado con `llama-server` en una GPU de 24 GB, gestiona diálogos multi-turno con contexto largo gracias a los 262.144 tokens, sin depender de APIs externas.
- Análisis de documentos extensos: contratos, informes o bases de código de cientos de miles de tokens caben en la ventana de contexto, permitiendo resumir y extraer información en una sola pasada.
- Procesamiento de imágenes con descripción textual: usando el mmproj BF16, el modelo puede responder preguntas sobre capturas, diagramas o documentos escaneados en un flujo local con llama-mtmd-cli.
- Razonamiento matemático asistido: con Q4_K_M mantiene 83,50% en GSM8K y 49,50% en MATH-500, suficiente para tutoría o verificación de cálculos en entornos sin conexión.
- Despliegue en estaciones de trabajo con una sola GPU: la banda de 20-24 GB de VRAM permite ejecutarlo en RTX 4090 o RTX 3090, útil para prototipado e investigación que requiera privacidad de datos.
- Evaluación de trade-offs de cuantización: los datos McNemar por ítem permiten a un equipo decidir entre Q8_0 (casi sin pérdida, 25,92 GB) y Q2_K (14,34 GB, para edge) según su presupuesto de memoria y tolerancia a errores.
- Generación de texto en pipelines de CI o scripts: al ser GGUF y compatible con llama.cpp, se integra en herramientas de línea de comandos para tareas batch de redacción o clasificación.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación paired holdout, N=200 por categoría, 600 prompts totales, seed 42, greedy chat completions vía llama-server contra el baseline BF16):

| Variante | Tamano disco | ARC-MC | GSM8K | MATH-500 | Estado |
|---|---:|---:|---:|---:|---|
| BF16 Base | 54,66 GB | 96,00% | 86,00% | 53,00% | Baseline |
| Q8_0 | 25,92 GB | 93,00% (-3,00 pp) | 82,50% (-3,50 pp) | 54,00% (+1,00 pp) | Casi sin pérdida |
| Q4_K_M (recomendada) | 18,03 GB | 95,50% (-0,50 pp) | 83,50% (-2,50 pp) | 49,50% (-3,50 pp) | Recomendada |
| Q2_K | 14,34 GB | 93,50% (-2,50 pp) | 87,00% (+1,00 pp) | 43,50% (-9,50 pp) | Edge restringido |

El autor advierte que las muestras son pequeñas para producir una declaración de incertidumbre resuelta y que un cambio dentro del intervalo de confianza no es prueba de ausencia de cambio. No se publican resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~20 GB para Q4_K_M (banda de referencia 20-24 GB); ~58 GB para el base BF16; 25,92 GB de disco para Q8_0 y 14,34 GB para Q2_K.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q4_K_M; A100 80 GB o 2x48 GB para el base BF16; GPUs de 16 GB o menos solo con Q2_K y asumiendo la pérdida de MATH-500.
- Cabe en GPU de consumo: sí, Q4_K_M en RTX 4090/3090; Q2_K en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama-mtmd-cli para vision), Ollama (`ollama run hf.co/Omega-Factory/Qwen3.8-27B-Turbo-GGUF`), descarga vía huggingface-cli.
- Latencia y throughput: no disponibles en la información proporcionada. El autor señala que el tamaño del artefacto es uso de disco, no un requisito medido de VRAM, y que la memoria en runtime y la caché KV dependen de arquitectura, backend, batch y longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Qwen3.8-27B-Turbo-GGUF (Q4_K_M) | 24,38B | 262.144 | Apache 2.0 | GGUF | Poda + cuantización; multimodal con mmproj |
| Qwen/Qwen3.8-27B (base BF16) | 27,32B | 262.144 | Apache 2.0 | safetensors | Referencia sin pérdida; ~58 GB de memoria |
| Omega-Factory/Qwen3.8-27B-GGUF (v1) | 27,32B | 262.144 | Apache 2.0 | GGUF | Versión anterior sin poda; perdía 25,5 pp en GSM8K a Q4_K_M |

No se dispone de comparación con modelos de otras familias (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- Es compresión, no mejora: no añade capacidades respecto al base y puede degradar algunas tareas, especialmente matemáticas complejas (MATH-500 cae 3,50 pp en Q4_K_M y 9,50 pp en Q2_K).
- La poda estructural de 2,94B parámetros feed-forward implica una pérdida de capacidad que el healing solo mitiga parcialmente.
- Los benchmarks publicados usan N=200 por categoría, muestra pequeña; el propio autor indica que no permite afirmar ausencia de cambio.
- El modelo solo declara soporte de inglés (`en`); el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a modelos generativos, no cuantificado en la model card.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad tras la poda; conviene validar en el dominio de producción.
- El tamaño del artefacto no equivale a VRAM real; la caché KV con contexto de 262.144 tokens puede exceder con creces la estimación de 20 GB.
- El tag `multimodal` requiere descargar y usar el mmproj BF16 por separado; sin él, el modelo funciona solo como texto.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Qwen3.8-27B-Turbo-GGUF
- Página de release de Omega Factory: https://omega-factory.ai/models/qwen3.8-27b-turbo-gguf-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión anterior (v1): https://huggingface.co/Omega-Factory/Qwen3.8-27B-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
