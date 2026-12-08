# Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8

## Resumen

Llama-3.1-8B-Instruct-Tensix-BFP8 es una cuantizacion del modelo meta-llama/Llama-3.1-8B-Instruct realizada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura y los pesos del Llama 3.1 8B Instruct original, pero transforma las matrices de atencion y de las capas MLP a formatos de coma flotante por bloques (block floating point) bfloat8_b, dejando el resto de tensores en bf16. El objetivo es reducir el peso en memoria y acelerar la inferencia sobre hardware Tenstorrent mediante las librerias tt-metal y ttnn.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: permite ejecutar un Llama 3.1 8B Instruct en NPUs Tensix con una perdida de calidad medida muy baja (KL medio de 0,00085 frente a bf16 en el conjunto de evaluacion del autor). El repositorio incluye dos variantes, BFP4 y BFP8, y scripts de empaquetado y verificacion.

El modelo mantiene la licencia Llama 3.1 Community License y esta pensado para equipos que ya trabajan con el stack de Tenstorrent (tt-metal v0.81.1, tt-transformers) y quieren desplegar un modelo de 8.030.261.248 parametros con cuantizacion nativa del hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados a block floating point para Tensix |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1, no confirmada en la model card) |
| Tipos de cuantizacion | bfloat8_b (BFP8) y bfloat4_b (BFP4); mezcla con bf16 en tensores no cuantizados |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License + Acceptable Use Policy) |
| Formato de pesos | safetensors, con metadatos de cuantizacion en quant4.json e index de safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del Llama 3.1 8B Instruct. No se ha reentrenado ni ajustado con RLHF adicional: los pesos provienen del checkpoint original de Meta y se han transformado mediante un proceso de cuantizacion por bloques (block floating point) implementado en el repositorio tensix-bfp-gptq de Xylolabs. En la variante BFP8, las matrices de atencion y de las capas MLP se almacenan en bfloat8_b, mientras que el resto de tensores permanece en bf16. En la variante BFP4, las matrices gate/up de las MLP usan bfloat4_b, atencion, down de MLP y LM head usan bfloat8_b, y el resto queda en bf16.

La innovacion tecnica principal es el uso del formato block floating point nativo de Tensix (bfloat8_b y bfloat4_b), que comparte exponente por bloque y reduce el ancho de banda de memoria en la NPU. El autor reporta una metrica de divergencia KL frente a bf16 calculada sobre 16.056 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat: 0,00085 para BFP8 y 0,02282 para BFP4, con un limite de KL medio fijado en 1,5 veces la referencia Q4_K_M. No se detalla en la informacion disponible el numero de tokens de entrenamiento original ni la composicion del dataset, que corresponden al modelo base de Meta.

## Capacidades

- Generacion de texto y conversacion multi-turno en el estilo instruct de Llama 3.1.
- Razonamiento y respuesta a instrucciones heredadas del modelo base.
- Generacion de codigo y matematicas (capacidades del Llama 3.1 8B Instruct original).
- Soporte de plantilla de chat (apply_chat_template) y formato de mensajes role/content.
- Capacidades multilingues limitadas a los idiomas declarados: en, de, fr, it, pt, hi, es, th.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, vision ni audio; estas capacidades dependerian del modelo base y no estan confirmadas en esta cuantizacion.
- No se menciona modo thinking ni etiquetas think en la model card.

## Casos de uso

