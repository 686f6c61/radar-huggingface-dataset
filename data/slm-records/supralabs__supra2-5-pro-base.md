# SLM-Records/SupraLabs__Supra2.5-Pro-Base

## Resumen

Supra2.5-Pro Base es un modelo de lenguaje de tipo base (sin ajuste por instrucciones ni alineacion) de aproximadamente 65 millones de parametros, desarrollado por SupraLabs y publicado en el Hub bajo el identificador `SLM-Records/SupraLabs__Supra2.5-Pro-Base`. Emplea la arquitectura Qwen3 (`Qwen3ForCausalLM`) con un tokenizador propio de 16.384 tokens y fue preentrenado desde cero sobre 100.000 millones de tokens de datos web y de codigo de alta calidad.

El modelo se posiciona como la tercera generacion de la familia Supra, pensada para entornos con recursos muy limitados: su tamano inferior a 70 millones de parametros permite ejecutarlo en CPU y en GPU de gama baja con un consumo de memoria minimo. La model card declara mejoras frente a Supra-50M y Supra2-100M en las pruebas ARC-Easy, ARC-Challenge, PIQA, HellaSwag y ArithMark-3, con una media de 42,45 % frente al 42,18 % y el 40,08 % de sus predecesores.

Su relevancia radica en el nicho de los modelos ultrapequenos entrenados con un presupuesto de datos muy superior al habitual en esta escala (ratio aproximado de 1.500 tokens por parametro). La ventana de contexto es de solo 512 tokens, por lo que su uso realista se limita a tareas de continuacion de texto, clasificacion ligera y prototipado, no a conversacion de largo alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3, `Qwen3ForCausalLM`), MHA con RoPE y RMSNorm |
| Parametros totales | ~65M (67.028.096 segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles (la model card indica que los datos contenian aleman, frances, espanol y otros idiomas, pero que no se aprendieron bien) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

Hiperparametros de arquitectura:

| Hiperparametro | Valor |
|---|---|
| Hidden size | 640 |
| Capas | 12 |
| Cabezas de atencion | 10 (MHA) |
| Dimension de cabeza | 64 |
| Tamano intermedio (SwiGLU) | 1600 |
| Tamano de vocabulario | 16.384 |
| Codificacion posicional | RoPE, theta = 10.000 |
| Normalizacion | RMSNorm, epsilon = 1e-6 |
| Embeddings atados | Si |
| Precision | bfloat16 |

## Arquitectura y entrenamiento

El modelo sigue el bloque estandar de Qwen3 para decodificacion causal: 12 capas transformer con atencion multi-cabeza (10 cabezas de dimension 64, por tanto sin atencion agrupada), red feed-forward con activacion SwiGLU de dimension intermedia 1600, normalizacion RMSNorm y embeddings atados entre la capa de entrada y la de salida. La codificacion posicional usa RoPE con base 10.000 y el tokenizador es propio, con un vocabulario de 16.384 entradas: una eleccion compacta que reduce el coste de la capa de embeddings, significativa en un modelo de este tamano.

El preentrenamiento se dividio en dos fases documentadas. La primera, de calentamiento mas fase estable, consumio 80.000 millones de tokens orientados a conocimiento general y codigo (`Ultra-FineWeb-en` con 44.000 millones, `dclm_100BT-shuffled` con 28.000 millones y `UltraData-Code-L2`, con un 70 % de Python y un 30 % de JavaScript, con 8.000 millones). La segunda fase, de decaimiento de la tasa de aprendizaje, anadio 20.000 millones de tokens procedentes de una mezcla de `Ultra-FineWeb-en`, Finephrase, TxT360-v2, Dolma3-Dolmino-Mix-100B-1025, UltraData-Math y datos sinteticos de IFM/Pretrain-Behaviors, con enfasis en Q&A, matematicas, comportamiento y libros de texto. No se menciona el uso de RLHF, DPO ni ningun otro metodo de alineacion: se trata explicitamente de un modelo base.

## Capacidades

- Generacion de texto autorregresiva en ingles, con especial atencion a continuacion de texto y completado de documentos.
- Conocimiento general basico: los datos de ARC-Easy, ARC-Challenge y HellaSwag indican capacidad de responder preguntas de sentido comun y razonamiento elemental, con margen notable de mejora.
- Razonamiento aritmetico basico, evaluado con el conjunto ArithMark-3.
- Generacion y completado de codigo limitado a la sintaxis vista en el corpus de entrenamiento (Python y JavaScript fundamentalmente), sin datos de ejecucion ni verificacion.
- Capacidad multilingue muy limitada: la model card advierte que otros idiomas distintos del ingles no se aprendieron bien.
- No dispone de soporte verificado de tool calling, function calling, uso de agentes, modo de razonamiento extenso, vision ni audio. Al ser un modelo base, tampoco tiene formato de chat ni plantilla de conversacion alineada.

## Casos de uso

- Prototipado de pipelines de generacion de texto en entornos sin GPU: con 65 millones de parametros el modelo cabe en cualquier portatil y permite validar rapidamente estructuras de inferencia en `transformers` antes de escalar a un modelo mayor.
- Clasificacion de texto mediante ajuste fino: la ventana de 512 tokens resulta suficiente para titulares, resenas cortas o fragmentos de documentos, y el coste de fine-tuning completo es asumible en una unica GPU de consumo.
- Completado de codigo en editores o scripts locales: habiendo recibido 8.000 millones de tokens de Python y JavaScript, puede usarse como experimento de autocompletado de bajo consumo, sin expectativas de calidad de un modelo de varios miles de millones de parametros.
- Investigacion sobre leyes de escalado y eficiencia de datos: con 100.000 millones de tokens para 65 millones de parametros, es una referencia util para estudiar el efecto de sobrentrenar modelos pequenos.
- Generacion de texto en dispositivos embebidos o entornos aislados: su huella de memoria en bfloat16 ronda los 134 MB en pesos, lo que permite empaquetarlo en aplicaciones de escritorio, demos educativas o pruebas de concepto sin conexion.
- Evaluacion comparativa de tokenizadores y arquitecturas: el uso de un tokenizador propio de 16.384 entradas sobre arquitectura Qwen3 lo convierte en un banco de pruebas para medir el impacto del vocabulario en el rendimiento de modelos ultrapequenos.
- Generacion de texto de corta longitud en tareas de etiquetado o reescritura muy acotada, siempre que la entrada y la salida quepan holgadamente en 512 tokens.

## Benchmarks y rendimiento

La model card publica una comparativa frente a generaciones anteriores de la propia familia Supra.

| Modelo | ARC-Easy | ARC-Challenge | PIQA | HellaSwag | ArithMark-3 | Media |
|---|---|---|---|---|---|---|
| Supra2.5-65M | 51,09 % | 25,77 % | 63,38 % | 34,43 % | 37,60 % | 42,45 % |
| Supra2-100M | 47,81 % | 24,83 % | 65,40 % | 35,98 % | 36,90 % | 42,18 % |
| Supra-50M | 46,00 % | 25,17 % | 61,19 % | 31,72 % | 36,30 % | 40,08 % |

No se han publicado resultados de benchmarks frente a modelos externos de la misma escala en la informacion disponible, ni datos de MMLU, HumanEval o GSM8K. La model card incluye una imagen comparativa frente a otros modelos, pero sin cifras textuales que puedan citarse.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,15 GB de pesos (67 millones de parametros), a los que se suma la memoria de la cache KV para 512 tokens de contexto y el overhead del framework; por debajo de 1 GB en la practica.
- Cabe con holgura en cualquier GPU de consumo, incluida una GTX 1060 de 6 GB o una RTX 3060, y tambien en CPU: el modelo completo ocupa unos 134 MB en disco.
- GPU recomendadas: no procede para un modelo de esta escala; cualquier acelerador moderno esta sobredimensionado. Es adecuado para Raspberry Pi y portatiles sin GPU dedicada siempre que la memoria del sistema permita cargar el peso.
- Opciones de despliegue: `transformers` es la via documentada (el repo incluye configuracion de Qwen3). Al no haber pesos GGUF publicados en la informacion disponible, llama.cpp u Ollama requeririan conversion previa. El modelo esta etiquetado como compatible con text-generation-inference y endpoints, aunque su tamano hace innecesario ese tipo de servidores.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con solo 12 capas y 512 tokens de contexto, la generacion en CPU deberia ser interactiva para respuestas cortas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supra2.5-Pro Base | ~65M | 512 | Media de 42,45 % en la bateria propia | Apache 2.0 | Hugging Face (`SLM-Records/SupraLabs__Supra2.5-Pro-Base`) |
| Supra2-100M | ~100M | no disponible | Media de 42,18 % en la misma bateria | no disponible en la informacion consultada | Familia Supra |
| Supra-50M | ~50M | no disponible | Media de 40,08 % en la misma bateria | no disponible en la informacion consultada | Familia Supra |
| Modelos externos de ~50-150M | — | — | no disponible | — | No se aportan cifras en la informacion disponible |

La unica comparativa con datos numericos disponible es interna a la familia Supra. No hay cifras verificables frente a alternativas externas de la misma escala (por ejemplo, modelos de 100 millones de parametros de otros laboratorios), por lo que la comparacion se limita a los datos de la model card.

## Limitaciones y advertencias

- Es un modelo base: no ha recibido ajuste por instrucciones, ajuste conversacional ni alineacion. No responde a ordenes ni mantiene formato de chat salvo que el usuario realice el ajuste fino correspondiente.
- Ventana de contexto de 512 tokens: impide conversaciones multi-turno largas, resumen de documentos extensos y casi cualquier caso de uso de agentes.
- Riesgo alto de alucinacion y de texto incoherente en dominios fuera de la distribucion de entrenamiento, dado el tamano y la ausencia de alineacion; no debe usarse en produccion para contenido factual sin verificacion humana.
- Capacidad cerrada al ingles: la propia model card advierte de que los datos contenian aleman, frances y espanol, pero que el aprendizaje de esos idiomas no fue bueno. No debe asumirse soporte multilingue.
- Sesgos: no hay documentacion sobre evaluacion de sesgos ni sobre filtrado del corpus. Los datos provienen de rastreo web (`Ultra-FineWeb-en`, `dclm_100BT`) y de un subconjunto de codigo, con los sesgos habituales de estas fuentes.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con obligaciones de atribucion y de conservacion de avisos; no impone restricciones de uso adicionales conocidas.
- Caveat de produccion: el rendimiento medio de 42,45 % en la bateria de evaluacion (con ARC-Challenge en 25,77 %) esta por debajo de un uso fiable en tareas de razonamiento; debe tratarse como modelo de investigacion o de demostracion.
- Los metadatos del Hub indican 0 descargas y 0 likes y una fecha de creacion de 2026-12-31, sin historial de versiones; no hay evidencia publica de adopcion ni de auditoria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/SupraLabs__Supra2.5-Pro-Base
- Model card con detalles de arquitectura, datos y benchmarks: https://huggingface.co/SLM-Records/SupraLabs__Supra2.5-Pro-Base (README del repositorio)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
