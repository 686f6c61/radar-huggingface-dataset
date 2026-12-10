# Pan-Wang-123456/MiniCPM5-15B-A2.5B-Uncensored-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-GGUF es una cuantizacion GGUF de un modelo de lenguaje conversacional derivado de la familia MiniCPM5, con 15.002.556.640 parametros totales y un esquema de activacion de aproximadamente 2.500 millones de parametros (indicado por el sufijo A2.5B, consistente con una arquitectura de mezcla de expertos dispersa). El repositorio analizado es un espejo de respaldo del original AtomicChat/MiniCPM5-15B-A2.5B-Uncensored-GGUF, publicado por el usuario Pan-Wang-123456 con el unico proposito de preservar la descarga ante una eventual retirada del repositorio fuente. No aporta pesos nuevos ni modificaciones sobre el original.

El modelo se distribuye unicamente en formato GGUF, en una sola variante de cuantizacion AD-Q4_K_M de 9,30 GB, generada con calibracion imatrix. La etiqueta "Uncensored" indica que el autor del modelo original ha aplicado un proceso de eliminacion o reduccion de los mecanismos de rechazo y alineacion de seguridad, lo que condiciona su uso en produccion. La licencia declarada es Apache 2.0.

La relevancia de esta ficha es acotada: se trata de un artefacto de preservacion con cero descargas y cero interacciones en el momento de la consulta, sin model card tecnica propia, sin datos de entrenamiento publicados y sin benchmarks. Cualquier evaluacion rigurosa debe remitirse al repositorio fuente, que no forma parte de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la nomenclatura A2.5B sugiere mezcla de expertos con ~2.5B parametros activos, sin confirmacion documental) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | Aproximadamente 2.500 millones (inferido del nombre, no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Una sola variante: AD-Q4_K_M (calibrada con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 9,30 GB) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna del modelo en la documentacion proporcionada. El nombre MiniCPM5-15B-A2.5B apunta a un transformer con mezcla de expertos (MoE) de 15.000 millones de parametros totales y unos 2.500 millones activos por token, patron habitual en la familia MiniCPM para reducir coste de inferencia manteniendo capacidad. Esta interpretacion no esta confirmada por ninguna fuente del repositorio.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del corpus, las fases de ajuste supervisado, RLHF o DPO, ni las tecnicas de alineacion aplicadas. La unica informacion tecnica verificable es el proceso de cuantizacion: un unico tensor GGUF en Q4_K_M generado con una matriz de importancia (imatrix), tecnica que pondera los canales segun su impacto en la perplejidad para reducir la perdida de calidad en cuantizaciones de 4 bits. Se desconoce el dataset de calibracion empleado.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational" del repositorio.
- Razonamiento y respuesta a instrucciones: inferido de la naturaleza del modelo base, no verificado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el espejo no declara idiomas.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision o audio: no disponible.
- La variante "Uncensored" implica ausencia o atenuacion de rechazos ante peticiones que los modelos alineados bloquearian; se desconoce el alcance exacto del desbloqueo.

## Casos de uso

- Evaluacion de modelos sin censura en entornos de investigacion controlados: el modelo permite estudiar el comportamiento de un LLM sin capas de rechazo, util para analisis de sesgos, robustez y dinámicas de alineacion, siempre en infraestructura aislada y con supervision.
- Despliegue local en estaciones de trabajo con GPU de consumo: el archivo Q4_K_M de 9,30 GB cabe en GPUs con 12-16 GB de VRAM, lo que habilita prototipos conversacionales offline sin dependencia de API.
- Preservacion y auditoria de artefactos: el repositorio cumple una funcion de archivo verificable por commit (`cdc47a4106408f139b57c5cb36185cd9c2696c0c`), util para reproducibilidad en publicaciones o peritajes que citen el modelo fuente.
- Generacion de narrativa y contenido creativo sin restricciones tematicas: para escritura de ficcion adulta o guiones donde los filtros estandar resultan limitantes, con revision humana obligatoria antes de cualquier publicacion.
- Experimentacion con cuantizacion imatrix: sirve como caso de estudio para medir la degradacion de un MoE de 15B al pasar a Q4_K_M, comparando perplejidad y calidad generativa frente al modelo original en precision completa.
- Base para fine-tuning ligero en dominios especializados: al ser Apache 2.0 y estar en GGUF, puede servir de referencia para pipelines de adaptacion con LoRA sobre el modelo fuente, aunque el ajuste directo sobre GGUF requiere conversion previa.
- Chatbot de soporte interno en redes air-gapped: con llama.cpp u Ollama, el modelo puede atender consultas de documentacion interna sin salida a Internet, aceptando el riesgo de contenido no filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,5-10,5 GB con Q4_K_M (9,30 GB de pesos mas cache KV y overhead); con contexto largo la cache KV puede anadir varios GB adicionales, cantidad no cuantificable sin conocer la longitud de contexto y el numero de cabezas.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para uso comodo en consumer; A100 40/80 GB y H100 para despliegues multiusuario con contexto extendido.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090). En GPUs de 8 GB requeriria offload parcial a CPU y perdida notable de velocidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no cargan GGUF de forma nativa sin conversion a safetensors; el repositorio no incluye pesos en ese formato.
- Latencia y throughput estimados: no disponibles. En una RTX 4090 con Q4_K_M y arquitectura MoE de ~2.5B activos es razonable esperar decenas de tokens por segundo, pero no hay mediciones publicadas que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Uncensored (este) | 15,0B totales / ~2,5B activos | No disponible | Apache 2.0 | GGUF Q4_K_M | Espejo de preservacion, sin benchmarks |
| Modelo fuente AtomicChat/MiniCPM5-15B-A2.5B-Uncensored | 15,0B totales / ~2,5B activos | No disponible | Apache 2.0 | Multiples (incluye GGUF) | Repositorio original; unica fuente fiable de documentacion |
| Familia MiniCPM5 base (sin censura eliminada) | 15,0B (variantes) | No disponible | No disponible | No disponible | Modelo de referencia del que deriva; datos no verificados en esta consulta |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica propia: no hay model card con arquitectura, datos de entrenamiento, contexto ni evaluaciones; toda la informacion procede del nombre y de metadatos.
- La variante "Uncensored" elimina o atenua los rechazos de seguridad, lo que implica riesgo elevado de generar contenido danino, ilegal o sexualmente explicito; no es apta para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion no cuantificado: sin benchmarks ni evaluaciones publicadas no puede estimarse su fiabilidad factual.
- Idiomas soportados desconocidos: el espejo no declara lista de lenguas; el rendimiento en castellano es una incognita.
- Longitud de contexto desconocida: impide planificar casos de uso con documentos largos o conversaciones extensas.
- Unica cuantizacion disponible (Q4_K_M): no hay variantes de mayor precision para evaluar la perdida por cuantizacion ni versiones de menor tamano para hardware limitado.
- Licencia Apache 2.0 declarada, pero la titularidad del modelo derivado y del proceso de desbloqueo no esta aclarada; conviene verificar la licencia en el repositorio fuente antes de uso comercial.
- Repositorio con cero descargas y cero likes: no hay evidencia de comunidad, validacion ni soporte.
- El autor del espejo advierte que solo replica el commit `cdc47a4106408f139b57c5cb36185cd9c2696c0c`; futuras actualizaciones del modelo original no se reflejaran aqui.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/Pan-Wang-123456/MiniCPM5-15B-A2.5B-Uncensored-GGUF
- Repositorio fuente citado en la model card: https://huggingface.co/AtomicChat/MiniCPM5-15B-A2.5B-Uncensored-GGUF
- Commit de origen referenciado: `cdc47a4106408f139b57c5cb36185cd9c2696c0c` (no se proporciona URL directa)
