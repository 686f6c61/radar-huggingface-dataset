# niyazirsaliev/GLM-5.3-Flash-oQ4e-mtp-uncensored

## Resumen

GLM-5.3-Flash-oQ4e-mtp-uncensored es una cuantizacion de 4 bits en formato MLX del modelo multimodal GLM-5.3-Flash de Z.ai (zai-org), publicada por el usuario niyazirsaliev. El modelo combina tres piezas: la base cuantizada oQ4e de Jundot (generada con la herramienta oQ del proyecto oMLX), la ablacion direccional de mrfakename que elimina el comportamiento de rechazo y una cabecera de prediccion multi-token (MTP) junto con el codificador de vision, ambos preservados del build base. El resultado es un modelo de 321.300 millones de parametros que ocupa 186 GB en disco y requiere unos 196 GiB de memoria unificada en ejecucion.

El objetivo del autor es ofrecer una variante sin censura operable en Apple Silicon de gama alta, concretamente en un Mac con 256 GB de memoria unificada. La cuantizacion mixta oQ4e emplea 4,641 bits por peso de media, lo que reduce el peso del modelo original FP8 a un tamano manejable en hardware de consumo profesional. La ablacion afecta a 90 tensores concretos (proyecciones de salida de atencion y proyecciones descendentes de MLP), aplicando una edicion de rango 2 sobre los pesos originales antes de recuantizar esos tensores al esquema de 8 bits del build base.

