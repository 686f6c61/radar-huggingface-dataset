# Xylolabs/Llama-3.1-8B-MLX-6bit

## Resumen

Llama-3.1-8B-MLX-6bit es una conversión cuantizada a 6 bits del modelo meta-llama/Llama-3.1-8B, publicada por Xylolabs para su uso con la librería MLX de Apple. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución de los pesos originales de Meta comprimidos mediante cuantización de 6 bits, empaquetados en formato safetensors y optimizados para ejecutarse en hardware Apple Silicon a través del framework MLX.

El modelo base, Llama 3.1 8B, es un transformer autorregresivo con atención de consultas agrupadas (GQA), 8 mil millones de parámetros, ventana de contexto de 128 000 tokens y entrenamiento sobre más de 15 billones de tokens con corte de conocimiento en diciembre de 2023. La versión de Xylolabs conserva esas capacidades y añade una tabla de métricas de fidelidad frente a la referencia BF16, lo que permite evaluar la pérdida de precisión introducida por la cuantización.

La relevancia de esta ficha radica en que ofrece un punto de equilibrio entre tamaño en disco (6,9 GB) y calidad (97,12 % de coincidencia top-1 en WikiText-2), lo que lo hace atractivo para desplegar Llama 3.1 8B en equipos con memoria unificada limitada sin recurrir a cuantizaciones de 4 bits, que degradan notablemente la fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con GQA (herencia de Llama 3.1) |
| Parametros totales | 8B (modelo base; recuento sin verificar en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (modelo base) |
| Tipos de cuantizacion | 6 bits (esta release); la familia incluye 3, 4, 6 y 8 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (segun model card del base) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer autorregresivo con atención de consultas agrupadas (GQA) para mejorar la escalabilidad en inferencia, entrenado por Meta sobre una mezcla nueva de datos públicos en línea que supera los 15 billones de tokens. Las versiones instruct se alinearon mediante SFT y RLHF para mejorar la utilidad y la seguridad de las respuestas. El corte de conocimiento es diciembre de 2023.

Xylolabs no reentrena el modelo: aplica cuantización de 6 bits sobre los pesos BF16 originales (commit d04e592bb4f6) y los empaqueta en el formato nativo de MLX. La model card reporta métricas de fidelidad frente a la referencia BF16 (divergencia KL y coincidencia top-1) sobre WikiText-2, un conjunto de chat y un conjunto held-out, lo que constituye la innovación técnica principal de esta release: transparencia cuantitativa sobre la degradación introducida por la compresión.

## Capacidades

- Generación de texto en modo chat y completado, heredadas del modelo instruct de Llama 3.1 8B.
- Razonamiento general y respuesta a preguntas sobre conocimiento con corte en diciembre de 2023.
- Generación de código y texto multilingüe en los ocho idiomas soportados por el modelo base.
- Soporte de conversaciones multi-turno gracias a la ventana de 128 000 tokens del modelo base.
- Compatibilidad con el ecosistema MLX (`mlx_lm.generate`), lo que permite ejecución nativa en Apple Silicon.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito para esta release cuantizada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx_lm.generate` sobre memoria unificada de Apple Silicon, lo que permite tener un asistente privado sin conexión a servicios en la nube y con 128 000 tokens de contexto para conversaciones largas.
- Procesamiento de documentos extensos en local: la ventana de 128 000 tokens permite resumir o extraer información de contratos, informes o artículos largos sin truncar, ejecutando todo en el portátil del usuario.
- Generación de código en entornos de desarrollo con Apple Silicon: útil para autocompletado, explicación de fragmentos y refactorización dentro de IDEs o scripts que invoquen MLX, manteniendo el código en la máquina local.
- Prototipado rápido de aplicaciones NLP: al ocupar 6,9 GB en disco y cargarse con MLX, sirve para validar pipelines de generación de texto antes de migrar a despliegues mayores en servidor.
- Traducción y redacción multilingüe: cubre inglés, alemán, francés, italiano, portugués, hindi, español y tailandés, adecuado para borradores y adaptación de contenido entre esos idiomas.
- Investigación sobre cuantización: la tabla de métricas KL y top-1 frente a BF16 convierte esta release en un punto de referencia para estudiar el impacto de la cuantización de 6 bits en tareas de generación.
- Educación y demos offline: permite montar talleres o demostraciones de LLM en aulas con equipos Apple sin depender de red ni de GPUs dedicadas.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,90 GB | 0,002927 | 97,12 % | 0,001657 | 97,94 % | 0,002140 | 97,20 % | 6/7 |
| Xylolabs MLX 8-bit | 8,54 GB | 0,000621 | 98,10 % | 0,000415 | 98,69 % | 0,000571 | 98,10 % | no disponible |
| Xylolabs MLX 4-bit | 4,64 GB | 0,038611 | 90,68 % | 0,024559 | 92,86 % | 0,027745 | 90,04 % | no disponible |
| Xylolabs MLX 3-bit | 4,164 GB | 0,129544 | 85,14 % | 0,075244 | 88,33 % | 0,102968 | 83,92 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta release cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 6,9 GB; se recomienda al menos 8 GB de memoria unificada libre para cargar los pesos y algo más para el contexto y el estado de inferencia.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX; no está pensado para GPUs NVIDIA.
- ¿Cabe en hardware de consumo? Sí, en equipos Apple con 16 GB o más de memoria unificada; en configuraciones de 8 GB puede ser ajustado según la longitud de contexto.
- Opciones de despliegue: `mlx_lm` (CLI y API Python) es la vía documentada; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---:|---:|---|---|
| Xylolabs Llama-3.1-8B-MLX-6bit | 8B | 128k | 6,90 GB | Llama 3.1 Community | Cuantizacion 6 bits para MLX; top-1 97,12 % en WikiText-2 |
| Xylolabs Llama-3.1-8B-MLX-8bit | 8B | 128k | 8,54 GB | Llama 3.1 Community | Mayor fidelidad (98,10 % top-1) a costa de mas memoria |
| Xylolabs Llama-3.1-8B-MLX-4bit | 8B | 128k | 4,64 GB | Llama 3.1 Community | Menor huella (4,64 GB) pero caida a 90,68 % top-1 |
| meta-llama/Llama-3.1-8B (BF16) | 8B | 128k | no disponible en la informacion | Llama 3.1 Community | Referencia de fidelidad y precision completa |

## Limitaciones y advertencias

- La cuantización de 6 bits introduce divergencia respecto a BF16 (KL de 0,002927 en WikiText-2 y 97,12 % de coincidencia top-1), por lo que no es equivalente bit a bit al modelo original.
- El modelo base es estático con corte de conocimiento en diciembre de 2023; no conoce eventos posteriores.
- Riesgo de alucinación inherente a los LLM de 8B, especialmente en tareas de conocimiento factual especializado.
- Los idiomas soportados son los del modelo base; no se garantiza un rendimiento uniforme fuera de los ocho idiomas listados.
- La licencia Llama 3.1 Community impone restricciones de uso comercial (incluida la política de uso aceptable) que deben revisarse antes de desplegar en producción.
- Esta release está orientada a MLX; no se documenta compatibilidad con otros runtimes, lo que limita su portabilidad fuera del ecosistema Apple.
- No se reportan evaluaciones de seguridad ni de sesgos específicas para esta conversión cuantizada.
- El recuento de parámetros del repo está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-6bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-3bit
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio Llama: https://github.com/meta-llama/llama3
- Recetas de Llama: https://github.com/meta-llama/llama-recipes
- Paper referenciado (arXiv 2204.05149): https://arxiv.org/abs/2204.05149
