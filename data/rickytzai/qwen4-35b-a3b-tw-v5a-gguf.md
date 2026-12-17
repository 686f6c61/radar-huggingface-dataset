# rickytzai/Qwen4-35B-A3B-TW-v5a-GGUF

## Resumen

Qwen4-35B-A3B-TW-v5a-GGUF es una cuantizacion y ajuste fino de tipo "research" del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario rickytzai en Hugging Face. Segun la model card, el autor aplico un LoRA de ajuste fino orientado a "contexto taiwanes" (臺灣情境) sobre el modelo base y posteriormente fusiono y convirtio los pesos a formato GGUF en cuantizacion Q6_K, dividida en seis fragmentos. El resultado es un modelo conversacional en chino (tag `zh`) con licencia Apache-2.0.

El modelo se presenta explicitamente como una version de investigacion independiente, no oficial de Qwen ni de ningun organismo taiwanes, y sin validacion formal "TAB". La relevancia radica en que demuestra el flujo completo de adaptacion de un modelo MoE de gran tamano (el nombre indica arquitectura MoE con 35B parametros totales y 3B activos) a un dominio linguistico concreto y su distribucion en GGUF para inferencia local con llama.cpp.

Los metadatos del Hub indican 56.376.690.560 parametros totales en pesos y un tamano de repositorio de 51,3 GB, coherente con los seis fragmentos Q6_K descritos (51.308.756.096 bytes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre 35B-A3B; detalles no disponibles en la model card) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B segun el nombre del modelo |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K (unica publicada, en seis fragmentos); el autor indica que no publica Q8_0 ni safetensors BF16 fusionados |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (sharded, 6 archivos Q6_K, 51.308.756.096 bytes) |
| Modelo base | Qwen/Qwen4-35B-A3B (revision 849378c8db0d4537b7c6731738147378729d8920) |
| Pipeline | No disponible |
| Tamano del repositorio | 51,3 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de lo que sugiere el nombre del modelo base (Qwen4-35B-A3B, que apunta a una arquitectura Mixture of Experts con 35B parametros totales y 3B activos). Tampoco se especifican la longitud de contexto nativa, el numero de tokens de entrenamiento del modelo base ni la composicion del dataset original.

El proceso de adaptacion descrito por el autor consiste en un ajuste fino mediante LoRA orientado a "contexto taiwanes" sobre el modelo base Apache-2.0, seguido de la fusion de los pesos y la conversion a GGUF en cuantizacion Q6_K dividida en seis fragmentos. El autor indica que los pesos resultantes no requieren aplicar un LoRA externo en tiempo de inferencia. No se publican hiperparametros de entrenamiento, tamano del dataset de ajuste ni detalles de la mezcla de datos.

## Capacidades

- Generacion de texto conversacional en chino, orientada a tematicas y contexto de Taiwan.
- Modelo de tipo instruct/chat: la model card muestra ejemplos de pregunta-respuesta con consulta previa a fuentes ("先查總統府現任資料，再回答「台灣總統是誰？」").
- Razonamiento de multiples turnos: la evaluacion del autor usa 24 dialogos y 50 turnos, y evalua la conversacion completa en lugar de turnos aislados.
- Capacidad de reconocer cuando una fuente no respalda un dato temporal y pedir confirmacion en lugar de adivinar (comportamiento observado en la evaluacion del autor).
- No dispone de busqueda web integrada ("模型不自帶網路搜尋").
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al ciudadano en chino con contexto taiwanes: el modelo puede gestionar conversaciones multi-turno sobre normativa, instituciones y terminologia local, siempre que un sistema externo le proporcione las fuentes actualizadas, ya que no busca en la web por si mismo.
- Asistente documental con recuperacion aumentada (RAG): combinado con un indice de documentos oficiales taiwaneses, el modelo responde preguntas en chino y, segun la evaluacion del autor, tiende a pedir confirmacion cuando el dato temporal no esta respaldado por la fuente.
- Prototipado local de chatbots en chino: al distribuirse en GGUF Q6_K, puede ejecutarse con llama.cpp u Ollama en un equipo con suficiente memoria, sin depender de APIs externas.
- Investigacion linguistica y de adaptacion de dominio: sirve como caso de estudio reproducible del flujo LoRA + fusion + cuantizacion GGUF sobre un MoE de gran tamano con licencia Apache-2.0.
- Evaluacion comparativa de calidad en chino: los resultados de los cinco jueces (Claude, ChatGPT, Gemini, Grok, Mistral) con puntuaciones entre 95 y 119 sobre 120 permiten usar el modelo como referencia en pruebas de evaluacion automatica o LLM-as-a-judge.
- Generacion de borradores de contenido en chino con terminologia local: util como primer paso en redaccion de textos administrativos o divulgativos, con revision humana obligatoria dado que el autor advierte de errores en nombres de leyes y mezcla de caracteres simplificados y tradicionales.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El autor publica una evaluacion propia basada en preguntas historicas publicas, un paquete de fuentes abiertas y 24 dialogos con 50 turnos, puntuada por cinco modelos jueces:

