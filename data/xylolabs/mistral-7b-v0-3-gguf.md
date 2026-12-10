# Xylolabs/Mistral-7B-v0.3-GGUF

## Resumen

Xylolabs/Mistral-7B-v0.3-GGUF es una conversión a formato GGUF y cuantización del modelo base mistralai/Mistral-7B-v0.3, publicada por el usuario Xylolabs. No se trata de un modelo nuevo ni de un fine-tuning: es un artefacto de distribución que empaqueta los pesos originales de Mistral 7B v0.3 en múltiples niveles de cuantización (desde IQ1_S hasta Q8_0) para su ejecución con llama.cpp. El modelo subyacente es un transformer decoder-only denso de 7.248.023.552 parámetros (aproximadamente 7,25 mil millones) desarrollado originalmente por Mistral AI.

La relevancia de esta ficha radica en que el modelo base Mistral 7B v0.3 amplió la ventana de contexto de las versiones anteriores (v0.1 y v0.2, de 8K y 32K respectivamente) hasta 32.768 tokens y añadió un tokenizer v3 con vocabulario ampliado, lo que mejora el soporte multilingüe y la eficiencia de codificación. Esta conversión GGUF permite desplegar el modelo en hardware de consumo y en entornos sin GPU dedicada, manteniendo la licencia Apache 2.0 del original.

El repositorio ocupa 63,3 GB e incluye 18 archivos GGUF con distintos compromisos entre tamaño y fidelidad. La model card reporta métricas de divergencia KL frente a BF16 para el archivo Q4_K_M, lo que permite evaluar la pérdida de calidad introducida por la cuantización. Es un recurso orientado a desarrolladores que necesitan ejecutar Mistral 7B localmente con llama.cpp y quieren elegir el archivo adecuado según su presupuesto de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Mistral 7B) |
| Parametros totales | 7.248.023.552 (7,25 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_M, IQ2_S, IQ3_XXS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K, Q3_K_M, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) y coreano (ko) declarados en la model card; el modelo base tiene cobertura multilingue mas amplia no documentada aqui |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original esta en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral 7B v0.3, un transformer decoder-only denso con atención de ventana deslizante (sliding window attention) y grouped-query attention, entrenado por Mistral AI. La versión v0.3 introduce un tokenizer actualizado (v3) con vocabulario ampliado respecto a v0.1/v0.2, lo que mejora la compresión de texto multilingüe y la eficiencia en la tokenización. La ventana de contexto se fija en 32.768 tokens. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponden a la model card original de Mistral AI, no incluida aquí.

Esta publicación concreta no entrena ni modifica el modelo: realiza la conversión de pesos a GGUF y genera las cuantizaciones. La model card menciona el uso de una build específica de llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8) y la etiqueta "imatrix" en los tags del repositorio, lo que sugiere el uso de matrices de importancia para calibrar algunas cuantizaciones de tipo IQ. No se detalla en la información disponible la metodología exacta de calibración ni el corpus empleado para las matrices de importancia.

## Capacidades

- Generación de texto autoregresiva en modo continuación de prefijo (la model card indica el uso de `llama-completion` con `-no-cnv`, es decir, sin modo conversacional).
- Modelo base sin ajuste de instrucciones: no está diseñado para seguir instrucciones ni para formato de chat de forma nativa.
- Razonamiento y conocimiento general heredados de Mistral 7B v0.3.
- Capacidad de generación de código y matemáticas como modelo base, sin garantías de formato.
- Soporte multilingüe: la model card declara inglés y coreano; el tokenizer v3 del modelo base amplía la cobertura respecto a versiones anteriores.
- No se documenta soporte de tool calling ni function calling en esta publicación.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni de etiquetas think.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Generación de texto y continuación de documentos: el modelo puede completar prefijos de texto largos gracias a su ventana de 32K tokens, útil para redacción asistida por lotes o generación de borradores sin necesidad de GPU dedicada.
- Experimentación e investigación en entornos con recursos limitados: las cuantizaciones IQ1/IQ2 (entre 1,6 y 2,8 GB) permiten ejecutar el modelo en portátiles y equipos sin GPU, facilitando la reproducción de experimentos y la docencia.
- Despliegue en CPU con llama.cpp: al ser un GGUF, se integra directamente en pipelines de inferencia local mediante `llama-completion` o `llama-server`, sin dependencias de CUDA.
- Base para fine-tuning posterior: al ser un modelo base Apache 2.0, puede servir como punto de partida para ajustes supervisados o LoRA en tareas específicas antes de cuantizar de nuevo.
- Prototipado rápido de aplicaciones de texto: el archivo Q4_K_M (4,4 GB) cabe en GPUs de consumo de 8 GB o más y permite iterar sobre prompts y flujos de generación sin coste de API.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de divergencia KL frente a BF16, lo que permite estudiar el impacto de cada nivel de cuantización en la calidad de salida para una tarea concreta.
- Inferencia en entornos edge o air-gapped: al no requerir conexión ni servicios externos, es adecuado para despliegues en máquinas aisladas con requisitos de privacidad.

