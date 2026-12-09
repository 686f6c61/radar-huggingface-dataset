# tcmofashi/mai_replier-9b-rp

## Resumen

mai_replier-9b-rp es un modelo de rol conversacional en chino derivado mediante ajuste fino de Qwen/Qwen3.5-9B, publicado por el usuario tcmofashi bajo licencia Apache-2.0. Su propuesta central no es un simple fine-tuning de estilo, sino la incorporacion de un modulo de memoria externo denominado `DualPersonaFactMemTBank`, que desacopla la personalidad estable de un personaje (`M_persona`) de su memoria de hechos a largo plazo (`M_fact`) en dos tensores ligeros e independientes, persistibles y sustituibles en caliente. El modelo se distribuye con pesos completos en BF16 (un unico `model.safetensors` de unos 18,82 GB, 9.409.813.744 parametros) y conserva la estructura multimodal de vision del modelo base.

El modelo esta disenado especificamente para roleplay y conversacion de acompanamiento de largo recorrido en chino, con soporte de dos modos de inferencia: respuesta directa (`enable_thinking=False`) o cadena de pensamiento corta (etiquetas think, `enable_thinking=True`). El repositorio incluye ademas 24 bloques de parametros preentrenados ("presets") para personajes de cuatro novelas visuales japonesas, aunque no se distribuye texto, guion ni material audiovisual de las obras originales.

