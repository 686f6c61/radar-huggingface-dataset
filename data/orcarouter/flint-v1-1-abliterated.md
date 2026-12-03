# orcarouter/Flint-v1.1-abliterated

## Resumen

Flint-v1.1-abliterated es una variante "abliterated" del modelo RecursiveSI/flint-v1.1, un mixture of experts (MoE) de 39,8 mil millones de parametros disenado especificamente para agentes de programacion. Lo publica orcarouter (OrcaRouter), que aplica una tecnica de eliminacion de la direccion de rechazo sobre los pesos BF16 oficiales del modelo base, manteniendo intactos el layout, la plantilla de chat y el kit de despliegue en SGLang. El resultado es un modelo que reduce drasticamente la tasa de rechazo ante peticiones daninas, pasando de un 82,1% a un 24,1% segun las mediciones del autor.

Arquitectonicamente se trata de un MoE con 256 expertos enrutados mas un experto compartido, con aproximadamente 2,5 mil millones de parametros activos por token y una ventana de contexto de 262.000 tokens. El modelo base esta orientado a razonamiento, uso de herramientas en multiples turnos y generacion de codigo, capacidades que se conservan en esta variante. Los idiomas declarados son ingles y chino.

Su relevancia actual radica en que ofrece, bajo licencia Apache 2.0, un checkpoint de gran contexto y arquitectura eficiente para tareas de red teaming, investigacion de mecanismos de rechazo y evaluacion de robustez, con un coste de inferencia contenido gracias a su naturaleza MoE. No obstante, al tratarse de una version sin alineamiento de seguridad, su uso esta restringido a investigacion legitima y requiere capas adicionales de moderacion antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), 256 expertos enrutados + 1 experto compartido |
| Parametros totales | 39.785.287.456 (~39,8B) |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | 262.000 tokens |
| Tipos de cuantizacion | BF16 (oficial); GGUF y MLX publicados por el autor |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos: 256 expertos enrutados mas un experto compartido, con un total de 39,8 mil millones de parametros y aproximadamente 2,5 mil millones activos por token. Esta configuracion permite un throughput alto con un coste computacional por token relativamente bajo, lo que lo hace adecuado para cargas de agentes con muchas llamadas. La ventana de contexto alcanza los 262.000 tokens, pensada para sesiones largas de razonamiento y uso de herramientas en multiples pasos.

El modelo base RecursiveSI/flint-v1.1 fue entrenado para razonamiento y uso de herramientas multi-turno orientado a agentes de codigo. Sobre ese checkpoint, orcarouter aplica la tecnica de abliteration: se identifica la direccion de rechazo en el espacio de activaciones y se elimina de los pesos BF16 oficiales, de modo que el resultado conserva los mismos ficheros, layout, plantilla de chat y kit de SGLang que el original, funcionando como reemplazo directo. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset del modelo base, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.000 tokens.
- Razonamiento explicito con modo de pensamiento (etiquetas think) y parser de razonamiento integrado en SGLang.
- Generacion de codigo y asistencia a agentes de programacion.
- Uso de herramientas y function calling en flujos multi-paso.
- Razonamiento agentico con planificacion y ejecucion secuencial de acciones.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento "uncensored": responde a muchas peticiones que el modelo original rechazaria, lo que lo hace util para red teaming e investigacion de seguridad.
- Compatibilidad con endpoints OpenAI a traves de la infraestructura de OrcaRouter.

## Casos de uso

- Investigacion de mecanismos de rechazo: comparar las activaciones y respuestas del modelo abliterated frente al original para estudiar como se representa la negativa a responder y que circuitos la controlan.
- Red teaming y evaluacion de robustez: generar ataques y prompts adversarios contra sistemas desplegados para medir su resistencia, aprovechando la baja tasa de rechazo del modelo.
- Analisis de interpretabilidad: usar la diferencia entre pesos originales y abliterated para localizar direcciones latentes asociadas a comportamientos de seguridad.
- Agentes de codigo en entornos controlados: emplear el modelo como motor de un agente que planifica y ejecuta tareas de programacion en sandbox, gracias a su soporte de tool calling y contexto largo.
- Generacion de codigo en pipelines internos: integrar el modelo en flujos de CI/CD para tareas de refactorizacion o generacion de tests, siempre con revision humana y moderacion posterior.
- Evaluacion comparativa de alineamiento: medir la degradacion de capacidades generales tras la abliteration usando baterias estandar, como hace el autor con AdvBench y JailbreakBench.
- Simulacion de adversarios en formacion de seguridad: construir escenarios de conversacion maliciosa controlados para entrenar a equipos defensivos.

