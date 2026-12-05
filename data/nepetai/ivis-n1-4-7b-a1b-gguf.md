# nepetai/Ivis-N1.4-7B-A1B-GGUF

## Resumen

Ivis-N1.4-7B-A1B es un modelo de lenguaje de tipo agente desarrollado por Nepetai AI Research (Al-Hasan Al-Mazhani, Yeda, Arabia Saudi) en colaboracion con Qissat Najah. Se presenta como parte de la familia Ivis-N1.4, construida sobre una arquitectura hibrida que combina Mamba-2, Transformer con atencion GQA y un mezcla de expertos dispersa (Sparse MoE), y deriva del modelo base ibm-granite/granite-4.0-h-tiny.

El modelo esta especializado en dos dominios concretos: diseno web profesional (HTML5, Tailwind CSS, React, Node.js, SQL) y gestion de tiendas de comercio electronico mediante tool calling en JSON estructurado. Declara una ventana de contexto de 128K tokens y esta optimizado para alto rendimiento incluso en CPU. La version publicada en este repositorio es una cuantizacion GGUF Q5_K_M de 4,61 GB, distribuible y ejecutable con Ollama o llama.cpp.

Con 6.939.037.248 parametros totales y aproximadamente 1B activos por token segun la model card, el modelo se posiciona como una opcion ligera para despliegues de agentes en produccion con requisitos de hardware modestos. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba-2 + Transformer (GQA) + Sparse MoE |
| Parametros totales | 6.939.037.248 (~6,94B) |
| Parametros activos | ~1B (Sparse MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | Q5_K_M (GGUF); no se documentan otras en la informacion disponible |
| Idiomas soportados | arabe, ingles, frances, espanol, aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 4,9 GB; archivo Q5_K_M de 4,61 GB) |

## Arquitectura y entrenamiento

La arquitectura es hibrida y combina tres componentes: capas Mamba-2 (modelo de espacio de estados), capas Transformer con atencion de consultas agrupadas (GQA) y una mezcla de expertos dispersa que activa aproximadamente 1B de los 6,94B parametros totales por token. Esta combinacion busca reducir el coste computacional en inferencia manteniendo capacidad de modelado, y es coherente con el objetivo declarado de alto throughput en CPU. El modelo deriva de ibm-granite/granite-4.0-h-tiny, del que hereda la licencia Apache 2.0.

No se dispone en la informacion proporcionada de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones adicionales como decodificacion especulativa. La model card menciona especializacion en diseno web y comercio electronico con tool calling en JSON, pero no detalla el proceso de ajuste.

## Capacidades

- Generacion de texto conversacional en arabe, ingles, frances, espanol y aleman.
- Generacion de codigo para desarrollo web: HTML5, Tailwind CSS, React, Node.js y SQL.
- Tool calling / function calling con salida JSON estructurada (etiquetas tool_call) orientada a operaciones de comercio electronico.
- Comportamiento de agente: la model card lo describe como modelo de tipo agent, con soporte para flujos multi-paso.
- Ventana de contexto de 128K tokens, adecuada para conversaciones largas y documentos extensos.
- Ejecucion en CPU con rendimiento declarado alto por parte del autor.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Gestion de tiendas de comercio electronico: el modelo puede emitir llamadas a herramientas en JSON estructurado para consultar inventario, crear pedidos o actualizar precios, integrandose en un backend que ejecute dichas llamadas.
- Generacion de interfaces web: produce componentes en HTML5 y Tailwind CSS, asi como codigo React, adecuado para prototipado rapido de front-ends.
- Asistente de backend Node.js y SQL: puede redactar endpoints, consultas y esquemas a partir de descripciones en lenguaje natural, gracias a su especializacion declarada en estas tecnologias.
- Agente de atencion al cliente multilingue: con 128K de contexto y soporte de cinco idiomas, puede mantener conversaciones multi-turno con historial extenso en entornos de soporte.
- Automatizacion en CPU: al estar cuantizado en Q5_K_M (4,61 GB) y disenado para alto throughput en CPU, es apto para despliegues en servidores sin GPU o en entornos con recursos limitados.
- Integracion en pipelines de agentes con Ollama: el comando de una linea permite incorporarlo rapidamente a prototipos y flujos de automatizacion locales.
- Generacion de consultas SQL asistida: traduccion de peticiones en lenguaje natural a consultas SQL para herramientas internas de analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q5_K_M ocupa 4,61 GB, por lo que requiere aproximadamente 5-6 GB de memoria (RAM o VRAM) para cargar el modelo, mas el espacio necesario para el contexto KV.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cabe en GPUs de consumo con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070).
- Cabe en GPU de consumo: si, segun el tamano del archivo cuantizado.
- Despliegue: Ollama (ollama run hf.co/nepetai/Ivis-N1.4-7B-A1B-GGUF) y llama.cpp (llama-server). No se documentan otras opciones como vLLM o TGI para este formato GGUF.
- Latencia y throughput: el autor declara alto rendimiento en CPU simple, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Ivis-N1.4-7B-A1B | 6,94B totales / ~1B activos | 128K | Apache 2.0 | GGUF Q5_K_M | Especializado en web y e-commerce |
| ibm-granite/granite-4.0-h-tiny (base) | no disponible en la informacion | no disponible | Apache 2.0 | no disponible | Modelo base del que deriva |
| Alternativas de ~7B con MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- No se han publicado evaluaciones independientes ni benchmarks; el rendimiento real no esta verificado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La especializacion en diseno web y comercio electronico puede implicar menor calidad en dominios ajenos a esos campos.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en la emision de tool calls con parametros estructurados; se recomienda validacion en el backend.
- El soporte de tool calling depende de que el consumidor interprete correctamente el formato JSON de las etiquetas tool_call.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base granite-4.0-h-tiny.
- No se documentan sesgos conocidos ni limitaciones especificas de idioma mas alla de los cinco declarados.
- El contexto de 128K declarado puede no estar soportado de forma efectiva en todas las configuraciones de llama.cpp/Ollama; el ejemplo de la model card usa -c 8192.

## Enlaces

- Hugging Face: https://huggingface.co/nepetai/Ivis-N1.4-7B-A1B-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- GitHub: https://github.com/HassanTech1
- LinkedIn: https://www.linkedin.com/in/alhasan-almazhani-9a78b4245/
- Zenodo: https://zenodo.org/records/24629843
