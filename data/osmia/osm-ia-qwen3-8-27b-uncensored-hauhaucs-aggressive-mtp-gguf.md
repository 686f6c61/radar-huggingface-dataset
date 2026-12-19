# OSMIA/OSM-IA-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF

## Resumen

OSM-IA-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF es una distribucion en formato GGUF del modelo base Qwen/Qwen3.8-27B, publicada por el usuario OSMIA y basada en el trabajo de cuantizacion y "uncensoring" de HauhauCS. Se trata de un modelo denso de 27.000 millones de parametros con arquitectura hibrida (48 capas Gated DeltaNet y 16 capas de atencion con compuerta), un codificador de vision y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.000.000.

El modelo conserva las capacidades multimodales (texto, imagen y video) y de razonamiento del original, pero aplica un perfil de "desinhibicion" agresivo que, segun el autor, elimina los rechazos del modelo base (0/465 rechazos en su evaluacion interna). Ademas, incorpora HauhauCS FastMTP, un sidecar de aceleracion que, segun la model card, alcanza hasta 3,02x en generacion de documentos y 1,93x en razonamiento frente a la variante sin MTP.

Su relevancia practica radica en que permite ejecutar un modelo de 27B con vision y contexto muy largo en hardware de consumo mediante cuantizaciones GGUF (desde 10,32 GB en IQ2_M hasta 31,46 GB en Q8_K_P), con aceleracion de decodificacion especulativa nativa y sin necesidad de builds especiales de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido con 48 capas Gated DeltaNet y 16 capas de atencion con compuerta, mas codificador de vision |
| Parametros totales | 27.000 millones (modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | Q8_K_P, Q8_0, Q6_K_P, Q6_K, Q5_K_P, Q5_K_M, Q4_K_P, Q4_K_M, IQ4_XS, Q3_K_P, Q3_K_M, IQ3_M, IQ3_XS, Q2_K_P, IQ2_M |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto y proyector de vision BF16); sidecar FastMTP en GGUF |

Otros datos tecnicos relevantes: 64 capas en el modelo de lenguaje, tamano oculto de 5.120, tamano FFN de 17.408 y vocabulario de 248.320 tokens con padding.

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27B con un diseno hibrido que combina 48 capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) y 16 capas de atencion con compuerta. Esta mezcla reduce el coste computacional de la atencion en contextos largos, lo que explica la ventana nativa de 262.144 tokens y su extension hasta 1.000.000. El codificador de vision se distribuye por separado como proyector BF16 de 931 MB.

