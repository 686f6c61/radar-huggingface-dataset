# taiphan74/Qwen4-18B-VL-K128-RL-GGUF

## Resumen

Qwen4-18B-VL-K128-RL-GGUF es un modelo vision-lenguaje multimodal de tipo Mixture-of-Experts (MoE) derivado de Qwen/Qwen4-35B-A3B mediante poda REAP con K=128 y posterior ajuste fino supervisado y aprendizaje por refuerzo. Lo publica el usuario taiphan74 en Hugging Face bajo licencia Apache-2.0, con fecha de creacion en diciembre de 2026, y esta orientado especificamente a la edicion agentica de retratos: el modelo analiza una imagen, invoca una cadena de herramientas de procesamiento de color en espacio OKLab, valida metricas de color y luminancia y corrige defectos de forma iterativa sin distorsionar el rostro.

El modelo conserva el encoder de vision completo y el pool de expertos de precision (PLE) del modelo base, mientras que la poda actua sobre el resto de expertos MoE. Se distribuye unicamente en formato GGUF cuantizado a IQ2_XS (aproximadamente 17 GB) junto con un proyector multimodal en f16, pensado para ejecutarse con llama-server de llama.cpp y consumirse desde un cliente Android mediante una interfaz MCP/REST.

Es relevante ahora porque ejemplifica el patron de modelos especializados en agentes de edicion visual que combinan tool calling estructurado (gramatica GBNF), razonamiento multi-paso y validacion propia de resultados, un caso de uso que los modelos generalistas cubren con menor fiabilidad. La informacion publica sobre el modelo es escasa: no hay benchmarks, idiomas declarados ni pipeline definidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con encoder de vision y pool PLE, poda REAP K=128 |
| Parametros totales | 446.571.248 (dato de safetensors del repo); la denominacion comercial indica 18B, discrepancia no aclarada en la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS (pesos del modelo); proyector multimodal en f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos del modelo y mmproj separados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE multimodal con encoder de vision y un pool de expertos de precision (PLE). Sobre esa base se aplica una poda REAP (Rank-Enhanced Adaptive Pruning) con K=128, que reduce el numero de expertos del MoE; segun la model card se retiene el 100 % del encoder de vision y el pool PLE completo, y el proyector multimodal se preserva en f16 para la entrada de imagen. La poda REAP selecciona expertos por relevancia de rango, lo que en teoria minimiza la perdida de capacidad frente a una poda uniforme, aunque no se publican metricas de degradacion.

El pipeline de entrenamiento consta de dos fases. Primero, un ajuste fino supervisado (healing SFT) sobre datos de restauracion de imagen, con pares del tipo PPR10K, para alinear las salidas vision-lenguaje con la intencion de restauracion. Despues, un aprendizaje por refuerzo en linea que combina Dr. GRPO (Group Relative Policy Optimization), muestreo dinamico DAPO y una recompensa multi-experto al estilo RetouchIQ para puntuar la calidad del retoque. La model card no detalla el volumen de tokens, la composicion del dataset ni hiperparametros de RL.

## Capacidades

