# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r5

## Resumen

El modelo `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r5` es un ajuste fino (fine-tuning) publicado en Hugging Face por el usuario sanggusti, construido sobre una base de la familia Qwen 3.5 de aproximadamente 2B parametros (1.881.825.088 parametros segun los pesos en safetensors). El nombre del repositorio sugiere que se ha entrenado sobre el conjunto de datos GSM8K en su variante indonesia ("gsm8k-id"), con una configuracion identificada como "s01c_language_medium" y un entrenamiento mediante KTO (Kahneman-Tversky Optimization), una variante de optimizacion por preferencias implementada en la libreria TRL. La "r5" final probablemente indica la quinta iteracion o ronda de entrenamiento.

Se trata de un modelo de generacion de texto de tipo conversacional, orientado a tareas de razonamiento matematico en indonesio, aunque la model card no documenta explicitamente el objetivo ni los datos de entrenamiento. La relevancia de esta ficha es limitada: es un experimento de ajuste fino con cero descargas y cero "likes" en el momento de la consulta, sin documentacion tecnica publicada, sin licencia declarada y sin resultados de evaluacion. Debe tratarse, por tanto, como un artefacto de investigacion personal y no como un modelo listo para produccion.

La informacion disponible es escasa: la model card es la plantilla automatica de Hugging Face sin rellenar, y los metadatos solo aportan el tamano de parametros, el pipeline, la libreria y las etiquetas. Todo lo que no este confirmado por esos metadatos se marca en esta ficha como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, segun el tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | No disponible (el nombre del repositorio sugiere enfoque en indonesio e ingles por el dataset GSM8K-id, sin confirmacion) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Etiquetas | trl, kto, conversational, endpoints_compatible |
| Tamano del repositorio | 3,9 GB |
| Fecha de creacion | 2026-12-10 |
| Fecha de actualizacion | 2026-12-10 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen 3.5, tal como indica el tag `qwen3_5_text` y el nombre del repositorio ("qwen35-2b"). No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion (si usa atencion lineal o hibrida), tokenizador ni vocabulario. El tamano de 1,88 mil millones de parametros es coherente con un modelo de clase 2B, adecuado para inferencia en GPU de consumo.

El entrenamiento se ha realizado con KTO (Kahneman-Tversky Optimization), una tecnica de alineacion por preferencias que, a diferencia de DPO, no requiere pares de respuestas preferidas/rechazadas, sino solo etiquetas binarias de deseabilidad sobre respuestas individuales. La libreria utilizada es TRL. El nombre del repositorio sugiere que el conjunto de datos es GSM8K traducido al indonesio ("gsm8k-id"), con una configuracion de idioma "medium" y una ronda "r5". No se documentan hiperparametros, numero de tokens de entrenamiento, composicion del dataset, ni si hubo fases previas de SFT. La model card no aporta ningun dato adicional.

## Capacidades