Es relevante ahora porque propone una via alternativa a la memoria por concatenacion de contexto: en lugar de reinyectar largas transcripciones en el prompt, inyecta el estado del personaje mediante embeddings en ranuras latentes, con un coste de almacenamiento de aproximadamente 1,6 MB por personaje (ambas ramas). El modelo es muy reciente (creado el 9 de diciembre de 2026) y no registra descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (24 capas GDN + 8 capas de atencion completa, dimension oculta 4096, vocabulario 248.320) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo distribuye pesos BF16 completos) |
| Idiomas soportados | chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 760 tensores) + `memory_bank.pt` (PyTorch) |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repositorio | 18,9 GB |
| Modulo de memoria | `DualPersonaFactMemTBank`: `M_persona [32, 256]` fp32, `persona_precision [32, 1]` fp32, `M_fact [6144, 128]` bf16 |
| Modos de lectura de memoria | `dual`, `persona_only`, `fact_only` |
| Tokens de parada | `eos_token_id: [248046, 248044]` (`<|im_end|>`, `<|endoftext|>`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer hibrido con 24 capas de atencion lineal (GDN) y 8 capas de atencion completa, dimension oculta de 4096 y un vocabulario de 248.320 tokens. Sobre esa base se anade el modulo `DualPersonaFactMemTBank`, implementado en PyTorch puro (`memory_bank.py`), que mantiene dos estados escribibles: un campo de personalidad de baja dimension (`M_persona`, 32x256 en fp32, con un buffer de precision asociado) y una matriz de hechos de mayor capacidad (`M_fact`, 6144x128 en bf16). El modulo se inyecta en ranuras de embedding latentes, de modo que el modelo no necesita que el prompt incluya la memoria explicita en texto.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. Si se especifica que los presets de personajes se construyeron a partir de 3.506 "actos" de guion de cuatro novelas visuales (Hamidashi Creative, White Album 2, Tsuki ni Yorisou Otome no Sahou y Aokana), con escritura sobre una unica linea argumental por personaje para evitar conflictos entre rutas paralelas; por ejemplo, Setsuna Ogiso acumula 269 actos y 79.330 tokens de hechos. El repositorio incluye herramientas de referencia para escribir trayectorias de conversacion humana (JSONL de chats de grupo y privados) en el banco de memoria.

## Capacidades

- Generacion de texto conversacional en chino orientada a roleplay y acompanamiento de largo plazo.
- Memoria de personaje desacoplada: personalidad estable y hechos a largo plazo en tensores separados, con modos de lectura `dual`, `persona_only` y `fact_only`.
- Persistencia y sustitucion en caliente de bloques de memoria por personaje (aproximadamente 1,6 MB por personaje con ambas ramas).
- Dos modos de inferencia: respuesta directa sin razonamiento visible o cadena de pensamiento corta mediante etiquetas think.
- Conservacion de la estructura multimodal de vision del modelo base (image-text-to-text), aunque la model card no detalla el rendimiento en tareas de vision.
- Escritura de nuevas trayectorias de memoria a partir de conversaciones humanas mediante el script de referencia incluido.
- No se documenta soporte explicito de tool calling ni de function calling.
- No se documenta soporte de agentes multi-paso ni de audio.
- Capacidad multilingue limitada al chino segun el campo `language` de la model card.

## Casos de uso

- Roleplay de personajes con continuidad: cargar un preset de personaje (`galgame_presets/<game>/<TAG>_<slug>.pt`) y mantener conversaciones multi-sesion donde la personalidad y los hechos vividos persisten sin reinyectar el historial completo en el prompt.
- Acompanamiento conversacional de largo recorrido: el modo `dual` permite que el personaje recuerde eventos pasados (matriz `M_fact`) mientras conserva un tono estable (campo `M_persona`), adecuado para chats recurrentes con usuarios.
- Creacion de personajes originales: partir de una ficha de personaje minima y escribir la memoria a partir de trayectorias de conversacion propias usando `write_human_trajectory.py`.
- Investigacion sobre representaciones latentes de personalidad: el desacoplamiento persona/hechos y los modos de lectura selectiva permiten experimentos controlados sobre que informacion condiciona el estilo frente al contenido.
- Prototipado de narrativa interactiva: el modo `persona_only` permite iniciar una historia nueva con la voz nativa de un personaje pero sin hechos precargados, util para guiones alternativos.
- Analisis de guion y caracterizacion: los presets y sus estadisticas por acto y token permiten estudiar la evolucion de un personaje a lo largo de una unica linea argumental.
- Despliegue de chatbots tematicos en chino: al ser pesos completos BF16 sin dependencia de PEFT, se puede servir con el stack estandar de transformers y tecnicas habituales de serving.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos del backbone suman unos 18,82 GB, por lo que se necesitan al menos 20-24 GB de VRAM solo para pesos, mas cache KV y overhead del runtime; en la practica, 24 GB es el minimo comodo y 40-80 GB es recomendable para contextos largos.
- El modulo de memoria anade un coste marginal: `memory_bank.pt` ocupa unos 27 MB y cada preset de personaje completo ronda 1,6 MB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para BF16 sin cuantizar; una RTX 4090 de 24 GB puede ser ajustada y dependera de la longitud de contexto.
- En GPU de consumo de 16 GB o menos no cabe en BF16; la model card no publica pesos cuantizados, por lo que habria que cuantizar por cuenta propia.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de usar vLLM o TGI si se valida la compatibilidad de la arquitectura hibrida GDN; llama.cpp y Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mai_replier-9b-rp | 9,41 B | no disponible | Roleplay en chino con memoria latente dual | Apache-2.0 | Hugging Face, pesos BF16 |
| Qwen/Qwen3.5-9B (base) | 9 B (aprox.) | no disponible | Modelo generalista multimodal | no disponible en la informacion | Hugging Face |
| Alternativas de roleplay de ~9B | no disponible | no disponible | Fine-tuning conversacional | no disponible | no disponible |

No se dispone de datos de benchmarks ni de resultados comparativos verificables frente a otros modelos de roleplay en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo unicamente en chino: no se declara soporte de castellano ni de otros idiomas, por lo que su uso en espanol no esta validado.
- No se publican resultados de benchmarks, por lo que el rendimiento real frente al modelo base es desconocido.
- Riesgo de alucinacion no cuantificado; en roleplay de larga duracion, los hechos inventados pueden quedar escritos en `M_fact` y persistir entre sesiones si no se audita la memoria.
- Los presets de personajes derivan de obras comerciales: aunque el repositorio no distribuye guiones ni material audiovisual, el uso comercial de personajes de terceros puede plantear problemas de derechos mas alla de la licencia Apache-2.0 del codigo y los pesos.
- La licencia Apache-2.0 se aplica a los pesos y al codigo, pero no exime del cumplimiento de derechos de autor sobre las obras de origen de los personajes.
- La model card no documenta sesgos, comportamiento en dominios sensibles ni politicas de seguridad; se desconoce si existe filtrado de contenido.
- El uso de memoria latente implica que la calidad de la personalidad depende de la correcta escritura de los tensores; una escritura defectuosa puede degradar el estilo sin senal evidente en la salida.
- No se documenta soporte de tool calling, agentes ni cuantizacion oficial, lo que limita su integracion en pipelines de produccion complejos.
- El modelo es muy reciente y sin adopcion registrada (0 descargas, 0 likes), por lo que no hay evidencia comunitaria sobre su robustez.

## Enlaces

- Hugging Face: https://huggingface.co/tcmofashi/mai_replier-9b-rp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos.
