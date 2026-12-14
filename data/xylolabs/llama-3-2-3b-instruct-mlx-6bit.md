# Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit

## Resumen

Llama-3.2-3B-Instruct-MLX-6bit es una version cuantizada a 6 bits del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion eficiente en hardware Apple Silicon. El modelo base, desarrollado por Meta y liberado en septiembre de 2024, es un transformer autoregresivo de 3.210 millones de parametros, instruction-tuned mediante SFT y RLHF, orientado a dialogos multilingues, recuperacion agentica y tareas de resumen. Esta version concreta reduce el peso de los pesos a 2,77 GB gracias a la cuantizacion de 6 bits, manteniendo una fidelidad muy alta respecto a la referencia BF16 (KL de 0,001929 en WikiText-2 y 97,65 % de acuerdo top-1).

La relevancia de esta ficha reside en que ofrece un punto de equilibrio poco habitual entre tamano y calidad: frente a la cuantizacion de 4 bits (1,85 GB), que degrada el acuerdo top-1 hasta el 90,15 %, la variante de 6 bits conserva mas del 97 % de fidelidad con solo un 50 % mas de almacenamiento. Esto la hace atractiva para despliegues en portatiles Mac con memoria unificada limitada, donde el modelo puede ejecutarse integramente en GPU sin necesidad de servidores dedicados.

