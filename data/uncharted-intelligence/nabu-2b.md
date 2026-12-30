# uncharted-intelligence/Nabu-2B

## Resumen

Nabu-2B es un modelo de lenguaje de 2.390.384.448 parametros desarrollado por Uncharted Intelligence, especializado en la prediccion del siguiente tactic en demostraciones formales de Lean 4. Parte del modelo base Qwen/Qwen3.5-2B, sobre el que la compania ha realizado un post-entrenamiento especifico para razonamiento formal, incluyendo trazas generadas mediante busqueda automatica de demostraciones. El modelo devuelve un tactic o un bloque corto de tactics a partir del estado de prueba tal y como lo muestra Lean 4 (hipotesis y objetivo).

El modelo resuelve un problema muy concreto: acelerar la construccion de pruebas en asistentes de demostracion formales, donde cada paso debe ser validado por el kernel de Lean. Es relevante ahora porque los modelos open source orientados a matematicas formales con licencia permisiva son escasos, y Nabu-2B se publica bajo Apache 2.0 con codigo de inferencia abierto en GitHub y soporte para vLLM. La familia incluye un referente mayor, Nabu-27B.

El objetivo principal son pipelines de busqueda de demostraciones y asistentes interactivos en Lean 4, no la generacion de texto general. El modelo esta disenado para emitir tactics con su log-probabilidad, de modo que un cliente externo pueda puntuar y ordenar movimientos candidatos durante una busqueda explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen3.5-2B (tag de Hugging Face: qwen3_5_text) |
| Parametros totales | 2.390.384.448 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponibles (el entrenamiento objetivo es notacion de Lean 4) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos tecnicos: tamano del repositorio de 4.8 GB, pipeline text-generation, soporte de endpoints compatibles segun los tags, y SHA-256 del conjunto de ficheros del modelo (excluyendo documentacion): `834645c47b0adf0a0c125aabc0c2a3029636e062d45c294aa24f8f7df96025c7`.

## Arquitectura y entrenamiento

Nabu-2B es un fine-tuning del componente de texto de Qwen/Qwen3.5-2B, una arquitectura transformer decoder-only con aproximadamente 2.4 mil millones de parametros. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron fases de RLHF o DPO; la model card solo indica que Uncharted Intelligence realizo post-entrenamiento sobre pasos de demostracion verificados de Lean, incluyendo trazas procedentes de busqueda automatica de demostraciones. El informe de investigacion enlazado (blog de Uncharted Intelligence) es la fuente declarada para los detalles de datos, procedimiento de busqueda y resultados de evaluacion.

El formato de entrada es especifico y no usa plantilla de chat: el estado de prueba se pasa directamente con el sufijo `:::` sin espacios intermedios, se tokeniza con `add_special_tokens=False` y la generacion se detiene en `<|endoftext|>` (ID 248044) o en un `:::` generado. La salida es un tactic o un bloque corto de tactics acompanado, en el cliente oficial, de su log-probabilidad y del numero de muestras que lo produjeron. Esa puntuacion ordena movimientos candidatos, pero no prueba que Lean los acepte.

## Capacidades