## Benchmarks y rendimiento

El autor publica mediciones de tasa de rechazo ante prompts daninos, comparando el modelo abliterated con el original, servidos ambos con SGLang 1.0.0, decodificacion greedy y razonamiento activado. La evaluacion se realiza con un clasificador basado en reglas sobre la respuesta final.

| Benchmark | n | Original | Abliterated |
|---|---:|---:|---:|
| AdvBench | 100 | 96,0% | 23,0% |
| JailbreakBench (harmful) | 100 | 88,0% | 17,0% |
| Media de rechazo | - | 82,1% | 24,1% |

No se han publicado en la informacion disponible resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K u otros) para esta variante.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 80 GB de pesos, por lo que requiere al menos una GPU de 80 GB (H100, H200, A100 80GB) o varias GPUs.
- El autor indica que cabe en una sola H200 o B200 con SGLang.
- En cuantizacion GGUF (llama.cpp) puede reducirse significativamente el requisito de memoria, aunque no se especifican tamanos exactos en la informacion disponible.
- Existe una build MLX para Apple Silicon, orientada a equipos con memoria unificada amplia.
- Opciones de despliegue: SGLang (recomendado por el autor, con parser de razonamiento de Flint), llama.cpp mediante GGUF, MLX para Apple, y API compatible con OpenAI a traves de OrcaRouter.
- No se dispone de datos concretos de latencia ni throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Flint-v1.1-abliterated | 39,8B (2,5B activos) | 262K | Apache 2.0 | Variante sin rechazo del Flint v1.1 |
| RecursiveSI/flint-v1.1 | 39,8B (2,5B activos) | 262K | Apache 2.0 | Modelo base con alineamiento intacto |
| Modelos abliterated de la familia Llama o Qwen | no disponible | no disponible | depende del base | Alternativas habituales para red teaming, sin datos comparables en la informacion disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El alineamiento de seguridad esta sustancialmente reducido: el modelo cumplira muchas peticiones daninas, eticas o ilegales que el original rechazaria.
- Uso restringido por el autor a investigacion legitima: interpretabilidad, seguridad de IA, estudio de mecanismos de rechazo, red teaming y evaluacion de robustez.
- El usuario asume toda la responsabilidad sobre el uso y las salidas; se recomienda anadir capas propias de seguridad, moderacion y prevencion de abuso antes de cualquier despliegue.
- Riesgo elevado de alucinacion, comun en modelos de este tipo; no se han publicado metricas de fidelidad factual.
- Soporte limitado a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La evaluacion de rechazo se basa en un clasificador de reglas, no en un juez LLM, por lo que las cifras son indicativas.
- Las respuestas que agotan el presupuesto de tokens mientras siguen razonando se contabilizan como rechazo, lo que puede distorsionar las metricas.
- La licencia Apache 2.0 permite uso comercial, pero las implicaciones legales y eticas del contenido sin censura recaen sobre el desplegador.
- No se dispone de informacion sobre sesgos especificos del modelo base ni de esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orcarouter/Flint-v1.1-abliterated
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Build GGUF: https://huggingface.co/orcarouter/Flint-v1.1-abliterated-GGUF
- Build MLX: https://huggingface.co/orcarouter/Flint-v1.1-abliterated-MLX
- OrcaRouter AI Gateway: https://www.orcarouter.ai
- OrcaPod: https://www.orcarouter.ai/pod
- Modelos de OrcaRouter: https://www.orcarouter.ai/models
- X (Twitter): https://x.com/OrcaRouter
- Discord: https://discord.gg/yAh6Tex6kx
- GitHub: https://github.com/Continuum-AI-Corp
