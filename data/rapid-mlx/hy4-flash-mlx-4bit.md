# rapid-mlx/Hy4-flash-MLX-4bit

## Resumen

Hy4-flash-MLX-4bit es una compilación cuantizada del modelo Hy4 flash de Tencent, adaptada para ejecutarse en Macs con Apple Silicon y memoria unificada de 128 GB o más mediante la librería MLX y el servidor Rapid-MLX. El autor de la conversión es rapid-mlx, un tercero no afiliado a Tencent, que parte del checkpoint original tencent/Hy4-flash-FP8 y reescribe los pesos en formato MLX con cuantización GPTQ de 4 bits para las proyecciones de los expertos enrutados.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 218.938.886.165 parámetros totales, orientado a generación de texto, razonamiento y código. Esta versión elimina el codificador de visión y el drafter DFly2 del original, por lo que es exclusivamente textual. Su relevancia radica en que permite ejecutar localmente en hardware de consumo de gama alta (un M3 Ultra con 128 GB) un modelo de escala cercana a los 219.000 millones de parámetros, con un rendimiento de 7 a 8 tokens por segundo en decodificación greedy.

La compilación conserva el tokenizador, la plantilla de chat y la configuración de generación del original, y mantiene las tablas Engram en 4 bits leídas desde SSD bajo demanda. La licencia es la Tencent Hy License, versión 1.0, basada en Apache 2.0 pero con condiciones comerciales adicionales en su sección 10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con capas de atención, indexer, capa densa, expertos compartidos y tablas Engram |
| Parametros totales | 218.938.886.165 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits (expertos enrutados, group size 64); 5 o 6 bits por capa en proyecciones down; 8 bits (atención, indexer, capa densa, expertos compartidos); 4 bits (tablas Engram); bf16 (embeddings y LM head) |
| Idiomas soportados | no disponible (la evaluación incluye inglés, chino, japonés, código, matemáticas, ciencia y finanzas) |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | safetensors en layout MLX (2.747 tensores), librería mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts. La conversión conserva la estructura de atención, un módulo indexer, una capa densa, expertos compartidos y tablas Engram, pero elimina el codificador de visión (ViT), el proyector MLP y las capas del drafter DFly2. Los pesos se reescribieron en 2.747 tensores en layout MLX. La cuantización emplea GPTQ con redondeo consciente de calibración para las proyecciones 4 bits de los expertos enrutados (gate y up con group size 64), mientras que las proyecciones down usan 5 o 6 bits según la capa con redondeo al más cercano; atención, indexer, capa densa y expertos compartidos quedan en 8 bits con group size 64, las tablas Engram en 4 bits y los embeddings y el LM head se mantienen en bf16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO. La model card de esta conversión no detalla esos aspectos del entrenamiento del modelo base. La innovación técnica destacable de esta compilación es la gestión de memoria: unas 100 GB permanecen en memoria y las tablas Engram se leen desde SSD a medida que se necesitan, lo que permite ajustar el modelo en 128 GB de memoria unificada. El pico de memoria Metal activa fue de aproximadamente 101,6 GB para una petición y de 111,0 GB con cuatro peticiones concurrentes.

## Capacidades

- Generación de texto conversacional y razonamiento de varios pasos, con modo thinking habilitado en las evaluaciones.
- Razonamiento científico y de conocimiento general: puntuaciones altas en GPQA Diamond y MMLU-Pro.
- Matemáticas: resolución de problemas con cadena de pensamiento (GSM8K con CoT).
- Generación de código: evaluación en MBPP+ con pass@1 del 93,1 %.
- Seguimiento de instrucciones: IFEval con métricas strict y loose.
- Capacidades multilingües: evaluación en inglés, chino (C-Eval, CMMLU) y japonés en el conjunto de comparación de cuantización.
- Exclusivamente texto: esta compilación no incluye codificador de visión ni capacidades multimodales.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni de agentes autónomos.
- No se documenta en la información disponible capacidad de audio.

## Casos de uso

- Razonamiento científico asistido en local: el modelo obtiene 80,8 en GPQA Diamond, por lo que puede emplearse para responder preguntas de nivel experto en dominios STEM en un Mac de 128 GB, sin enviar datos a la nube.
- Generación de código en estaciones de trabajo Apple: con 93,1 de pass@1 en MBPP+, sirve para autocompletar y revisar código en entornos de desarrollo locales donde la privacidad del código es crítica.
- Resolución de problemas matemáticos con cadena de pensamiento: su 95,6 en GSM8K con 8-shot lo hace adecuado para tutoría o verificación de cálculos paso a paso.
- Evaluación y anotación de instrucciones: con 83,4/87,1 en IFEval (prompt strict/loose) puede usarse como juez o generador en pipelines de evaluación de instrucciones.
- Procesamiento de documentación en chino e inglés: las puntuaciones de 88,9 en C-Eval y 88,1 en CMMLU permiten usarlo para resumen y extracción en corpus bilingües.
- Prototipado de asistentes conversacionales en local: al ejecutarse con un endpoint compatible con OpenAI mediante Rapid-MLX, se integra en aplicaciones existentes sin cambiar el cliente.
- Investigación sobre cuantización: la comparación de distribuciones frente al original FP8 (KL mediana de 0,0006 nats, acuerdo top-1 del 92,6 %) lo convierte en un caso de estudio para medir el impacto de la cuantización 4 bits en modelos MoE grandes.

