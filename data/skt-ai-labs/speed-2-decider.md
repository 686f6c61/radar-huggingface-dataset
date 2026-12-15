# sKT-Ai-Labs/Speed-2-Decider

## Resumen

Speed-2-Decider es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) entrenado desde cero por sKT-Ai-Labs, disenado especificamente para tomar decisiones tipadas: dado un estado y un conjunto de opciones etiquetadas, el modelo elige una de ellas y devuelve probabilidades calibradas. Con aproximadamente 740 millones de parametros (881 millones incluyendo embeddings), 12 capas, atencion GQA con 4 cabezas de consulta y 1 de clave, y 32 expertos con enrutamiento top-2, el modelo se posiciona como una alternativa ligera y especializada frente a modelos generativos generalistas para tareas de clasificacion y enrutamiento.

El modelo se entrena mediante un pipeline completo: preentrenamiento base, SFT de decisiones con 500.000 ejemplos, fine-tune especialista, objetivo de ajuste de distribucion y calibracion de temperatura. Su relevancia actual radica en que aborda un problema practico muy comun en sistemas de produccion (enrutamiento de tickets, clasificacion de intenciones, decisiones binarias o multietiqueta) con un modelo pequeno que puede desplegarse en hardware modesto, y con artefactos de evaluacion publicados que permiten reproducir las puntuaciones.

La licencia Apache 2.0 y el formato safetensors con codigo remoto personalizado facilitan su integracion en pipelines existentes, aunque su naturaleza de modelo de decision de un solo turno y la necesidad de ejecucion con batch size 1 limitan su uso a escenarios muy concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion GQA (4 query heads / 1 KV head, head_dim 128, RoPE), 12 capas, hidden 512, 32 expertos top-2 con SwiGLU (intermediate 1024) |
| Parametros totales | ~740M (~881M con embeddings) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,5 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo Mixture-of-Experts con 12 capas y dimension oculta de 512. La atencion usa Grouped Query Attention con 4 cabezas de consulta y 1 de clave, head_dim de 128 y codificacion posicional rotatoria (RoPE). La capa MoE cuenta con 32 expertos con enrutamiento top-2 y expertos SwiGLU de dimension intermedia 1024. El vocabulario es de 262.162 tokens con embeddings atados (tied embeddings), lo que explica la diferencia entre los ~740M de parametros del cuerpo y los 881M totales del checkpoint.

El entrenamiento se realizo integramente desde cero con un bucle de entrenamiento propio: preentrenamiento base, SFT de decisiones con 500.000 ejemplos, fine-tune especialista, un objetivo de ajuste de distribucion (distribution-matching) y calibracion de temperatura. El formato de prompt es `### User:` / `### Assistant:`, y las respuestas terminan en `###`. El modelo incluye un metodo `generate()` personalizado con cadenas de parada en `###` dentro del codigo remoto. Se proporciona un fichero `calibration_params.json` con temperaturas por flujo de trabajo y pregunta, ajustadas sobre el split de entrenamiento, para aplicar `softmax(logprobs / T)` y obtener la distribucion calibrada.

## Capacidades