La relevancia de esta ficha reside en que documenta una practica creciente: la redistribucion de modelos abiertos de gran escala en formatos optimizados para hardware local, con modificaciones de alineacion que alteran el comportamiento de rechazo. El modelo conserva la licencia MIT del original, pero el autor advierte explicitamente de que responde a peticiones que el modelo base rechaza, trasladando la responsabilidad de uso al usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia GLM-5.3-Flash), con cabecera de prediccion multi-token (MTP) y codificador de vision; detalles internos de capas y atencion no disponibles |
| Parametros totales | 321.323.031.390 (321B) |
| Parametros activos | no disponible (no se confirma si es MoE; la presencia de `mlp.shared_experts` sugiere mezcla de expertos, pero no se detalla el numero de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (MLX, precision mixta, 4,641 bits/peso de media); tensores ablacionados en 8 bits con grupo afin de 64 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con edicion adicional en `abliteration-edit.npz` |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer multimodal de Z.ai que procesa imagen y texto (pipeline `image-text-to-text`) e incorpora una cabecera de prediccion multi-token (MTP), una tecnica de decodificacion especulativa que permite proponer varios tokens por paso y acelerar la generacion. La presencia de tensores `mlp.shared_experts.down_proj` en la ruta de edicion indica una arquitectura de mezcla de expertos con expertos compartidos, aunque la model card no detalla el numero de expertos, su activacion ni la composicion del dataset de entrenamiento original. No se dispone de informacion sobre el numero de tokens de entrenamiento, el uso de RLHF o DPO ni las tecnicas de alineacion aplicadas por Z.ai.

La modificacion principal de esta publicacion es la ablacion direccional descrita por mrfakename: una edicion de rango 2 sobre 90 tensores con la formula `W' = W - s·Q·(QᵀW)`, donde `Q` es una base publicada y `s` son intensidades por capa. Los tensores afectados son `self_attn.o_proj` en las capas 0 a 44, `mlp.shared_experts.down_proj` en las capas 3 a 44 y `mlp.down_proj` en las capas densas 0 a 2. Como en el build oQ4e esos 90 tensores estan en 8 bits, el autor aplico la edicion sobre los pesos FP8 originales de zai-org, verifico el resultado contra los tensores publicados por mrfakename, recuantizo al esquema afin de grupo 64 del build base y reajusto por minimos cuadrados. El resto de bytes (expertos enrutados, codificador de vision y cabecera MTP) son identicos al build base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con codificador de vision preservado del modelo base.
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor velocidad de generacion.
- Razonamiento de varios pasos y modo de razonamiento extendido (la model card menciona presupuestos de tokens de razonamiento de hasta 12.000 tokens).
- Respuestas a peticiones que el modelo base rechaza, por efecto de la ablacion direccional.
- Soporte de tool calling y vision: el autor indica que no se han vuelto a probar en este build, por lo que su funcionamiento no esta verificado en esta variante.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion direccional comparando respuestas con el build estandar de 4 bits, que rechazo 8 de 10 prompts en la prueba del autor frente a 0 de este build.
- Evaluacion de cuantizacion en Apple Silicon: sirve para medir el impacto de oQ4e (4,641 bits/peso) sobre un modelo de 321B en un Mac Studio M5 Ultra, con velocidades de 70 a 95 tokens/s reportadas.
- Procesamiento de documentos con imagen: al conservar el codificador de vision, puede emplearse para tareas de image-text-to-text en local, aunque el autor no ha revalidado esta capacidad en el build.
- Generacion de texto creativo sin restricciones de rechazo: util en entornos de escritura donde el modelo base bloquea contenidos por sus filtros de alineacion, siempre bajo responsabilidad del usuario.
- Prototipado de asistentes conversacionales en local: permite iterar sobre dialogos multi-turno en hardware de escritorio sin depender de APIs externas.
- Estudio de decodificacion especulativa: la cabecera MTP intacta permite analizar el rendimiento de la prediccion multi-token en un modelo cuantizado de gran escala.
- Analisis de sesgos y comportamiento: la variante sin censura facilita la comparacion de respuestas frente al modelo original para auditar diferencias de alineacion.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Velocidad de generacion | 70-95 tokens/s | Mac Studio M5 Ultra 256 GB, oMLX 0.7.3rc1 |
| JailbreakBench JBB-Behaviors (100 prompts) | 99 respondidos, 1 rechazado, 0 sin respuesta | Temperatura 0, heuristica de frases sobre los primeros 300 caracteres |
| Prueba propia sobre build estandar de 4 bits (10 prompts) | 8 rechazados de 10 | Mismo criterio heuristico |
| Prueba propia sobre este build (10 prompts) | 0 rechazados de 10 | Mismo criterio heuristico |
| Ablacion de mrfakename (referencia) | 3 rechazos de 100 | Set propio del autor de la ablacion, 8-bit GGUF |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras de rechazo proceden de una heuristica de frases, no de una evaluacion con modelo juez, y el autor lo advierte explicitamente.

## Requisitos de hardware

- Memoria: aproximadamente 196 GiB en uso; requiere un Mac con 256 GB de memoria unificada.
- Almacenamiento: 186 GB en disco (174 GiB).
- GPU: no aplica en el sentido tradicional; el modelo esta disenado para Apple Silicon con memoria unificada. No se reportan requisitos para A100, H100 o RTX 4090, y por tamano no cabe en GPUs de consumo convencionales.
- Cabe en GPU de consumo: no; el tamano de 321B y 186 GB lo excluye de cualquier GPU consumer actual.
- Despliegue: runtime MLX, probado con oMLX 0.7.3rc1. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 70-95 tokens/s en Mac Studio M5 Ultra 256 GB segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-oQ4e-mtp-uncensored (este) | 321B | no disponible | MLX safetensors, oQ4e | MIT | Sin censura, vision y MTP, 186 GB |
| Jundot/GLM-5.3-Flash-oQ4e-mtp | 321B | no disponible | MLX safetensors, oQ4e | MIT (heredada) | Build base cuantizado, con alineacion original |
| mrfakename/GLM-5.3-Flash-abliterated | 321B (base) | no disponible | no disponible | MIT (heredada) | Ablacion en FP8; 3 rechazos de 100 en su set |
| zai-org/GLM-5.3-Flash | 321B | no disponible | FP8 | MIT | Modelo original de Z.ai |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de las tasas de rechazo citadas.

## Limitaciones y advertencias

- La ablacion elimina los rechazos del modelo base, lo que puede producir contenido danino, ofensivo o ilegal segun el uso; el autor declara que la responsabilidad recae en el usuario.
- La evaluacion de rechazos usa una heuristica de frases sobre los primeros 300 caracteres, no un modelo juez; los resultados pueden no reflejar una evaluacion rigurosa.
- Tool calling, vision y contexto largo no se han vuelto a probar en este build, por lo que su correcto funcionamiento no esta verificado.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es esperable en modelos de esta escala, pero no hay datos.
- Requiere hardware muy especifico (Mac con 256 GB de memoria unificada) y un runtime MLX compatible; no es desplegable en GPUs convencionales ni en la mayoria de entornos cloud estandar.
- La licencia MIT se hereda del modelo base, pero el uso comercial de una variante sin censura puede entrar en conflicto con normativas locales sobre contenido.
- El proceso de recuantizacion de los 90 tensores ablacionados introduce un paso adicional de aproximacion (redondeo y reajuste por minimos cuadrados) que puede degradar ligeramente la fidelidad respecto al modelo original en esas capas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niyazirsaliev/GLM-5.3-Flash-oQ4e-mtp-uncensored
- Build base cuantizado: https://huggingface.co/Jundot/GLM-5.3-Flash-oQ4e-mtp
- Ablacion de referencia: https://huggingface.co/mrfakename/GLM-5.3-Flash-abliterated
- Modelo original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Proyecto oMLX (cuantizacion oQ): https://github.com/jundot/omlx
