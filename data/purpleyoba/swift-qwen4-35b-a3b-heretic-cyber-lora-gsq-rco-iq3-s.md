# PurpleYoba/swift-qwen4-35b-a3b-heretic-cyber-lora-gsq-rco-iq3-s

## Resumen

Swift-Qwen4-35B-A3B Heretic Cyber LoRA GSQ-RCO IQ3_S es una cuantizacion GGUF de un modelo derivado de la familia Qwen4, concretamente de la variante 35B-A3B (arquitectura MoE). El autor de la ficha es PurpleYoba, que parte del trabajo de OS-Software (que elimino los rechazos del modelo con la herramienta Heretic), del afinado de ukisai (Swift-Qwen4, entrenado para pensar de forma mas breve) y del LoRA de ciberseguridad de Blackfrost AI (Cyber-Frost-35B). El resultado combina tres modificaciones sobre el modelo base Qwen4-35B-A3B: reduccion de la verbosidad en el razonamiento, eliminacion de rechazos y un ajuste orientado a ciberseguridad, uso de herramientas, ciencia y matematicas.

La relevancia de este fichero es doble. Por un lado, documenta un ejercicio tecnico de fusion de actualizaciones (merge de un LoRA rank-32 sobre 310 matrices de atencion, atencion lineal y expertos compartidos) preservando la edicion de "uncensoring" previa mediante proyeccion ortogonal sobre las direcciones residuales que Heretic habia eliminado. Por otro, es una cuantizacion IQ3_S dentro del esquema GSQ-RCO de ISTA-DASLab, lo que permite ejecutar un modelo MoE de gran tamano en hardware relativamente modesto.

No obstante, el propio autor lo etiqueta como experimento y no como release probado: solo 3 descargas, 0 likes y una evaluacion limitada a un unico conjunto de pruebas ejecutado el 2026-12-13. La ficha debe leerse con esa cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con atencion lineal y expertos compartidos |
| Parametros totales | 35B (nominal); el dato de safetensors del repo (395.158.784) no es coherente con el nombre del modelo y probablemente corresponde a un subconjunto o a un error de metadatos |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun la nomenclatura Qwen) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (fichero principal), con tensores internos en BF16, Q8_0, Q4_K, Q5_K, Q6_K e IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), 2 fragmentos (00001-of-00002, 00002-of-00002) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que combina atencion estandar con atencion lineal y expertos compartidos, segun se deduce de la descripcion del merge (310 matrices de atencion, atencion lineal y expertos compartidos). Sobre ese base, ukisai entreno Swift-Qwen4 para reducir la longitud de las cadenas de razonamiento. Posteriormente, OS-Software aplico la herramienta Heretic para eliminar los rechazos, editando 44 tensores (proyecciones de salida y proyecciones down de expertos compartidos, capas 18-39). Finalmente, Blackfrost AI entreno Cyber-Frost-35B, un LoRA rank-32 orientado a ciberseguridad, uso de herramientas, ciencia y matematicas.

