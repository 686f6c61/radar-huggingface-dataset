# Theunixroot/Qwen3.5-2B-KLQAT-PQ2_0

## Resumen

Qwen3.5-2B-KLQAT-PQ2_0 es una cuantización ternaria del modelo Qwen/Qwen3.5-2B, publicada por el usuario Theunixroot como artefacto de investigación. El autor lo describe explícitamente como un proyecto de aprendizaje, no como un modelo de producción. Los pesos se reducen a valores ternarios {-1, 0, +1} con una escala fp16 por cada 128 pesos, lo que resulta en 2,125 bits por peso y un fichero GGUF de 493,3 MiB. El modelo base cuenta con 1.881.825.088 parámetros.

La relevancia de esta ficha es metodológica: documenta una receta completa de cuantización extrema que combina una rotación de Hadamard por bloques de 512, una inicialización ternaria con GPTQ (receta "N3A-1") y un entrenamiento consciente de la cuantización por divergencia KL (KL-QAT) contra el profesor F16 congelado. El autor compara sus resultados con el modelo ternario público de referencia del mismo tamaño, Ternary-Bonsai-2-2B, y reconoce que queda por detrás.

El modelo hereda la arquitectura y licencia Apache-2.0 de Qwen3.5-2B, pero solo declara soporte para inglés. No se han publicado evaluaciones en tareas downstream (GSM8K, MMLU, IFEval), ni en contextos largos, ni en uso de herramientas: las únicas métricas disponibles son perplejidad y divergencia KL sobre WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.5-2B (detalles de arquitectura no disponibles en la información proporcionada); incluye tensores SSM (ssm_alpha, ssm_beta) según la receta de cuantización |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como especificación oficial; el autor solo ha validado hasta 2.048 tokens (`-c 2048`) |
| Tipos de cuantizacion | Ternaria PQ2_0: pesos en {-1, 0, +1} con una escala fp16 por cada 128 pesos (2,125 bits por peso); ssm_alpha y ssm_beta en F32; token embedding también en PQ2_0; salida atada (tied_output) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: PQ2_0 de 493,3 MiB y F16 rotado de 3,52 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B y aplica un pipeline de cuantización en tres fases. Primero, se pliega una rotación de Hadamard por bloques de 512 con signos explícitos (implementación `prism.hadamard` v2) dentro de los pesos. Segundo, se realiza una inicialización ternaria con GPTQ siguiendo la receta "N3A-1". Tercero, se ejecuta un entrenamiento consciente de la cuantización con pérdida de divergencia KL (KL-QAT) contra el profesor F16 congelado durante 427 pasos.

El entrenamiento usa un estimador straight-through con la rejilla exacta de PQ2_0, pesos latentes en bf16, Adam en fp32 y tasas de aprendizaje diferenciadas (latentes 5e-5, escalas 1e-4, normas 1e-5, SSM 1e-5), con 20 pasos de calentamiento y recorte de gradiente a 1,0. La pérdida combina 0,85 × T² × KL(profesor || estudiante) + 0,15 × entropía cruzada, con temperatura 2. El lote es de 427 pasos × 32 filas × 2.048 tokens, aproximadamente 28 millones de tokens, con semilla 1234.

Los datos de entrenamiento (27,99 millones de tokens) son una mezcla equitativa de cuatro dominios, deduplicada contra los conjuntos de evaluación y fuera de distribución: `HuggingFaceFW/fineweb-edu` (ODC-By), `codeparrot/github-code-clean` (Apache-2.0, filtrado a licencias permisivas), `HuggingFaceTB/smoltalk` (Apache-2.0) y `nvidia/OpenMathReasoning` (CC-BY-4.0). El cómputo total fue de 6.716 segundos en una H100 de 80 GB, con un coste aproximado de 5,5 euros. Como innovación destacable, el autor verifica que la conversión del GGUF F16 rotado al PQ2_0 es exacta: 14.688.256 grupos, 0 con fuga y diferencia máxima de ida y vuelta de 0,0.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-2B.
- Razonamiento y matemáticas: el conjunto de entrenamiento incluye OpenMathReasoning, aunque no se han medido tareas de matemáticas.
- Generación de código: el entrenamiento incluye código de GitHub filtrado a licencias permisivas, sin evaluación posterior.
- Plantilla de chat y marcadores de razonamiento propios de Qwen3.5 (etiquetas think), según indica el autor.
- Inferencia local en GPUs muy pequeñas gracias al tamaño reducido del fichero (493,3 MiB).
- No se ha evaluado el soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni contextos largos.

