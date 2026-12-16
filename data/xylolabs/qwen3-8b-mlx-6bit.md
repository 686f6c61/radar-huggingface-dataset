# Xylolabs/Qwen3-8B-MLX-6bit

## Resumen

Xylolabs/Qwen3-8B-MLX-6bit es una version cuantizada a 6 bits en formato MLX affine del modelo Qwen3-8B de Alibaba Qwen, preparada por Xylolabs para su ejecucion en Apple Silicon. El modelo base es un transformer denso de 8.200 millones de parametros (6.950 millones sin embeddings) con 36 capas y atencion GQA (32 cabezas de consulta y 8 de clave-valor), disenado para generacion de texto, razonamiento, codigo y tareas de agente.

La cuantizacion se ha realizado con OBS/GPTQ sobre el commit fijado `b968826d9c46` del modelo original, con un peso medio de 6,50 bits por peso y un tamano de 6,655 GB. El modelo conserva la longitud de contexto nativa de 32.768 tokens del Qwen3-8B y la posibilidad de ampliarla a 131.072 tokens mediante YaRN. La licencia Apache 2.0 del modelo base se mantiene.

Su relevancia radica en que permite ejecutar un modelo de 8B con calidad cercana a BF16 (divergencia KL de 0,002370 en WikiText-2 y 97,91 % de acuerdo top-1) en equipos con memoria unificada de Apple Silicon, donde el formato MLX y el soporte nativo de `mlx-lm` ofrecen un rendimiento optimizado frente a otras rutas de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con GQA (32 cabezas Q, 8 KV), 36 capas |
| Parametros totales | 8,2B (6,95B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | 6 bits MLX affine (group size 64) con OBS/GPTQ; embeddings y LM head en 8 bits; RMSNorms en BF16 |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), dos ficheros: `model-00001-of-00002.safetensors` y `model-00002-of-00002.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer causal denso de 36 capas con atencion por consultas agrupadas (GQA), 32 cabezas de consulta y 8 de clave-valor, y 8,2B de parametros totales (6,95B sin contar embeddings). El entrenamiento del modelo original incluye fases de preentrenamiento y postentrenamiento con alineacion de preferencias humanas, segun la model card de Qwen.

La version de Xylolabs aplica una cuantizacion post-entrenamiento con OBS/GPTQ a 6 bits affine con tamano de grupo 64 sobre las proyecciones de atencion y MLP, manteniendo los embeddings y la LM head en 8 bits affine y los RMSNorms en BF16. El resultado pesa 6,655 GB (6,50 bits por peso). La model card reporta divergencia KL y acuerdo top-1 frente al BF16 original, lo que permite evaluar la perdida de calidad de forma cuantitativa.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento en modo thinking y modo no-thinking conmutables dentro del mismo modelo (etiquetas think).
- Generacion de codigo, matematicas y razonamiento logico de sentido comun.
- Soporte de tool calling y function calling en ambos modos.
- Capacidades de agente y razonamiento multi-paso.
- Multilingue: mas de 100 idiomas y dialectos, con instrucciones y traduccion.
- Alineacion con preferencias humanas orientada a escritura creativa, role-playing y dialogos multi-turno.
- No incluye vision ni audio (modelo exclusivamente de texto).

## Casos de uso

- Asistente local en Mac con Apple Silicon: el formato MLX y el peso de 6,655 GB permiten ejecutar el modelo con `mlx-lm` en equipos con memoria unificada de 16 GB o superior, sin depender de la nube.
- Generacion de codigo en pipelines de desarrollo: el soporte de tool calling y modo thinking permite integrarlo en flujos de autocompletado, revision de codigo o generacion de tests dentro de herramientas locales.
- Atencion al cliente automatizada: la ventana nativa de 32.768 tokens (ampliable a 131.072 con YaRN) permite mantener conversaciones multi-turno con historial extenso y contexto documental.
- Agentes autonomos con herramientas: el modelo puede planificar y ejecutar tareas multi-paso invocando APIs externas mediante function calling, tanto en modo thinking como directo.
- Analisis y resumen de documentos largos: con YaRN a 131.072 tokens se pueden procesar informes, contratos o articulos extensos en una sola pasada.
- Traduccion y asistencia multilingue: el soporte de mas de 100 idiomas lo hace adecuado para herramientas de traduccion o atencion en varios idiomas en local.
- Prototipado e investigacion en entornos sin GPU: al ejecutarse sobre MLX en Apple Silicon, sirve para experimentar con Qwen3-8B sin infraestructura CUDA.

## Benchmarks y rendimiento

La model card de la version cuantizada reporta metricas de fidelidad frente al modelo BF16 original (KL divergence, menor es mejor, y acuerdo top-1), no benchmarks de tareas estandar:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,703 | 0,000602 | 98,82 | 0,000502 | 99,06 | 5/7 |
| Xylolabs MLX 6-bit | 6,655 | 0,002370 | 97,91 | 0,001966 | 98,27 | 6/7 |
| Xylolabs MLX 4-bit | 4,717 | 0,051408 | 89,49 | 0,041108 | 91,87 | 6/7 |
| Xylolabs MLX 3-bit | 4,419 | 0,115225 | 86,42 | 0,096281 | 87,94 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta version cuantizada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 6,655 GB de pesos en 6 bits, mas overhead de contexto y runtime; en la practica se recomienda al menos 8-10 GB de memoria unificada.
- Plataforma objetivo: Apple Silicon (MLX). No es un formato para GPU NVIDIA/AMD sin conversion previa.
- Cabe en equipos consumer Apple con 16 GB de memoria unificada (M1/M2/M3/M4 y variantes Pro/Max); con 8 GB es ajustado y puede requerir reducir contexto.
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX para LLM); el modelo no esta pensado para vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-6bit | 8,2B (denso) | 32.768 (131.072 con YaRN) | MLX 6-bit, Apple Silicon | Apache 2.0 | KL 0,002370 en WikiText-2 |
| Xylolabs/Qwen3-8B-MLX-8bit | 8,2B (denso) | 32.768 (131.072 con YaRN) | MLX 8-bit, Apple Silicon | Apache 2.0 | 8,703 GB, KL 0,000602 |
| Xylolabs/Qwen3-8B-MLX-4bit | 8,2B (denso) | 32.768 (131.072 con YaRN) | MLX 4-bit, Apple Silicon | Apache 2.0 | 4,717 GB, KL 0,051408 |
| Qwen/Qwen3-8B (BF16) | 8,2B (denso) | 32.768 (131.072 con YaRN) | Safetensors BF16, multiplataforma | Apache 2.0 | Modelo base de referencia |

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una perdida medible de fidelidad respecto al BF16 (KL 0,002370 frente a 0,000602 en 8 bits); en tareas sensibles conviene validar con el 8-bit o el original.
- Riesgo de alucinacion inherente a los modelos de 8B; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- El formato MLX solo es directamente utilizable en Apple Silicon; para otras plataformas hay que usar el modelo base o convertir los pesos.
- La longitud de contexto ampliada a 131.072 tokens requiere activar YaRN y aumenta el consumo de memoria y la latencia.
- La model card de la version cuantizada no detalla sesgos conocidos ni composicion del dataset de entrenamiento; hay que remitirse a la documentacion de Qwen3-8B.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de licencia.
- El recuento de parametros del repositorio figura como no verificado; no debe inferirse el tamano a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variantes MLX de Xylolabs:
  - https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
  - https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
  - https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Referencia BENCHMARKS.md del repo (citada en la model card): no disponible como enlace directo en la informacion proporcionada.