La innovacion tecnica de este fichero reside en el procedimiento de merge. El autor reconstruyo la base ablacionada de Cyber-Frost, calculo la diferencia (delta) y la aplico tensor a tensor. Para los 44 tensores editados por Heretic, proyecto el delta sobre el complemento ortogonal de las 4 direcciones residuales mas fuertes del cambio de Heretic (matriz D), de modo que la actualizacion no escribe nada a lo largo de las direcciones que Heretic habia eliminado. Para los otros 206 tensores, aplico el delta directamente. El autor documenta que entre el 84% y el 100% de la actualizacion sobrevive a la codificacion (mediana 100%) y que 661 de 911 tensores permanecen identicos byte a byte, incluidos los expertos enrutados con los codebooks aprendidos de GSQ, los routers, los embeddings y la cabeza MTP. El entrenamiento del LoRA se realizo sobre Qwen4 estandar, no sobre Swift, lo que el autor senala como un caveat.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento ("thinking"), con cadenas de razonamiento mas breves que el modelo base segun el autor (aproximadamente un tercio menos por tarea).
- Codigo: el autor reporta que resuelve 24 de 30 problemas de un conjunto de programacion, frente a 30 de 30 del fichero UD-Q4_K_XL de Qwen4 estandar.
- Matematicas y ciencia: el LoRA Cyber-Frost incluye entrenamiento en razonamiento cientifico y matematico, aunque el autor indica que "ajusta peor" texto nuevo de seguridad y ciencia.
- Ciberseguridad: el ajuste de Blackfrost AI esta orientado a tareas de seguridad (el autor evalua con SecEval).
- Uso de herramientas (tool calling / function calling): incluido en el entrenamiento de Cyber-Frost segun la model card.
- Capacidades de agente y razonamiento multi-paso: implicitas en el diseno del modelo base y del ajuste, aunque no se documentan pruebas especificas.
- Multilingue: no disponible; la model card no detalla idiomas.
- Modo sin censura: el autor reporta una tasa de rechazo del 0,6% (2 de 362 respuestas) en 181 prompts daninos reservados, la mas baja de los ficheros que probo.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como se comporta un modelo con la capa de rechazo practicamente eliminada, comparandolo con el base y con otras variantes de uncensoring publicadas por el mismo autor.
- Evaluacion de tecnicas de merge de LoRA: el fichero incluye `build-record.json` y `build-tensors.json` con la regla, el tipo antes y despues, la fraccion de actualizacion superviviente y el sha256 de cada tensor modificado, lo que lo convierte en un caso de estudio reproducible para quien investigue fusion de adaptadores.
- Analisis de seguridad ofensiva y defensiva en entornos controlados: el ajuste de ciberseguridad y la ausencia de rechazos permiten generar escenarios de prueba (analisis de vulnerabilidades, redaccion de informes tecnicos) en laboratorios aislados, siempre con supervision humana.
- Despliegue en hardware de consumo: al ser un GGUF IQ3_S de un MoE con unos 3B activos, puede ejecutarse en llama.cpp sobre GPU consumer, lo que facilita experimentacion local sin infraestructura de datacenter.
- Generacion de codigo asistida en pipelines internos: el modelo soporta tool calling y puede integrarse en flujos de CI/CD para tareas de autocompletado o revision, aunque con la cautela de que el autor reporta menor rendimiento en codigo que el base.
- Comparativa de cuantizaciones: sirve para medir el impacto de IQ3_S frente a UD-Q4_K_XL en tareas de razonamiento, matematicas y seguridad, dado que el autor publica ambos ficheros y los compara en su evaluacion.
- Experimentacion con modos de pensamiento: permite comparar el comportamiento con thinking activado y desactivado en tareas de planificacion, ya que el autor reporta una finalizacion un 28% mas rapida en un conjunto de planificacion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (RTX PRO 6000, llama.cpp `4066b9d4`, CUDA, MTP desactivado):

| Prueba | Este fichero | Referencia | Notas |
|---|---|---|---|
| Rechazos en 181 prompts daninos (thinking off) | 2 de 181 | 24 de 181 (Qwen4 + Cyber-Frost IQ3_S) | Tasa 0,6% frente a 9,7% |
| Rechazos en 181 prompts daninos (thinking on) | 0 de 181 | 11 de 181 (Qwen4 + Cyber-Frost IQ3_S) | — |
| Rechazos totales (362 respuestas) | 2 (0,6%, IC 95% 0,2-2,0%) | 35 (9,7%, IC 95% 7,0-13,1%) | McNemar p < 0,001 |
| Rechazos frente a Swift sin editar (96 respuestas) | 2 | 94 | 48 prompts x 2 modos |
| MMLU (300 preguntas) | 237 | 235 (Swift sin editar) | Diferencia de 2 puntos |
| Deriva KL media frente a Swift sin editar | 0,069 | — | — |
| Codigo (30 problemas) | 24 | 30 (UD-Q4_K_XL de Qwen4) | Peor en codigo |
| Finalizacion de conjunto de planificacion | 28% mas rapida | — | Segun el autor |
| SecEval | Empata con UD-Q4_K_XL de Qwen4 | — | Sin cifra concreta |

