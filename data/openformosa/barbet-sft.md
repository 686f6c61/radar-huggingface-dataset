# OpenFormosa/barbet-sft

## Resumen

OpenFormosa/barbet-sft es un modelo de generacion de texto de aproximadamente 1.118 millones de parametros (1,12 B) publicado por el proyecto OpenFormosa en el Hub de Hugging Face. Se distribuye en formato safetensors para la libreria transformers y esta etiquetado como modelo conversacional con soporte explicito de tool calling y uso como agente (tags `tool-calling`, `agent`, `conversational`). Su licencia es Apache 2.0 y los idiomas declarados son chino (`zh`) e ingles (`en`).

El sufijo `sft` indica que se trata de un ajuste supervisado (supervised fine-tuning) sobre una base previa del mismo proyecto denominada `barbet`, de la que no se detallan caracteristicas en la informacion disponible. El repositorio ocupa 2,2 GB y emplea codigo personalizado (`custom-code`, `custom_code`), lo que implica que la carga del modelo requiere `trust_remote_code=True` en transformers. El acceso es restringido (gated): es necesario aceptar las condiciones en la pagina del Hub antes de descargar los pesos.

Su relevancia ahora mismo es limitada pero concreta: es un modelo pequeno de 1,12 B orientado a flujos agente y function calling en un momento en el que la mayoria de alternativas de esa escala no cubren de forma nativa el uso como agente. Aun asi, el modelo registra 0 descargas y 0 likes, fue creado el 26 de diciembre de 2026 y no hay benchmarks publicados, por lo que su evaluacion practica exige pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre de arquitectura declarado es `barbet`; se distribuye con codigo personalizado, no se especifica si es transformer, MoE o hibrida) |
| Parametros totales | 1.118.799.096 (aproximadamente 1,12 B) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no hay versiones GGUF ni AWQ/GPTQ en la informacion disponible) |
| Idiomas soportados | Chino (`zh`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-generation |
| Libreria | transformers (requiere codigo personalizado) |
| Tamano del repositorio | 2,2 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones en el Hub |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo. Los metadatos del Hub indican unicamente que la arquitectura declarada es `barbet`, que el modelo se carga mediante codigo personalizado y que cuenta con 1.118.799.096 parametros en pesos completos. No se especifica si emplea atencion estandar, atencion lineal, una mezcla de expertos (MoE) o un esquema hibrido, ni el tamano de la ventana de contexto.

Respecto al entrenamiento, el sufijo `sft` del identificador indica que el checkpoint corresponde a un ajuste supervisado sobre una base del mismo proyecto. No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO. Tampoco hay datos sobre innovaciones tecnicas como decodificacion especulativa o modos de razonamiento extendido; si la model card menciona etiquetas think, no se detalla en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` y el pipeline `text-generation`.
- Soporte de tool calling y function calling, segun las etiquetas `tool-calling`.
- Uso en modo agente, segun la etiqueta `agent`; no se detalla si hay razonamiento multi-paso explicito.
- Multilinguee para chino e ingles (`zh`, `en`).
- Capacidad de generacion de codigo, matematicas, vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Orquestacion de agentes con llamadas a herramientas: con 1,12 B de parametros y soporte explicito de tool calling, el modelo puede gestionar el bucle de seleccion de herramienta y formateo de argumentos en un orquestador que ejecute las funciones reales, siempre que el contexto de sistema se mantenga corto por la ausencia de datos sobre la ventana de contexto.
- Asistente conversacional bilinguee chino-ingles: puede desplegarse como chatbot de soporte en entornos donde la interaccion se reparte entre ambos idiomas, aprovechando que la licencia Apache 2.0 permite su integracion comercial sin restricciones de uso.
- Clasificacion y reescritura de intents en pipelines internos: el modelo puede actuar como paso intermedio que traduce peticiones en lenguaje natural a llamadas estructuradas antes de ejecutar acciones en un backend, reduciendo la carga sobre el modelo principal del sistema.
- Automatizacion de tareas de extraccion con herramientas: combinado con funciones de busqueda o acceso a bases de datos, puede decidir cuando invocar cada herramienta y construir los parametros, aunque requiere pruebas propias dado que no hay benchmarks publicados.
- Inferencia en entornos con VRAM limitada: al ser un modelo de 1,12 B con pesos safetensors, cabe en GPU de consumo si se cuantifica a 8 o 4 bits, lo que permite prototipar agentes localmente antes de pasar a modelos mayores.
- Base para fine-tuning propio: la combinacion de licencia Apache 2.0, tamano pequeno y formato safetensors lo hace adecuado como punto de partida para ajustes especificos de dominio en chino o ingles con recursos moderados.
- Evaluacion comparativa de modelos pequenos para agentes: util como linea base en experimentos academicos sobre tool calling en la escala de 1 B, siempre que se documente la falta de benchmarks oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,12 B de parametros en precision de 16 bits, los pesos ocupan aproximadamente 2,2 GB, coherente con el tamano del repositorio. En cuantizacion de 8 bits se estiman unos 1,2 GB de pesos y en 4 bits unos 0,7 GB; a estas cifras hay que sumar la memoria de activaciones y KV cache, no disponible.
- GPU recomendadas: no hay recomendaciones oficiales en la informacion disponible; por tamano, el modelo es compatible con GPU de consumo como RTX 3060, RTX 4060 Ti o RTX 4090, y con GPU de datacenter como A100 o H100 si se escala el batch.
- Cabe en GPU de consumo: si, con toda probabilidad en GPUs con 8 GB de VRAM o mas en precision de 16 bits, y en GPUs de 6 GB o menos si se cuantiza.
- Opciones de despliegue: vLLM, TGI y Ollama o llama.cpp no estan confirmados en la informacion disponible, ya que no hay conversiones GGUF publicadas y el modelo requiere codigo personalizado; en transformers se puede servir con `trust_remote_code=True`.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad | Benchmarks |
|---|---|---|---|---|---|---|
| OpenFormosa/barbet-sft | 1,12 B | No disponible | Si (segun tags) | Apache 2.0 | Gated en Hugging Face | No disponible |
| Alternativas de escala ~1 B con tool calling | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente en la fuente para elaborar una comparativa con modelos concretos de la misma categoria; no se han proporcionado datos de alternativas cercanas ni resultados que permitan contrastar rendimiento.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay forma de validar el rendimiento en tool calling, codigo o razonamiento sin evaluaciones propias.
- Cero descargas y cero likes en el momento de la consulta, y repositorio creado y actualizado el mismo dia (26 de diciembre de 2026): el modelo no ha sido validado por la comunidad.
- Requiere codigo personalizado (`custom_code`): cargarlo implica ejecutar codigo del repositorio con `trust_remote_code=True`, con el riesgo de seguridad que ello conlleva en entornos de produccion.
- Acceso restringido (gated): no puede descargarse de forma automatica sin aceptar previamente las condiciones en el Hub, lo que condiciona pipelines de CI/CD.
- Ventana de contexto desconocida: no se puede planificar el uso en conversaciones largas ni en tareas que exijan documentos extensos sin mediciones propias.
- Cobertura linguistica limitada a chino e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion propio de un modelo de 1,12 B ajustado con SFT: no se han documentado medidas de mitigacion ni evaluaciones de fidelidad.
- Sesgos no evaluados: no hay informacion sobre datos de entrenamiento, composicion del dataset ni analisis de sesgos.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero al tratarse de un ajuste sobre una base denominada `barbet` conviene verificar las condiciones de la licencia de la base original, no detalladas en la informacion disponible.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita su despliegue en llama.cpp, Ollama u otros motores de inferencia local sin conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenFormosa/barbet-sft
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo, demo) en la informacion disponible.