## Benchmarks y rendimiento

| Benchmark | Muestras | Metrica | Resultado |
|---|---:|---|---:|
| GPQA Diamond (generativo) | 198 (conjunto completo) | exact match | 80,8 ± 2,8 |
| MMLU-Pro | 700 (50 por materia, 14 materias) | exact match, 5-shot | 83,3 ± 1,4 |
| GSM8K (CoT) | 500 | exact match, 8-shot | 95,6 ± 0,9 |
| IFEval | 541 prompts (conjunto completo) | prompt strict / loose | 83,4 / 87,1 |
| IFEval | 541 prompts (conjunto completo) | instruction strict / loose | 87,9 / 91,0 |
| C-Eval (generativo) | 1.195 (hasta 30 por materia, 52 materias) | exact match | 88,9 ± 0,9 |
| CMMLU (generativo) | 1.340 (20 por materia, 67 materias) | exact match | 88,1 ± 0,9 |
| MBPP+ (instruct) | 378 (conjunto completo) | pass@1 | 93,1 ± 1,3 |

Error de cuantización frente al original FP8 (16 respuestas, 4.902 tokens):

| Metrica | Esta compilacion |
|---|---:|
| KL mediana por token | 0,0006 nats |
| KL media por token | 0,21 nats |
| Acuerdo top-1 | 92,6 % |
| Acuerdo top-1 con confianza FP8 superior al 90 % | 99,4 % |

Referencia de ruido (subconjunto de 6 respuestas, 1.436 tokens): KL media de 0,25 nats y acuerdo top-1 del 90,7 % para esta compilación, frente a 0,14 nats y 94,3 % para el FP8 con ruido gaussiano de tamaño relativo 1e-4 en los embeddings de entrada.

Rendimiento en M3 Ultra: 7 a 8 tokens por segundo en una petición única con decodificación greedy y hasta 400 tokens nuevos.

## Requisitos de hardware

- Memoria: Macs con 128 GB de memoria unificada o más; aproximadamente 100 GB permanecen en memoria y las tablas Engram se leen desde SSD.
- Almacenamiento: unos 139 GB en disco (el repositorio ocupa 223,2 GB) y aproximadamente 160 GB de SSD libre.
- GPU: Apple Silicon de gama alta, con M3 Ultra como referencia medida; no se contemplan GPU NVIDIA ni AMD.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por la magnitud del modelo y el formato MLX.
- Despliegue: servidor Rapid-MLX 1.1.1 o superior, con endpoint compatible con OpenAI; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Concurrencia: en un Mac de 128 GB se recomienda una petición a la vez y cerrar aplicaciones que consuman mucha memoria; con cuatro peticiones concurrentes el pico observado fue de 111,0 GB.
- Throughput: 7 a 8 tok/s en una petición única; no se publican datos de latencia por token ni de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Hy4-flash-MLX-4bit (esta compilacion) | 218.938.886.165 | no disponible | Tencent Hy License 1.0 | Hugging Face, requiere Rapid-MLX |
| tencent/Hy4-flash-FP8 (original) | no disponible | no disponible | Tencent Hy License 1.0 | Hugging Face, pesos FP8 |
| Alternativas de escala similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la información disponible; al ser un derivado de un modelo entrenado con corpus multilingües, es previsible que herede los sesgos del original.
- Alucinación: no se publican tasas de alucinación; como modelo generativo, existe riesgo de afirmaciones incorrectas, especialmente fuera de los dominios evaluados.
- Idiomas: la lista oficial de idiomas soportados no está disponible; las evaluaciones cubren inglés, chino y, en la comparación de cuantización, japonés.
- Contexto: la longitud de contexto no se detalla en la información disponible, lo que impide planificar cargas que dependan de ventanas largas.
- Licencia: la Tencent Hy License 1.0 exige una licencia escrita adicional de Tencent para operar el modelo como servicio (Model-as-a-Service); debe revisarse antes de uso comercial o redistribución.
- Cuantización: la KL media por token (0,21 nats) es superior a la referencia de ruido (0,14 nats), lo que indica cierta sensibilidad del modelo a perturbaciones pequeñas; el acuerdo top-1 cae al 92,6 % global.
- Multimodalidad: esta compilación elimina el codificador de visión y el drafter DFly2, por lo que no admite imágenes ni decodificación especulativa.
- Hardware: requiere 128 GB de memoria unificada y unos 160 GB de SSD libre; no es ejecutable en GPU convencionales.
- Concurrencia limitada: con cuatro peticiones concurrentes el pico de memoria alcanza 111,0 GB, lo que puede provocar presión de memoria en un Mac de 128 GB.
- Afiliación: la compilación no está afiliada ni respaldada por Tencent.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rapid-mlx/Hy4-flash-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Repositorio Rapid-MLX: https://github.com/raullenchai/Rapid-MLX
- Instalador Rapid-MLX: https://rapidmlx.com/install.sh
- Licencia Tencent Hy License 1.0: incluida en el repositorio del modelo (archivo LICENSE)