- Prediccion del siguiente tactic en Lean 4 a partir de hipotesis y objetivos tal y como los muestra Lean (`suggest` y `suggest_batch`).
- Muestreo multiple con parametros de temperatura y semilla, devolviendo log-probabilidad por sugerencia para ordenar movimientos.
- Generacion de bloques cortos de varios tactics, no solo pasos individuales.
- Integracion con un cliente HTTP de servidor (vLLM) sin necesidad de PyTorch en el lado cliente.
- Razonamiento formal orientado a demostraciones, no a conversacion general ni a matematicas informales.
- Soporte de ejecucion en Apple Silicon mediante `--device mps` en el cliente.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Busqueda de demostraciones en Lean 4: usar `suggest(state, samples=N, temperature)` dentro de un arbol de busqueda (BFS o best-first) donde la log-probabilidad del modelo sirve como heuristica para ordenar expansiones de nodos.
- Asistente interactivo en un IDE de Lean: ejecutar el servidor vLLM en local y consultar sugerencias de tactic para el estado actual del fichero, dejando la validacion final al kernel de Lean.
- Generacion de datos sinteticos de entrenamiento: producir multiples candidatos por estado y filtrar los que Lean acepta para construir nuevos conjuntos de trazas verificadas.
- Completado de bloques de tactics en pruebas existentes: dado un estado intermedio, proponer los pasos que cierran el objetivo pendiente antes de ejecutar la verificacion.
- Investigacion en razonamiento formal: usar el modelo como componente tacito de comparacion frente a qwen base para estudiar la mejora del post-entrenamiento supervisado en tareas formales.
- Pipelines de revision de formalizaciones matematicas: integrar `nabu-lean --json` en un script que registre sugerencias y tiempos de verificacion, con el modelo ejecutandose en GPU y el cliente en un entorno ligeramente aislado.
- Sandbox de ejecucion de tactics: dado el aviso de que los tactics generados deben tratarse como codigo no confiable, se puede desplegar el cliente en un contenedor sin red y validar cada salida en un proceso de Lean aislado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al informe de investigacion en `https://www.unchartedintelligence.ai/blog/nabu` para los resultados de evaluacion, pero no incluye cifras en el README, y no se ha proporcionado el contenido de dicho informe.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4.8 GB solo para los pesos (segun la model card), mas memoria adicional para KV cache y el proceso de inferencia. No se proporcionan cifras de cuantizacion.
- GPU recomendadas: el flujo documentado de servidor con vLLM requiere Linux con GPU NVIDIA; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Consumer GPU: cabe en GPUs con un capacidad de VRAM compatible con los pesos en formato transformers; no se documentan requisitos especificos por tarjeta.
- Apple Silicon: soportado en cliente con `--device mps`, segun el quickstart.
- Opciones de despliegue: vLLM mediante `nabu-lean-serve` (extra `serve` del repositorio), uso directo con transformers y cliente `nabu-lean` en modo linea de comandos o Python. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nabu-2B | 2.390.384.448 | Prediccion de tactics en Lean 4 (fine-tune de Qwen/Qwen3.5-2B) | Apache 2.0 | Hugging Face, codigo de inferencia en GitHub |
| Nabu-27B | no disponible en esta ficha | Prediccion de tactics en Lean 4, miembro mayor de la familia Nabu | no disponible en esta ficha | Hugging Face (enlazado desde la model card) |
| Qwen/Qwen3.5-2B | 2B (aprox., segun nombre del modelo) | Modelo base de texto general | no disponible en esta ficha | Hugging Face |

El modelo base Qwen/Qwen3.5-2B es la referencia directa: Nabu-2B es un fine-tuning del componente de texto de ese modelo, y el repo de Qwen esta enlazado a un commit concreto. No se dispone de cifras de rendimiento para comparar ninguno de los tres modelos.

## Limitaciones y advertencias

- Una sugerencia de tactic no es una prueba verificada: el resultado debe comprobarse en Lean contra el enunciado original.
- Los tactics generados deben tratarse como codigo no confiable y ejecutarse en sandbox en cualquier automatizacion.
- La puntuacion log-probabilistica ordena candidatos, pero no garantiza que Lean acepte el tactic.
- El formato de entrada es estricto (`:::` al final del estado, sin aplicar plantilla de chat, con `add_special_tokens=False` y parada en `<|endoftext|>` o `:::` generado); desviarse de este formato degrade el comportamiento.
- El modelo esta entrenado para Lean 4 tactic prediction, no para chat general ni para generacion de texto libre; su utilidad fuera del dominio formal no esta documentada.
- No se proporciona informacion sobre sesgos, riesgo de alucinacion fuera del ambito de Lean, ni sobre contextos con caracteres o sintaxis no vista en entrenamiento.
- Licencia Apache 2.0: permisiva para uso comercial, con obligaciones de atribucion y conservacion del aviso (ver NOTICE del repositorio).
- No se publican cifras de rendimiento ni detalles del dataset de entrenamiento en la model card; los datos exhaustivos estan en el informe de investigacion enlazado.
- El cliente incluido no incorpora el arnes de busqueda de benchmark.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uncharted-intelligence/Nabu-2B
- Licencia: https://huggingface.co/uncharted-intelligence/Nabu-2B/blob/main/LICENSE
- NOTICE: https://huggingface.co/uncharted-intelligence/Nabu-2B/blob/main/NOTICE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B (commit enlazado en la model card: 15852e8c16360a2fea060d615a32b45270f8a8fc)
- Modelo de la misma familia: https://huggingface.co/uncharted-intelligence/Nabu-27B
- Repositorio de inferencia: https://github.com/Uncharted-Intelligence/nabu (rama v0.2.0 en el quickstart)
- Web del autor: https://www.unchartedintelligence.ai/
- Informe de investigacion: https://www.unchartedintelligence.ai/blog/nabu
