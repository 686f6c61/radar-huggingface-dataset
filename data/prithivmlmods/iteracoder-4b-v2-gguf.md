# prithivMLmods/IteraCoder-4B-v2-GGUF

## Resumen

IteraCoder-4B-v2-GGUF es la distribución en formato GGUF del modelo IteraCoder-4B-v2, desarrollado por IteraCompute y publicado en el Hub por el usuario prithivMLmods. Se trata de un modelo de 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) especializado en generación de código, razonamiento algorítmico y uso de herramientas (tool-use), obtenido mediante ajuste fino de Qwen/Qwen3.5-4B con un pipeline de post-entrenamiento nativo en BF16 de tres etapas: SFT con rsLoRA+ sobre 200 capas lineales densas y DeltaNet, alineamiento con ORPO y refuerzo online con GRPO-RLVR.

El modelo incorpora de forma nativa Multi-Token Prediction (MTP) para decodificación especulativa sin necesidad de un modelo borrador externo, así como cabezales de visión heredados de la base (los 297 tensores de visión y 15 tensores MTP se mantienen bit-exactos). La versión GGUF publicada incluye cuantizaciones desde BF16 (8,67 GB) hasta IQ3_XXS (2,02 GB), lo que permite ejecutarlo en GPUs de 4 GB o portátiles de 8 GB mediante llama.cpp, Ollama, LM Studio, vLLM o SGLang.

Es relevante ahora porque combina un tamaño de 4B con un rendimiento declarado superior a modelos base de 27B y 35B sin ajustar en la suite determinista IteraCoder-36, además de reducir el consumo de tokens de razonamiento y la latencia de inferencia (2,58× de aceleración según el autor), lo que lo posiciona como candidato para despliegues en el borde y entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet y cabezales MTP (multi-token prediction); base Qwen/Qwen3.5-4B |
| Parámetros totales | 4.326.350.848 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, FP8 [128×128], IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q4_K_XL, IQ4_XS, IQ4_NL |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base IteraCompute/IteraCoder-4B-v2) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta con un pipeline de post-entrenamiento nativo en BF16 dividido en tres etapas. La primera es un SFT con rsLoRA+ aplicado sobre 200 capas lineales densas y DeltaNet, con rango r=32, alpha=32 y un factor de 4,0× en el learning rate de la matriz B de LoRA+. La segunda es un alineamiento ORPO monolítico que, según el autor, alcanza un 100 % de precisión en preferencias. La tercera es un refuerzo online con GRPO-RLVR que obtiene una recompensa media de 0,8642. Durante todo el proceso se preservan bit-exactos los 297 tensores de visión y los 15 tensores MTP de la base.

La innovación técnica más destacable es la integración nativa de Multi-Token Prediction (MTP) directamente en los pesos del modelo GGUF, lo que permite decodificación especulativa sin un modelo borrador separado: los cabezales adicionales predicen varios tokens futuros en un solo forward pass. El modelo también emplea cuantización con matrices de importancia (imatrix) para las variantes IQ, y etiquetas think para el modo de razonamiento adaptativo (adaptive-thinking), con cierre limpio del bloque de pensamiento en el 97,22 % de los casos según la evaluación del autor.

## Capacidades

- Generación de texto y razonamiento algorítmico y matemático (la evaluación del autor reporta un aumento del 41,67 % al 66,67 % en tareas de matemáticas algorítmicas y de sistemas).
- Generación de código ejecutable en Python y tareas de tipo SWE (del 25,00 % al 41,67 % en la suite del autor).
- Uso estructurado de herramientas (tool-use / function calling), con un 100,00 % (12/12) en la evaluación determinista del autor.
- Soporte de agentes y razonamiento multi-paso.
- Modo de razonamiento adaptativo con etiquetas think, con cierre limpio en el 97,22 % de los casos y una reducción del 73,54 % en el número medio de tokens de pensamiento.
- Capacidades de imagen a texto (pipeline image-text-to-text), con los tensores de visión preservados de la base.
- Decodificación especulativa nativa mediante MTP.
- Capacidades multilingües limitadas al inglés según los metadatos del Hub.

## Casos de uso

- Asistente de programación en el borde: el modelo puede ejecutarse en un portátil de 8 GB con cuantización Q4_K_M (2,82 GB) y ofrecer autocompletado y generación de código en local sin conexión, aprovechando su especialización en Python y su reducido consumo de tokens de razonamiento.
- Integración en pipelines de CI/CD para revisión y generación de parches: su soporte de tool-use estructurado (100 % en la evaluación del autor) permite invocar funciones de análisis estático y aplicar cambios de forma controlada.
- Agentes autónomos de múltiples pasos: el modo de razonamiento adaptativo y el cierre limpio de las etiquetas think (97,22 %) facilitan la orquestación de bucles de planificación-acción con menor latencia (2,58× de aceleración declarada).
- Atención al cliente técnica automatizada: aunque el modelo está orientado a código, su pipeline image-text-to-text y su naturaleza conversacional permiten gestionar consultas con capturas de pantalla o diagramas de error.
- Servicio de inferencia de bajo coste con vLLM o SGLang: la versión BF16 (8,67 GB) y la FP8 [128×128] (5,36 GB) permiten desplegar en una única GPU de gama media con decodificación especulativa MTP activada.
- Evaluación y benchmarking reproducible: la suite determinista IteraCoder-36-Deterministic-Eval-v1 y las cuantizaciones publicadas facilitan comparar calidad frente a tamaño en entornos de investigación.
- Prototipado de herramientas de análisis de documentos técnicos: el modelo puede recibir imágenes y texto (pipeline image-text-to-text) y extraer información estructurada mediante function calling.

