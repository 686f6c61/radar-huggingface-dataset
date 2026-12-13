# Xylolabs/Qwen3-1.7B-GGUF

## Resumen

Xylolabs/Qwen3-1.7B-GGUF es una colección de cuantizaciones en formato GGUF del modelo Qwen/Qwen3-1.7B, desarrollada por Xylolabs para su uso con llama.cpp y otros motores compatibles. El modelo base es Qwen3-1.7B, un transformer denso de 1.700 millones de parámetros (2.031.739.904 parámetros reales según safetensors) desarrollado por Alibaba Qwen, orientado a generación de texto y conversación. Esta versión cuantizada resuelve el problema del despliegue en hardware con memoria limitada, ofreciendo desde variantes de 0,53 GB (IQ1_S) hasta 2,17 GB (Q8_0).

La relevancia de esta ficha radica en que Xylolabs no se limita a generar cuantizaciones estándar: publica una escalera completa de cuantizaciones calibradas con imatrix y, de forma destacable, evalúa cada una frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada. Esto permite elegir la cuantización con criterio cuantitativo en lugar de por intuición. El repositorio ocupa 18,7 GB e incluye además cuantizaciones IQ experimentales por debajo de 4,5 bits por peso, pensadas para entornos con restricciones severas de memoria.

El modelo base Qwen3-1.7B pertenece a la familia Qwen3, que incorpora modo de razonamiento (etiquetas think) y capacidades conversacionales. La licencia Apache 2.0 del modelo base se mantiene en esta redistribución cuantizada, lo que facilita su uso comercial. Con casi 10.000 descargas en pocos días desde su publicación (3 de diciembre de 2026), la ficha resulta relevante para desarrolladores que necesitan un modelo pequeño, ligero y desplegable en CPU o GPU de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B); pesos cuantizados para llama.cpp |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ2_S, IQ3_M, IQ3_S, IQ2_XS, IQ3_XXS, IQ2_XXS, IQ2_M, IQ1_M, IQ1_S |
| Idiomas soportados | No disponible (la model card no especifica; el modelo base Qwen3 es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer denso de aproximadamente 2.000 millones de parámetros. Esta ficha corresponde exclusivamente al proceso de cuantización: Xylolabs parte del checkpoint Qwen/Qwen3-1.7B (commit `70d244cc`) y genera cuantizaciones GGUF calibradas con imatrix para llama.cpp. La calibración imatrix ajusta los tipos de tensor según la importancia de cada peso, lo que mejora la fidelidad respecto a cuantizaciones sin calibrar, especialmente en bits bajos.

La model card documenta además un conjunto de cuantizaciones IQ experimentales (IQ1_S hasta IQ4_NL) con bits por peso (bpw) explícitos, que van desde 2,078 bpw (IQ1_S, 0,528 GB) hasta 4,151 bpw (IQ4_NL, 1,054 GB). Estas variantes se describen como "pending" y con tipos de tensor ajustados al tamaño de cuantizaciones públicas equivalentes, lo que indica que son propuestas de compresión agresiva orientadas a entornos con memoria muy limitada. No se detalla en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO); esos datos corresponden a la model card original de Qwen, no a esta redistribución.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-1.7B.
- Modo de razonamiento del modelo base Qwen3 (etiquetas think), según la familia a la que pertenece.
- Capacidades multilingües del modelo base (no detalladas en esta model card).
- Compatibilidad con llama.cpp y motores que consumen GGUF (Ollama, LM Studio, entre otros).
- Ejecución en CPU y GPU de gama baja gracias a las cuantizaciones de 0,5 a 2,2 GB.
- Soporte de contexto de hasta 32K tokens según la tabla de hardware de la model card.
- No se documentan en esta ficha capacidades de tool calling, visión, audio ni agentes; dependen del modelo base y no se verifican aquí.

## Casos de uso

