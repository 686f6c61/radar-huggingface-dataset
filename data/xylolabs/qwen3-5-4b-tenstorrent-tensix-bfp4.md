# Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-4B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo multimodal Qwen/Qwen3.5-4B, desarrollada por Xylolabs, especificamente optimizada para su ejecucion sobre aceleradores NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base, desarrollado por el equipo Qwen, es un transformer multimodal de tipo image-text-to-text orientado a agentes nativos, con 5.295.564.288 parametros totales segun los pesos en safetensors. Esta version aplica cuantizacion de bloque en coma flotante (block floating point, BFP) en formatos bfloat4_b y bfloat8_b sobre las capas de atencion, DeltaNet y MLP, manteniendo el resto de componentes en bf16 o float32.

La relevancia de esta ficha radica en que ejemplifica el ecosistema emergente de cuantizaciones especificas para hardware no-GPU, en este caso las NPU Tensix de Tenstorrent, que compiten con GPUs convencionales en escenarios de inferencia eficiente en energia. El modelo se distribuye en dos carpetas independientes (bfp4 y bfp8), cada una con su propio conjunto de pesos empaquetados, y emplea la licencia Apache 2.0 heredada del modelo base.

El repositorio tiene 176 descargas y 0 likes en el momento de la consulta, con un tamano total de 17,7 GB, y fue creado el 11 de noviembre de 2026 y actualizado el 7 de diciembre de 2026. La model card indica que el 27 de noviembre de 2026 ambos formatos (BFP4 y BFP8) se unificaron en un unico repositorio, anteriormente separados como Qwen3.5-4B-Tenstorrent-Tensix-BFP4 y Qwen3.5-4B-Tenstorrent-Tensix-BFP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con componentes DeltaNet (arquitectura exacta del base no detallada en la informacion disponible) |
| Parametros totales | 5.295.564.288 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) sobre atencion, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para ttnn), con ficheros auxiliares quant4.json, model.safetensors.index.json, pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B pertenece a la familia Qwen3.5, descrita por el equipo Qwen como orientada a "agentes multimodales nativos". La model card de esta cuantizacion menciona explicitamente capas de atencion, DeltaNet y MLP como los modulos cuantizados, lo que sugiere una arquitectura hibrida que combina atencion clasica con capas DeltaNet (un tipo de modelo de estado recurrente lineal). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica principal de esta version es la cuantizacion en formato block floating point (BFP) implementada por Xylolabs mediante la herramienta tensix-bfp-gptq. Se ofrecen dos variantes: BFP4, que empaqueta en 3,281 GB y presenta una divergencia KL media de 0,04447 respecto a BF16, y BFP8, que empaqueta en 5,065 GB con una divergencia KL media de 0,00084. La evaluacion KL se realizo sobre 16.312 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat, con un limite de KL media de 1,5 veces la referencia Q4_K_M. Los pesos se empaquetan para su uso con ttnn (tt-metal) y se validan mediante scripts de verificacion incluidos en el repositorio.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de comprension visual.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen3.5-4B.
- Capacidades de agente multimodal nativo, segun la denominacion del equipo Qwen en la cita del modelo base.
- Soporte multilingue parcial, con evaluacion documentada en ingles y coreano.
- Ejecucion en hardware Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal, con soporte para formatos bfloat4_b y bfloat8_b.
- Compatibilidad con transformers para inferencia en GPU/CPU usando los pesos empaquetados.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta disenado para ejecutarse en NPU Tensix (Wormhole, Blackhole) usando tt-metal v0.81.1 y ttnn, lo que permite inferencia multimodal en hardware no-GPU con menor consumo energetico en entornos de borde o centros de datos especializados.
- Inferencia multimodal de bajo coste en produccion: la variante BFP4 ocupa 3,281 GB empaquetados, lo que reduce los requisitos de memoria DRAM en la NPU y permite servir un modelo de 5,3 mil millones de parametros con una divergencia KL de 0,04447 respecto a BF16.
- Prototipado de agentes multimodales: al heredar el pipeline image-text-to-text del base, puede emplearse para tareas de comprension de imagenes combinadas con razonamiento textual en flujos de agente.
- Evaluacion de cuantizacion en hardware alternativo: util para investigadores que comparan el impacto de BFP4 frente a BFP8 en calidad (KL media 0,04447 vs 0,00084) sobre el mismo modelo base.
- Generacion de codigo asistida en entornos con NPU: el modelo base Qwen3.5-4B soporta generacion de codigo; esta version permite ejecutarlo en infraestructura Tensix para pipelines de CI/CD o asistentes internos.
- Investigacion en eficiencia energetica: adecuado para estudios que comparen throughput y consumo de NPU Tensix frente a GPUs en cargas multimodales de 4-5B parametros.
- Despliegue en ingles y coreano: la evaluacion KL documentada en ambos idiomas respalda su uso en aplicaciones bilingues de estas dos lenguas, con la cautela de que no se detalla la cobertura completa de idiomas.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media a BF16 | Cobertura KL |
|---|---|---|---|
| Xylolabs BFP4 | 3,281 | 0,04447 | 16.312 posiciones (WikiText-2 test y Wikipedia coreano; texto plano y plantilla de chat) |
| Xylolabs BFP8 | 5,065 | 0,00084 | 16.312 posiciones (WikiText-2 test y Wikipedia coreano; texto plano y plantilla de chat) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparacion completa, pero su contenido no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante BFP4 empaquetada ocupa 3,281 GB y la BFP8 5,065 GB; el repositorio completo ocupa 17,7 GB. El consumo real de memoria depende del backend (ttnn en NPU o transformers en GPU/CPU).
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, con tt-metal v0.81.1 y ttnn.
- GPU recomendadas: no especificadas en la informacion disponible para la ejecucion via transformers; el modelo base de 5,3 mil millones de parametros es compatible con GPUs de consumo si se ejecuta en bf16 o cuantizaciones estandar, pero esta version esta pensada para Tensix.
- Cabe en GPU de consumo: no confirmado para esta cuantizacion BFP; depende del soporte del backend.
- Opciones de despliegue: ttnn/tt-metal en Tensix; transformers (AutoModelForCausalLM) para carga de pesos; scripts pack_tensix.py y verify_grid.py para empaquetado y verificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4 (este) | 5.295.564.288 | no disponible | BFP4 / BFP8 | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) |
| Qwen/Qwen3.5-4B (base) | no disponible en la informacion | no disponible | bf16 (original) | Apache 2.0 | GPU/CPU |
| Qwen3.5-4B-Tenstorrent-Tensix-BFP8 (predecesor, ahora unificado) | mismo base | no disponible | BFP8 | Apache 2.0 | NPU Tensix |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,04447 respecto a BF16, muy superior a la de BFP8 (0,00084); puede degradar la calidad en tareas sensibles.
- La evaluacion de calidad solo cubre 16.312 posiciones en ingles y coreano; no hay garantias documentadas para otros idiomas.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto del modelo base en la informacion disponible.
- El modelo esta optimizado para hardware Tensix; su ejecucion en GPUs convencionales mediante transformers no esta validada en la model card.
- Requiere tt-metal v0.81.1 y ttnn para el despliegue en NPU; la configuracion de MESH_DEVICE es obligatoria en el entorno Tensix.
- Aunque la licencia es Apache 2.0, se recomienda revisar el fichero NOTICE para conocer los cambios introducidos por Xylolabs respecto al modelo base.
- El repositorio tiene un numero bajo de descargas (176) y 0 likes, lo que sugiere una validacion comunitaria limitada.
- No se confirma soporte de tool calling ni de function calling en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Fichero de benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card, no enlazado directamente)
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix/blob/main/LICENSE
