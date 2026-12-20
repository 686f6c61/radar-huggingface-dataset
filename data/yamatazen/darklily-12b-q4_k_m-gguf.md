# yamatazen/DarkLily-12B-Q4_K_M-GGUF

## Resumen

DarkLily-12B-Q4_K_M-GGUF es la version cuantizada en formato GGUF del modelo DarkLily-12B, un modelo de lenguaje de aproximadamente 12.250 millones de parametros creado por el usuario yamatazen mediante tecnicas de fusion de modelos (mergekit con metodo SLERP). El checkpoint original fue convertido a GGUF con cuantizacion Q4_K_M utilizando el espacio GGUF-my-repo de ggml.ai sobre llama.cpp, lo que permite ejecutar el modelo en hardware de consumo sin necesidad de GPU de gran capacidad.

El modelo esta orientado a conversacion (tag conversational) y declara soporte para ingles y japones. Su relevancia practica radica en que ofrece un checkpoint de 12B en un formato directamente desplegable con llama.cpp, Ollama o cualquier runtime compatible con GGUF, con un tamano de repositorio de 7,5 GB. La licencia Apache 2.0 facilita su uso comercial, aunque al tratarse de una fusion cuyos modelos progenitores no se detallan en la informacion disponible, conviene verificar las obligaciones de licencia de los componentes originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base fusionado con mergekit/SLERP; arquitectura del checkpoint original no detallada) |
| Parametros totales | 12.247.782.400 (aproximadamente 12,25B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (los ejemplos de la model card usan `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `darklily-12b-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del checkpoint original DarkLily-12B. Los metadatos indican que se trata de una fusion de modelos generada con mergekit aplicando el metodo SLERP (spherical linear interpolation), una tecnica que interpola los pesos de dos o mas checkpoints en el espacio de parametros. El resultado es un modelo de 12.247.782.400 parametros de tipo denso (no se indica que sea MoE).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste instruccional. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica transformacion documentada es la cuantizacion a Q4_K_M mediante llama.cpp y el espacio GGUF-my-repo de ggml.ai, que reduce el peso a aproximadamente 7,5 GB en disco.

## Capacidades

- Generacion de texto conversacional en ingles y japones, segun los idiomas declarados en la model card.
- Uso como modelo de chat multi-turno (tag conversational en los metadatos del Hub).
- Ejecucion local mediante llama.cpp, tanto en modo CLI (`llama-cli`) como en servidor (`llama-server`).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que permite servirlo a traves de infraestructura compatible con la API de Hugging Face.
- No se documentan capacidades de vision, audio, tool calling, function calling, agentes, modo de razonamiento extendido ni etiquetas think.
- No se documentan capacidades especificas de generacion de codigo o matematicas mas alla de las que pueda ofrecer el modelo base fusionado.

## Casos de uso

- Asistente conversacional local en ingles o japones: el modelo puede desplegarse con `llama-server` en una maquina con GPU de consumo y atender conversaciones multi-turno mediante la API compatible con OpenAI que expone llama.cpp.
- Prototipado rapido de chatbots bilingues en-ja: al estar en GGUF Q4_K_M, permite iterar sobre prompts y flujos conversacionales sin infraestructura de GPU dedicada.
- Despliegue en entornos con recursos limitados: el archivo de 7,5 GB cabe en GPUs consumer de 8-12 GB de VRAM o incluso en CPU con suficiente RAM, lo que lo hace adecuado para aplicaciones de escritorio o edge.
- Evaluacion comparativa de fusiones SLERP: investigadores que estudien el efecto de mergekit pueden usar este checkpoint como referencia cuantizada para medir degradacion por cuantizacion frente al modelo original en safetensors.
- Generacion de texto en aplicaciones de contenido en japones: el soporte declarado de japones permite usarlo en tareas de redaccion o resumen en ese idioma, aunque sin benchmarks publicados que garanticen calidad.
- Integracion en pipelines de llama.cpp/Ollama: al seguir el formato estandar GGUF, puede cargarse en herramientas como Ollama o en servidores propios para tareas de generacion de texto por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB con cuantizacion Q4_K_M (el archivo pesa 7,5 GB y hay que sumar la cache KV, que depende del contexto configurado).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090; en gama profesional, A100 o H100 si se busca mayor throughput o contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para contextos cortos (los ejemplos de la model card usan `-c 2048`); con 12 GB hay margen para contextos mayores.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con infraestructura de endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, cualquier modelo denso de 12B en Q4_K_M tendria un tamano de archivo similar (7-8 GB) y requisitos de VRAM equivalentes, pero no se pueden establecer comparaciones de calidad sin benchmarks publicados.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| DarkLily-12B-Q4_K_M | 12,25B | no disponible | Apache 2.0 | GGUF | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Al tratarse de una fusion SLERP sin documentacion de los modelos progenitores, no se conocen los sesgos heredados ni la composicion de los datos de entrenamiento originales.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Longitud de contexto no documentada; los ejemplos de la model card usan 2048 tokens, por lo que contextos mayores pueden degradar la calidad.
- Soporte limitado a ingles y japones; no se declara castellano ni otros idiomas.
- Aunque la licencia del repositorio es Apache 2.0, al ser una fusion conviene verificar las licencias de los checkpoints originales fusionados antes de un uso comercial en produccion.
- La cuantizacion Q4_K_M introduce perdida de precision frente al modelo original en safetensors; no hay datos publicados sobre el impacto en calidad.
- Modelo con muy baja adopcion (10 descargas, 0 likes en el momento de la consulta), sin comunidad ni soporte documentado.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para flujos agenticos sin validacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/yamatazen/DarkLily-12B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/yamatazen/DarkLily-12B
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
