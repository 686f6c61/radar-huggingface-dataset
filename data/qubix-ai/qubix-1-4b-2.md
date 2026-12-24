# qubix-ai/qubix-1.4b

## Resumen

Qubix 1.4B es un modelo de lenguaje conversacional publicado por qubix-ai en Hugging Face bajo el identificador `qubix-ai/qubix-1.4b`. Se distribuye en formato GGUF y esta pensado para ejecutarse localmente mediante `llama.cpp` (a traves de `llama-cpp-python`) con un runner de ejemplo incluido en el propio repositorio. Los metadatos del Hub indican 1.881.825.088 parametros y un tamano de repositorio de 0,8 GB.

El modelo se presenta como un proyecto de generacion de texto orientada a conversacion, con una ventana de contexto configurada en 4096 tokens en el script de ejemplo. Es relevante como ejemplo de publicacion temprana: el repositorio incluye el runner y los ficheros de configuracion, pero la model card advierte explicitamente de que los pesos GGUF deben subirse por separado, por lo que el paquete no es descargable ni ejecutable todavia en el momento de la consulta.

No se dispone de informacion publicada sobre la arquitectura interna, el dataset de entrenamiento, los idiomas soportados ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de texto en formato GGUF; no se detalla la familia) |
| Parametros totales | 1.881.825.088 (~1,88 B segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (configuracion del runner de ejemplo) |
| Tipos de cuantizacion | no disponible (etiqueta `imatrix` sugiere cuantizacion con importancia matrix, sin ficha de variantes) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia no estandar; condiciones no especificadas) |
| Formato de pesos | GGUF (`Qubix1.4b.gguf`, pendiente de subida segun la model card) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura: la model card no indica si se trata de un transformer denso, un modelo hibrido o cualquier otra variante, ni detalla el numero de capas, dimensiones o mecanismo de atencion. Tampoco se documentan los datos de entrenamiento, el numero de tokens procesados, la composicion del corpus ni el uso de tecnicas de alineacion como RLHF o DPO.

Los unicos elementos tecnicos explicitos son el formato de distribucion (GGUF para `llama.cpp`), el contexto de 4096 tokens en el runner de ejemplo y la capacidad de descargar capas en GPU de forma automatica (con opcion de forzar CPU mediante `GPU_LAYERS=0` en `run.py`). La etiqueta `imatrix` del Hub apunta a cuantizacion guiada por matriz de importancia, aunque no se especifican los niveles de cuantizacion disponibles.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la propia descripcion del proyecto ("conversational language model").
- Ejecucion local en CPU y GPU mediante `llama-cpp-python` / `llama.cpp`.
- Descarga de capas a GPU configurable (automatica por defecto, desactivable para inferencia solo en CPU).
- Compatibilidad con endpoints del Hub (`endpoints_compatible` en los tags).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito o vision/audio: no disponible.

## Casos de uso

- Asistente conversacional local en escritorio: el modelo se carga con `llama-cpp-python` en un equipo sin GPU dedicada y mantiene dialogos de hasta 4096 tokens, adecuado para prototipos sin dependencia de la nube.
- Pruebas de integracion de runners GGUF: el repositorio incluye `run.py` y `requirements.txt`, por lo que sirve como base para validar pipelines de inferencia con `llama.cpp` antes de integrar pesos definitivos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local sin llamadas externas, encaja en escenarios donde los datos no pueden salir de la maquina (una vez disponibles los pesos).
- Evaluacion comparativa de modelos pequenos: con ~1,88 B de parametros, permite testear latencia y consumo de memoria de cuantizaciones GGUF en hardware modesto.
- Inferencia en CPU para entornos contenedorizados: la opcion `GPU_LAYERS=0` facilita despliegues en nodos sin acelerador.
- Base para fine-tuning o adaptacion conversacional: el tamano reducido permite experimentar con ajustes ligeros en una unica GPU consumer, siempre que la licencia lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~1,88 B de parametros en GGUF de 0,8 GB de repositorio, una cuantizacion de 4 bits rondaria aproximadamente 1 GB de pesos, y 8 bits en torno a 2 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; el modelo esta disenado para `llama.cpp`, por lo que funciona tanto en CPU como en GPU consumer (GTX/RTX) con descarga de capas.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en cuantizaciones bajas, aunque el autor no publica cifras.
- Opciones de despliegue: `llama.cpp` y `llama-cpp-python` (soporte documentado); vLLM, Ollama o TGI no estan confirmados en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qubix-ai/qubix-1.4b | ~1,88 B | 4096 tokens (runner) | other | Pesos GGUF pendientes de subida |
| No se dispone de modelos comparables identificados en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene los pesos: la model card indica que `Qubix1.4b.gguf` debe subirse por separado, por lo que el modelo no es ejecutable todavia.
- Licencia `other`: las condiciones de uso comercial, redistribucion y modificacion no estan detalladas en la informacion disponible y deben consultarse antes de cualquier uso en produccion.
- Idiomas soportados no especificados: no hay garantia de cobertura multilingue ni de comportamiento en castellano.
- Arquitectura y datos de entrenamiento desconocidos: imposible evaluar sesgos, riesgo de alucinacion o calidad esperada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento que respalde su uso en tareas criticas.
- Contexto limitado a 4096 tokens en el ejemplo: insuficiente para conversaciones largas o tareas de recuperacion con documentos extensos.
- Al ser un modelo de ~1,88 B de parametros, es previsible una capacidad de razonamiento y conocimiento factual reducida en comparacion con modelos de mayor escala, aunque no se aportan mediciones.

## Enlaces

- Hugging Face: https://huggingface.co/qubix-ai/qubix-1.4b
