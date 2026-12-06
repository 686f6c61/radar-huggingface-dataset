# yogeshncoder/adaption_ai_hallucination_audit_data_

## Resumen

adaption_ai_hallucination_audit_data_ es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base mistralai/Mixtral-8x7B-Instruct-v0.1. Lo desarrolla el usuario yogeshncoder utilizando AutoScientist, la herramienta de entrenamiento automatizado de Adaption Labs. No se trata de un modelo independiente, sino de un conjunto de pesos de adaptacion de bajo rango (0,2 GB) que debe cargarse sobre el Mixtral-8x7B-Instruct original para funcionar.

El adaptador esta especializado en el dominio que su nombre indica: auditoria de alucinaciones. Se entreno sobre un dataset de 5.680 filas con formato de chat, con una distribucion tematica muy dispersa (43% en la categoria "other", 16% tecnologia, 10% educacion academica y porcentajes menores en areas como legal, codigo, matematicas o medicina). El objetivo declarado es mejorar el comportamiento del modelo base en tareas relacionadas con la deteccion y evaluacion de alucinaciones, aunque la model card solo reporta una win rate del 84% en el dominio "general" frente al modelo base.

Es relevante ahora porque ejemplifica el flujo de trabajo de Adaption Labs: adaptacion automatica de modelos abiertos grandes mediante LoRA con hiperparametros fijados por su sistema (r=64, alpha=128, dropout 0,05, 5 epocas, learning rate 2e-4). El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto de experimentacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (Mixtral-8x7B-Instruct-v0.1) |
| Parametros totales | 46,7B (modelo base); el adaptador ocupa 0,2 GB |
| Parametros activos | 12,9B (modelo base Mixtral, 8 expertos de 7B con top-2 routing) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mixtral soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Modulos entrenados | k_proj, o_proj, q_proj, v_proj |
| Rango LoRA (r) | 64 |
| LoRA alpha | 128 |
| LoRA dropout | 0,05 |
| Epocas | 5 |
| Learning rate | 2e-4 (scheduler cosine, warmup 0,05) |
| Formato de datos | chat |
| Metodo de entrenamiento | SFT con AutoScientist (Adaption Labs) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mixtral-8x7B-Instruct-v0.1, un transformer de tipo Mixture of Experts con 8 expertos y routing top-2, 46,7B parametros totales y aproximadamente 12,9B activos por token. La adaptacion LoRA se limita a las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) con rango 64 y alpha 128, lo que implica una tasa de aprendizaje efectiva elevada sobre los pesos inyectados. No se entrenan las capas MLP ni los expertos, de modo que la especializacion se concentra en el mecanismo de atencion.

El entrenamiento se realizo con SFT en formato chat sobre 5.680 filas del dataset ai_hallucination_audit_data (aumentado), con 5 epocas, batch size maximo, weight decay 0,01, max_grad_norm 1,0 y 5 evaluaciones intermedias. La distribucion del dataset es muy heterogenea: el 43% cae en "other", lo que sugiere datos no clasificados o de proposito general, y las categorias tecnicas y academicas suman apenas un 26%. No se menciona uso de RLHF, DPO ni decodificacion especulativa. La model card no detalla la composicion exacta del dataset ni el proceso de aumento de datos.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Mixtral-8x7B-Instruct.
- Razonamiento y respuesta multi-turno heredados del modelo base.
- Especializacion declarada en auditoria de alucinaciones: identificacion y evaluacion de afirmaciones factuales en respuestas generadas.
- Soporte de tool calling y function calling heredado del modelo base (no verificado especificamente en el adaptador).
- Capacidades de agente y razonamiento multi-paso heredadas del base.
- Capacidades multilingues limitadas al ingles segun la model card, aunque el base soporta varios idiomas.
- No se reportan capacidades de vision, audio ni modo thinking especifico.

## Casos de uso

