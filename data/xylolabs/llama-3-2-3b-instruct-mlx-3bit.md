# Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit

## Resumen

Llama-3.2-3B-Instruct-MLX-3bit es una version cuantizada a 3 bits del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs. El modelo original lo desarrollo Meta y forma parte de la familia Llama 3.2, una coleccion de LLMs multilingues de tipo texto a texto en tamanos de 1B y 3B, optimizados para dialogos multilingues y tareas agenticas como recuperacion de conocimiento y resumen. Esta version concreta aplica cuantizacion de 3 bits sobre los pesos en formato MLX, pensada para ejecucion en hardware Apple Silicon mediante la libreria mlx.

El modelo resuelve el problema de desplegar un asistente conversacional de 3.210 millones de parametros en entornos con memoria muy limitada. El repositorio ocupa 1,7 GB y el archivo de pesos cuantizado pesa 1,68 GB, lo que permite ejecutar el modelo en equipos con poca memoria unificada. La cuantizacion se situa por debajo de 4,5 bits por peso, segun indica el autor, y esta orientada explicitamente a usos con restricciones de memoria.

La relevancia actual radica en que ofrece un equilibrio entre tamano reducido y calidad aceptable: mantiene un 85,86% de coincidencia top-1 en WikiText-2 y un 81,71% en el conjunto held-out respecto a la referencia BF16, con una comprobacion de respuesta de 7/7. Es una opcion practica para prototipado local en Mac, aunque con una perdida de fidelidad notable frente a las versiones de 4, 6 y 8 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo optimizado, con Grouped-Query Attention (GQA) y embeddings compartidos |
| Parametros totales | 3.210 millones (3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128k en el modelo original; 8k en la version cuantizada segun la model card |
| Tipos de cuantizacion | 3 bits (esta version); el autor publica tambien variantes de 4, 6 y 8 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (soporte oficial) |
| Licencia | Llama 3.2 Community License (licencia comercial personalizada) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer autorregresivo que emplea Grouped-Query Attention (GQA) para mejorar la escalabilidad en inferencia y embeddings compartidos. Segun la model card de Meta, el modelo fue entrenado con hasta 9 billones (9T) de tokens sobre una mezcla nueva de datos online publicos, con fecha de corte de conocimiento en diciembre de 2023. Las versiones instruct se alinearon mediante supervised fine-tuning (SFT) y reinforcement learning with human feedback (RLHF) para ajustarse a las preferencias humanas en cuanto a utilidad y seguridad.

La innovacion de esta publicacion concreta es la cuantizacion a 3 bits en formato MLX, realizada por Xylolabs a partir del checkpoint `0cb88a4f764b` del modelo original. El autor reporta metricas de divergencia KL frente a la referencia BF16 en tres conjuntos (WikiText-2, Chat y Held-out), ademas de la tasa de coincidencia top-1, lo que permite evaluar la perdida de calidad introducida por la cuantizacion. No se detalla en la informacion disponible la tecnica exacta de cuantizacion mas alla de la referencia a la herramienta tensix-bfp-gptq del repositorio del autor.

## Capacidades

- Generacion de texto y conversacion multilingue en ocho idiomas oficiales.
- Razonamiento y respuesta a instrucciones gracias al ajuste SFT y RLHF del modelo base.
- Generacion de codigo, ya que el modelo original produce texto y codigo multilingue.
- Casos de uso agenticos: recuperacion de conocimiento y resumen, segun la model card de Meta.
- Asistentes de escritura para movil y reescritura de consultas y prompts.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta modo thinking ni capacidades de vision o audio; es un modelo exclusivamente de texto.

## Casos de uso

- Prototipado local en Apple Silicon: ejecutable con `mlx_lm.generate` en Macs con memoria unificada limitada, gracias a sus 1,68 GB de pesos, lo que permite iterar sobre prompts sin infraestructura de GPU dedicada.
- Asistente conversacional de bajo consumo: adecuado para chatbots de escritorio o demos donde el espacio de memoria es critico y se acepta una fidelidad top-1 en torno al 85% respecto a BF16.
- Resumen de documentos: el modelo base esta optimizado para resumen y recuperacion de conocimiento; con la ventana de 8k de la version cuantizada puede procesar articulos y actas de reunion de longitud media.
- Generacion de codigo en entornos educativos: el modelo base produce codigo multilingue, util para autocompletado o explicacion de fragmentos en herramientas de aprendizaje sin conexion.
- Traduccion y asistencia multilingue: con soporte oficial de espanol, ingles, frances, aleman, italiano, portugues, hindi y thai, sirve para tareas de traduccion ligera o reescritura en esos idiomas.
- Reescritura de consultas y prompts: aplicable en pipelines de busqueda o RAG donde se necesita reformular la pregunta del usuario antes de la recuperacion, con latencia baja en hardware de consumo.
- Pruebas de regresion de cuantizacion: util como referencia practica para comparar la perdida de calidad de 3 bits frente a las variantes de 4, 6 y 8 bits del mismo autor antes de decidir el despliegue definitivo.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a la referencia BF16 (divergencia KL y coincidencia top-1). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Version | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 1,68 GB | 0,097052 | 85,86% | 0,104113 | 86,78% | 0,112110 | 81,71% | 7/7 |
| MLX 4-bit | 1,85 GB | 0,037574 | 90,15% | 0,041731 | 91,31% | 0,050510 | 87,10% | no disponible |
| MLX 6-bit | 2,77 GB | 0,001929 | 97,65% | 0,002904 | 97,80% | 0,002717 | 96,71% | 7/7 |
| MLX 8-bit | 3,41 GB | 0,001313 | 98,14% | 0,001379 | 98,69% | 0,001863 | 97,75% | no disponible |

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 1,7 GB solo para los pesos; con overhead de ejecucion conviene disponer de al menos 3-4 GB libres.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores) mediante la libreria MLX; no esta pensado para GPU NVIDIA ni AMD.
- Cabe en cualquier Mac con memoria unificada de 8 GB o superior; en equipos de 16 GB o mas deja margen amplio para el contexto.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`) es la via documentada; otras herramientas como llama.cpp, vLLM, Ollama o TGI no son compatibles de forma nativa con el formato MLX de este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct MLX 3-bit | 3,21B | 8k | 85,86% top-1 (WikiText-2) | Llama 3.2 Community | MLX, 1,68 GB |
| Xylolabs Llama-3.2-3B-Instruct MLX 4-bit | 3,21B | no disponible | 90,15% top-1 (WikiText-2) | Llama 3.2 Community | MLX, 1,85 GB |
| Xylolabs Llama-3.2-3B-Instruct MLX 8-bit | 3,21B | no disponible | 98,14% top-1 (WikiText-2) | Llama 3.2 Community | MLX, 3,41 GB |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3,21B | 128k | referencia | Llama 3.2 Community | safetensors originales |

La variante de 4 bits ocupa solo 0,17 GB mas que la de 3 bits y mejora la coincidencia top-1 en WikiText-2 de 85,86% a 90,15%, por lo que la de 3 bits solo se justifica cuando la memoria es un limite estricto.

## Limitaciones y advertencias

- Perdida de calidad apreciable: la divergencia KL de 0,097 en WikiText-2 y el 81,71% de top-1 en held-out indican degradacion frente a BF16; no es recomendable para tareas que exijan alta fidelidad.
- Ventana de contexto reducida: la version cuantizada figura con 8k tokens frente a los 128k del modelo original, lo que limita casos de uso con documentos largos.
- Riesgo de alucinacion inherente a los LLM de 3B, acentuado por la cuantizacion agresiva a 3 bits.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo hereda los del dataset de entrenamiento de Meta.
- Restricciones de licencia: la Llama 3.2 Community License es un acuerdo comercial personalizado con politica de uso aceptable; es necesario revisar `LICENSE.txt` y `USE_POLICY.md` antes de un uso comercial.
- Dependencia de hardware Apple: el formato MLX no es portable a GPUs NVIDIA o AMD sin conversion previa.
- Proyecto con muy baja adopcion: 75 descargas y 0 likes en el momento de la consulta, sin garantias de mantenimiento futuro por parte del autor.
- Modelo estatico: entrenado sobre un dataset offline con corte en diciembre de 2023; no incorpora conocimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Variante 4 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.2: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Repositorio de recetas de Llama: https://github.com/meta-llama/llama-recipes
- README de modelos Llama: https://github.com/meta-llama/llama-models/blob/main/README.md
