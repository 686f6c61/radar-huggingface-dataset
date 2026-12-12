# Thox-ai/ThoxOpen-Vision-Heretic

## Resumen

ThoxOpen-Vision-Heretic es un empaquetado para Ollama de un modelo multimodal de tipo image-text-to-text construido sobre Gemma 4 E2B, en su variante instruction (it) cuantizada con QAT en Q4 y posteriormente sometida a abliteration por parte de la comunidad. El desarrollo del empaquetado corre a cargo de Thox-ai (THOX.ai), que no ha entrenado ni modificado los pesos: su aportacion consiste en un perfil de sistema propio, el THOX Knowledge Pack v0.1, el Modelfile de Ollama y la documentacion de medicion.

El modelo resuelve el caso de uso de inferencia multimodal local con un sesgo claro hacia el minimo rechazo ("minimal-refusal"), es decir, respuestas directas ante peticiones que otros modelos alineados rechazarian. Es relevante porque combina un footprint reducido (1,86 GB cargados, segun el autor), vision integrada y un throughput medido de 120,44 tok/s en generacion de texto largo, lo que lo situa en el rango de equipos de consumo.

La ficha se basa unicamente en la informacion publicada en la model card y en los metadatos de Hugging Face. Cualquier dato no presente en esas fuentes se marca como no disponible. Conviene subrayar que el repositorio contiene exclusivamente el empaquetado (Modelfile, manifiesto y Knowledge Pack); los pesos reales se descargan desde el modelo base fijado en la card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4 E2B, con proyector de vision incluido en el build |
| Parametros totales | E2B (denominacion del autor; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (contexto usado en la medicion de rendimiento) |
| Tipos de cuantizacion | QAT Q4 (heredada del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0, heredada del modelo base; se debe conservar el aviso Apache |
| Formato de pesos | Ollama Modelfile (empaquetado); pesos servidos por Ollama desde el modelo base fijado |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 E2B en su variante instruction, un modelo multimodal que acepta imagen y texto y genera texto. El build incorpora el proyector de vision, cuya presencia se verifica en el manifiesto del modelo empaquetado y mediante una prueba de entrada de imagen registrada en el informe de release. La cuantizacion QAT Q4 procede del build de unsloth y la abliteration del build de MobiusDevelopment; THOX no realizo ni entrenamiento ni abliteration, y declara que los pesos son byte-identicos a los del modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que la card no los detalla y corresponden al modelo original de Google, no al empaquetado. La aportacion tecnica de THOX se limita a la configuracion: un perfil de sistema que define la postura "THOX Open" (respuestas honestas, directas y con rechazos minimos) y el THOX Knowledge Pack v0.1, un paquete de conocimiento versionado que se inyecta en el contexto.

## Capacidades

- Generacion de texto en ingles con un throughput medido de 120,44 tok/s en formato largo.
- Comprension de imagen y texto combinados (pipeline image-text-to-text) mediante el proyector de vision incluido.
- Postura de rechazo minimo: responde a peticiones que otros modelos alineados rechazarian.
- Perfil de sistema THOX Open y Knowledge Pack v0.1 inyectados en la configuracion.
- Despliegue directo en Ollama mediante `ollama run Thox-ai/thoxopen-vision-heretic`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en local sobre hardware de consumo: con 1,86 GB de footprint cargado y cuantizacion Q4, el modelo cabe en equipos con GPU modesta o incluso en CPU, lo que permite procesar imagenes y texto sin depender de la nube.
- Prototipado rapido de aplicaciones vision-lenguaje: al estar disponible como modelo de Ollama, se puede integrar en un pipeline de pruebas en minutos mediante `ollama run`, sin gestionar pesos ni servidores de inferencia.
- Analisis de capturas y documentos escaneados en ingles: el modelo acepta imagen y texto y puede describir o extraer informacion de la imagen dentro de una ventana de 8.192 tokens.
- Generacion de texto largo a alta velocidad: los 120,44 tok/s medidos lo hacen adecuado para tareas de redaccion o resumen donde prima el throughput sobre la profundidad de razonamiento.
- Investigacion sobre alineacion y rechazo: al ser un build abliterated de rechazo minimo, sirve para estudiar el comportamiento de modelos sin capas de rechazo y comparar respuestas frente a la version original.
- Asistentes conversacionales con contexto de imagen en entornos controlados: util para demos internas donde se necesita que el modelo no bloquee peticiones legitimas que otros modelos rechazan por precaucion excesiva.
- Evaluacion de tecnicas de cuantizacion: al emplear QAT Q4, permite medir la perdida de calidad frente al modelo en precision completa en tareas de vision y texto.

## Benchmarks y rendimiento

La card unicamente publica mediciones de release del empaquetado, no resultados de benchmarks academicos.

| Metrica | Valor |
|---|---|
| Throughput en generacion de texto largo | 120,44 tok/s (medido por el autor) |
| Footprint cargado | 1,86 GB a contexto de 8.192 tokens |
| MMLU, HumanEval, GSM8K u otros | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para el modelo cargado a contexto de 8.192 tokens, segun el footprint de 1,86 GB declarado.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia ser suficiente; no se especifican modelos concretos en la card.
- Cabe en GPU de consumo: si, dado el footprint reducido; tambien es viable en CPU mediante Ollama.
- Opciones de despliegue: Ollama es el unico formato soportado oficialmente (`ollama run Thox-ai/thoxopen-vision-heretic`). No se mencionan vLLM, llama.cpp, TGI ni otros runners.
- Latencia y throughput: 120,44 tok/s en generacion de texto largo, medido por el autor; no se detalla el hardware empleado en la medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Despliegue |
|---|---|---|---|---|---|
| ThoxOpen-Vision-Heretic | E2B | 8.192 | Si | Apache-2.0 | Ollama |
| Gemma 4 E2B it (original) | E2B | no disponible | Si | terminos de Google (no disponible en detalle) | multiple |
| MobiusDevelopment/gemma4-E2B-it-qat-Q4-unsloth-heretic | E2B | no disponible | Si | no disponible | no disponible |

La comparativa se limita a los modelos citados en la propia card. No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo abliterated y de rechazo minimo: puede generar contenido que otros modelos rechazan; el autor advierte explicitamente de la responsabilidad del usuario y de la necesidad de cumplir la legislacion aplicable.
- No apto para uso no supervisado por menores, segun la propia card.
- Solo soporta ingles; no se declaran capacidades multilingues.
- THOX no ha entrenado ni evaluado los pesos mas alla del smoke test de release; la calidad real depende del build de la comunidad sobre el que se apoya.
- El repositorio contiene solo empaquetado y documentacion; los pesos se descargan desde el modelo base, por lo que la reproducibilidad depende de que ese repositorio siga disponible.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad factual ni de tasas de alucinacion.
- Licencia Apache-2.0 heredada: se debe conservar el aviso Apache, pero la cadena de licencias del modelo base de Google no se detalla en la card.
- Sin datos publicados de benchmarks academicos, tool calling ni razonamiento multi-paso, lo que limita la evaluacion para uso en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxOpen-Vision-Heretic
- Modelo base: https://huggingface.co/MobiusDevelopment/gemma4-E2B-it-qat-Q4-unsloth-heretic
- Ejecucion en Ollama: `ollama run Thox-ai/thoxopen-vision-heretic`
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
