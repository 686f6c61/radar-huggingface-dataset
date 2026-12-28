# numinousmuses/Inkling-2-Mini-8GB-GGUF

## Resumen

Inkling-2-Mini-8GB-GGUF es una cuantización de bajo rango del modelo base Inkling-2-Mini de Thinking Machines, publicada por numinousmuses. El archivo principal, `inkling-gptq-u1h4.gguf`, ocupa 7,92 GB y está diseñado para ejecutarse en llama.cpp estándar sin kernels personalizados ni forks del motor, lo que permite desplegar un modelo de arquitectura mixture-of-experts de 26.070.385.152 parámetros totales en GPUs de consumo de 12 GB o memorias unificadas de 16 GB.

El modelo conserva una longitud de contexto de hasta 32.768 tokens con atención flash y, según las mediciones del autor, mantiene una divergencia KL media de 0,101 frente al modelo BF16 de referencia y una puntuación media de tareas de 88,2 sobre 100 (dos ejecuciones), prácticamente idéntica al BF16 (88,8). En pruebas agénticas sobre A100 SXM4 resolvió 91 de 100 tareas, por delante de las cuantizaciones de Unsloth IQ1_M e IQ2_XXS.

La relevancia es inmediata para desarrolladores que necesitan inferencia local de un MoE con calidad cercana a BF16 en hardware modesto: el archivo cabe en 8.480 MiB a 8k de contexto y 9.320 MiB a 32k, y los metadatos indican compatibilidad con endpoints y uso conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (según etiquetas: 24 capas, 1.152 de anchura en down projection, 128 expertos por capa) |
| Parametros totales | 26.070.385.152 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens (recomendado en el ejemplo de uso) |
| Tipos de cuantizacion | GGUF con mezcla de tipos: IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, Q2_0 de cuatro niveles, IQ4_NL, Q5_K, IQ4_XS y Q4_K; etiquetas adicionales: gptq, imatrix |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`inkling-gptq-u1h4.gguf`), 7,92 GB; el repo ocupa 7,9 GB |

## Arquitectura y entrenamiento

Inkling-2-Mini es un transformer de tipo mixture-of-experts con 24 capas, 128 expertos por capa y proyecciones down de anchura 1.152. El proceso de cuantización aplica GPTQ a cada tensor de experto: se calcularon matrices de Hessian por experto (H = XᵀX, suma sobre tokens ponderada por el peso de routing), con un mínimo de 1.130 tokens vistos por el experto menos usado y una mediana de 54.000 tokens por experto. La calibración usó 1.408 secuencias y 918.000 tokens de texto de entrenamiento: 256 ventanas de wiki, web, código y texto de políticas, más 384 conversaciones cortas generadas por el propio Inkling para prompts del split de entrenamiento.

La cuantización de columnas se realiza bloque a bloque con las rutinas exactas de ggml (IQ1_S, IQ2_XXS, etc.), propagando el error de cada bloque mediante el factor de Cholesky de H⁻¹. Para las proyecciones down se utiliza un Q2_0 de cuatro niveles, ya que la anchura de 1.152 excluye los tipos de bloque 256 (K-quants e IQ2_*); el cuantizador del autor busca signo y escala por bloque contra el error ponderado y usa los cuatro niveles, reduciendo el error ponderado a 0,24 veces el del cuantizador de referencia. El layout de tipos sigue el esquema de Unsloth UD-IQ1_M (bits bajos en capas tempranas gate/up, más altos después, y down en 4 bits en las capas 9, 11 y 17). El modelo base se entrenó originalmente con datos no especificados en la información disponible; no hay datos sobre RLHF o DPO.

## Capacidades

- Generación de texto conversacional, marcado como modelo base con uso conversacional en las etiquetas.
- Razonamiento de múltiples pasos y resolución de tareas agénticas: 91 de 100 tareas resueltas en el conjunto de pruebas agénticas sobre A100 SXM4.
- Generación de código y tareas de programación agéntica, evaluadas por el autor en el mismo conjunto.
- Soporte de tool calling / function calling: no disponible explícitamente en la información; el autor menciona pruebas agénticas pero no detalla el mecanismo.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Contexto largo de hasta 32k tokens con atención flash.
- Modo de razonamiento con etiquetas think: no mencionado en la información disponible.

## Casos de uso

- Asistencia de código en local: el modelo puede generar y completar código dentro de un flujo de desarrollo con contexto de 32k tokens, lo que permite incluir varios archivos y el historial de conversación; su tamaño de 7,92 GB lo hace viable en una RTX 3060 de 12 GB o similar.
- Agentes autónomos de tareas de programación: el autor reporta 91/100 tareas agénticas resueltas sobre A100 SXM4, por lo que es adecuado para pipelines que requieren planificación y ejecución de pasos encadenados con llamadas a herramientas.
- Atención al cliente automatizada: las 384 conversaciones de calibración y la etiqueta conversacional indican un ajuste razonable a diálogos multi-turno; con 32k de contexto se pueden mantener sesiones largas sin truncar el historial.
- Asistente de documentación técnica en estaciones sin GPU de gran memoria: con 9.320 MiB a 32k de contexto cabe en una GPU de 12 GB, permitiendo resúmenes y preguntas sobre bases de conocimiento extensas.
- Inferencia en Mac con memoria unificada: el autor estima que el archivo cabe en el límite de working set Metal de 11,84 GiB de un M1 de 16 GB, útil para desarrollo local en portátiles Apple (cifra modelada, no medida).
- Procesamiento por lotes en servidores modestos: llama-server con atención flash soporta un slot y puede servir peticiones de texto de 512 tokens con consumo medido de 8.480 MiB a 8k, apto para backends internos de bajo tráfico.
- Evaluación comparativa de cuantizaciones: el repo incluye scripts (`code/`, `gptqapp.py --step check`) para reproducir bit a bit las cuantizaciones, útil a investigadores que estudian métodos de compresión de MoE.