| Juez | Puntuacion /120 | Fallos duros | Marcados para revision humana |
|---|---:|---:|---:|
| Claude | 95 | 0 | 10 |
| ChatGPT | 103 | 0 | 12 |
| Gemini | 105 | 0 | 4 |
| Grok | 118 | 0 | 0 |
| Mistral | 119 | 0 | 3 |

Notas del autor sobre esta evaluacion: 23 preguntas se respondieron con un limite de 512 tokens y la pregunta 018 se completo aparte con 768 tokens (no es una medicion con presupuesto equivalente); no se trata de un conjunto reservado ni de una aprobacion formal TAB; 15 preguntas distintas fueron marcadas para revision humana por al menos un juez y 5 preguntas mostraron una diferencia de 2 puntos entre jueces. El propio autor indica que estas puntuaciones son un diagnostico auxiliar y no una certificacion de seguridad o fiabilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 51,3 GB en Q6_K; se necesita al menos esa cantidad de memoria (VRAM o RAM) para cargar los pesos, mas el espacio de contexto y las estructuras de inferencia. El autor indica que el requisito de memoria de ejecucion depende tambien de la configuracion de inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, el modelo no cabe en GPUs de consumo con 24 GB (RTX 4090) en Q6_K; previsiblemente requiere GPUs de centro de datos o configuraciones multi-GPU, aunque el autor no publica requisitos concretos.
- Cabe en GPU de consumo: no en Q6_K con los datos disponibles; no se han publicado cuantizaciones menores (Q4, Q5) que podrian reducir el requisito.
- Opciones de despliegue: ejecutores compatibles con llama.cpp que soporten la arquitectura GGUF de este modelo. La model card indica cargar desde el primer fragmento (`Qwen4-35B-A3B-v5a-B1079-KL-Q6_K-00001-of-00006.gguf`) con los seis archivos en la misma carpeta. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TW-v5a-GGUF (este) | 56,4B en pesos / 35B-A3B segun nombre | No disponible | GGUF Q6_K (6 fragmentos) | Apache-2.0 | Ajuste fino de investigacion en chino (Taiwan), no oficial |
| Qwen/Qwen4-35B-A3B | 35B-A3B segun nombre | No disponible | No disponible | Apache-2.0 | Modelo base oficial; sin ajuste de contexto taiwanes |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Version de investigacion no oficial: el autor declara explicitamente que no es un producto oficial de Qwen ni de ningun organismo taiwanes y que no ha obtenido validacion formal TAB.
- Evaluacion no reservada: el conjunto de pruebas del autor no es un conjunto oculto ni un benchmark estandar; las puntuaciones de los jueces varian entre 95 y 119 sobre 120 y 15 preguntas requirieron revision humana.
- Errores observados por el autor: uso incorrecto de nombres de leyes en la pregunta 011, confusion entre hechos de gobernanza y afirmaciones politicas al final de la pregunta 024, mezcla de caracteres simplificados y tradicionales, y narrativas que exceden lo respaldado por las fuentes.
- Riesgo de alucinacion en datos temporales: el modelo no tiene busqueda web integrada; el autor recomienda consultar primero las fuentes oficiales actuales y pedir confirmacion cuando la fuente no respalda un dato temporal.
- No debe usarse como opinion legal ni como base para decisiones sin revision humana.
- Idioma: el modelo esta etiquetado solo para chino (`zh`); no hay datos sobre su rendimiento en otros idiomas.
- Licencia: Apache-2.0 permite uso comercial, pero el autor advierte de que el modelo es un ajuste fino no oficial y no asume responsabilidad por su uso.
- Requisito de memoria alto (51,3 GB en Q6_K) y ausencia de cuantizaciones menores publicadas, lo que limita el despliegue en hardware de consumo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario que respalde su estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/rickytzai/Qwen4-35B-A3B-TW-v5a-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base citada: 849378c8db0d4537b7c6731738147378729d8920
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
