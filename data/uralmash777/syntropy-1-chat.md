# UralMash777/Syntropy-1-Chat

## Resumen

Syntropy-1-Chat es un modelo de generacion de texto en ruso de ~291 millones de parametros, desarrollado por el usuario UralMash777 y publicado en Hugging Face. Se trata de una variante instructiva ajustada mediante SFT (2.170 dialogos) y posteriormente refinada con DPO (160 pares de preferencias) sobre una base entrenada desde cero, con una ventana de contexto de 16.384 tokens y formato de prompt ChatML.

Su relevancia radica en su tamano reducido, que permite ejecutarlo en dispositivos con recursos muy limitados, como telefonos iPhone mediante PocketPal AI o llama.cpp, con un archivo GGUF Q8_0 de aproximadamente 297 MB. Es un modelo especializado exclusivamente en ruso, orientado a conversacion, y publicado en formatos safetensors y GGUF, lo que facilita su despliegue local.

No se dispone de informacion sobre la arquitectura interna concreta ni sobre los datos de entrenamiento mas alla de los mencionados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como qwen3 en los tags del Hub) |
| Parametros totales | 290.907.264 (~291M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | F16, Q4_K_M, Q8_0 (GGUF) |
| Idiomas soportados | Ruso (ru) |
| Licencia | No disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la etiqueta `qwen3` en los tags del Hub, que sugiere una base de tipo transformer inspirada en la familia Qwen3, aunque no se confirma explicitamente. El modelo fue entrenado desde cero en tres fases: una fase base, un ajuste supervisado (SFT) con 2.170 dialogos y un refinamiento posterior mediante DPO con 160 pares de preferencias. El formato de prompt empleado es ChatML y la ventana de contexto es de 16.384 tokens.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas adicionales como RLHF o decodificacion especulativa. Tampoco se documentan innovaciones tecnicas destacables.

## Capacidades

- Generacion de texto conversacional en ruso.
- Formato de chat mediante ChatML.
- Ajuste instructivo mediante SFT y alineacion con DPO.
- Ventana de contexto de 16.384 tokens para conversaciones multi-turno.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multimodal (vision, audio).
- No se documenta modo de razonamiento (etiquetas think).
- Capacidad multilingue limitada al ruso segun los metadatos.

## Casos de uso

- Asistente conversacional local en movil: el modelo cabe en un archivo GGUF Q8_0 de ~297 MB y esta pensado para ejecutarse en PocketPal AI en iPhone o en llama.cpp, lo que permite un chatbot en ruso sin conexion y con baja huella de memoria.
- Prototipado rapido de chatbots en ruso: su tamano reducido permite iterar sobre prompts y ajustes de muestreo (temperatura 0.6, top-P 0.9, min-P 0.05, repeat penalty 1.12) en equipos sin GPU dedicada.
- Integracion en aplicaciones de escritorio o embebidas: al disponer de pesos GGUF y safetensors, puede integrarse en pipelines locales con llama.cpp o transformers para tareas de generacion de texto en ruso.
- Educacion e investigacion: sirve como caso de estudio de un pipeline completo Base → SFT → DPO en un modelo pequeno y en un idioma distinto del ingles.
- Generacion de respuestas en entornos con restricciones de privacidad: al ejecutarse localmente, los datos de conversacion no salen del dispositivo.
- Evaluacion comparativa de tecnicas de alineacion: los 160 pares de DPO permiten analizar el efecto del refinamiento por preferencias en un modelo de ~291M de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en F16 (291M parametros), ~0,3 GB en Q8_0 y ~0,2 GB en Q4_K_M, mas el overhead de la ventana de contexto.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer y en dispositivos moviles: la model card recomienda explicitamente PocketPal AI en iPhone con el archivo Q8_0.
- Opciones de despliegue: llama.cpp, PocketPal AI, transformers (safetensors), text-generation-inference (segun tags del Hub).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Syntropy-1-Chat | ~291M | 16.384 | Ruso | No disponible | safetensors, GGUF |
| Qwen3 (familia base) | No disponible | No disponible | Multilingue | No disponible | No disponible |
| Otros modelos rusos pequenos | No disponible | No disponible | Ruso | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta disponible, por lo que no se puede confirmar si se permite el uso comercial.
- El modelo solo soporta ruso; no se documenta capacidad multilingue.
- Al estar entrenado con un volumen pequeno de datos (2.170 dialogos SFT y 160 pares DPO), es previsible un riesgo elevado de alucinacion y de respuestas poco fiables en dominios especializados.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento.
- La arquitectura interna no esta documentada; la etiqueta `qwen3` es solo un tag del Hub y no una confirmacion tecnica.
- La model card recomienda dejar el system prompt vacio, lo que limita el control sobre el comportamiento del asistente.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.
- El modelo tiene muy pocas descargas (391) y likes (1), lo que sugiere una validacion comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/UralMash777/Syntropy-1-Chat
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