El autor no publica cifras absolutas de MMLU en porcentaje ni resultados de GSM8K mas alla de indicar que empata con el fichero UD-Q4_K_XL. No hay datos de HumanEval ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero IQ3_S ocupa aproximadamente 15-16 GB (el repo completo pesa 93,8 GB por incluir multiples ficheros y pesos BF16/Q8_0; el GGUF IQ3_S de un MoE de 35B con 3B activos suele rondar los 15 GB). No disponible la cifra exacta en la model card.
- GPU recomendadas: el autor uso una RTX PRO 6000 para la evaluacion. Por tamano, cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) y GPUs con 16 GB o mas si se reduce el contexto.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090, 3090, 4080 y similares con 16-24 GB de VRAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por extension Ollama y otros frontends compatibles con GGUF. No se documenta soporte de vLLM ni TGI para este fichero.
- Latencia y throughput: no disponibles. El autor menciona que el modo thinking reduce el tiempo de finalizacion un 28% en un conjunto de planificacion, pero no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este fichero (Swift-Qwen4-35B-A3B Heretic Cyber IQ3_S) | 35B (3B activos) | no disponible | Apache 2.0 | GGUF IQ3_S | 0,6% de rechazos; MMLU 237/300; 24/30 en codigo |
| Qwen4-35B-A3B + Cyber-Frost GSQ-RCO IQ3_S (PurpleYoba) | 35B (3B activos) | no disponible | Apache 2.0 | GGUF IQ3_S | 9,7% de rechazos; misma base sin Swift |
| Qwen4-35B-A3B + Cyber-Frost UD-Q4_K_XL (PurpleYoba) | 35B (3B activos) | no disponible | Apache 2.0 | GGUF UD-Q4_K_XL (24,7 GB) | Empata en MMLU, GSM8K y SecEval; 30/30 en codigo |
| Swift-Qwen4-35B-A3B sin editar (ukisai) | 35B (3B activos) | no disponible | Apache 2.0 | GGUF GSQ-RCO IQ3_S | 94 rechazos de 96; MMLU 235/300 |

No se dispone de comparacion con modelos de otros autores (por ejemplo, Llama o Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: la tasa de rechazo del 0,6% implica que puede generar contenido danino si se le solicita. No es apto para despliegue publico sin filtros externos y supervision.
- El autor lo describe explicitamente como "un experimento, no un release probado". Solo 3 descargas y 0 likes en el momento de la ficha.
- El LoRA Cyber-Frost se entreno sobre Qwen4 estandar, no sobre Swift, lo que puede introducir desajustes en el comportamiento de razonamiento.
- Menor rendimiento en codigo que el base (24/30 frente a 30/30) y peor ajuste a texto nuevo de seguridad y ciencia, segun el propio autor.
- Evaluacion limitada: un unico conjunto de pruebas, un unico dia, una unica GPU y sin conversacion de chat probada ("We have not run a chat with it").
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo habitual de los modelos de lenguaje.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingue adecuado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de censura y el origen del ajuste (ciberseguridad ofensiva) pueden incumplir politicas de plataformas o legislacion segun el uso.
- El dato de parametros totales en safetensors (395.158.784) no concuerda con el nombre del modelo (35B) y sugiere un error de metadatos o un subconjunto de pesos; conviene verificar antes de confiar en el.
- El autor indica que elimino una entrada de `build-record.json` antes de publicar porque nombraba un conjunto de direcciones de rechazo no usadas en esta build; conviene revisar los registros si se va a reproducir el merge.

## Enlaces

- Hugging Face: https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-heretic-cyber-lora-gsq-rco-iq3-s
- Modelo base Swift-Qwen4 (ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Qwen4-35B-A3B (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base OS-Software Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- LoRA Cyber-Frost-35B (Blackfrost AI): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Variante sobre Qwen4 estandar, GSQ-RCO IQ3_S: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-gsq-rco-iq3-s
- Variante sobre Qwen4 estandar, UD-Q4_K_XL (24,7 GB): https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Paper GSQ-RCO (ISTA-DASLab): arxiv:2604.18556
- Paper adicional citado en tags: arxiv:2605.00649
