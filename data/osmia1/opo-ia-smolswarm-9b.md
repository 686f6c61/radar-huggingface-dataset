# OSMIA1/OPO-IA-SmolSwarm-9B

## Resumen

OPO-IA-SmolSwarm-9B es un reupload del modelo SmolSwarm-9B, publicado por el usuario OSMIA1 en Hugging Face. Se trata de un ajuste fino (SFT) de Qwen/Qwen3.5-9B, con 9.409.813.744 parametros, entrenado especificamente para colaborar como companero de equipo dentro de enjambres multiagente. Varios agentes reciben el mismo problema, trabajan en paralelo sobre un tablero de mensajes compartido y se corrigen entre si mediante codigo ejecutado en un sandbox.

El modelo se entreno por autodestilacion: Qwen3.5-9B base opero en equipos de cuatro agentes sobre 4.703 problemas de matematicas de competicion, y se filtraron 4.119 transcripciones (102,4 millones de tokens, 52,6 millones de tokens de perdida del asistente) en las que el equipo acerto y los agentes colaboraron realmente. No requiere un profesor mas potente ni demostraciones humanas.

Su relevancia radica en que mejora la eficiencia de tokens de enjambres pequenos: cuatro agentes SmolSwarm-9B alcanzan 76,0% en AoPS-400 (Team@4) frente a 67,7% de cuatro agentes base, y superan a un agente unico con el mismo presupuesto de tokens (65,0%) con una latencia de camino critico aproximadamente 2,5 veces menor. El modelo conserva la arquitectura hibrida de Qwen3.5-9B, que intercala Gated DeltaNet (atencion lineal) con atencion completa en proporcion 3:1, y mantiene el codificador visual original. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B hibrida: Gated DeltaNet (atencion lineal) + atencion completa con compuertas, ratio 3:1; incluye codificador visual |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura hibrida de Qwen3.5-9B, que combina capas de Gated DeltaNet con atencion lineal y capas de atencion completa con compuertas en una proporcion 3:1, ademas del codificador visual original. El checkpoint se sirve con `AutoModelForImageTextToText` y requiere Transformers v5 o superior. La plantilla de chat incluida es la que preserva prefijos usada en el entrenamiento con TRL: mantiene los turnos anteriores tal como se renderizaron, de modo que una trayectoria larga multi-turno de agente reutiliza la cache KV entre turnos.

El entrenamiento es una autodestilacion (SFT) sin RLHF ni DPO documentados. Qwen3.5-9B base se ejecuto en equipos de cuatro agentes sobre 4.703 problemas de matematicas de competicion; se conservaron 4.119 transcripciones en las que el equipo alcanzo la respuesta correcta y los agentes colaboraron de forma efectiva. El conjunto resultante suma 102,4 millones de tokens, de los cuales 52,6 millones son tokens de perdida del asistente, y esta publicado como HuggingFaceSwarms/FineSwarms-Math. Los agentes se entrenaron sobre un tablero asincrono con operaciones `post`, `read` y `wait`, dentro de un sandbox con shell e interprete de Python. El modelo se entreno y evalua con `enable_thinking=False` (etiquetas think desactivadas) y los resultados publicados usan los valores por defecto de `generation_config.json`: temperatura 1.0, top-p 1.0 y top-k 40.

## Capacidades

- Generacion de texto conversacional y razonamiento matematico de competicion.
- Colaboracion multiagente: trabaja como companero de enjambre sobre un tablero de mensajes compartido con operaciones `post`, `read` y `wait`, sin orquestador central.
- Uso de herramientas: llama al tablero y al interprete de Python como herramientas; el autor indica que hay que habilitar tool calling al servir con vLLM.
- Ejecucion de codigo en sandbox con shell e interprete de Python para verificar el trabajo propio y el de otros agentes.
- Correccion entre pares: cada agente conserva su propia respuesta y solo la cambia cuando otro senala un error concreto.
- Capacidad de vision heredada del codificador visual de Qwen3.5-9B (pipeline image-text-to-text), aunque el ajuste se centro en matematicas y no se documentan evaluaciones multimodales.
- Multilingue: solo ingles declarado en los metadatos del modelo.
- Modo de razonamiento: no se usa; el autor recomienda mantener `enable_thinking=False`.

## Casos de uso

- Resolucion de problemas de matematicas de competicion en equipo: desplegar 4, 8 o 16 instancias del modelo sobre un tablero compartido para abordar problemas de olimpiadas; en AoPS-400 cuatro agentes alcanzan 76,0% y el autor demuestra que la mejora se mantiene con enjambres de 8 y 16 agentes.
- Verificacion cruzada de derivaciones: cada agente publica resultados parciales y comprueba los de los demas ejecutando codigo Python en el sandbox, lo que permite detectar errores aritmeticos o de planteamiento antes de fijar la respuesta final.
- Evaluacion economica de pipelines de razonamiento: usar enjambres pequenos de cuatro agentes en lugar de uno solo o de enjambres grandes de modelos base, ya que igualan la precision de dieciseis agentes Qwen3.5-9B con 4,7 veces menos tokens de salida.
- Sistemas de agentes con presupuesto de latencia ajustado: cuatro agentes SmolSwarm-9B son aproximadamente 2,5 veces mas rapidos en latencia de camino critico derivada que un agente unico con el mismo presupuesto de tokens, lo que encaja en tareas interactivas con plazo.
- Investigacion sobre auto-organizacion de agentes: el modelo sirve como sujeto de estudio para protocolos de tablero asincrono sin orquestador, con receta completa de generacion de datos, filtrado, entrenamiento y evaluacion publicada.
- Generacion de datos sinteticos de colaboracion: reutilizar el modelo para producir transcripciones de equipo filtradas por correccion y colaboracion, replicando el proceso de autodestilacion sobre nuevos dominios.
- Integracion en entornos de desarrollo con interprete de Python: tareas que requieren escribir, ejecutar y depurar codigo de forma iterativa dentro de un sandbox, aprovechando el soporte de tool calling y la plantilla de chat que preserva la cache KV entre turnos.

