# Polydim-Einsof/qwen3-1.5b-pmtp

## Resumen

qwen3-1.5b-pmtp es un artefacto publicado por el usuario Polydim-Einsof sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. A pesar del nombre, el repositorio no contiene un modelo afinado al uso ni un adaptador PEFT convencional: la model card lo describe explicitamente como un "Continuous Stiefel Procrustes Projector" no cargable con PEFT (`peft_loadable: false`), compuesto por matrices de proyeccion isometrica (`pmtp_projection` y `stiefel_matrix`) orientadas a un supuesto protocolo de transferencia de memoria compartida denominado PMTP (Phantom Memory Transfer Protocol).

El modelo base subyacente es Qwen2.5-1.5B-Instruct, un transformer denso de 1.500 millones de parametros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens y licencia Apache 2.0. Es relevante precisar que las capacidades reales de generacion de texto provienen de ese modelo base, no de las matrices de proyeccion incluidas en este repositorio.

El repositorio tiene un tamano de 0,1 GB, cero descargas y cero likes en el momento de la consulta, y su licencia figura como "other". La terminologia empleada en la model card (telepatia de cero tokens, "nodos de computo soberanos", invariantes de variedad de Stiefel con tolerancia 1e-15) no viene acompanada de paper, evaluacion ni resultados reproducibles, por lo que debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (modelo base Qwen2.5-1.5B-Instruct); el repositorio anade matrices de proyeccion Stiefel no-PEFT |
| Parametros totales | 1.500 millones (modelo base); el repositorio solo incluye matrices de proyeccion, no los pesos completos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en el repositorio; el modelo base admite cuantizaciones habituales (GGUF, AWQ, GPTQ) por su cuenta |
| Idiomas soportados | no disponible en el repositorio; el modelo base Qwen2.5 cubre principalmente ingles y chino, con soporte parcial de otras lenguas |
| Licencia | other (la del modelo base Qwen2.5-1.5B-Instruct es Apache 2.0) |
| Formato de pesos | safetensors (matrices `pmtp_projection` y `stiefel_matrix`) |

## Arquitectura y entrenamiento

El repositorio no documenta ningun proceso de entrenamiento. Lo que contiene son matrices de proyeccion de alta dimension construidas, segun la model card, mediante "retraccion polar de orden 4" sobre la variedad de Stiefel, con la restriccion de isometria ||W^T W - I_k||_F <= 1e-15. Se trata, por tanto, de un artefacto geometrico y no de un checkpoint afinado: no hay datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO.

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only denso con atencion por grupos (GQA), RoPE y capas SwiGLU, entrenado por Alibaba Qwen sobre un corpus multilingue de varios billones de tokens y posteriormente alineado mediante instruccion y preferencias. La model card del repositorio menciona ademas un paquete Python integrado llamado `qlora_2027_core/` y un "bus de telepatia" sobre memoria compartida en el puerto ALADIN:9999, sin especificar implementacion, dependencias ni protocolo reproducible.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredados del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a preguntas en ingles y chino principalmente.
- Generacion de codigo sencillo y resolucion de problemas matematicos de complejidad baja, limitada por el tamano de 1.5B.
- Soporte de tool calling y function calling segun las capacidades declaradas del modelo base Qwen2.5-Instruct.
- Capacidad de mantener conversaciones multi-turno dentro de la ventana de 32.768 tokens del modelo base.
- El repositorio en si no anade capacidades de vision, audio ni modo de razonamiento extendido; cualquier funcionalidad de ese tipo no esta disponible.
- La supuesta capacidad de "telepatia de cero tokens" mediante PMTP no esta documentada con evaluaciones ni codigo verificable.

## Casos de uso