## Benchmarks y rendimiento

Los datos provienen de la suite determinista IteraCoder-36-Deterministic-Eval-v1 del autor, con decodificación greedy y pesos BF16 fusionados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Métrica | Base (Qwen3.5-4B sin ajustar) | IteraCoder-4B-v2 |
|---|---|---|
| Pass@1 global (36 tareas) | 55,56 % | 69,44 % |
| Matemáticas algorítmicas y de sistemas | 41,67 % | 66,67 % |
| Python ejecutable / SWE | 25,00 % | 41,67 % |
| Tool-use estructurado | No disponible | 100,00 % (12/12) |
| Cierre limpio de etiquetas think | 69,44 % | 97,22 % |
| Tokens medios de pensamiento | No disponible | −73,54 % (respecto a la base) |
| Latencia media (wall-clock) | 32,75 s | 12,71 s (2,58× más rápido) |

El autor declara que el modelo supera a modelos base de 27B y 35B sin ajustar en esta suite, aunque no se proporcionan los números concretos de esos modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0-2,3 GB con cuantizaciones IQ3/Q3, 2,6-2,8 GB con Q4_K_M o IQ4_XS, 5,36 GB con FP8 [128×128] y 8,67 GB con BF16 (más el overhead de contexto y KV cache).
- GPU recomendadas: el autor indica despliegue en GPUs de 4 GB o portátiles de 8 GB; para BF16 o FP8 se recomienda una GPU de al menos 12-16 GB (RTX 4080/4090, A10, L4) y para producción con vLLM o SGLang, A100 o H100 si se requiere alto throughput.
- Compatibilidad con GPU de consumo: sí, en tarjetas de 4 GB o superiores con cuantización Q4 o inferior (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Opciones de despliegue: Ollama, LM Studio, llama.cpp (llama-cli), vLLM, SGLang y Transformers.
- Latencia y throughput estimados: el autor reporta una latencia media de 12,71 s frente a 32,75 s de la base en la suite de evaluación, es decir, una aceleración de 2,58× gracias a MTP y a la reducción de tokens de pensamiento. No se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-4B-v2 | 4,33B | No disponible | 69,44 % Pass@1 en IteraCoder-36 | Apache 2.0 | GGUF, BF16, FP8 en Hugging Face |
| Qwen/Qwen3.5-4B (base) | No disponible | No disponible | 55,56 % Pass@1 en IteraCoder-36 | No disponible | Hugging Face |
| Modelos base de 27B y 35B sin ajustar | 27B / 35B | No disponible | Inferior a IteraCoder-4B-v2 según el autor (sin cifras) | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de código de tamaño similar (por ejemplo, familias Qwen2.5-Coder o CodeLlama) porque la información proporcionada no incluye sus resultados en la misma suite.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al estar entrenado principalmente en inglés y en tareas de código, es previsible un sesgo hacia ese dominio.
- Riesgo de alucinación: no se han publicado tasas de alucinación; como todo modelo de 4B, puede generar código o llamadas a herramientas plausibles pero incorrectas.
- Limitaciones de contexto e idioma: los metadatos declaran únicamente inglés; no se especifica la longitud de contexto máxima, lo que impide planificar tareas de contexto largo con garantías.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y el cumplimiento de la licencia del modelo base Qwen/Qwen3.5-4B.
- Caveats para producción: el modelo tiene 0 descargas y 2 likes en el Hub en el momento de la ficha, por lo que carece de validación comunitaria amplia; los benchmarks son una suite propia del autor (36 tareas deterministas), no estándares externos; el tamaño del repositorio (78,8 GB) refleja múltiples cuantizaciones y puede complicar la descarga; la cuantización IQ3_XXS (2,02 GB) degrada la calidad según el propio autor.
- El modo de razonamiento con etiquetas think requiere gestión explícita del cierre del bloque en el pipeline de inferencia para evitar respuestas truncadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/IteraCoder-4B-v2-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-4B-v2
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen3.5-4B
- Archivo BF16 GGUF: https://huggingface.co/prithivMLmods/IteraCoder-4B-v2-GGUF/blob/main/IteraCoder-4B-v2.BF16.gguf
- Archivo Q4_K_M GGUF: https://huggingface.co/prithivMLmods/IteraCoder-4B-v2-GGUF/blob/main/IteraCoder-4B-v2.Q4_K_M.gguf
- Archivo IQ4_XS GGUF: https://huggingface.co/prithivMLmods/IteraCoder-4B-v2-GGUF/blob/main/IteraCoder-4B-v2.IQ4_XS.gguf