## Casos de uso

- Investigación sobre cuantización extrema: sirve como referencia reproducible de una receta ternaria completa (Hadamard + GPTQ + KL-QAT) con comandos, hiperparámetros y métricas publicadas para replicar o comparar variantes.
- Docencia sobre entrenamiento consciente de la cuantización: el par de ficheros (F16 rotado y PQ2_0) permite ilustrar la rejilla ternaria exacta y verificar la conversión sin pérdida con `llama-quantize`.
- Inferencia en hardware muy limitado: con 493,3 MiB cabe holgadamente en GPUs de 2 GB como la GTX 1050, donde el autor mide 59,8 tokens/s con el modelo completo en GPU, adecuado para prototipos locales sin conexión.
- Pruebas de pipelines de llama.cpp con kernels personalizados: requiere los forks de PrismML o TheUnixRoot, por lo que es útil para validar compilaciones CMake y kernels CUDA `sm_61` en GPUs Pascal.
- Generación de texto de baja criticidad en inglés: respuestas conversacionales breves donde un modelo de 493 MiB y licencia Apache-2.0 es suficiente y el coste de error es bajo.
- Comparación de metodologías de cuantización: el autor publica PPL, KLD y coincidencia top-1 frente a Ternary-Bonsai-2-2B, lo que permite contrastar recetas en igualdad de tamaño y velocidad.

## Benchmarks y rendimiento

Mediciones del autor sobre WikiText-2 test, 32 fragmentos de 512 tokens. El error estándar de la perplejidad a 32 fragmentos es de aproximadamente ±0,7 a ±0,8. La referencia de KLD y coincidencia top-1 es el Qwen3.5-2B F16 (PPL 10,65 en los mismos fragmentos).

| Modelo (PQ2_0, 493,3 MiB) | PPL | KLD media | Mismo token top-1 | tg128 en GTX 1050 |
|---|---:|---:|---:|---:|
| Qwen3.5-2B F16 (referencia) | 10,65 | 0 | 100 % | no disponible |
| Punto de partida: Hadamard + GPTQ ternario sin entrenamiento ("N3A-1") | 40,59 | 1,294 | 50,9 % | 59,9 tok/s |
| Este modelo (KL-QAT, 427 pasos) | 23,23 | 0,783 | 61,3 % | 59,8 tok/s |
| prism-ml/Ternary-Bonsai-2-2B (ternario público del mismo tamaño) | 20,11 | 0,521 | 66,8 % | 59,7 tok/s |

El autor señala que una primera ejecución detenida en el paso 300 obtuvo prácticamente el mismo resultado (PPL 23,23, KLD 0,786), por lo que los últimos 127 pasos no aportaron mejora en esta métrica. La comprobación de generación corta (10 prompts fijos, greedy, 128 tokens) dio 0/10 respuestas vacías, pero el propio autor la califica de prueba de humo, no de benchmark de calidad. No se han evaluado GSM8K, IFEval, MMLU, texto no inglés, contextos superiores a 2k ni uso de herramientas.

## Requisitos de hardware

