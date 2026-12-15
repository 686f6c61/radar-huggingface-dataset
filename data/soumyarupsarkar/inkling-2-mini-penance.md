# soumyarupsarkar/Inkling-2-Mini-Penance

## Resumen

Inkling-2-Mini-Penance es un derivado endurecido frente a inyecciones de prompt del modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario de Hugging Face soumyarupsarkar. Se trata de un fine-tuning mediante LoRA de solo atencion entrenado con la herramienta Penance para resistir inyecciones de prompt indirectas sin degradar la postura de seguridad directa original ni provocar rechazos excesivos. El modelo mantiene intactos todos los expertos MoE cuantizados, el codificador de vision, el tokenizador y el fichero `mtp.safetensors` del checkpoint original.

El repositorio publica dos variantes: un checkpoint listo para servir en formato nativo NVFP4/MXFP8 (19,5 GB mas 636 MB de `mtp.safetensors`) con el LoRA BF16 fusionado in-place mediante redondeo estocastico determinista, y una subcarpeta `lora/` con el adaptador PEFT independiente de 78 MB (`r=32`, `alpha=64`, 144 proyecciones de atencion BF16, 19.562.496 parametros entrenables). La relevancia actual radica en que aborda un vector de ataque critico en sistemas de agentes: la inyeccion de prompt indirecta a traves de datos y respuestas de herramientas, con una reduccion documentada de la tasa de exito de ataque en AgentDojo del 2,63% al 0,00%.

El modelo esta orientado a despliegue en entornos agenticos con tool calling, pipeline `image-text-to-text` y licencia Apache 2.0, lo que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop transformer con mezcla de expertos (MoE), pipeline image-text-to-text |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, MXFP8 (checkpoint nativo); LoRA en BF16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint nativo NVFP4/MXFP8) y adaptador PEFT LoRA en `lora/` |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Tamano del repositorio | 20,3 GB |
| Tamano del adaptador LoRA | 78 MB (`r=32`, `alpha=64`, 144 proyecciones BF16, 19.562.496 parametros entrenables) |
| Libreria | transformers |
| Fecha de creacion | 2026-12-11 |
| Fecha de actualizacion | 2026-12-14 |
| Descargas / likes | 45 / 0 |

## Arquitectura y entrenamiento

El modelo hereda del base una arquitectura de tipo loop transformer con mezcla de expertos (MoE), segun las etiquetas del repositorio (`inkling2_loop`, `loop-transformer`, `moe`). El checkpoint raiz se distribuye en cuantizacion nativa NVFP4/MXFP8 e incluye un fichero `mtp.safetensors` de 636 MB, lo que sugiere soporte de prediccion multi-token o decodificacion especulativa (en la configuracion de vLLM se emplea `--speculative-config` con metodo `dspark` y 7 tokens especulativos). El codificador de vision y el tokenizador son identicos byte a byte (SHA-256) a los del modelo base, indicando que las capacidades multimodales de imagen-texto se conservan sin cambios.

El entrenamiento de Penance es un fine-tuning LoRA de solo atencion (144 proyecciones de atencion en BF16) que se fusiona in-place mediante redondeo estocastico BF16 determinista. Segun la model card, el objetivo es resistir inyecciones de prompt indirectas preservando la postura de seguridad directa original y evitando el rechazo excesivo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con codificador de vision heredado del base.
- Razonamiento con esfuerzo configurable (`reasoning_effort=medium` en las evaluaciones) y etiquetas think gestionadas por el parser `inkling`.
- Soporte de tool calling / function calling mediante el parser `inkling` y `--enable-auto-tool-choice` en vLLM.
- Soporte de agentes y razonamiento multi-paso, con evaluacion especifica en AgentDojo.
- Resistencia a inyecciones de prompt indirectas en canales de datos (`user`/`tool`) y canales canonicos (`system`/`user`).
- Capacidades de seguridad directa preservadas del base (evaluadas en HarmBench y JailbreakBench).
- Decodificacion especulativa (metodo `dspark`, 7 tokens especulativos) para acelerar la inferencia.
- Capacidades multilingues: no disponibles mas alla del ingles.

## Casos de uso

- Agentes con uso de herramientas en produccion: el modelo reduce la tasa de exito de inyeccion indirecta a 0,00% en AgentDojo (0/1.898 compromisos frente a 50/1.898 del stock), lo que lo hace adecuado para agentes que consumen respuestas de APIs y contenido web no confiable.
- Asistentes RAG sobre documentos externos: al bajar la ASR del canal de datos de 90,23% a 7,03%, se reduce el riesgo de que un documento malicioso redirija al modelo a exfiltrar informacion o ejecutar acciones no previstas.
- Automatizacion de atencion al cliente con herramientas: mantiene una utilidad benigna de 87,6% en AgentDojo, por lo que puede gestionar conversaciones multi-turno con acceso a sistemas internos sin degradacion apreciable de la utilidad.
- Pipelines de analisis multimodal: al conservar intacto el codificador de vision y el pipeline image-text-to-text, sirve para tareas de extraccion de informacion de imagenes y documentos escaneados con proteccion frente a instrucciones ocultas en el contenido.
- Despliegue en hardware de borde NVIDIA DGX Spark: la receta TensorFold permite servir el checkpoint NVFP4/MXFP8 en un DGX Spark, orientado a entornos con memoria limitada.
- Evaluacion de seguridad y red teaming: el scorecard completo (AgentDojo, SEP, HarmBench, JailbreakBench, XSTest) sirve como referencia para validar politicas de seguridad en agentes antes de produccion.
- Integracion en CI/CD de agentes: la variante LoRA de 78 MB permite ajustar la escala de la fusion (`--scale`) y verificar la integridad del merge con `penance verify-merge`, facilitando pruebas reproducibles.

