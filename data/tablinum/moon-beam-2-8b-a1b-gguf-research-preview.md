# tablinum/Moon-Beam-2-8B-A1B-GGUF-Research-Preview

## Resumen

Moon-Beam 2 · 8B-A1B · GGUF (Research Preview) es una cuantización en formato GGUF del modelo experimental Moon-Beam 2, desarrollado por tablinum. Se trata de un modelo de mezcla de expertos (MoE) con 7.893 millones de parámetros totales y aproximadamente 1.000 millones activos por token, diseñado para investigar si ejecutar las capas 12 a 19 una segunda vez sobre los mismos pesos mejora el razonamiento. Esta build concreta es la "Research Preview", un adaptador de ronda 2 entrenado sobre 14 millones de tokens que funciona en una sola pasada en llama.cpp estándar.

El modelo parte de Moon-Beam 1 y lo mejora en 8 de 11 benchmarks muestreados según el autor, con avances notables en GPQA Diamond (61,99 %), AIME 2026 (65,83 %) e IMO-AnswerBench (32,00 %). La innovación central es el "loop" o segunda pasada opcional por las capas 12-19, que en esta etapa alcanza paridad estadística con la ejecución de una sola pasada, un resultado negativo relevante para la comunidad que investiga el cómputo recurrente en transformers.

La relevancia actual radica en su ventana de contexto de 131K tokens, su licencia MIT permisiva y su disponibilidad en GGUF con cuantización MXFP4 e imatrix, lo que permite desplegarlo en hardware de consumo. Es un modelo orientado a investigación en inglés, con foco en razonamiento matemático y científico, no un modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con segunda pasada opcional sobre capas 12-19 |
| Parametros totales | 7.893.392.800 (7,9B) |
| Parametros activos | Aproximadamente 1B por token |
| Longitud de contexto | 131K tokens (build Research Preview); 3M en la release actual |
| Tipos de cuantizacion | GGUF con MXFP4 e imatrix; pesos completos en BF16 en el modelo base |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Moon-Beam 2 es un transformer de mezcla de expertos con 8B parámetros totales y aproximadamente 1B activos por token. La arquitectura incorpora un mecanismo experimental de cómputo recurrente: las capas 12 a 19 pueden ejecutarse una segunda vez con routers dedicados para la segunda pasada, reutilizando los mismos pesos. Esta build Research Preview corresponde a un adaptador de ronda 2 entrenado sobre 14 millones de tokens, que corre en una sola pasada en llama.cpp estándar; la segunda pasada requiere el runtime personalizado y los pesos completos del repositorio base.

El entrenamiento se organiza en varias etapas. La etapa 1 (Preview Checkpoint 1) es previa al entrenamiento de contexto largo de 384K y 3M tokens y a la etapa 2b de ajuste del loop. El autor reporta que el segundo pase no produjo ganancia de precisión estadísticamente significativa en la suite evaluada, con paridad entre loop on y loop off en los 11 conjuntos de matemáticas, ciencia y HLE (por ejemplo, p = 0,39 en HLE, p = 0,90 en IMO-AnswerBench, p = 1,0 en MATH-500). La evaluación se realizó en BF16 sobre SGLang con los ajustes recomendados (temperature 1,0, top_p 0,95, top_k 20, thinking activado, 32K tokens máximos) y el juicio de HLE con Qwen3-30B-A3B-Instruct-2507-FP8.

## Capacidades

- Generación de texto y razonamiento matemático de nivel competitivo en GSM8K, MATH-500, AIME y HMMT.
- Razonamiento científico y de posgrado, con resultados destacados en GPQA Diamond y Humanity's Last Exam.
- Modo "thinking" activable, con etiquetas think en la plantilla de chat.
- Razonamiento multi-paso en contexto largo, evaluado en BABILong de 4K a 64K y en AA-LCR con documentos de aproximadamente 100K tokens.
- Capacidad de segunda pasada opcional sobre capas 12-19 mediante runtime personalizado.
- Soporte de tool calling y uso conversacional según los tags del repositorio.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Multilingüe limitado al inglés.

## Casos de uso

- Investigación en cómputo recurrente: el modelo permite reproducir el experimento de segunda pasada sobre capas 12-19 y comparar loop on frente a loop off con paridad estadística documentada, útil para grupos que estudian transformers recurrentes.
- Evaluación de razonamiento matemático: con 65,83 % en AIME 2026 y 87,20 % en MATH-500, sirve como banco de pruebas para pipelines de verificación de soluciones y generación de cadenas de razonamiento.
- Razonamiento sobre documentos largos: su contexto de 131K tokens permite procesar informes técnicos, artículos científicos o expedientes multi-documento en una sola pasada, con el matiz de que BABILong pre-etapa 3 ronda el 30-32 % global.
- Despliegue en hardware de consumo: al estar en GGUF con MXFP4 e imatrix, cabe en GPUs de gama alta de consumo para prototipos e investigación sin infraestructura de datacenter.
- Generación de código asistida por razonamiento: la combinación de thinking mode y tool calling permite integrarlo en asistentes de programación que necesitan descomponer problemas antes de emitir código.
- Fine-tuning e investigación de adaptadores: la licencia MIT y los pesos abiertos permiten entrenar adaptadores de dominio (matemáticas, ciencia) y medir el impacto del loop en cada etapa del entrenamiento.
- Análisis de QA sobre corpus científicos: con GPQA Diamond al 61,99 %, es adecuado para tareas de pregunta-respuesta experta en biología, física y química, siempre con verificación humana.

## Benchmarks y rendimiento

