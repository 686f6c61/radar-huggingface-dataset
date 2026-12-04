# TokenAI-zer/Qwen4-35B-A3B-abliterated-oQ4-mtp

## Resumen

Qwen4-35B-A3B-abliterated-oQ4-mtp es una cuantizacion en 4 bits (formato oQ, orientado a Apple Silicon) de un modelo Qwen4 con arquitectura MoE (Mixture of Experts), publicado por el usuario TokenAI-zer. Se trata de una variante "abliterated", es decir, una version del modelo original a la que se le han eliminado o atenuado los mecanismos de rechazo (refusal) mediante tecnicas de abliteration sobre las direcciones de activacion, lo que da lugar a un modelo sin censura alineada. El modelo base declarado es orcarouter/Qwen4-35B-A3B-abliterated-GGUF, y este repositorio ofrece una conversion a safetensors cuantizado compatible con la libreria MLX de Apple.

El nombre indica una configuracion MoE con 35B parametros (designacion comercial) y 3B parametros activos, aunque los safetensors del repositorio suman 56.823.261.843 parametros totales, discrepancia habitual entre el nombre comercial y el conteo real de pesos (posiblemente por incluir capas de vision y embeddings). El modelo es multimodal (pipeline image-text-to-text), soporta decodificacion especulativa mediante MTP (Multi-Token Prediction) y esta pensado para ejecucion local en hardware Apple Silicon a traves de MLX.

La relevancia de esta ficha es doble: por un lado documenta una cuantizacion de un modelo Qwen4 abliterated para el ecosistema Apple; por otro, advierte de que se trata de un modelo sin alineacion de seguridad, con acceso restringido (gated) y con implicaciones de uso que conviene conocer antes de desplegarlo. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (segun safetensors); designacion comercial 35B-A3B |
| Parametros activos | 3B (aproximado, segun designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (oQ4), formato oQ para MLX |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), cuantizado 4-bit |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) de tipo transformer, con un total de pesos que ronda los 56.800 millones y una activacion estimada de 3.000 millones por token, lo que reduce el coste computacional en inferencia respecto a un modelo denso del mismo tamano. Incluye componentes multimodales (vision) dado su pipeline image-text-to-text, y soporta MTP (Multi-Token Prediction), una tecnica de decodificacion especulativa que permite predecir varios tokens por paso y acelerar la generacion en hardware compatible. La cuantizacion oQ4 reduce los pesos a 4 bits para su ejecucion en Apple Silicon mediante MLX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La variante "abliterated" implica una modificacion post-entrenamiento que elimina direcciones de rechazo en el espacio de activaciones, pero no se documentan en la informacion disponible los detalles tecnicos de ese proceso ni su impacto cuantificado en benchmarks.

## Capacidades

- Generacion de texto y razonamiento general en ingles y chino.
- Procesamiento de imagenes y texto (image-text-to-text), con capacidad de responder sobre contenido visual.
- Razonamiento multi-paso y cadenas de pensamiento (etiquetas think, segun el ecosistema Qwen).
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Ejecucion local en Apple Silicon a traves de MLX.
- Capacidades de codigo y matematicas heredadas del modelo base Qwen4 (no verificadas en este repositorio).
- Sin alineacion de rechazo (abliterated), lo que implica que no aplica filtros de seguridad conversacionales.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo para analizar sesgos, riesgos y eficacia de tecnicas de abliteration en entornos controlados.
- Evaluacion de cuantizacion en Apple Silicon: sirve para medir la degradacion de calidad y el rendimiento de la cuantizacion oQ4 frente al modelo en precision completa en chips M-series.
- Prototipado local de asistentes multimodales: al ejecutarse con MLX en equipos Apple, permite desarrollar demos de vision-lenguaje sin depender de la nube.
- Pruebas de decodificacion especulativa: el soporte MTP permite experimentar con tecnicas de aceleracion de inferencia y medir su impacto en latencia y throughput.
- Generacion de contenido en ingles y chino: util para tareas de redaccion y traduccion entre ambos idiomas en entornos de investigacion.
- Analisis de imagenes en pipelines offline: al ser multimodal y local, puede integrarse en flujos de procesamiento de documentos o imagenes donde la privacidad impide el envio a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: al tratarse de una cuantizacion 4-bit de un modelo de ~56.800 millones de parametros, el peso en disco es de 35,2 GB; se necesita memoria unificada disponible en torno a 36-40 GB para cargar el modelo, mas margen para el contexto y las activaciones.
- Hardware objetivo: Apple Silicon con MLX (chips M-series con memoria unificada suficiente, como M2/M3/M4 Pro, Max o Ultra de 48 GB o mas).
- No es compatible de forma nativa con GPUs NVIDIA mediante este repositorio (formato MLX); para CUDA habria que recurrir al modelo base en GGUF u otra cuantizacion.
- Despliegue: libreria MLX; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este repositorio concreto.
- Latencia y throughput: no disponibles; el soporte MTP deberia reducirlos respecto a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-oQ4-mtp (este) | ~56,8B totales, ~3B activos | no disponible | Apache 2.0 | Gated en Hugging Face, formato MLX |
| Qwen4-35B-A3B-abliterated-GGUF (base) | ~35B (designacion) | no disponible | Apache 2.0 | Hugging Face, formato GGUF |
| Modelo Qwen4 original (no abliterated) | ~35B MoE | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: carece de mecanismos de rechazo, por lo que puede generar contenido danino, ofensivo o inseguro sin filtros; no es apto para aplicaciones de cara al publico sin capas adicionales de moderacion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a los LLM, agravado por la falta de alineacion.
- La cuantizacion 4-bit puede degradar la calidad respecto al modelo en precision completa; no se aportan metricas de esa degradacion.
- Discrepancia entre el nombre comercial (35B) y el conteo real de safetensors (~56,8B), que conviene verificar antes de dimensionar hardware.
- Formato MLX limita el despliegue a ecosistema Apple; no hay soporte documentado para CUDA.
- No se documentan sesgos especificos ni evaluaciones de seguridad del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-abliterated-oQ4-mtp
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
