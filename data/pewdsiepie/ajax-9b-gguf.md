# pewdsiepie/Ajax-9B-GGUF

## Resumen

Ajax-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo Ajax-9B, creado por el usuario pewdsiepie a partir del modelo base Qwen/Qwen3.5-9B. El repositorio incluye pesos cuantizados en 4 y 8 bits, un adaptador LoRA obligatorio y un proyector multimodal (mmproj) que habilita el procesamiento de imagenes. La etiqueta "agent" y "tool-use" indica que el modelo esta orientado a flujos de agentes y uso de herramientas.

El paquete esta disenado para ejecutarse con llama.cpp en ordenadores Mac y GPU con poca memoria, segun indica la propia model card. Ademas del modelo principal, el repositorio ofrece un adaptador que siempre debe cargarse y una router asociada (Ajax Router) para orquestar su uso, junto con el proyecto Odysseus, que automatiza la configuracion. La arquitectura concreta, el numero de parametros y la longitud de contexto no se detallan en la informacion disponible, aunque el comando de ejemplo emplea una ventana de 65536 tokens.

Su relevancia actual radica en que permite desplegar un modelo de 9B con capacidades de agente y vision en hardware de consumo, mediante cuantizacion agresiva y decodificacion especulativa con borrador MTP. La licencia Apache 2.0 facilita el uso comercial, aunque la ausencia de benchmarks publicados salvo un unico valor GAIA limita la evaluacion objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen/Qwen3.5-9B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65536 tokens (segun el comando de ejemplo de la model card) |
| Tipos de cuantizacion | Q4_K_M (4 bits) y Q8_0 (8 bits); adaptador en F32; proyector en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo tambien etiquetado con safetensors) |

El repositorio ocupa 17.3 GB e incluye cuatro ficheros: `ajax-base-Q4_K_M.gguf` (5.8 GB), `ajax-base-Q8_0.gguf` (9.8 GB), `ajax-adapter-f32.gguf` (0.35 GB) y `mmproj-ajax-f16.gguf` (0.9 GB).

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo en la informacion proporcionada; unicamente se indica que deriva de Qwen/Qwen3.5-9B mediante cuantizacion. Tampoco se documentan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO.

Como innovaciones tecnicas destacables, la model card menciona el uso de decodificacion especulativa con borrador MTP (`--spec-type draft-mtp --spec-draft-n-max 3`), que acelera la generacion en llama.cpp. Tambien incorpora un adaptador LoRA que debe cargarse siempre junto al modelo base y un proyector multimodal para el tratamiento de imagenes.

## Capacidades

- Generacion de texto y razonamiento orientado a agentes, segun las etiquetas "agent" y "tool-use".
- Uso de herramientas y llamadas a funciones (tool calling), indicado por el tag correspondiente.
- Capacidades multimodales: el fichero `mmproj-ajax-f16.gguf` habilita el procesamiento de imagenes.
- Ejecucion de tareas de agente de varios pasos, como sugiere la evaluacion en GAIA.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible.
- Capacidades de audio o voz: no disponibles.

## Casos de uso

- Agentes autonomos en local: el modelo puede ejecutarse en un Mac o GPU de consumo mediante llama.cpp con una ventana de 65536 tokens, gestionando tareas multi-paso con herramientas, lo que encaja con la evaluacion en el benchmark de agentes GAIA.
- Asistentes con vision: gracias al proyector multimodal `mmproj-ajax-f16.gguf`, puede procesar imagenes en el mismo flujo de servidor llama-server, por ejemplo para analizar capturas o documentos escaneados.
- Automatizacion de escritorio y navegacion web guiada: adecuado para agentes que consultan herramientas externas y mantienen contexto largo, con cuantizacion de 4 bits para reducir requisitos de memoria.
- Prototipado de pipelines de agentes con orquestacion: el proyecto Odysseus y Ajax Router permiten configurar el modelo y enrutar peticiones sin montar manualmente llama.cpp, util para experimentar con flujos de tool-use.
- Despliegue en portatiles Apple Silicon: los tamanos de 5.8 GB y 9.8 GB encajan en memoria unificada de un Mac, permitiendo usar el modelo en entornos de desarrollo sin GPU dedicada.
- Integracion como backend local de API: llama-server expone un endpoint HTTP en el puerto 8080, lo que facilita conectarlo a clientes OpenAI-compatibles en aplicaciones internas de desarrollo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GAIA | 49.7 | Configuracion Q4_K_M, una sola pasada, segun la model card |
| Q8_0 | no evaluado | La model card indica "not scored" |
| MMLU, HumanEval, GSM8K y otros | no disponible | No se publican resultados |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El unico dato es el valor de 49.7 en GAIA con la cuantizacion Q4_K_M en una unica pasada, sin comparativa con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5.8 GB para Q4_K_M y 9.8 GB para Q8_0, mas 0.35 GB del adaptador y 0.9 GB del proyector multimodal; la memoria real dependera del contexto configurado (hasta 65536 tokens en el ejemplo).
- GPU recomendadas: cualquier GPU con al menos 8-10 GB de VRAM para Q4_K_M; 12-16 GB para Q8_0 con contexto largo. La model card menciona Macs y tarjetas pequenas.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 12 GB, RTX 4070, RTX 4090 o Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (llama-server) y el proyecto Odysseus, que automatiza la configuracion; otros backends compatibles con GGUF no se documentan.
- Latencia y throughput: no disponibles. El uso de decodificacion especulativa con borrador MTP y tres tokens de borrador (`--spec-draft-n-max 3`) esta pensado para acelerar la generacion, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ajax-9B-GGUF | no disponible | 65536 tokens | GAIA 49.7 (Q4_K_M) | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | Modelo base de Ajax |
| Alternativas de 9B con tool-use | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada, aparte del modelo base Qwen/Qwen3.5-9B, cuyas especificaciones no se detallan en el material consultado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta el origen de los datos ni analisis de sesgos.
- Riesgo de alucinacion: no cuantificado; la evaluacion en GAIA (49.7) sugiere margen de mejora en tareas de agente, pero no hay datos de fiabilidad factual.
- Limitaciones de contexto o idioma: se indica una ventana de ejemplo de 65536 tokens, pero no se detalla el contexto real soportado ni los idiomas cubiertos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-9B, cuyas condiciones deben verificarse por separado.
- El adaptador `ajax-adapter-f32.gguf` es obligatorio segun la model card: usar solo el fichero base puede degradar el comportamiento o no reflejar el modelo previsto.
- Validacion limitada: la cuantizacion Q8_0 no tiene evaluacion publicada y solo existe un dato de benchmark (GAIA Q4_K_M), por lo que la calidad en produccion no esta verificada de forma exhaustiva.
- Existe un aviso de que el recuento de parametros no esta verificado y de que el tamano de este repositorio (17.3 GB) no debe usarse para inferir los pesos reales del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pewdsiepie/Ajax-9B-GGUF
- Modelo base (GGUF): https://huggingface.co/pewdsiepie/Ajax-9B
- Router asociada: https://huggingface.co/pewdsiepie/Ajax-Router
- Proyecto Odysseus: https://github.com/odysseus-dev/odysseus
- Logotipos del repositorio (en la model card): https://huggingface.co/pewdsiepie/Ajax-9B-GGUF/resolve/main/assets/ajax-logo-dark.png y https://huggingface.co/pewdsiepie/Ajax-9B-GGUF/resolve/main/assets/ajax-logo-white.png