| Benchmark | Ling-3.0-tiny | Moon-Beam 1 | Preview Ckpt 1 (loop off) | Preview Ckpt 1 (loop on) |
|---|---:|---:|---:|---:|
| GSM8K (n=1.319) | 94,92 % | 95,53 % | 95,45 % | 95,38 % |
| GSM8K-Platinum (n=1.209) | 97,77 % | 98,10 % | 97,77 % | 97,77 % |
| MATH-500 (n=500) | 84,40 % | 86,00 % | 87,20 % | 87,40 % |
| GPQA Diamond (198 × 4, avg@4) | 50,51 % | 54,17 % | 61,99 % | 60,86 % |
| AIME 2026 (30 × 8, avg@8) | 51,67 % | 60,83 % | 65,83 % | 64,17 % |
| AIME 2025 (30 × 8, avg@8) | 53,33 % | 55,00 % | 60,00 % | 60,00 % |
| AIME 2024 (30 × 8, avg@8) | 65,00 % | 72,08 % | 77,08 % | 75,42 % |
| HMMT Feb 2026 (33 × 8, avg@8) | 28,03 % | 31,82 % | 35,23 % | 34,09 % |
| HMMT Feb 2025 (30 × 8, avg@8) | 42,92 % | 52,92 % | 42,50 % | 43,75 % |
| IMO-AnswerBench (n=400) | 15,25 % | 18,75 % | 31,50 % | 32,00 % |
| Humanity's Last Exam (text-only, n=2.158, judged) | 4,08 % (88) | 5,89 % (127) | 7,46 % (161) | 6,81 % (147) |

| BABILong (4K-64K, qa1-qa5, thinking off) | 4K | 16K | 32K | 64K | Global (n=2.000) |
|---|---:|---:|---:|---:|---:|
| Ling-3.0-tiny | 43,6 % | 32,6 % | 35,6 % | 27,0 % | 34,7 % |
| Moon-Beam 1 | 42,4 % | 35,8 % | 32,0 % | 28,8 % | 34,8 % |
| Preview Ckpt 1 (loop off, pre-Stage-3) | 38,8 % | 30,4 % | 27,4 % | 25,4 % | 30,5 % |
| Preview Ckpt 1 (loop on, pre-Stage-3) | 40,8 % | 30,2 % | 30,0 % | 26,6 % | 31,9 % |

Resultados adicionales reportados por el autor: tasa de parada del 97,6 % en GPQA frente al 68,3 % de Moon-Beam 1 y 58,3 % de Ling-3.0-tiny; McNemar exacto frente a Ling en HLE con p = 3,8e-7 (loop off) y p = 1,9e-5 (loop on); loop off frente a Moon-Beam 1 con p = 0,025. La verificación del runtime reporta 64/64 tokens greedy idénticos a la referencia PyTorch.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; el repositorio ocupa 46,9 GB en total, correspondiente a varias cuantizaciones GGUF.
- GPU recomendadas: el autor evaluó en una A2000 con cuantización NF4 (ronda 2) y en BF16 sobre SGLang para los benchmarks principales.
- GPU de consumo: la disponibilidad de GGUF con MXFP4 e imatrix sugiere viabilidad en GPUs de consumo de gama alta, aunque no se especifican modelos concretos ni requisitos exactos.
- Opciones de despliegue: llama.cpp (single-pass en stock), SGLang (BF16 con checkpoint de 32 capas desplegado), runtime personalizado del repositorio base para la segunda pasada (loop_infer.py).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | AIME 2026 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Moon-Beam 2 8B-A1B (Preview Ckpt 1) | 7,9B totales / ~1B activos | 131K (3M en release) | 61,99 % | 65,83 % | MIT | GGUF y safetensors |
| Moon-Beam 1 | no disponible | no disponible | 54,17 % | 60,83 % | no disponible | no disponible |
| Ling-3.0-tiny | no disponible | no disponible | 50,51 % | 51,67 % | no disponible | no disponible |

Moon-Beam 2 supera a Moon-Beam 1 y a Ling-3.0-tiny en 8 de 11 benchmarks, con la excepción de HMMT Feb 2025, donde Moon-Beam 1 mantiene el liderazgo (52,92 % frente a 42,50-43,75 %). En BABILong pre-etapa 3, Moon-Beam 2 queda por debajo de ambos (30,5-31,9 % global frente a 34,7-34,8 %), lo que refleja que aún no ha recibido el entrenamiento de contexto largo.

## Limitaciones y advertencias

- Es una Research Preview: los resultados corresponden a la etapa 1, previa al entrenamiento de contexto largo de 384K y 3M tokens y al ajuste del loop de la etapa 2b.
- El segundo pase no aporta ganancia estadísticamente significativa de precisión en la suite evaluada; la hipótesis central del modelo no se confirma en esta etapa.
- Rendimiento inferior a los baselines en BABILong antes de la etapa 3 (30,5-31,9 % frente a 34,7-34,8 %), lo que limita su uso fiable en tareas de contexto largo reales.
- Moon-Beam 1 conserva el liderazgo en HMMT Feb 2025, lo que indica regresiones en algunos dominios matemáticos.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en HLE (7,46 % de acierto) y en razonamiento científico de posgrado.
- La segunda pasada requiere un runtime personalizado y pesos completos; la build GGUF de este repositorio funciona solo en single-pass.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- Licencia MIT: permite uso comercial, pero el estado de investigación y la falta de validación en producción desaconsejan su despliegue sin evaluación propia.

## Enlaces

- [Hugging Face: tablinum/Moon-Beam-2-8B-A1B-GGUF-Research-Preview](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research-Preview)
- [Modelo base: tablinum/Moon-Beam-2-8B-A1B-Research](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research)
- [GGUF de la release actual](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF)
- [Pesos completos y código del loop](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B)
- [GGUF de investigación (descarga)](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research/tree/main)
