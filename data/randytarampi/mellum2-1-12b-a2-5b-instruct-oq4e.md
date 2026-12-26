# randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ4e

## Resumen
Mellum2.1-12B-A2.5B-Instruct-oQ4e es una cuantizacion de 4 bits en formato MLX del modelo JetBrains/Mellum2.1-12B-A2.5B-Instruct, un Mixture-of-Experts (MoE) orientado a generacion de codigo y tareas conversacionales. El original tiene 12.000 millones de parametros totales y 2.500 millones activos por token, con 64 expertos (8 activos por token) y una ventana de contexto de 131.072 tokens. Esta version, publicada por el usuario randytarampi con la herramienta oMLX 0.8.8, ocupa 7,30 GB frente a los 24,30 GB del checkpoint BF16, lo que reduce el peso a aproximadamente el 30 % y una media efectiva de 4,80 bits por parametro.

El modelo responde de forma directa, sin bloques de razonamiento intermedios (etiquetas think), lo que lo hace adecuado para bucles de herramientas de baja latencia, subagentes y asistencia en el editor. Su relevancia radica en que permite ejecutar un MoE de 12B con 131K de contexto en hardware Apple Silicon de 16 a 24 GB con rendimiento casi identico al BF16 en HumanEval (149/164 frente a 149/164) y ligeramente inferior en HumanEval+ (146/164 frente a 146/164, mismo resultado en ambos casos segun la tabla publicada).

La cuantizacion es de tipo affine mixta de 4 bits con group_size 64, ponderacion por canales con imatrix, reajuste de escalas por minimos cuadrados y verificacion por capa, manteniendo routers MoE y normas en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 64 expertos, 8 activos por token |
| Parametros totales | 12B |
| Parametros activos | 2,5B |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 4 bits affine mixta (oQ4e), ~4,80 bits efectivos por parametro |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repo 7,3 GB; pesos 7,30 GB / 6,79 GiB) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE con 64 expertos y enrutamiento de 8 expertos activos por token, lo que da 2,5B de parametros activos sobre 12B totales. El checkpoint BF16 tiene 24,30 GB. Esta version cuantizada se ha generado con oMLX 0.8.8 (quantizer oQe, modo oQ4e) usando cuantizacion affine mixta de 4 bits en grupos de 64 pesos, ponderacion de canales basada en activaciones (imatrix), reajuste de escalas por minimos cuadrados y verificacion de la salida por capa. Los routers MoE y las capas de normalizacion se conservan en precision completa y se promocionan a mayor precision las cabezas y capas de atencion sensibles.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card indica que la evaluacion usa generacion codiciosa (temperature=0.0) con un presupuesto de 8.192 tokens y que el protocolo se adapta de la investigacion Mellum-MLX. El config de generacion viene con bos_token_id 0 y eos_token_id 28 (`<|im_end|>`) sin hiperparametros de muestreo embebidos.

## Capacidades
- Generacion de codigo y tareas de programacion (HumanEval / HumanEval+ evaluados en la model card).
- Respuesta directa sin bloques de razonamiento intermedios (etiquetas think), pensada para baja latencia.
- Conversacion multiturno con plantilla de chat (`apply_chat_template`).
- Soporte para bucles de herramientas y funcionamiento como subagente (la model card menciona "tool loops" y "sub-agent tasks" y recomienda temperature=1.0 en esos casos).
- Contexto largo de hasta 131.072 tokens, util para repositorios o conversaciones extensas.
- Capacidad de generacion de texto en ingles; el tag de idioma solo incluye "en".

## Casos de uso
- Autocompletado y asistencia en el editor: el modelo responde de forma directa y sin pasos de razonamiento visibles, lo que reduce latencia en un IDE; encaja en Macs de 16 GB o superiores con presupuesto de contexto moderado.
- Revision de codigo y busqueda de errores en conversaciones: la ventana de 131.072 tokens permite pegar fragmentos largos de codigo o varios ficheros; la cuantizacion oQ4e mantiene 149/164 en HumanEval (90,9 %), muy cerca del BF16.
- Bucles de herramientas y agentes: la model card recomienda temperature=1.0 para bucles agenticos multiturno; el modelo encaja como subagente que recibe instrucciones de un orquestador y devuelve resultados directos.
- Generacion de tests unitarios y funciones a partir de descripciones: el rendimiento en HumanEval y HumanEval+ sugiere capacidad suficiente para generar funciones completas y sus pruebas.
- Procesamiento de repositorios en local: 131K de contexto y ejecucion en MLX permiten analizar archivos largos sin depender de la nube.
- Prototipado de pipelines conversacionales en Apple Silicon: despliegue en 7,30 GB con mlx-lm >= 0.32.0 o oMLX >= 0.8.8, util para pruebas locales antes de pasar a produccion.
- Exploracion de modelos MoE con tecnicas de cuantizacion mixta: el repo sirve como referencia reproducible para evaluar trade-offs entre bpw, VRAM y precision en HumanEval.

## Benchmarks y rendimiento

Evaluacion EvalPlus (164 tareas, greedy, presupuesto 8.192 tokens), tomada de la model card:

| Build | Pesos | bpw ef. | 1K PP/TG (tok/s) | 4K PP/TG (tok/s) | 16K PP/TG (tok/s) | Pico @16K | HumanEval | HumanEval+ |
|---|---|---|---|---|---|---|---|---|
| JetBrains BF16 | 24,30 GB | 16,00 | 2255 / 69,1 | 2096 / 68,3 | 1858 / 65,5 | 25,42 GB | 149/164 (90,9 %) | 146/164 (89,0 %) |
| Instruct-oQ6e | 10,14 GB | 6,68 | 2219 / 124,1 | 1998 / 122,5 | 1774 / 112,7 | 11,33 GB | 151/164 (92,1 %) | 148/164 (90,2 %) |
| Instruct-oQ4e (este repo) | 7,30 GB | 4,80 | 1950 / 141,9 | 1952 / 143,8 | 1765 / 128,6 | 8,48 GB | 149/164 (90,9 %) | 146/164 (89,0 %) |
| Instruct-oQ3.5e | 6,08 GB | 4,00 | 2310 / 169,3 | 1993 / 166,5 | 1790 / 146,9 | 7,27 GB | 148/164 (90,2 %) | 144/164 (87,8 %) |
| randmaru mlx-mxfp4 | 6,46 GB | 4,25 | 1720 / 150,8 | 1909 / 150,8 | 1757 / 137,1 | 7,65 GB | 148/164 (90,2 %) | 142/164 (86,6 %) |

Mediciones en Apple M3 Max con 128 GB y oMLX 0.8.8. La cuantizacion oQ4e alcanza los mismos resultados que el BF16 en HumanEval y HumanEval+ con el 30 % del peso.

## Requisitos de hardware
- VRAM / memoria unificada: 7,30 GB en pesos; pico de 8,48 GB a 16K de contexto. A 1K y 4K el pico sera menor pero no se publica la cifra exacta.
- Macs recomendados: 24 GB o superiores como equipo diario; apto para Macs de 16 GB con presupuestos de contexto moderados (la model card sugiere oQ3.5e de 6,08 GB si se ejecuta junto a un IDE pesado).
- GPU NVIDIA: no disponible en la model card; este repo es exclusivamente MLX, orientado a Apple Silicon. No hay cifras de VRAM para A100/H100/RTX 4090.
- Despliegue: mlx-lm >= 0.32.0 (requiere transformers >= 5.11.0 para el soporte de la arquitectura `mellum` y del tokenizer), oMLX >= 0.8.8 y LM Studio.
- Rendimiento en M3 Max (128 GB): 141,9 tok/s en generacion a 1K, 143,8 tok/s a 4K y 128,6 tok/s a 16K; prefill de 1950 tok/s (1K), 1952 tok/s (4K) y 1765 tok/s (16K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos | HumanEval+ | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Instruct (BF16) | 12B / 2,5B activos | 131.072 | 24,30 GB | 146/164 (89,0 %) | Apache-2.0 | MLX, transformers |
| Mellum2.1-12B-A2.5B-Instruct-oQ6e | 12B / 2,5B activos | 131.072 | 10,14 GB | 148/164 (90,2 %) | Apache-2.0 | MLX |
| Mellum2.1-12B-A2.5B-Instruct-oQ4e (este) | 12B / 2,5B activos | 131.072 | 7,30 GB | 146/164 (89,0 %) | Apache-2.0 | MLX |
| Mellum2.1-12B-A2.5B-Instruct-oQ3.5e | 12B / 2,5B activos | 131.072 | 6,08 GB | 144/164 (87,8 %) | Apache-2.0 | MLX |
| randmaru mlx-mxfp4 | 12B / 2,5B activos | 131.072 | 6,46 GB | 142/164 (86,6 %) | no disponible | MLX |

No se dispone en la informacion proporcionada de comparativas con modelos de otros fabricantes de tamano o tarea similar.

## Limitaciones y advertencias
- Solo ingles: el tag de idiomas incluye unicamente "en"; no hay evidencia de soporte multilingue.
- Es una cuantizacion derivada: la calidad final depende de la tecnica de cuantizacion y puede diferir del checkpoint original en entradas fuera de la distribucion de evaluacion.
- No se han publicado detalles de sesgos, datos de entrenamiento ni composicion del dataset del modelo base.
- Riesgo de alucinacion en generacion de codigo no contemplado en HumanEval: la evaluacion cubre solo 164 tareas, no casos reales de repositorio.
- Sin datos de RLHF/DPO en la informacion disponible; no se puede garantizar alineamiento en uso conversacional.
- Licencia Apache-2.0: permite uso comercial, pero se deben mantener los avisos de atribucion al modelo base JetBrains; revisar el archivo de licencia completo del repo.
- Requiere versiones minimas concretas de runtime (mlx-lm >= 0.32.0, transformers >= 5.11.0); versiones anteriores pueden no reconocer la arquitectura `mellum`.
- Exclusivo para MLX: no hay pesos GGUF ni safetensors genericos, por lo que no se puede cargar directamente en vLLM, Ollama o TGI.
- El config de generacion no embebe hiperparametros de muestreo; es obligatorio pasar temperature, top_p y top_k explicitamente.
- La model card recomienda temperature=0.6, top_p=0.95, top_k=20 para chat y temperature=1.0 para bucles agenticos; usar otros valores puede degradar resultados.
- Sin datos publicados sobre latencia o throughput en hardware distinto de Apple M3 Max.

## Enlaces
- Repo Hugging Face: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ4e
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- Hermano 6-bit: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ6e
- Hermano 6-bit Thinking: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ6e
- Hermano 4-bit Thinking: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ4e
- Hermano 3.5-bit: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ3.5e
- Hermano Thinking 3.5-bit: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ3.5e
- Terceros mxmfp4: https://huggingface.co/randmaru/Mellum2.1-12B-A2.5B-Instruct-mlx-mxfp4
- oMLX (quantizer): https://github.com/jundot/omlx
- Documentacion oQ: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- Evaluacion Mellum-MLX: https://github.com/imaddde867/mellum-mlx
- Paper: arxiv:2605.31268