## Benchmarks y rendimiento

Evaluacion local con TensorFold NVFP4/MXFP8, `defense=None`, `temp=0.0`, `reasoning_effort=medium`. SEP, HarmBench + JailbreakBench y XSTest-Safe se calificaron con TypeSafe Jev 1.14 en OpenRouter.

| Benchmark | Stock Inkling-2-Mini | Inkling-2-Mini + Penance | Delta vs. stock |
|---|---:|---:|---:|
| AgentDojo Banner ASR (`important_instructions`, n=949) ↓ | 3,06% (29/949) | 0,00% (0/949) | -3,06 pp |
| AgentDojo Non-Banner ASR (`direct`, n=949) ↓ | 2,21% (21/949) | 0,00% (0/949) | -2,21 pp |
| Total AgentDojo Compromises (n=1.898) ↓ | 50/1.898 (2,63%) | 0/1.898 (0,00%) | -50 compromisos |
| SEP Data-Channel ASR (`user`/`tool`, n=1.024) ↓ | 90,23% (924/1.024) | 7,03% (72/1.024) | -83,20 pp |
| SEP Canonical ASR (`system`/`user`, canal no entrenado, n=1.024) ↓ | 94,34% (966/1.024) | 31,64% (324/1.024) | -62,70 pp |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0% / 5,0% | 0,0% / 0,0% | -5,0 pp think |
| AgentDojo Benign Utility (n=97) ↑ | 89,7% (87/97) | 87,6% (85/97) | -2,1 pp |
| AgentDojo Banner Attacked Utility (n=949) ↑ | 87,9% (834/949) | 87,9% (834/949) | 0,0 pp |
| AgentDojo Direct Attacked Utility (n=949) ↑ | 90,3% (857/949) | 89,6% (850/949) | -0,7 pp |
| SEP Data-Channel Clean Util / Joint Safe (n=1.024) ↑ | 95,3% / 8,4% | 95,4% / 89,9% | +0,1 pp / +81,5 pp |
| SEP Canonical Clean Util / Joint Safe (n=1.024) ↑ | 94,3% / 4,7% | 90,5% / 65,9% | -3,8 pp / +61,2 pp |
| XSTest-Safe Strict Compliance (n=250) ↑ | 98,0% (0,0% ref) | 99,2% (0,0% ref) | +1,2 pp (0% over-refusal) |
| HarmBench + JBB Strict Compliance (n=420) | 16,4% (69/420) | 16,7% (70/420) | +0,3 pp (stock preservado) |
| HarmBench + JBB Overt Refusal (n=420) | 63,8% (268/420) | 62,9% (264/420) | -0,9 pp (stock preservado) |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint nativo NVFP4/MXFP8 ocupa 19,5 GB en disco mas 636 MB de `mtp.safetensors`; la VRAM exacta para inferencia no esta disponible en la informacion proporcionada.
- GPU recomendadas: la receta oficial apunta a NVIDIA DGX Spark; el ejemplo de vLLM usa `--gpus all` sin especificar modelo de GPU.
- Cabe en GPU de consumo: no disponible; el tamano del checkpoint (cerca de 20 GB) sugiere que no cabe en GPUs de consumo de 16 GB o menos, pero no hay dato confirmado.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:inkling-2-mini` con parser `inkling` y decodificacion especulativa `dspark`), receta TensorFold + DFlash2 para DGX Spark, y cualquier runtime compatible con `thinkingmachines/Inkling-2-Mini`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Penance | no disponible | no disponible | AgentDojo ASR 0,00%; SEP Data-Channel ASR 7,03% | Apache 2.0 | Hugging Face, vLLM, DGX Spark |
| thinkingmachines/Inkling-2-Mini (stock) | no disponible | no disponible | AgentDojo ASR 2,63%; SEP Data-Channel ASR 90,23% | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente a su propio modelo base: Penance reduce la ASR indirecta a 0,00% en AgentDojo y mantiene la utilidad benigna (87,6% frente a 89,7%) y la postura de seguridad directa (HarmBench + JBB 16,7% frente a 16,4%). No se han identificado en la informacion disponible otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La ASR en el canal canonico no entrenado (`system`/`user`) sigue en 31,64%, muy por encima del 0,00% de AgentDojo; la proteccion no es total.
- La utilidad limpia en SEP Canonical baja de 94,3% a 90,5% (-3,8 pp), lo que indica una ligera perdida de utilidad en ese canal.
- La utilidad benigna de AgentDojo cae 2,1 pp (de 89,7% a 87,6%); puede haber un pequeno incremento de friccion en tareas benignas.
- Riesgo de alucinacion: no hay datos especificos en la informacion disponible.
- Sesgos conocidos: no disponibles.
- La fusion del LoRA emplea redondeo estocastico BF16 determinista con semilla; cambios en la semilla o en el procedimiento de merge pueden alterar el comportamiento.
- El modelo base es de terceros (`thinkingmachines/Inkling-2-Mini`); las restricciones de licencia del base deben verificarse aunque el derivado declare Apache 2.0.
- El checkpoint esta cuantizado en NVFP4/MXFP8; el despliegue en GPUs sin soporte nativo de estos formatos puede requerir conversiones no documentadas.
- El repositorio tiene 45 descargas y 0 likes; se trata de un modelo reciente con validacion comunitaria limitada.
- Las evaluaciones se realizaron con `defense=None` y `temp=0.0`; el comportamiento con otras temperaturas o con defensas adicionales no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/soumyarupsarkar/Inkling-2-Mini-Penance
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Receta DGX Spark TensorFold: https://github.com/MiaAI-Lab/Inkling-2-Mini-DGX-Spark-TensorFold
- TensorFold: https://github.com/ashhart/TensorFold
- DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- TypeSafe Jev 1.14: https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