- Comprension de imagenes mediante encoder de vision y proyector multimodal en f16.
- Razonamiento agentico multi-paso: analisis de la imagen, planificacion de la edicion, ejecucion y autovalidacion.
- Tool calling estructurado mediante gramatica GBNF para el parseo de llamadas a herramientas de procesamiento de imagen.
- Invocacion de una cadena de herramientas con esquemas Pydantic sobre ONNX Runtime (editor_core), con operaciones en espacio Linear RGB y OKLab en float32.
- Autoevaluacion de metricas de color y luminancia para decidir correcciones adicionales.
- Edicion de retratos con restriccion de no repintar el rostro para evitar distorsiones.
- Integracion con llama-server y exposicion de interfaz MCP/REST para clientes externos (cliente Android photoadvisor).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Edicion agentica de retratos en aplicaciones moviles: el modelo analiza la foto, decide que ajustes de color y luminancia aplicar, los ejecuta via tool calling y valida el resultado antes de devolverlo, pensado para el cliente Android photoadvisor con llama-server como backend.
- Correccion automatica de color en lotes: uso de las herramientas OKLab y las metricas de validacion para normalizar temperatura, exposicion y contraste en series de fotografias, con el modelo actuando como planificador de la cadena de operaciones.
- Restauracion de fotografias antiguas o danadas: la fase de healing SFT sobre pares PPR10K lo orienta a tareas de restauracion, donde el modelo puede decidir secuencias de realce y comprobar el resultado contra umbrales de calidad.
- Asistente de retoque interactivo: conversacion multi-turno en la que el usuario describe el ajuste deseado y el modelo traduce la instruccion en llamadas a herramientas estructuradas, manteniendo el estado entre pasos.
- Prototipado de pipelines de vision con agentes: al exponer MCP/REST, sirve como componente de razonamiento en arquitecturas donde otro servicio ejecuta las herramientas, util para integrar en entornos de investigacion.
- Docencia y experimentacion en IA multimodal: la licencia Apache-2.0 y el marco del curso PTIT permiten su uso academico para estudiar poda de MoE, RL con recompensas compuestas y tool calling con gramaticas.
- Despliegue en hardware de gama baja: la cuantizacion IQ2_XS (~17 GB) esta optimizada para GPUs de 8 GB de VRAM como la RTX 4060 Laptop, lo que habilita pruebas locales de agentes de edicion de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB para la cuantizacion IQ2_XS, segun la model card (optimizada para RTX 4060 Laptop).
- Tamano en disco: pesos del modelo ~17 GB mas el proyector multimodal f16; el repositorio ocupa 0,9 GB segun los metadatos de Hugging Face, dato que no concuerda con el tamano indicado de los ficheros.
- GPU recomendadas: RTX 4060 Laptop (8 GB) como objetivo declarado; no se especifican otras.
- Cabe en GPU de consumo: si, al menos en la RTX 4060 Laptop con IQ2_XS.
- Opciones de despliegue: llama-server de llama.cpp con `-m` para los pesos y `-mmp` para el proyector multimodal, mas una gramatica GBNF para tool calling. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-18B-VL-K128-RL-GGUF | 446.571.248 (safetensors); 18B en denominacion | no disponible | GGUF IQ2_XS + mmproj f16 | Apache-2.0 | Poda REAP K=128, RL con Dr. GRPO y DAPO, especializado en edicion de retratos |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, A3B activos | no disponible | safetensors | no disponible | MoE multimodal sin podar; mayor coste de inferencia |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La model card esta parcialmente en vietnamita e ingles y declara un uso academico/educativo en el marco del curso PTIT; conviene verificar que el uso comercial previsto encaja con esa intencion aunque la licencia sea Apache-2.0.
- Existe una discrepancia entre la denominacion (18B) y los parametros reportados en safetensors (446 millones); no se aclara si el dato de safetensors corresponde solo a una parte del modelo o si la cifra comercial es aproximada.
- El repositorio ocupa 0,9 GB segun los metadatos, pero la model card indica ~17 GB para el fichero IQ2_XS; el estado real de los ficheros debe comprobarse antes de descargar.
- La cuantizacion IQ2_XS es muy agresiva (2 bits), lo que puede degradar la calidad de las respuestas y la fidelidad del razonamiento frente al modelo base; no se publican evaluaciones de la perdida de rendimiento.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento multilingue.
- El modelo esta especializado en edicion de retratos; su rendimiento en otras tareas de vision o de texto general no esta documentado.
- La dependencia de una gramatica GBNF y de esquemas Pydantic concretos implica que el tool calling puede fallar si se modifica el formato de las herramientas.
- No se especifican la longitud de contexto ni los idiomas soportados, lo que limita la planificacion de despliegues en produccion.
- El modelo se publico con 0 descargas y 0 likes, sin validacion externa conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taiphan74/Qwen4-18B-VL-K128-RL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