- Toma de decisiones tipadas: dado un estado y un conjunto de opciones etiquetadas, selecciona una opcion y devuelve probabilidades calibradas.
- Generacion de etiquetas cortas, no prosa: el modelo esta disenado para emitir respuestas breves (por ejemplo, `true`, `false`, `billing`).
- Clasificacion multietiqueta y enrutamiento: soporta decisiones con dos o mas opciones y devuelve una distribucion de probabilidad sobre todas ellas.
- Razonamiento de un solo turno: no esta pensado para conversaciones multi-turno ni para razonamiento extendido.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y una lista de equipos o categorias, y devuelve la probabilidad de cada uno. Es adecuado porque su salida calibrada permite umbralizar y derivar automaticamente a un humano cuando la confianza es baja.
- Clasificacion de intenciones en chatbots: dado un mensaje y un conjunto de intenciones predefinidas, el modelo elige la mas probable. Su tamano reducido permite ejecutarlo en CPU o GPU consumer con latencia baja.
- Decisiones binarias en pipelines de moderacion: por ejemplo, aprobar o rechazar contenido, con probabilidad asociada para auditar casos limite.
- Enrutamiento de consultas en sistemas RAG: decidir si una pregunta debe ir a busqueda web, a base de datos interna o a un modelo generativo, usando las probabilidades como senal de confianza.
- Triaje en flujos de atencion al cliente: clasificar solicitudes de reembolso, incidencias tecnicas o consultas de envio con etiquetas cortas y probabilidades calibradas.
- Automatizacion de decisiones en formularios: seleccionar la opcion correcta entre alternativas etiquetadas en encuestas o formularios estructurados, aprovechando la calibracion de temperatura incluida en el repo.
- Evaluacion de sistemas de decision: el repositorio incluye artefactos `.eval` con predicciones y resultados que permiten reproducir puntuaciones y comparar variantes del modelo en un benchmark propio.

## Benchmarks y rendimiento

Resultados publicados en el benchmark LocalLLaMA/typed-decisions (400 casos de test, 2.000 decisiones):

| Version | Accuracy | KL ↓ | Brier ↓ | ECE ↓ |
|---|---|---|---|---|
| Zero-shot SFT | 0,233 | 1,558 | 0,447 | 0,323 |
| Specialist v1 (argmax FT) | 0,513 | 0,961 | 0,310 | 0,151 |
| Specialist v2 (+3 epochs) | 0,560 | 0,851 | 0,272 | 0,119 |
| v2 + calibration | 0,587 | 0,272 | 0,152 | 0,067 |
| Final (v3 dist-match + temp cal) | 0,5955 | 0,286 | 0,156 | 0,084 |

Notas del autor: la fila "Specialist" esta ajustada sobre el split de entrenamiento del benchmark (1.200 casos) y no es comparable con las filas zero-shot. Como referencia, el suelo de la leaderboard (Prior floor) es 0,470, la auto-coincidencia del teacher es 0,735 y el mejor especialista (9B) alcanza 0,8305.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~881M parametros en bfloat16 el checkpoint ocupa aproximadamente 1,8 GB, por lo que la inferencia cabe en GPUs con 4-8 GB de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente.
- Cabe en GPU consumer: si, dado el tamano del modelo.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica opcion documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor indica que la generacion debe hacerse con batch size 1 (sin mascara de atencion; el right-padding solo es seguro en posiciones de respuesta).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speed-2-Decider | ~740M (~881M con embeddings) | no disponible | 0,5955 accuracy en typed-decisions (specialist) | Apache 2.0 | Hugging Face |
| SPEED-2-DECISION-SFT (hermano zero-shot) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Mejor especialista 9B (referencia del benchmark) | 9B | no disponible | 0,8305 accuracy | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos genericos de tamano similar (por ejemplo, Qwen, Llama o Mistral en el rango 1B-3B), ya que el benchmark empleado es especifico de decisiones tipadas.

## Limitaciones y advertencias

- Modelo de decision de un solo turno: no esta disenado para prosa ni para conversaciones multi-turno.
- Generacion con batch size 1 obligatoria: no usa mascara de atencion y el right-padding solo es seguro en posiciones de respuesta.
- Requiere `trust_remote_code=True` para cargar el modelo y su `generate()` personalizado, lo que implica ejecutar codigo del autor.
- El modo "Specialist" esta ajustado sobre el split de entrenamiento del benchmark, por lo que sus metricas no son comparables con las de zero-shot.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de etiquetas cortas, el riesgo se limita a elegir una opcion incorrecta.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el ejemplo de uso esta en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se indican restricciones adicionales.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Modelo hermano zero-shot: https://huggingface.co/Shrijanagain/SPEED-2-DECISION-SFT
- Carpeta de evaluacion: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider/tree/main/.eval
- Resultado de busqueda web (no relacionado con el modelo): https://decider.com/2014/10/20/netflix-original-series/