El modelo hereda la ventana de contexto de la familia Llama 3.2 (128k tokens en la version original, aunque la model card de la version cuantizada indica 8k para las variantes cuantizadas), soporte de GQA y embeddings compartidos, y una licencia Llama 3.2 Community que permite uso comercial bajo condiciones. La model card incluye metricas de divergencia KL y acuerdo top-1 frente a BF16, lo que facilita la evaluacion objetiva del impacto de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo optimizado (Llama 3.2), con Grouped-Query Attention (GQA) y embeddings compartidos |
| Parametros totales | 3.210 millones (3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128k tokens en el modelo original; 8k tokens indicado para la version cuantizada en la model card |
| Tipos de cuantizacion | 6 bits (esta release); la familia Xylolabs incluye tambien 8, 4 y 3 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (soporte oficial); entrenado en una coleccion mas amplia |
| Licencia | Llama 3.2 Community License (acuerdo comercial personalizado) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Llama 3.2: un transformer autoregresivo con atencion de consultas agrupadas (GQA) para mejorar la escalabilidad en inferencia y embeddings compartidos entre la capa de entrada y la de salida. Fue preentrenado con hasta 9 billones de tokens de una mezcla nueva de datos publicos en linea, con fecha de corte de conocimiento en diciembre de 2023. La version Instruct se alinea mediante supervised fine-tuning (SFT) y reinforcement learning with human feedback (RLHF) para mejorar utilidad y seguridad.

La release de Xylolabs no modifica la arquitectura: aplica cuantizacion de 6 bits sobre los pesos BF16 originales (commit `0cb88a4f764b`) y los empaqueta en el formato MLX, optimizado para el framework MLX de Apple. La model card reporta metricas de fidelidad frente a la referencia BF16: divergencia KL de 0,001929 en WikiText-2, 0,002904 en el conjunto de chat y 0,002717 en held-out, con acuerdos top-1 de 97,65 %, 97,80 % y 96,71 % respectivamente, y una verificacion de respuesta de 7/7. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal en esta release.

## Capacidades

- Generacion de texto multilingue en ocho idiomas oficiales (ingles, aleman, frances, italiano, portugues, hindi, espanol y thai), con capacidad de generalization a otros idiomas.
- Razonamiento y dialogo multi-turno orientado a asistentes conversacionales.
- Generacion de codigo y respuesta a consultas tecnicas, heredada del entrenamiento del modelo base.
- Soporte de aplicaciones agenticas: recuperacion de conocimiento (RAG) y resumen de documentos, segun la model card de Meta.
- Reescritura de consultas y prompts, util para asistentes de escritura en movil.
- Capacidad de instruction-following gracias al ajuste SFT + RLHF.
- No se documenta soporte explicito de tool calling, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistentes de escritura en portatiles Mac: el modelo puede ejecutarse integramente en memoria unificada de un Mac con Apple Silicon gracias al formato MLX y a sus 2,77 GB de pesos, ofreciendo reescritura y generacion de texto sin conexion.
- Chatbot de atencion al cliente en espanol: con contexto de hasta 8k tokens en la version cuantizada, puede gestionar conversaciones multi-turno con historial extenso y documentacion de soporte embebida.
- Resumen de documentos y actas: adecuado para pipelines de resumen sobre textos largos dentro del limite de contexto, con buena fidelidad respecto a BF16 segun las metricas KL reportadas.
- Prototipado rapido en investigacion: al ser una release MLX ligera, permite iterar sobre prompts y evaluaciones en local sin depender de GPUs dedicadas.
- Generacion de codigo en entornos de desarrollo locales: util para autocompletado y explicacion de fragmentos en editores sobre macOS, aunque sin tool calling documentado.
- Traduccion y reescritura multilingue: cubre los ocho idiomas oficiales de Llama 3.2, apropiado para herramientas de productividad en equipos internacionales.
- Educacion y tutoria automatizada: el modelo puede mantener dialogos explicativos multi-turno con contexto suficiente para seguir el hilo de una leccion.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 2,77 GB | 0,001929 | 97,65 % | 0,002904 | 97,80 % | 0,002717 | 96,71 % | 7/7 |
| Xylolabs MLX 8-bit | 3,41 GB | 0,001313 | 98,14 % | 0,001379 | 98,69 % | 0,001863 | 97,75 % | no disponible |
| Xylolabs MLX 4-bit | 1,85 GB | 0,037574 | 90,15 % | 0,041731 | 91,31 % | 0,050510 | 87,10 % | no disponible |
| Xylolabs MLX 3-bit | 1,68 GB | 0,097052 | 85,86 % | 0,104113 | 86,78 % | 0,112110 | 81,71 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 2,77 GB en 6 bits; en la practica se necesita memoria adicional para el contexto y el estado de inferencia, por lo que se recomienda al menos 4-6 GB de memoria unificada disponible.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada suficiente; el formato MLX no esta pensado para GPUs NVIDIA o AMD.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; tambien en Macs con 16 GB o mas para contextos largos.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate` documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-MLX-6bit | 3,21B | 8k (cuantizado) | MLX safetensors | Llama 3.2 Community | Hugging Face, 77 descargas |
| Xylolabs Llama-3.2-3B-Instruct-MLX-8bit | 3,21B | 8k (cuantizado) | MLX safetensors | Llama 3.2 Community | Hugging Face |
| Xylolabs Llama-3.2-3B-Instruct-MLX-4bit | 3,21B | 8k (cuantizado) | MLX safetensors | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3,21B | 128k | safetensors | Llama 3.2 Community | Hugging Face |

La comparativa se limita a variantes de cuantizacion del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento en tareas que permitan comparar con modelos de otros desarrolladores. Las diferencias medibles entre variantes son el tamano (1,68-3,41 GB) y la fidelidad top-1 frente a BF16 (81,71 %-98,69 %).

## Limitaciones y advertencias

- Sesgos: el modelo base puede heredar sesgos presentes en los datos de preentrenamiento; la model card de Meta no detalla evaluaciones de sesgo especificas para esta release.
- Alucinacion: como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en tareas factuales o con contexto insuficiente.
- Contexto reducido en la version cuantizada: la model card indica 8k tokens para las variantes cuantizadas frente a los 128k del modelo original, lo que limita casos de uso con documentos muy largos.
- Idioma: el soporte oficial se limita a ocho idiomas; el rendimiento en otros idiomas puede degradarse y requiere validacion.
- Licencia: la Llama 3.2 Community License es un acuerdo comercial personalizado con condiciones de uso aceptable (`USE_POLICY.md`) y obligaciones de atribucion ("Built with Llama"); es necesario revisarla antes de un despliegue comercial.
- Formato propietario: al estar en formato MLX, no es directamente portable a ecosistemas NVIDIA ni a herramientas como vLLM o llama.cpp sin conversion adicional.
- Estado estatico: el modelo se entreno sobre un dataset offline con corte en diciembre de 2023; no incorpora conocimiento posterior.
- Baja adopcion: 77 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Variante 8 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Licencia Llama 3.2: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Repositorio Llama Models: https://github.com/meta-llama/llama-models/blob/main/README.md
- Llama Recipes: https://github.com/meta-llama/llama-recipes
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper de referencia (arXiv:2204.05149): https://arxiv.org/abs/2204.05149
- Paper de referencia (arXiv:2405.16406): https://arxiv.org/abs/2405.16406
