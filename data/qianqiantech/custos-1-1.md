# QianqianTech/custos-1.1

## Resumen

Custos 1.1 (nombre chino Gu Si, "guardian del dominio digital") es un ajuste fino de Qwen3.5-9B desarrollado por QianqianTech y orientado a operaciones de seguridad (SecOps). El modelo parte de los pesos de Qwen/Qwen3.5-9B y se ha especializado en asistencia a analistas: triaje de logs y alertas, analisis de riesgos, autoevaluacion de cumplimiento y respuesta ante incidentes. Su relevancia actual radica en que aplica un modelo generalista de 9.650 millones de parametros a un dominio vertical donde la precision del razonamiento y la capacidad de invocar herramientas son criticas.

La version 1.1 incorpora dos cambios respecto a la anterior: refuerza el uso de herramientas (seleccion de herramientas y generacion de parametros estructurados para tareas de seguridad, con capacidad de continuar la respuesta a partir del resultado devuelto por la herramienta) y amplia el conocimiento de ciberseguridad del modelo. Se distribuye en formato BF16 Safetensors compatible con Transformers y vLLM, con una variante MLX para Apple Silicon en un repositorio aparte.

El modelo es multimodal de entrada (image-text-to-text segun sus etiquetas), con licencia Apache 2.0 y soporte declarado de chino e ingles. Es un modelo reciente y de escasa traccion publica (0 descargas y 0 likes en el momento de la consulta), por lo que su evaluacion independiente esta por llegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos BF16 Safetensors) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); variante MLX en repositorio separado |

## Arquitectura y entrenamiento

Custos 1.1 es un ajuste fino supervisado (fine-tune) sobre Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9.650 millones de parametros. La model card no detalla la composicion del dataset de ajuste, el numero de tokens utilizados, ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO. Tampoco se especifican innovaciones arquitectonicas propias: las capacidades estructurales (mecanismo de atencion, decodificacion, contexto) heredan las del modelo base, cuyos detalles no se recogen en la informacion disponible.

El trabajo de especializacion se centra en dos ejes declarados por el autor. El primero es el refuerzo del uso de herramientas: el modelo aprende a seleccionar herramientas adecuadas para tareas de operaciones de seguridad y a generar parametros estructurados, asi como a continuar el razonamiento a partir de los resultados devueltos por dichas herramientas. El segundo es la ampliacion del conocimiento de dominio en ciberseguridad. No se publican cifras sobre el volumen de datos de entrenamiento ni sobre el proceso de curacion del corpus.

## Capacidades

- Generacion de texto conversacional en chino e ingles, con registro tecnico orientado a seguridad.
- Razonamiento sobre alertas y logs: correlacion de eventos, explicacion de hallazgos y priorizacion de incidentes.
- Analisis de riesgos y apoyo a la autoevaluacion de cumplimiento normativo.
- Soporte de tool calling / function calling reforzado en la version 1.1: seleccion de herramientas y generacion de parametros estructurados.
- Razonamiento multi-paso con continuacion a partir de resultados de herramientas (flujos de tipo agente).
- Procesamiento de entrada multimodal image-text-to-text (segun las etiquetas del repositorio; el alcance exacto no se detalla en la model card).
- Conocimiento especializado de ciberseguridad ampliado respecto a la version anterior.
- Compatibilidad declarada con vLLM y con endpoints compatibles.

## Casos de uso

- Triaje de alertas SIEM: el modelo recibe el texto de una alerta junto con contexto de logs y genera una clasificacion de severidad, una hipotesis de causa raiz y los siguientes pasos recomendados, aprovechando su ajuste especifico en operaciones de seguridad.
- Investigacion de incidentes asistida: encadenando llamadas a herramientas (consultas a bases de datos de eventos, enriquecimiento de IOC), el modelo puede construir una narracion del incidente y continuar el analisis con los resultados devueltos por cada herramienta.
- Analisis de riesgos y priorizacion: a partir de inventarios de activos y hallazgos de vulnerabilidades, el modelo ayuda a estimar impacto y probabilidad y a ordenar la remediacion.
- Autoevaluacion de cumplimiento: el modelo puede contrastar politicas internas y controles descritos en texto con requisitos normativos y senalar brechas, en chino o en ingles.
- Redaccion de informes y runbooks: generacion de resumenes post-incidente, guias de respuesta y documentacion operativa a partir de notas tecnicas.
- Asistente de mesa de ayuda de seguridad: conversaciones multi-turno con analistas de nivel 1 para resolver dudas sobre procedimientos y clasificacion de tickets.
- Integracion en pipelines automatizados: gracias al soporte de tool calling y a la compatibilidad con vLLM, puede desplegarse como servicio detras de un orquestador que le pase herramientas de consulta y ejecute las acciones propuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19,3 GB solo para pesos (9.653 millones de parametros a 2 bytes), mas el overhead de cache KV y activaciones; en la practica se recomienda partir de 24 GB.
- GPU de datacenter recomendadas: A100 (40/80 GB), H100, L40S; permiten servir el modelo en BF16 con margen para contexto largo.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos en BF16, aunque el margen para cache KV es limitado; con cuantizacion a 8 bits o 4 bits (si se generan pesos GGUF/AWQ, no publicados en el repositorio) cabria en GPUs de 16 GB o menos.
- Apple Silicon: el autor publica una variante MLX en `QianqianTech/custos-1.1-mlx`, adecuada para equipos con memoria unificada suficiente.
- Opciones de despliegue: vLLM (soporte declarado), Transformers, y herramientas derivadas de GGUF si se convierten los pesos; no se confirma compatibilidad nativa con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Custos 1.1 | 9,65 B | no disponible | SecOps (ajuste fino de Qwen3.5-9B) | Apache 2.0 | Hugging Face (QianqianTech) |
| Qwen3.5-9B (base) | ~9 B | no disponible | Proposito general, multilingue | segun modelo base | Hugging Face (Qwen) |
| Alternativas de seguridad de 7-9 B | no disponible | no disponible | Dominio seguridad | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparacion cuantitativa con alternativas de la misma categoria; la comparacion mas solida es frente al modelo base Qwen3.5-9B, del que Custos 1.1 hereda arquitectura y tamano y del que se diferencia por el ajuste de dominio y el refuerzo de tool calling.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo generativo, puede inventar indicadores, referencias a vulnerabilidades o procedimientos; en un contexto de seguridad esto exige verificacion humana antes de actuar.
- Sesgos: no se documentan evaluaciones de sesgo; el entrenamiento esta sesgado hacia dominios de seguridad y hacia los idiomas chino e ingles.
- Cobertura idiomatica limitada: solo se declaran chino e ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: la longitud de contexto no se especifica, por lo que no debe asumirse la del modelo base sin verificacion.
- Traccion y validacion: el repositorio no tiene descargas ni likes y no se publican evaluaciones independientes; conviene tratarlo como modelo experimental.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3.5-9B y las de cualquier componente de terceros.
- Produccion: no se documentan tasas de error, latencia ni comportamiento bajo carga; se recomienda evaluacion propia antes de integrarlo en flujos automatizados de respuesta a incidentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QianqianTech/custos-1.1
- Variante MLX: https://huggingface.co/QianqianTech/custos-1.1-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