- VRAM estimada: el fichero PQ2_0 ocupa 493,3 MiB; con overhead de contexto y caché KV para 2.048 tokens cabe en GPUs de 2 GB.
- GPU recomendadas: el autor valida una GeForce GTX 1050 (2 GB, Pascal `sm_61`) con el modelo completo en GPU. Para el fork de referencia de PrismML se requieren kernels compatibles con PQ2_0; el fork de TheUnixRoot añade kernels CUDA `sm_61` para GTX 10-series.
- Cabe en GPU de consumo: sí, al menos en GTX 1050; no se han publicado pruebas en otras GPUs de consumo.
- Despliegue: exclusivamente mediante forks de llama.cpp que incluyan PQ2_0 y los metadatos `prism.hadamard.*` (PrismML-Eng/llama.cpp rama `prism`, commit 43f31f4, o TheUnixRoot/llama.cpp rama `prism`, commit 14bb12d). No es compatible con llama.cpp upstream, vLLM, TGI, Ollama ni llama.cpp estándar.
- Comando de referencia: `llama-cli -m Qwen3.5-2B-N3A1-KLQAT-PQ2_0.gguf -ngl 99 -fa on -c 2048`.
- Latencia y throughput: 59,8 tokens/s en GTX 1050 con `llama-bench` `tg128`, GPU en estado P0 y 3 repeticiones. No se han publicado datos de prompt processing ni de otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-KLQAT-PQ2_0 (este) | 1.881.825.088 | no disponible (validado a 2.048) | 23,23 | Apache-2.0 | GGUF en Hugging Face, requiere fork de llama.cpp |
| prism-ml/Ternary-Bonsai-2-2B | mismo orden (ternario del mismo tamaño) | no disponible | 20,11 | no disponible en la información proporcionada | GGUF público en Hugging Face |
| Qwen/Qwen3.5-2B F16 (modelo base) | 1.881.825.088 | no disponible | 10,65 | Apache-2.0 | pesos originales en Hugging Face |

La comparación se limita a perplejidad y velocidad de decodificación, los únicos datos publicados por el autor. No hay datos de benchmarks downstream que permitan comparar capacidades.

## Limitaciones y advertencias

- Calidad claramente inferior al modelo F16: PPL 23,23 frente a 10,65, con una brecha real y de varios errores estándar respecto a Ternary-Bonsai-2-2B (20,11).
- El autor lo declara explícitamente artefacto de investigación y no modelo de producción.
- Solo se ha evaluado en inglés y en contextos de hasta 2.048 tokens; no hay datos sobre contextos largos ni otros idiomas.
- No se han medido tareas downstream (GSM8K, IFEval, MMLU), uso de herramientas ni razonamiento multi-paso.
- Riesgo de alucinación y errores de generación inherente a la cuantización ternaria; la prueba de humo de 10 prompts no es una garantía de calidad.
- Requiere forks no oficiales de llama.cpp; no funciona con llama.cpp upstream ni con servidores de inferencia estándar (vLLM, TGI, Ollama), lo que complica el despliegue en producción.
- Los datos de entrenamiento incluyen material CC-BY-4.0 y ODC-By, por lo que aplican obligaciones de atribución a esas fuentes.
- Licencia Apache-2.0 heredada del modelo base, que permite uso comercial, pero sin garantías del autor sobre idoneidad para producción.
- El autor no ha vuelto a medir este modelo con su propio fork (TheUnixRoot/llama.cpp); las cifras provienen del commit de PrismML.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theunixroot/Qwen3.5-2B-KLQAT-PQ2_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo ternario de comparación: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-gguf
- Fork de referencia de llama.cpp (PrismML): https://github.com/PrismML-Eng/llama.cpp/tree/prism
- Commit de referencia de PrismML: https://github.com/PrismML-Eng/llama.cpp/commit/43f31f4
- Fork con kernels Pascal del autor: https://github.com/TheUnixRoot/llama.cpp/tree/prism
- Commit del fork del autor: https://github.com/TheUnixRoot/llama.cpp/commit/14bb12d