- Despliegue en portátiles y equipos sin GPU dedicada: con la cuantización IQ1_S (0,528 GB) o IQ2_XXS (0,589 GB) el modelo cabe en RAM de sistema modesta y permite generar texto en CPU con llama.cpp, útil para prototipos y asistentes locales.
- Asistentes conversacionales embebidos: la variante Q4_K_M (1,28 GB) ofrece un equilibrio entre calidad (89,83% de acuerdo top-1 en WikiText-2) y tamaño, adecuada para chatbots de escritorio o integraciones en aplicaciones de escritorio.
- Procesamiento de documentos con contexto largo: la ventana de 32K tokens permite resumir o extraer información de documentos extensos en local, sin depender de APIs externas.
- Filtrado y clasificación de texto en pipelines: el bajo coste de inferencia de un modelo de 2.000 millones de parámetros permite clasificar, etiquetar o moderar grandes volúmenes de texto en servidores sin GPU.
- Evaluación y experimentación educativa: la escalera de cuantizaciones con métricas KL y top-1 publicadas convierte este repositorio en un material didáctico para estudiar el impacto de la cuantización en la fidelidad del modelo.
- Inferencia en entornos con GPU de 24 GB o más: con Q8_0 (2,17 GB) y 32K de contexto, el modelo cabe holgadamente en una RTX 4090/3090 y deja margen para lotes grandes o aplicaciones concurrentes.
- Generación de texto en dispositivos edge o contenedores con límite de memoria: las variantes IQ de 2-3 bpw permiten incluir el modelo en imágenes Docker pequeñas o dispositivos con menos de 1 GB de RAM disponible.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (divergencia KL media y acuerdo top-1 frente a la referencia BF16) sobre WikiText-2 y prosa reservada:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 0,88 GB | 0,535481 | 71,05% | 0,696087 | 65,39% |
| Q3_K_M | 1,07 GB | 0,173089 | 83,28% | 0,201476 | 80,96% |
| IQ4_XS | 1,18 GB | 0,077986 | 88,36% | 0,083841 | 87,41% |
| Q4_K_S | 1,24 GB | 0,064579 | 89,28% | 0,065105 | 88,60% |
| Q4_K_M | 1,28 GB | 0,060707 | 89,83% | 0,060003 | 89,14% |
| Q5_K_M | 1,47 GB | 0,023418 | 93,45% | 0,023577 | 92,66% |
| Q6_K | 1,67 GB | 0,010279 | 95,67% | 0,009906 | 95,56% |
| Q8_0 | 2,17 GB | 0,003164 | 97,50% | 0,003146 | 97,47% |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para el modelo base ni para las cuantizaciones.

## Requisitos de hardware

- VRAM/RAM estimada: desde 0,528 GB (IQ1_S) hasta 2,17 GB (Q8_0) solo para los pesos; hay que sumar la memoria del contexto KV para 32K tokens, que no se detalla en la model card.
- GPU recomendadas según la model card: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: sí, cualquier GPU con 4 GB o más puede ejecutar las cuantizaciones Q4/Q5; las variantes IQ1/IQ2 caben incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio y cualquier motor compatible con GGUF; la model card incluye el comando `llama-cli -hf Xylolabs/Qwen3-1.7B-GGUF:Q4_K_M`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-1.7B-GGUF | 2,03 B | 32K | GGUF | Apache 2.0 | Cuantizaciones calibradas con imatrix y métricas KL publicadas |
| Qwen/Qwen3-1.7B | 2,03 B | No disponible en esta ficha | safetensors | Apache 2.0 | Modelo base sin cuantizar |
| Otras cuantizaciones GGUF de Qwen3-1.7B | 2,03 B | 32K | GGUF | Apache 2.0 | Sin métricas de fidelidad publicadas en la información disponible |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento funcional con modelos alternativos de tamaño similar.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bpw (IQ1_S a IQ4_NL) se marcan como "pending" y están pensadas para entornos con memoria limitada; la pérdida de fidelidad es notable (Q2_K baja al 71,05% de top-1 en WikiText-2).
- Las métricas publicadas miden fidelidad frente al BF16, no calidad absoluta en tareas; un KL bajo no garantiza buen rendimiento en razonamiento o código.
- Riesgo de alucinación inherente a un modelo de 1.700 millones de parámetros; no se han publicado evaluaciones específicas de alucinación.
- Sesgos: no documentados en esta información; dependen del dataset de entrenamiento del modelo base Qwen3.
- Idiomas soportados: no especificados en la model card; conviene verificar el comportamiento multilingüe antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base Qwen3 para condiciones adicionales.
- El contexto de 32K requiere memoria KV adicional no cuantificada en los tamaños de archivo indicados; en hardware justo puede ser necesario reducir la ventana.
- No se documentan capacidades de tool calling ni de agentes en esta ficha; no asumirlas sin verificar en el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggerganov/llama.cpp