- Despliegue en NPU Tenstorrent: ejecutar Llama 3.1 8B Instruct sobre hardware Tensix usando tt-metal v0.81.1 y tt-transformers, con la configuracion de precision indicada en la model card (bfp8 en ff1_3, ff2, wqkv, wo, kv_cache y activacion mixta). Es el caso de uso principal del artefacto.
- Prototipado en entornos con memoria limitada: la variante BFP8 ocupa 9,517 GB empaquetada y la BFP4 7,146 GB, lo que permite cargar el modelo en dispositivos con menos VRAM que el checkpoint bf16 completo.
- Evaluacion de calidad de cuantizacion: usar las metricas KL reportadas y los scripts verify_grid.py y pack_tensix.py para validar que la cuantizacion no degrada tareas concretas antes de pasar a produccion.
- Generacion de texto asistida en ingles y otros idiomas declarados: al conservar el tokenizador y la plantilla de chat del modelo base, se puede usar en pipelines de transformers con device_map="auto".
- Investigacion en eficiencia de hardware: comparar el rendimiento de bfloat8_b y bfloat4_b en Tensix frente a otras cuantizaciones (Q4_K_M, etc.) usando la referencia de KL del autor.
- Integracion en demos de tt-transformers: el comando simple_text_demo.py con --use_hf_rope permite medir rendimiento batch-1 y validar la configuracion de precision en un entorno reproducible.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). El autor publica metricas de divergencia KL frente a bf16 y una comparacion completa en BENCHMARKS.md, de la que solo se recogen aqui los datos citados en la model card:

| Variante | Formatos | Tamano empaquetado (GB) | KL medio vs bf16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP gate/up bfloat4_b; atencion, MLP down y LM head bfloat8_b; resto bf16 | 7,146 | 0,02282 |
| Xylolabs BFP8 | Atencion y MLP bfloat8_b; resto bf16 | 9,517 | 0,00085 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint bf16 completo ronda los 16 GB; la variante BFP8 empaquetada ocupa 9,517 GB y la BFP4 7,146 GB, por lo que la inferencia en GPU requiere al menos esos margenes mas overhead de activaciones y cache KV.
- GPU recomendadas: no especificadas por el autor; el destino principal es la NPU Tensix de Tenstorrent, no GPU convencionales.
- Cabe en GPU consumer: si, en principio, modelos con 12-16 GB o mas podrian alojar la variante BFP8 o BFP4, aunque no esta validado por el autor.
- Opciones de despliegue: transformers (device_map="auto", dtype="bfloat16"), tt-metal v0.81.1 con tt-transformers y --use_hf_rope, scripts pack_tensix.py y verify_grid.py. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a la demo simple_text_demo.py para medir rendimiento batch-1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-Tensix-BFP8 | 8.030.261.248 | no disponible | BFP8 / BFP4 para Tensix | llama3.1 | Hugging Face, 282 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8.030.261.248 | no disponible en esta ficha | bf16 original | llama3.1 | Hugging Face (modelo base) |
| Otras cuantizaciones de Llama 3.1 8B (referencia Q4_K_M citada por el autor) | 8.030.261.248 | no disponible | Q4_K_M | llama3.1 | no disponible en detalle |

La comparativa se limita al modelo base y a la referencia Q4_K_M mencionada en la model card; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos y riesgos de alucinacion del Llama 3.1 8B Instruct original.
- La perdida de calidad es medible: KL medio de 0,00085 en BFP8 y 0,02282 en BFP4 frente a bf16; la variante BFP4 puede degradar tareas sensibles.
- La evaluacion KL se limita a 16.056 posiciones de ingles y coreano, aunque el coreano no figura entre los idiomas declarados del modelo; la cobertura multilingue real es limitada.
- No se documentan capacidades de tool calling, agentes ni vision en esta cuantizacion; no asumirlas en produccion sin validacion.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y una Acceptable Use Policy; hay que revisar ambos documentos antes de desplegar.
- El artefacto esta orientado a hardware Tenstorrent Tensix; su uso en GPU convencional no esta validado por el autor y puede requerir conversion adicional.
- Requiere tt-metal v0.81.1 y --use_hf_rope para el flujo tt-transformers; versiones distintas pueden no ser compatibles.
- El repositorio incluye dos variantes en carpetas separadas (bfp4/ y bfp8/); descargar la carpeta correcta y ajustar TT_CACHE_PATH y precision_cfg en consecuencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks completos: BENCHMARKS.md dentro del repositorio del modelo
- Licencia: LICENSE dentro del repositorio del modelo
- Politica de uso aceptable: USE_POLICY.md dentro del repositorio del modelo
