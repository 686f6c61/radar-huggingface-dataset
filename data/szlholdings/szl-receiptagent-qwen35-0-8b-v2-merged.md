# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged

## Resumen

ReceiptAgent Qwen3.5 0.8B v2 merged es un modelo de la familia Qwen3.5 afinado por SZLHOLDINGS a partir de `unsloth/Qwen3.5-0.8B` (commit `23c69c53358a07516b5827588b3fdb12ae78fd65`), orientado a la extraccion y el tratamiento de informacion de recibos. El repositorio distribuye el paquete "merged" historico: seis ficheros (pesos, configuracion, tokenizer, plantilla de chat y configuracion de generacion) verificados por SHA-256 el 29 de noviembre de 2026 contra el registro de publicacion de septiembre.

El modelo tiene 852.985.920 parametros y un fichero de pesos `model.safetensors` de 3.412.002.208 bytes con 473 tensores. La model card lo declara explicitamente como "research release" con "production disposition: HOLD": no hay puntuaciones de benchmarks publicadas ni cualificacion de produccion, y la unica comprobacion documentada es una carga en CPU con PyTorch 2.15.0+cpu y Transformers 5.24.1 sin claves faltantes ni inesperadas, mas cinco repeticiones greedy sobre una unica entrada (`Receipt ID: 1042. Total:`) que devolvieron los mismos cuatro token IDs.

Su relevancia es acotada pero clara: es un ejemplo de artefacto de investigacion con cadena de procedencia y verificacion criptografica documentada, util para quien necesite evaluar el estado real de un fine-tuning pequeno de Qwen3.5 antes de decidir si merece una cualificacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tipo `qwen3_5`, pipeline `image-text-to-text`; detalles internos no disponibles) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (473 tensores, 3.412.002.208 bytes) |

## Arquitectura y entrenamiento

No se documenta en la informacion disponible la arquitectura interna del modelo base Qwen3.5-0.8B mas alla del identificador de tipo `qwen3_5` y del pipeline declarado `image-text-to-text`, que sugiere soporte de entrada multimodal imagen-texto en el modelo base. El artefacto es un merge de pesos completos ("szl-kind:full-weights") derivado de un adaptador cuyo comparador original se versiona por separado; el registro de merge enlaza al repositorio `szl-forge` con el commit `1bc717c12ad40b03e50b05ae3c50e21a81fb55fc`.