- Generacion de texto conversacional en formato chat (etiqueta `conversational`).
- Razonamiento matematico de nivel escolar, presumiblemente orientado a problemas tipo GSM8K, aunque no hay evaluacion publicada que lo confirme.
- Entrenamiento con KTO, lo que sugiere cierta alineacion con preferencias humanas, sin datos sobre su eficacia.
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`), lo que facilita su despliegue via Inference Endpoints.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).
- Capacidades multilingues: no confirmadas; el nombre sugiere indonesio e ingles, pero no hay datos oficiales.

## Casos de uso

- Experimentacion academica con KTO: el modelo sirve como caso de estudio para comparar KTO frente a DPO o RLHF en modelos pequenos, ya que su configuracion (r5) sugiere iteraciones sucesivas que pueden analizarse.
- Investigacion sobre razonamiento matematico en indonesio: util para reproducir o analizar el efecto del ajuste fino sobre GSM8K traducido, siempre que se valide con un conjunto de test propio.
- Pruebas de alineacion en modelos 2B: adecuado para estudiar como KTO afecta al comportamiento conversacional en modelos de baja capacidad, donde los efectos de la alineacion son mas visibles.
- Generacion de respuestas educativas en indonesio: podria emplearse como base para un asistente de matematicas escolares, aunque requeriria validacion exhaustiva por la falta de evaluacion publicada.
- Despliegue en entornos con recursos limitados: con 1,88B parametros, cabe en GPU de consumo (ver seccion de hardware), lo que permite prototipado rapido en estaciones de trabajo.
- Base para nuevos ajustes finos: al estar en formato safetensors y libreria transformers, puede reutilizarse como punto de partida para SFT adicional sobre dominios especificos.
- Evaluacion de robustez multilingue: util para medir como un modelo entrenado sobre datos traducidos se comporta en otros idiomas, aunque sin garantias de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica, entre 5 y 7 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 2 GB de pesos, con VRAM total estimada de 3-4 GB.
- Cuantizacion a 4 bits: alrededor de 1 GB de pesos, con VRAM total estimada de 2-3 GB (aunque no se publican pesos GGUF ni AWQ/GPTQ oficiales; habria que generarlos).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070). Para cuantizacion 4 bits, cabe en GPUs de 4-6 GB (GTX 1650 Super, RTX 3050). Para despliegue en servidor, A100 o H100 no son necesarias por el tamano, pero permiten mayor throughput.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 8 GB o mas en fp16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (nativo), vLLM (si se convierte a formato compatible), llama.cpp/Ollama (requiere conversion a GGUF, no publicada), TGI (posible con conversion). No se documentan pesos cuantizados oficiales.
- Latencia y throughput estimados: no disponibles. En una RTX 4090, un modelo 2B en fp16 suele generar decenas de tokens por segundo, pero no hay medicion oficial para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r5 | 1,88B | No disponible | No disponible | Hugging Face (0 descargas) | Ajuste KTO sobre Qwen 3.5 2B, sin evaluacion |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 (segun Qwen) | Hugging Face, ampliamente usado | Base oficial con evaluacion publica |
| Qwen2.5-Math-1.5B | 1,54B | 4.096 tokens (segun documentacion publica) | Apache 2.0 (segun Qwen) | Hugging Face | Especializado en matematicas, con benchmarks publicados |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens (segun documentacion publica) | Apache 2.0 (segun Hugging Face) | Hugging Face | Alternativa pequena con evaluacion publica |

Nota: los datos de los modelos comparativos provienen de documentacion publica general y no de la informacion proporcionada en esta consulta; se incluyen como referencia orientativa. El modelo objeto de esta ficha no dispone de benchmarks publicados que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es la plantilla automatica sin rellenar; no se conocen datos de entrenamiento, hiperparametros ni evaluacion.
- Licencia no declarada: no se puede asumir uso comercial; en ausencia de licencia explicita, los derechos de uso son inciertos y deben consultarse con el autor.
- Riesgo elevado de alucinacion: al ser un ajuste fino sobre un modelo 2B con KTO y sin evaluacion, la fidelidad factual no esta verificada.
- Sesgos desconocidos: no se documenta composicion del dataset ni procesos de filtrado; los sesgos del corpus GSM8K-id y de la base Qwen 3.5 se heredan sin analisis.
- Limitaciones de idioma: el enfoque parece ser indonesio e ingles; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Contexto desconocido: no se publica la longitud de contexto, lo que impide planificar usos con documentos largos.
- Sin cuantizaciones oficiales: no hay GGUF, AWQ ni GPTQ publicados; el despliegue en entornos con poca VRAM requiere conversion manual.
- Cero traccion comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin issues ni discusiones que permitan validar su calidad.
- Entrenamiento KTO sin detalle: no se especifica el numero de pasos, el tamano del dataset ni la funcion de perdida exacta, lo que impide reproducir el ajuste.
- No apto para produccion sin validacion: cualquier uso real exige una evaluacion propia sobre el dominio objetivo y una revision de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r5
- Paper de KTO (referencia de la tecnica, no del modelo): no disponible en la informacion proporcionada
- Paper de TRL: no disponible en la informacion proporcionada
- Repositorio de TRL: no disponible en la informacion proporcionada
- Dataset GSM8K: no disponible en la informacion proporcionada
- Demo: no disponible
- Blog o paper del autor: no disponible