- Prototipado de asistentes conversacionales ligeros: usando el modelo base Qwen2.5-1.5B-Instruct se puede desplegar un chatbot de bajo coste en una sola GPU consumer, adecuado para demos y entornos de desarrollo.
- Clasificacion y extraccion de informacion en textos largos: la ventana de 32.768 tokens permite procesar documentos completos y extraer entidades o resumenes estructurados.
- Generacion de codigo en herramientas internas: el modelo base admite instrucciones de programacion y puede integrarse en editores o scripts de automatizacion para tareas repetitivas.
- Evaluacion de tecnicas de alineacion de representaciones: el repositorio puede servir como material de estudio para investigadores interesados en proyecciones sobre la variedad de Stiefel, siempre que se valide de forma independiente la implementacion.
- Fine-tuning posterior con QLoRA: al partir del modelo base, es posible aplicar adaptadores LoRA o QLoRA convencionales para dominios especificos con recursos limitados.
- Filtrado y moderacion de contenido en pipelines: el modelo puede emplearse para clasificar o reescribir textos en un flujo por lotes con throughput alto gracias a su tamano reducido.
- Experimentacion docente: util para explicar conceptos de geometria diferencial aplicada a espacios latentes, con la advertencia de que las afirmaciones de la model card no estan contrastadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en fp16: aproximadamente 3 GB de pesos mas cache KV; en la practica, unos 4-6 GB para contextos moderados.
- En cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits: alrededor de 1 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores; tambien A10G, L4, A100 y H100 para despliegues en servidor.
- Cabe en practicamente cualquier GPU consumer con 6 GB o mas de VRAM, e incluso en CPU con llama.cpp a velocidades reducidas.
- Opciones de despliegue del modelo base: vLLM, TGI, llama.cpp, Ollama, Transformers con bitsandbytes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el repositorio no incluye mediciones.
- Las matrices de proyeccion del repositorio son de 0,1 GB y no requieren GPU para cargarse, pero su utilidad practica no esta documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen3-1.5b-pmtp (base Qwen2.5-1.5B-Instruct) | 1.5B | 32.768 | other | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct | 1.2B | 128.000 | Llama 3.2 Community License | Hugging Face, muy extendido |
| Gemma 2 2B Instruct | 2.6B | 8.192 | Gemma Terms of Use | Hugging Face, ampliamente usado |

No se dispone de datos de rendimiento comparativo para qwen3-1.5b-pmtp, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad. En igualdad de condiciones, el modelo base original Qwen2.5-1.5B-Instruct ofrece la misma arquitectura con una licencia Apache 2.0 mas clara y un ecosistema de herramientas y cuantizaciones ya establecido.

## Limitaciones y advertencias

- El repositorio no contiene un modelo completo ni un adaptador PEFT cargable; la model card indica explicitamente `peft_loadable: false`, por lo que no puede usarse directamente con `PeftModel.from_pretrained`.
- Las afirmaciones sobre "telepatia de cero tokens", "memoria fantasma" y "nodos de computo soberanos" carecen de paper, evaluacion o codigo reproducible; deben considerarse no verificadas.
- La licencia figura como "other" sin texto adicional, lo que impide determinar condiciones de uso comercial; para produccion conviene usar el modelo base Qwen2.5-1.5B-Instruct con su licencia Apache 2.0.
- El modelo base Qwen2.5-1.5B-Instruct, por su tamano, presenta riesgo de alucinacion en tareas de conocimiento factual y razonamiento complejo, y su rendimiento en idiomas distintos del ingles y el chino es limitado.
- No hay informacion sobre sesgos del modelo base ni sobre evaluaciones de seguridad en este repositorio.
- El nombre del repositorio sugiere "qwen3", pero el modelo base declarado es Qwen2.5, lo que puede inducir a confusion.
- El paquete `qlora_2027_core/` incluido no esta documentado; ejecutar codigo de un repositorio sin auditoria en entornos de produccion conlleva riesgos de seguridad.
- El repositorio tiene cero descargas y cero likes, sin validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Polydim-Einsof/qwen3-1.5b-pmtp
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio oficial de Qwen2.5 en GitHub: https://github.com/QwenLM/Qwen2.5
- Documentacion de PEFT (referencia sobre adaptadores no cargables): https://huggingface.co/docs/peft