No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del fine-tuning. La model card menciona un registro historico de septiembre con acuerdo greedy entre la version merged y el adaptador sobre cinco prompts, pero no se publican los prompts ni las salidas. Tampoco se detalla el esquema de atencion ni si se empleo decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Procesamiento de entradas imagen-texto segun el pipeline declarado `image-text-to-text`; no hay evidencia publicada de que el fine-tuning conserve o explote esa capacidad.
- Extraccion de campos de recibos: la unica prueba documentada es la continuacion de la cadena `Receipt ID: 1042. Total:` con cuatro tokens deterministas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado (`en`).
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de campos de recibos en un pipeline de investigacion: el modelo se uso para continuar plantillas del tipo `Receipt ID: <id>. Total:`, de modo que puede servir como punto de partida para prototipos de parsing de tickets siempre que se valide la precision sobre un conjunto propio, ya que no hay benchmarks publicados.
- Evaluacion de artefactos con cadena de procedencia: el repositorio incluye SHA-256 de los seis ficheros y un registro de merge enlazado, lo que lo hace adecuado para estudiar flujos de auditoria y reproducibilidad de fine-tunings pequenos.
- Pruebas de carga y determinismo en CPU: con 852 millones de parametros y un unico safetensors de 3,4 GB, el modelo cabe en memoria de sistema y permite verificar carga con Transformers y generacion greedy reproducible sin GPU.
- Baseline para comparativas de adaptadores: al existir un comparador de adaptador versionado por separado, el merged sirve como referencia para medir el efecto del merge frente al adaptador original.
- Prototipado de asistentes de contabilidad o gastos en ingles: con licencia Apache 2.0 y pesos abiertos, puede integrarse en pruebas internas de extraccion de importes y numeros de recibo, siempre con validacion humana.
- Docencia y experimentacion con modelos multimodales pequenos: el pipeline `image-text-to-text` del modelo base permite explorar tecnicas de ajuste sobre tareas de documentos, aunque el fine-tuning concreto solo este verificado en texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que "Published benchmark scores and production qualification remain unavailable". La unica medicion documentada es cualitativa: carga en CPU con PyTorch 2.15.0+cpu y Transformers 5.24.1, cero claves faltantes, inesperadas o desajustadas, logits finitos en la ultima posicion y cinco repeticiones greedy sobre `Receipt ID: 1042. Total:` que devolvieron los token IDs `[220, 16, 15, 19]`.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,7 GB solo de pesos, mas overhead de activaciones y cache KV; el fichero safetensors ocupa 3,4 GB en disco.
- VRAM estimada con cuantizacion de 4 bits (si se genera con herramientas externas, no incluidas en el repo): del orden de 0,5-0,7 GB de pesos, mas overhead.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente en fp16; el modelo cabe en RTX 3050, RTX 4060, RTX 4090, A100 y H100 sin problemas de capacidad.
- Cabe en GPU consumer: si, con margen amplio dado el tamano de 0,85 mil millones de parametros.
- Opciones de despliegue: la model card solo verifica carga con `transformers` (`AutoModelForImageTextToText`, `attn_implementation="eager"`, `dtype="auto"`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y no se distribuyen pesos GGUF.
- Latencia y throughput estimados: no disponibles. La unica referencia es una ejecucion en CPU con generacion greedy de cuatro tokens, sin tiempos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReceiptAgent Qwen3.5 0.8B v2 merged | 852.985.920 | no disponible | no disponible | apache-2.0 | Hugging Face, safetensors |
| unsloth/Qwen3.5-0.8B (base) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Adaptador ReceiptAgent v2 (comparador separado) | no disponible | no disponible | acuerdo greedy historico en 5 prompts | no disponible | Repositorio SZLHOLDINGS, versionado aparte |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (modelos de ~0,8 B para extraccion de documentos) sin recurrir a informacion no proporcionada.

## Limitaciones y advertencias

- Estado de produccion: la propia model card lo marca como "Research release. Production disposition: HOLD" y senala que los ficheros restaurados no confieren autoridad de enrutamiento ni de promocion.
- Ausencia total de benchmarks: no hay MMLU, HumanEval, GSM8K ni metricas de extraccion de recibos publicadas; cualquier evaluacion de calidad debe hacerse por cuenta del usuario.
- Verificacion muy limitada: la unica prueba documentada cubre carga en CPU y generacion greedy de cuatro tokens sobre una unica entrada; la propia card indica que la precision de tarea, los recibos no vistos, las entradas multimodales y el servicio en produccion quedaron fuera de esa comprobacion.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta verificado.
- Contexto: no se publica la longitud de contexto soportada, lo que impide planificar usos con documentos largos.
- Riesgo de alucinacion: no cuantificado; en tareas de extraccion de importes y numeros de recibo, cualquier salida debe validarse contra el documento original.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el estado "HOLD" y la falta de cualificacion desaconsejan desplegarlo en produccion sin una evaluacion propia.
- Trazabilidad: el repositorio ha pasado por periodos en los que solo contenia activos de presentacion y metadatos de recuperacion (tarjeta archivada y recibo enlazados en la card); conviene revisar el historial de commits antes de confiar en el artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Registro de merge y cualificacion (candidate.json): https://github.com/szl-holdings/szl-forge/blob/1bc717c12ad40b03e50b05ae3c50e21a81fb55fc/frontier/qwen35-receiptagent-v2-merged/candidate.json
- Huellas de la publicacion historica (2026-09-24): https://github.com/szl-holdings/szl-forge/blob/1bc717c12ad40b03e50b05ae3c50e21a81fb55fc/frontier/qwen35-receiptagent-v2-merged/publication-followup.20260924.json
- Registro de publicacion historico: https://github.com/szl-holdings/szl-forge/blob/1bc717c12ad40b03e50b05ae3c50e21a81fb55fc/frontier/qwen35-receiptagent-v2-merged/publication.json
- Copia preservada del merge: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2/tree/b21e3c113b0e338bd5e83f549e22f61dbdef9887/salvaged-merge
- Tarjeta y recibo archivados: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged/tree/f4b754aca14e0ef6b46434633623309424f63de4
- Dataset de procedencia y cadena de evidencia: https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