- Auditoria de respuestas generadas: el adaptador puede emplearse para revisar salidas de otros LLM y senalar afirmaciones potencialmente alucinadas, aprovechando su entrenamiento especifico en el dominio.
- Control de calidad en pipelines RAG: integrar el adaptador como verificador secundario que contrasta las respuestas del generador principal con las fuentes recuperadas antes de mostrarlas al usuario.
- Evaluacion de factualidad en entornos academicos: usar el modelo para clasificar y anotar respuestas de sistemas de IA en estudios sobre alucinacion, dado el sesgo del dataset hacia contenido academico-educativo.
- Moderacion de contenido informativo: desplegar el adaptador como capa de revision en plataformas que publican contenido generado automaticamente en ingles.
- Investigacion sobre LoRA y adaptacion: sirve como caso de estudio reproducible del pipeline AutoScientist de Adaption Labs, con hiperparametros y configuracion publicados.
- Prototipado de asistentes especializados en verificacion: combinado con el base Mixtral, permite construir un asistente que responde y autoevalua la fiabilidad de sus afirmaciones en dominios tecnicos y legales.
- Fine-tuning incremental: el adaptador puede servir como punto de partida para experimentos adicionales de LoRA sobre Mixtral en tareas de auditoria.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 84% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la win rate del 84% en el dominio general frente al modelo base, sin detalle del conjunto de evaluacion, el numero de muestras ni el protocolo de comparacion.

## Requisitos de hardware

- El adaptador en si ocupa 0,2 GB, pero requiere cargar el modelo base Mixtral-8x7B-Instruct completo (46,7B parametros).
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 90-100 GB, lo que exige multiples GPU o una GPU de gran memoria.
- VRAM estimada con cuantizacion 4-bit (GPTQ/AWQ/GGUF Q4): en torno a 24-28 GB, viable en una RTX 4090 (24 GB) con margen ajustado o en una A6000 (48 GB) con holgura.
- GPU recomendadas: H100 80GB, A100 80GB, 2x A100 40GB o 2x RTX 4090 para FP16; RTX 4090 o A6000 para cuantizacion 4-bit.
- Opciones de despliegue: transformers + PEFT (merge_and_unload segun la model card), vLLM, TGI, llama.cpp/Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_ai_hallucination_audit_data_ (este) | 46,7B base + LoRA | no disponible | Auditoria de alucinaciones | other | Hugging Face, 0 descargas |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46,7B (12,9B activos) | 32.768 tokens | Instruccion general | Apache 2.0 | Ampliamente disponible |
| Adaptadores LoRA genericos sobre Mixtral | 46,7B base + LoRA | depende del base | Variable | Variable | Multiples en Hugging Face |

La comparativa directa con otros adaptadores especializados en deteccion de alucinaciones no esta disponible en la informacion proporcionada. Frente al modelo base, la unica ventaja cuantificada es la win rate del 84% en el dominio general, sin datos que permitan evaluar si esa mejora se traslada a tareas especificas de auditoria.

## Limitaciones y advertencias

- La licencia es "other": no se especifican los terminos exactos, por lo que el uso comercial requiere consultar la model card o contactar con el autor.
- El adaptador solo declara soporte para ingles; su rendimiento en castellano u otros idiomas no esta verificado.
- El dataset de entrenamiento tiene una distribucion muy desequilibrada (43% "other"), lo que puede introducir sesgos hacia respuestas genericas.
- No se han publicado benchmarks estandar, solo una win rate del 84% sin protocolo detallado; la evidencia de mejora es limitada.
- Riesgo de alucinacion persistente: el adaptador se entrena sobre el modelo base y no elimina los fallos factuales del mismo, solo los modula en el dominio de entrenamiento.
- El modelo base Mixtral-8x7B-Instruct puede presentar sesgos conocidos de genero, raza y cultura que el adaptador no corrige.
- Requiere cargar el modelo base completo (46,7B parametros), lo que implica costes de infraestructura elevados para produccion.
- Repo con 0 descargas y 0 likes: no hay evidencia de validacion por la comunidad ni de uso en produccion.
- El proceso de "aumento de datos" del dataset no se detalla, lo que dificulta reproducir el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yogeshncoder/adaption_ai_hallucination_audit_data_
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Adaption Labs: https://adaptionlabs.ai
