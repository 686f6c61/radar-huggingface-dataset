# Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8

## Resumen

Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8 es una distribucion cuantizada del modelo ibm-granite/granite-4.2-8b, adaptada especificamente para su ejecucion en las NPU Tensix de Tenstorrent. El trabajo lo firma Xylolabs, que publica los pesos en dos formatos de coma flotante por bloques (BFP4 y BFP8) empaquetados en carpetas independientes dentro del mismo repositorio. El objetivo no es crear un modelo nuevo, sino hacer viable el modelo base de IBM en hardware de inferencia no convencional (aceleradores Tensix via tt-metal y ttnn), manteniendo la fidelidad respecto al original en bf16.

El modelo subyacente es un transformer denso de aproximadamente 8.790 millones de parametros, con licencia Apache 2.0 y soporte declarado para doce idiomas (entre ellos castellano, ingles, aleman, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino). La cuantizacion se aplica selectivamente a las capas de atencion y MLP, dejando el resto de pesos en bf16, lo que reduce el tamano empaquetado a 10,1 GB en BFP8 y 6,1 GB en BFP4.

La relevancia actual de esta ficha radica en que documenta una via practica para desplegar un LLM de 8B en aceleradores Tensix con degradacion medible y acotada: la divergencia KL media frente a bf16 es de 0,00487 en BFP8 y 0,13995 en BFP4, calculada sobre 16.216 posiciones de texto en ingles y coreano. Es, por tanto, una pieza util para quienes trabajan con hardware Tenstorrent y necesitan cuantificar el coste de precision de cada formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base ibm-granite/granite-4.2-8b), cuantizado para NPU Tensix |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b) y BFP4 (bfloat4_b) en atencion y MLP; resto en bf16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetado por carpetas bfp4/ y bfp8/), compatible con ttnn |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de IBM perteneciente a la familia Granite 4.2, con 8.791.592.960 parametros. Xylolabs no reentrena el modelo: aplica una cuantizacion de coma flotante por bloques (block floating point) sobre los pesos de atencion y MLP, manteniendo el resto de capas en bf16. Los formatos resultantes son bfloat8_b (BFP8) y bfloat4_b (BFP4), que son los tipos nativos que entiende la pila ttnn de Tenstorrent para su layout TILE.

La innovacion tecnica principal no esta en el entrenamiento sino en el pipeline de empaquetado y verificacion: el repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` que permiten empaquetar una matriz en el formato adecuado, cargarla en el dispositivo Tensix y comprobar el round-trip de los valores empaquetados. La fidelidad se mide con divergencia KL media frente al modelo en bf16 sobre WikiText-2 (test) y Wikipedia en coreano, tanto en texto plano como aplicando la plantilla de chat. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre procesos de RLHF o DPO en esta ficha.

## Capacidades

- Generacion de texto en doce idiomas, incluyendo castellano, ingles, aleman, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Ejecucion en NPU Tensix de Tenstorrent mediante ttnn y tt-metal, con soporte de los formatos bfloat8_b y bfloat4_b.
- Carga y ejecucion estandar via transformers (AutoModelForCausalLM) en bf16, lo que permite usar el modelo en GPU convencional ademas de en Tensix.
- Aplicacion de plantilla de chat (chat template) para conversaciones multi-turno, segun el ejemplo de la model card.
- Cuantizacion selectiva por capas: atencion y MLP en BFP, resto en bf16, lo que preserva la precision de las partes mas sensibles.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso de uso central es ejecutar un LLM de 8B en NPU Tensix usando los pesos BFP8 o BFP4, aprovechando que el repositorio incluye el pipeline de empaquetado y verificacion para tt-metal.
- Inferencia en entornos con restricciones de memoria: la variante BFP4 ocupa 6,1 GB empaquetados, lo que permite alojar el modelo en dispositivos con DRAM limitada, a costa de una KL media de 0,13995 frente a bf16.
- Evaluacion de precision de cuantizacion: investigadores pueden comparar BFP4 y BFP8 contra bf16 usando los datos de KL publicados (16.216 posiciones en ingles y coreano) para decidir que formato usar en produccion.
- Generacion de texto multilingue en castellano: el modelo declara soporte de es, por lo que puede emplearse en tareas de redaccion, resumen o respuesta a preguntas en castellano, siempre que el hardware destino sea compatible.
- Integracion en pipelines de transformers: al cargarse con AutoModelForCausalLM en bf16, puede usarse como cualquier modelo de la libreria para prototipado y pruebas antes de portarlo a Tensix.
- Verificacion de round-trip en hardware: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar que los pesos empaquetados se reconstruyen correctamente en el dispositivo, util para control de calidad en despliegues.
- Experimentacion con plantillas de chat: el ejemplo de la model card muestra como aplicar el chat template y generar respuestas, lo que sirve de base para asistentes conversacionales simples.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las metricas de fidelidad de cuantizacion (divergencia KL media frente a bf16), no benchmarks de tareas como MMLU o HumanEval.

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (bfp4/) | 6,127 | 0,13995 |
| BFP8 (bfp8/) | 10,112 | 0,00487 |

La KL se calcula sobre 16.216 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP8 requiere unos 10,1 GB empaquetados; BFP4 unos 6,1 GB. El modelo completo en bf16 (carga via transformers) ronda los 17,6 GB solo en pesos.
- GPU recomendadas: no especificadas en la informacion disponible; el modelo esta pensado para NPU Tensix de Tenstorrent (tt-metal, ttnn, tt-forge).
- Compatibilidad con GPU de consumo: la variante BFP4 (6,1 GB) podria caber en GPUs consumer con 8 GB o mas si se usa el flujo de transformers en bf16 con cuantizacion adicional, pero la informacion disponible no lo confirma.
- Opciones de despliegue: transformers (bf16, device_map auto) y pila ttnn/tt-metal para Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8 | 8,79B | no disponible | safetensors BFP8/BFP4 | apache-2.0 | Cuantizado para NPU Tensix |
| ibm-granite/granite-4.2-8b | 8,79B | no disponible | safetensors bf16 | apache-2.0 | Modelo base original |
| Otras variantes cuantizadas de Granite 4.2 8B | 8,79B | no disponible | GGUF/AWQ/GPTQ segun variante | apache-2.0 | No verificadas en la informacion disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye datos de benchmarks de tareas que permitan contrastar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: la KL media de BFP4 (0,13995) es considerablemente mayor que la de BFP8 (0,00487), por lo que BFP4 debe evaluarse con cuidado en tareas sensibles a la precision.
- La metrica de KL se calcula solo sobre ingles y coreano; no hay garantia de que el comportamiento en castellano u otros idiomas sea equivalente.
- El modelo esta optimizado para NPU Tensix; fuera de ese hardware, el uso de los pesos BFP requiere el flujo de transformers en bf16, lo que anula parte de la ventaja de tamano.
- No se documentan en la informacion disponible sesgos conocidos, riesgo de alucinacion especifico ni limitaciones de contexto del modelo base.
- La licencia es Apache 2.0, lo que permite uso comercial, pero se recomienda revisar el archivo NOTICE y la licencia del modelo base para cumplir con las atribuciones.
- El repositorio tiene 181 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- No se dispone de informacion sobre tool calling, agentes ni modo de razonamiento, por lo que no deben asumirse estas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE dentro del repositorio de Hugging Face
