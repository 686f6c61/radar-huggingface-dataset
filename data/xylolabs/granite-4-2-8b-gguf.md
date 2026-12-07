# Xylolabs/granite-4.2-8b-GGUF

## Resumen

Granite-4.2-8b-GGUF es la colección de cuantizaciones GGUF del modelo base ibm-granite/granite-4.2-8b, publicada por Xylolabs para su uso con llama.cpp. No se trata de un modelo nuevo, sino de una redistribución optimizada del modelo de IBM en formato GGUF, calibrada con imatrix y evaluada frente a la referencia BF16 mediante divergencia KL. El modelo subyacente cuenta con 8.791.592.960 parámetros y está orientado a generación de texto conversacional.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~8.800 millones de parámetros en hardware de consumo, desde GPUs de 24 GB hasta equipos Apple Silicon, con distintos niveles de fidelidad respecto al original. La model card documenta ocho niveles de cuantización (de Q2_K a Q8_0) con métricas de divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada, lo que facilita elegir el compromiso entre tamaño y calidad.

La licencia es Apache 2.0, lo que habilita uso comercial sin restricciones adicionales. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks de tareas no está incluida en la model card de esta cuantización; se indica como no disponible cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, dato no confirmado en la informacion proporcionada) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); repo de 45,8 GB con todos los niveles |

## Arquitectura y entrenamiento

La model card de esta cuantización no describe la arquitectura interna del modelo base granite-4.2-8b. Se trata de una redistribución en formato GGUF del checkpoint ibm-granite/granite-4.2-8b (referencia `a7042144`), por lo que las decisiones de arquitectura, dataset y alineación corresponden al autor original (IBM) y no se detallan aquí.

La innovación técnica documentada en esta ficha es el proceso de cuantización: las ocho variantes están calibradas con imatrix y evaluadas mediante divergencia KL media y acuerdo top-1 frente a la referencia BF16, sobre WikiText-2 y prosa reservada. Los resultados muestran una degradación progresiva y controlada: Q8_0 alcanza 97,44% de acuerdo top-1 en WikiText-2 y 97,56% en prosa reservada, mientras que Q2_K cae a 72,28% y 68,00% respectivamente. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional, segun el pipeline declarado (text-generation) y la etiqueta conversational.
- Compatible con endpoints (etiqueta endpoints_compatible), lo que facilita su integración en servicios de inferencia.
- Ejecutable con llama.cpp mediante `llama-cli -hf Xylolabs/granite-4.2-8b-GGUF:Q4_K_M`.
- Soportado por el ecosistema GGUF, lo que permite su uso en herramientas compatibles con este formato (Ollama, llama.cpp, entre otras).
- Capacidades específicas del modelo base (razonamiento, código, matemáticas, tool calling, agentes, multilingüismo) no están documentadas en esta model card: no disponible.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de 24 GB: cargar Q8_0 (9,35 GB) con contexto de 32K en una RTX 4090 o 3090, aprovechando la máxima fidelidad documentada (97,44% top-1 en WikiText-2).
- Prototipado rápido en portátil con Apple Silicon: usar Q4_K_M (5,35 GB) en un Mac con memoria unificada suficiente, manteniendo un 89,21% de acuerdo top-1 y un tamaño manejable.
- Servicio de generación de texto conversacional en producción: integrar el GGUF en un endpoint compatible con llama.cpp, eligiendo Q5_K_M (6,25 GB) como equilibrio entre calidad (92,88% top-1) y huella de memoria.
- Evaluación comparativa de cuantizaciones: emplear la escalera Q2_K–Q8_0 para medir el impacto de la compresión en una tarea concreta antes de fijar un nivel en producción.
- Inferencia en hardware de gama alta con contexto largo: en H100 (80 GB) o RTX PRO 6000 (96 GB), cargar Q8_0 con 32K de contexto para conversaciones multi-turno extensas.
- Experimentación académica reproducible: al estar calibrado con imatrix y con métricas KL publicadas, sirve como referencia para estudiar el efecto de la cuantización en modelos de ~8.800 millones de parámetros.
- Sustitución de un modelo mayor en entornos con restricciones de VRAM: desplegar Q4_K_S (5,09 GB, 88,14% top-1) en GPUs de 8–12 GB para tareas de generación de texto con requisitos moderados de fidelidad.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad de cuantización frente a la referencia BF16:

| Quant | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,41 GB | 0,528974 | 72,28% | 0,646606 | 68,00% |
| Q3_K_M | 4,35 GB | 0,248784 | 82,00% | 0,238110 | 81,22% |
| IQ4_XS | 4,82 GB | 0,119851 | 87,97% | 0,097859 | 87,69% |
| Q4_K_S | 5,09 GB | 0,111676 | 88,14% | 0,090314 | 88,72% |
| Q4_K_M | 5,35 GB | 0,097330 | 89,21% | 0,073322 | 89,34% |
| Q5_K_M | 6,25 GB | 0,050171 | 92,88% | 0,031393 | 93,10% |
| Q6_K | 7,22 GB | 0,023382 | 95,43% | 0,013117 | 95,47% |
| Q8_0 | 9,35 GB | 0,011274 | 97,44% | 0,003813 | 97,56% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 3,41 GB (Q2_K) hasta 9,35 GB (Q8_0) solo para los pesos; hay que añadir la memoria del contexto (32K tokens) y el overhead de llama.cpp.
- GPUs recomendadas segun la model card: RTX 4090 / 3090 (24 GB) y RTX 5090 (32 GB) con Q8_0 y 32K de contexto; RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB) también con Q8_0 a 32K.
- Cabe en GPU de consumo: sí. Con 24 GB se puede usar Q8_0 a 32K; con 8–12 GB son viables Q4_K_M o Q4_K_S con contexto reducido.
- Apple Silicon: Mac Studio M5 Max (128 GB) listado para Q8_0 con 32K de contexto.
- Opciones de despliegue: llama.cpp (comando documentado), y por extensión cualquier runtime compatible con GGUF (Ollama, entre otros); la etiqueta endpoints_compatible sugiere integración en servicios de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada. La comparación solo puede establecerse frente al propio modelo base:

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---:|---|---|---|
| Xylolabs/granite-4.2-8b-GGUF (Q8_0) | 8.791.592.960 | 32K | GGUF | Apache 2.0 |
| ibm-granite/granite-4.2-8b (BF16) | 8.791.592.960 | no disponible | safetensors | Apache 2.0 |

Comparativa con alternativas de la misma categoria: no disponible.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad medible: Q2_K baja a 72,28% de acuerdo top-1 en WikiText-2 y 68,00% en prosa reservada, lo que puede degradar tareas sensibles.
- Para producción se recomienda Q5_K_M o superior si la calidad es crítica; Q2_K y Q3_K_M son adecuados solo para pruebas o entornos con memoria muy limitada.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos del inglés; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su repositorio original.
- El contexto máximo documentado es de 32K; superar ese límite puede provocar errores o degradación.
- Las métricas KL y top-1 miden fidelidad respecto al BF16, no calidad absoluta en tareas; no sustituyen a una evaluación propia.
- El repositorio ocupa 45,8 GB por incluir todos los niveles de cuantización; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