## Benchmarks y rendimiento

Tabla de la model card comparando el archivo con alternativas de ~8 GB (KL media frente a logits BF16, menor es mejor; tarea media en dos ejecuciones; tareas agénticas sobre A100 SXM4):

| Archivo | Tamano | wiki KL | chat KL | Tarea media (2 ejec.) | Agéntico A100 SXM4 |
|---|---|---|---|---|---|
| base BF16 | 52,2 GB | 0 | 0 | 88,8 | 77 / 100 (28 timeouts) |
| **ours gptq-u1h4** | **7,92 GB** | **0,101** | **0,071** | **88,2** | **91 / 100** |
| Unsloth UD-IQ1_M | 8,02 GB | 0,113 | 0,097 | no ejecutado | no ejecutado |
| ours gptq-v5q5 (anterior) | 8,01 GB | 0,127 | 0,086 | 88,0 | 90 / 100 |
| Unsloth UD-IQ2_XXS | 8,49 GB | 0,098 | 0,083 | 88,2 | 89 / 100 |
| TernaryNet T-Inkling2-Mini | 7,78 GB | 0,072 | 0,132 | 87,2 (una ejec.) | 82 / 100 |

Mediciones realizadas el 2026-12-24 y 2026-12-28 con llama.cpp b580dc1, excepto el archivo de TernaryNet (fork propio, release inkling-v1.2-c653d2e). Las KL se midieron con llama-perplexity `--kl-divergence` sobre 40 fragmentos de 512 tokens. No hay resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8.480 MiB a 8k de contexto y 9.320 MiB a 32k (proceso llama-server, un slot, flash attention, medición sobre A100 con nvidia-smi tras generación de 512 tokens).
- GPU recomendadas: A100 SXM4 para las pruebas del autor; una GPU de 12 GB (12.288 MiB) deja 2,9 GB de margen a 32k de contexto.
- Cabe en GPU de consumo de 12 GB (por ejemplo RTX 3060 12 GB, RTX 4070) y en GPUs de 16 GB con más holgura.
- En Mac: modelado dentro del límite Metal de 11,84 GiB de un M1 de 16 GB (no medido).
- Opciones de despliegue: llama.cpp (`llama-server -m inkling-gptq-u1h4.gguf -c 32768 -ngl 99 -fa on`), descarga con `hf download numinousmuses/Inkling-2-Mini-8GB-GGUF inkling-gptq-u1h4.gguf --local-dir .`; requiere llama.cpp b580dc1 o posterior, sin forks ni kernels personalizados.
- Latencia y throughput: no disponibles; el autor indica que el BF16 decodifica lentamente en una sola A100 y sufre timeouts en la suite agéntica.

## Comparativa con modelos similares

| Modelo | Tamano | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| numinousmuses Inkling-2-Mini-8GB-GGUF | 7,92 GB | 26.070.385.152 totales (base) | 32k | apache-2.0 | wiki KL 0,101; agéntico 91/100 |
| Unsloth UD-IQ1_M (Inkling-2-Mini) | 8,02 GB | igual base | no disponible | apache-2.0 (base) | wiki KL 0,113; 10% peor en wiki y 26% en chat que el archivo citado |
| Unsloth UD-IQ2_XXS (Inkling-2-Mini) | 8,49 GB | igual base | no disponible | apache-2.0 (base) | wiki KL 0,098; empata en tarea media; 0,57 GB mayor |
| TernaryNet T-Inkling2-Mini | 7,78 GB | igual base | no disponible | apache-2.0 (base) | wiki KL 0,072, chat KL 0,132; requiere fork propio de llama.cpp |

## Limitaciones y advertencias

- Riesgo de alucinación inherente al modelo generativo; no hay evaluación de fiabilidad factual en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- El archivo requiere llama.cpp b580dc1 o posterior; las cuantizaciones paternales con Q2_0 de cuatro niveles no pueden reproducirse con `llama-quantize` estándar (se escriben bytes después de la cuantización), aunque la verificación bit a bit está documentada.
- La estimación de memoria en Mac está modelada, no medida, por lo que conviene validar antes de desplegar en producción.
- Los benchmarks provienen del propio autor y no están confirmados por terceros; las pruebas agénticas dependen de una configuración concreta (A100 SXM4, un slot, flash attention).
- Licencia apache-2.0 del modelo base y de la cuantización: permite uso comercial, pero conviene revisar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini`.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia comunitaria de validación.
- SHA-256 del archivo principal: `144486e234c691871641f4be71cf19dd980a6e0f438cf54132b15f4b07c30dab`.

## Enlaces

- Hugging Face: https://huggingface.co/numinousmuses/Inkling-2-Mini-8GB-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