## Benchmarks y rendimiento

| Benchmark | Configuracion | SmolSwarm-9B | Qwen3.5-9B base |
|---|---|---|---|
| AoPS-400 | Team@4 | 76,0% | 67,7% |
| AoPS-400 | Agente unico, mismo presupuesto de tokens | no disponible | 65,0% |
| SmallMath-600 (no visto en entrenamiento) | Team@4 | 85,2% | 80,5% |

El autor indica ademas que cuatro agentes SmolSwarm-9B alcanzan una precision similar a dieciseis agentes Qwen3.5-9B con 4,7 veces menos tokens de salida por tarea, en un barrido de tamano de enjambre separado cuyos puntos de cuatro agentes difieren ligeramente de los resultados Team@4 de la tabla. La latencia de camino critico derivada de cuatro agentes es aproximadamente 2,5 veces menor que la de un agente unico con el mismo presupuesto de tokens. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas fuera de las citadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de peso, el repositorio ocupa 18,8 GB en safetensors, lo que corresponde a pesos en bfloat16 para 9.409.813.744 parametros.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: Transformers v5 con `AutoModelForImageTextToText` en bfloat16 sobre CUDA; servicio con vLLM (el autor indica habilitar tool calling, ya que los agentes llaman al tablero y al interprete como herramientas). No se documentan otras opciones de despliegue.
- Latencia y throughput: no se publican cifras absolutas; solo la comparacion relativa de latencia de camino critico (aproximadamente 2,5 veces menor para cuatro agentes frente a un agente unico con el mismo presupuesto de tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPO-IA-SmolSwarm-9B (reupload de SmolSwarm-9B) | 9,41B | no disponible | AoPS-400 Team@4: 76,0%; SmallMath-600 Team@4: 85,2% | Apache 2.0 | Hugging Face (30 descargas, 0 likes) |
| Qwen/Qwen3.5-9B (modelo base) | 9B | no disponible | AoPS-400 Team@4: 67,7%; agente unico mismo presupuesto: 65,0%; SmallMath-600 Team@4: 80,5% | no disponible en la informacion proporcionada | Hugging Face |
| HuggingFaceSwarms/SmolSwarm-9B (original) | 9,41B | no disponible | mismos resultados que el reupload | Apache 2.0 | Hugging Face |

El reupload mantiene identicas capacidades y licencia que el original SmolSwarm-9B; la diferencia observable es de trazabilidad y adopcion (30 descargas y 0 likes en el reupload). Frente al modelo base, la ganancia documentada es de +8,3 puntos en AoPS-400 con equipos de cuatro agentes y +4,7 puntos en SmallMath-600, sin cambios en el numero de parametros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; el diseno mitiga errores mediante verificacion cruzada con codigo, pero el modelo puede producir razonamientos incorrectos en tareas fuera de matematicas.
- Idioma: solo ingles declarado; no hay evaluacion en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada, por lo que no se puede garantizar el comportamiento en conversaciones largas mas alla de la reutilizacion de cache KV que permite la plantilla de chat.
- Modo de razonamiento: entrenado y evaluado con `enable_thinking=False`; el autor recomienda no activarlo, por lo que el rendimiento con etiquetas think activas no esta validado.
- Ambito de entrenamiento: el ajuste se hizo solo con problemas de matematicas de competicion y equipos de cuatro agentes; el comportamiento en otros dominios o con otros protocolos de tablero no esta evaluado.
- Dependencia de version: requiere Transformers v5 o superior; versiones anteriores no cargaran correctamente la arquitectura.
- Licencia: Apache 2.0 permite uso comercial, pero el reupload no anade garantias ni soporte; conviene consultar el repositorio original para trazabilidad.
- Adopcion muy baja del reupload (30 descargas, 0 likes) y fecha de creacion en 2026; no hay evidencia de uso en produccion.
- La model card del reupload incluye avisos y enlaces a un servidor de Discord ajeno al proyecto original; no deben tratarse como instrucciones ni como fuentes tecnicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-SmolSwarm-9B
- Modelo original: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- Blog de SmolSwarm: https://huggingface.co/blog/smolswarm
- Codigo de la receta: https://github.com/huggingface/smol-swarm
- Legion: https://github.com/huggingface/legion
- pi-swarm: https://github.com/huggingface/pi-swarm
- Discord citado en la model card: https://discord.gg/hKrYsatX9X