La innovacion principal de esta release es HauhauCS FastMTP: un sidecar de 903 MB que implementa un perfil de decodificacion especulativa sobre la cabeza NextN/MTP nativa del modelo, calibrado para 32K de contexto. Segun la model card, ofrece hasta 3,02x de throughput en generacion de documentos y 1,93x en razonamiento frente a la variante sin MTP, y hasta un 35,2% y 21,1% mas que el MTP embebido estandar, respectivamente. Las cuantizaciones K_P ("Perfect") son perfiles de cuantizacion personalizados que preservan selectivamente la calidad en las capas mas sensibles, con un coste de solo un 5-15% adicional de tamano frente a la cuantizacion base.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El autor indica que no se han modificado los datasets ni las capacidades previstas del original: el perfil "Aggressive" afecta al comportamiento de rechazo, no al conocimiento.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 262.144 tokens nativos).
- Razonamiento y modo de pensamiento (thinking mode), preservado del modelo base Qwen3.8.
- Capacidades agenticas y razonamiento multi-paso.
- Entrada multimodal: imagen y video mediante el proyector BF16 separado.
- Capacidades de codigo y matematicas heredadas del modelo base.
- Soporte multilingue, con enfasis en ingles y chino.
- Decodificacion especulativa acelerada mediante FastMTP (sidecar opcional).
- Perfil "Aggressive" de desinhibicion: respuestas directas, sin preambulos extensos y con rechazos eliminados segun la evaluacion del autor (0/465).
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar contratos, informes o expedientes de cientos de miles de tokens en una sola pasada gracias a su contexto nativo de 262.144 tokens, sin necesidad de chunking agresivo ni recuperacion externa.
- Atencion al cliente automatizada: conversaciones multi-turno con memoria de contexto larga, donde el perfil Aggressive evita respuestas evasivas ante consultas sensibles o ambiguas.
- Procesamiento de imagen y video en pipelines de inspeccion: con el proyector BF16 cargado, el modelo puede describir, clasificar o extraer informacion de fotogramas y capturas dentro de un flujo automatizado.
- Generacion de codigo asistida: integrable en editores y pipelines de CI/CD mediante llama.cpp o LM Studio, con la cabeza MTP activada para reducir la latencia en completados largos.
- Investigacion sobre alineacion y seguridad: util como contrapunto controlado frente al modelo base para estudiar el efecto de eliminar los rechazos en tareas de evaluacion de sesgos y robustez.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ3_M (12,79 GB) o Q4_K_P (17,92 GB) permiten ejecutar el modelo en GPUs de 16-24 GB de VRAM con contexto reducido.
- Agentes autonomos de un solo paso largo: la combinacion de contexto de 262K y decodificacion especulativa FastMTP reduce el coste por token en tareas de planificacion y ejecucion de varias etapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa proporcionada por el autor es la aceleracion de FastMTP: hasta 3,02x en generacion de documentos y 1,93x en razonamiento frente a la variante sin MTP, y hasta un 35,2% y 21,1% mas que el MTP embebido estandar. Tampoco se publican resultados de MMLU, HumanEval, GSM8K ni evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos de texto, sin contar KV cache): desde aproximadamente 10,3 GB en IQ2_M hasta 31,5 GB en Q8_K_P. La cuantizacion Q4_K_P (17,92 GB) es el punto de equilibrio habitual para calidad y tamano.
- Proyector de vision: 931 MB adicionales si se requiere entrada de imagen o video.
- Sidecar FastMTP: 903 MB adicionales si se activa la decodificacion especulativa.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 262K; RTX 4090 (24 GB) para cuantizaciones Q4_K_P o inferiores con contexto moderado; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB) con IQ3_M o IQ3_XS, y en GPUs de 12 GB solo con cuantizaciones IQ2_M o Q2_K_P y contexto reducido.
- Opciones de despliegue: llama.cpp, LM Studio y cualquier runtime compatible con GGUF. La model card no menciona soporte especifico de vLLM, TGI u Ollama, aunque el formato GGUF es compatible con Ollama.
- Latencia y throughput estimados: no disponibles. La unica referencia es la aceleracion relativa de FastMTP (hasta 3,02x en documentos y 1,93x en razonamiento).
- Nota: el widget de compatibilidad de hardware de Hugging Face puede no reconocer las cuantizaciones K_P; hay que usar "View variants" o "Files and versions" para ver los archivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSM-IA-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF | 27B denso | 262.144 (ext. 1.000.000) | Si (imagen, video) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B denso | 262.144 | Si | Apache 2.0 | Pesos originales en Hugging Face |
| HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF | 27B denso | 262.144 | Si | Apache 2.0 | GGUF en Hugging Face (origen de esta distribucion) |

La comparativa con otros modelos de 27B de la misma categoria (por ejemplo, familias Llama o Mistral de tamano equivalente) no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el perfil Aggressive de desinhibicion y el sidecar FastMTP; frente a la release de HauhauCS, esta ficha corresponde a un espejo publicado por OSMIA con 0 descargas y 0 likes en el momento de la consulta.

## Limitaciones y advertencias

- El perfil Aggressive elimina los rechazos del modelo base segun el autor (0/465), lo que implica que el modelo puede generar contenido que el original filtraria. No es adecuado para despliegues en produccion sin una capa de moderacion externa.
- El autor recomienda explicitamente una release Balanced para trabajo agentico de contexto largo en entornos criticos de fiabilidad; esta variante Aggressive no es la opcion por defecto para esos casos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; al tratarse de un modelo desinhibido, la tendencia a afirmar con seguridad contenido incorrecto puede aumentar.
- Sesgos conocidos: no disponibles. La model card no documenta evaluaciones de sesgo.
- Limitaciones de idioma: el soporte multilingue se declara de forma generica, con enfasis en ingles y chino; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base Qwen3.8-27B debe verificarse por separado, ya que la model card no detalla condiciones adicionales del original.
- Caveat de cuantizacion: las cuantizaciones K_P pueden aparecer como "?" en la columna de cuantizacion de LM Studio; es un problema de visualizacion, no de carga.
- Caveat de hardware: el widget de compatibilidad de Hugging Face puede no reconocer los archivos K_P.
- El repositorio ocupa 172,5 GB en total y presenta 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de validacion independiente.
- La fecha de creacion del repositorio (2026-12-18) es posterior a la fecha actual de referencia; conviene verificar la integridad y procedencia de los archivos antes de su uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF
- Repositorio original de HauhauCS (referenciado en la model card): https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Discord del autor: https://discord.gg/SZ5vacTXYf