## Benchmarks y rendimiento

La model card reporta únicamente métricas de fidelidad de cuantización frente a BF16 para el archivo Q4_K_M, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Q4_K_M (4,373 GB) |
|---|---|
| WikiText-2 KL | 0,008046 |
| WikiText-2 top-1 | 95,789 % |
| Held-out KL | 0,008078 |
| Held-out top-1 | 95,265 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta conversión. Los benchmarks del modelo base Mistral 7B v0.3 deben consultarse en la model card original de Mistral AI.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más overhead de contexto KV cache. Para Q4_K_M (4,4 GB) se recomienda al menos 6-8 GB de memoria total; para Q8_0 (7,7 GB) se recomienda 10-12 GB; para IQ2_XXS (2,0 GB) basta con 3-4 GB.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) con Q4_K_M y contexto 32K según la tabla del autor; también RTX 5090 (32 GB), RTX 6000 Ada, H100 (80 GB), B200 (192 GB) y B300 (288 GB) figuran en la tabla del autor, aunque para este tamaño de modelo son sobredimensionadas.
- Cabe en GPU de consumo: sí. Cualquier GPU con 8 GB o más puede ejecutar Q4_K_M; con 4 GB se pueden usar cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp (build indicada en la model card), llama-server, y por compatibilidad de formato GGUF también Ollama y otros runners basados en llama.cpp. vLLM y TGI no son compatibles directamente con GGUF en esta publicación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-GGUF | 7,25 B | 32K | Apache 2.0 | GGUF (18 cuantizaciones) | Conversion del base Mistral 7B v0.3 |
| mistralai/Mistral-7B-v0.3 | 7,25 B | 32K | Apache 2.0 | safetensors | Modelo base original |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25 B | 32K | Apache 2.0 | safetensors | Version ajustada a instrucciones del mismo base |
| Llama 3.1 8B | 8,03 B | 128K | Llama 3.1 Community License | safetensors, GGUF | Mayor contexto, licencia no Apache |

No se dispone en la información proporcionada de comparativas de rendimiento entre estas alternativas para esta conversión concreta.

## Limitaciones y advertencias

- Es un modelo base, no ajustado a instrucciones: no sigue instrucciones de forma fiable ni mantiene formato de chat; para uso conversacional conviene partir de Mistral-7B-Instruct-v0.3.
- Riesgo de alucinación inherente a los modelos de lenguaje de 7B; sin RLHF específico en esta publicación.
- Sesgos conocidos del modelo base Mistral 7B v0.3, no documentados en esta model card; deben evaluarse en el modelo original.
- Idiomas declarados limitados a inglés y coreano; el rendimiento en castellano no está garantizado ni documentado.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1, IQ2, IQ3, Q2_K, Q3_K_M) degradan la calidad de forma notable; la model card las etiqueta como "para uso con memoria limitada".
- El archivo Q4_K_M aparece con fecha de actualización 2026-12-06 según la sección Updates, mientras que el resto de archivos figuran como "pending"; conviene verificar la integridad de cada archivo antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y citar la release original de Mistral 7B v0.3.
- No se documentan garantías de soporte ni mantenimiento por parte del autor de la conversión.
- El repositorio ocupa 63,3 GB; descargar solo el archivo necesario para evitar consumo innecesario de almacenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-GGUF
- Modelo base original: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Build de llama.cpp referenciada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de cuantizacion: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-GGUF/blob/main/LICENSE
