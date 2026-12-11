# Rockerleo/partial-credit-c6-fact-checks

## Resumen

partial-credit-c6-fact-checks es un ajuste fino supervisado (SFT) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario Rockerleo como uno de los siete miembros del ensemble "Partial Credit E7" para la competicion White Circle Halo Competition (pista ft-hf), con MohitGoyal09 como lider de equipo e isthatananya como colaboradora. El modelo esta especializado en verificacion de hechos (fact verification) y atribucion de evidencia, tomando como base el conjunto de datos WiCE (Wikipedia-based Claim Evaluation). Su funcion es descomponer una afirmacion en subafirmaciones verificables, emitir una comprobacion por cada hecho y devolver una etiqueta final estructurada en JSON junto con la evidencia de respaldo.

Arquitectonicamente hereda la estructura transformer decoder-only de Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros totales y pesos en formato safetensors (8,1 GB de repositorio). El ajuste se realizo mediante LoRA con rango 64 durante 2 epocas sobre el split de entrenamiento de WiCE, con los adaptadores fusionados en el modelo base. El modelo responde con un formato estructurado de comprobaciones por hecho seguido de la etiqueta final y la evidencia, con un maximo de 768 tokens nuevos.

Su relevancia radica en que aborda una tarea concreta y medible (verificacion de afirmaciones con atribucion) con resultados reportados en la propia model card: macro-F1 de 0,717 y exactitud de 0,746 sobre el split de test de WiCE (358 afirmaciones, decodificacion greedy, una sola semilla de entrenamiento). El sistema presentado a la competicion es el voto mayoritario de los siete miembros del ensemble.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4.000 millones de parametros, y se ajusta mediante SFT con LoRA de rango 64 durante 2 epocas sobre el split de entrenamiento de WiCE. Los objetivos de entrenamiento se construyen hecho por hecho a partir de las subafirmaciones de WiCE, de modo que el modelo aprende a emitir una comprobacion por cada subafirmacion y, a continuacion, la etiqueta final. Los adaptadores LoRA se fusionan en el modelo base, por lo que el repositorio contiene pesos completos en safetensors y no requiere cargar adaptadores por separado.

El prompt de inferencia es estructurado: la model card indica que debe usarse `prompt_messages(..., structured=True)` de `partial_credit/task.py`, que corresponde a `task.SYSTEM_STRUCTURED`. La generacion se limita a 768 tokens nuevos. No se documentan en la informacion disponible detalles sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset mas alla de WiCE, ni si se aplicaron tecnicas de RLHF o DPO; el entrenamiento descrito es exclusivamente SFT.

## Capacidades

- Verificacion de hechos: descompone una afirmacion en subafirmaciones y emite una comprobacion por cada hecho.
- Atribucion de evidencia: devuelve la evidencia que respalda cada comprobacion junto con la etiqueta final.
- Salida estructurada: produce un JSON final con la etiqueta y la evidencia, pensado para consumo programatico.
- Clasificacion de soporte: distingue entre afirmaciones soportadas y no soportadas, con metricas reportadas de recall de soporte (0,919) y falsa assurance (0,219).
- Generacion de texto conversacional: hereda la capacidad conversacional del modelo base Qwen3-4B-Instruct-2507.
- Participacion en ensemble: disenado para combinarse por voto mayoritario con los otros seis miembros del ensemble Partial Credit E7.
- Tool calling y function calling: no documentado en la informacion disponible.
- Capacidades multimodales (vision, audio): no documentadas; el modelo base es de texto.
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Verificacion automatizada de afirmaciones en articulos: el modelo recibe una afirmacion y devuelve comprobaciones por subafirmacion con evidencia, adecuado para pipelines de fact-checking editorial donde se necesita trazabilidad por hecho.
- Moderacion de contenido informativo: integrado en un flujo previo a publicacion, clasifica afirmaciones como soportadas o no soportadas y aporta la evidencia, lo que permite revision humana dirigida.
- Auditoria de respuestas de otros modelos: se usa como verificador de las afirmaciones generadas por un LLM, aprovechando su formato de salida JSON para encadenar la decision de forma automatica.
- Sistemas de retrieval-augmented generation con control de veracidad: tras recuperar pasajes, el modelo comprueba cada subafirmacion de la respuesta contra la evidencia recuperada y emite la etiqueta final.
- Ensemble de verificacion en produccion: al ser un miembro de un ensemble de siete, se despliega junto a los demas y se agrega por voto mayoritario, tal como se hizo en la competicion, para reducir la varianza de un unico modelo.
- Investigacion en atribucion de evidencia: sirve como linea base reproducible sobre WiCE para comparar tecnicas de descomposicion en subafirmaciones y verificacion por hecho.
- Clasificacion de reclamaciones en dominios documentales: con el prompt estructurado, se adapta a la comprobacion de afirmaciones extraidas de documentos internos frente a fuentes de referencia.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de test de WiCE (358 afirmaciones, decodificacion greedy, una sola semilla de entrenamiento):

| Metrica | Valor |
|---|---|
| Macro-F1 | 0,717 |
| Exactitud | 0,746 |
| Falsa assurance | 0,219 |
| Recall de soporte | 0,919 |

El sistema presentado a la competicion es el voto mayoritario de los siete miembros del ensemble; no se reportan en la informacion disponible los resultados del ensemble ni comparaciones con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB para contexto moderado.
- Cuantizacion: no se documentan tipos de cuantizacion en la informacion disponible; al ser un modelo de 4.000 millones de parametros, es candidato a cuantizaciones de 8 y 4 bits, pero no hay confirmacion del autor.
- GPU recomendadas: A100, H100 o L40S para despliegue con throughput alto; RTX 4090 y RTX 3090 para inferencia en fp16 con contexto limitado.
- GPU de consumo: cabe en GPUs consumer de 16 GB o mas en fp16; en cuantizacion de 4 bits podria caber en 8 GB, aunque no esta verificado por el autor.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible) y, por herencia del modelo base, vLLM y llama.cpp son opciones plausibles aunque no documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| partial-credit-c6-fact-checks | 4.022.468.096 | no disponible | Verificacion de hechos con atribucion (WiCE) | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4.000 millones | no disponible en la informacion | Generacion de texto general | apache-2.0 | Hugging Face |
| Modelos especificos de fact verification sobre WiCE | no disponible | no disponible | Verificacion de hechos | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados comparativos con otros modelos de verificacion de hechos sobre WiCE, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para verificacion de hechos con el formato estructurado de WiCE; fuera de ese formato o dominio su rendimiento no esta caracterizado.
- Falsa assurance del 0,219: aproximadamente una de cada cinco afirmaciones no soportadas podria clasificarse como soportada, un riesgo relevante en produccion.
- Dependencia del prompt estructurado: la model card exige usar `prompt_messages(..., structured=True)`; un prompt distinto puede degradar la salida.
- Sesgos: no documentados en la informacion disponible; al derivar de WiCE, hereda los sesgos del corpus de Wikipedia y de las anotaciones originales.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, aunque la tarea de atribucion de evidencia reduce parcialmente este riesgo al exigir evidencia explicita.
- Idiomas: no disponibles; el entrenamiento se realizo sobre WiCE, predominantemente en ingles.
- Licencia: apache-2.0 permite uso comercial, pero los datos de entrenamiento derivan de WiCE (anotaciones ODC-BY; texto CC BY-SA y terminos de Common Crawl), lo que impone obligaciones de atribucion y posibles restricciones sobre el texto fuente.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, creado en diciembre de 2026; no hay evidencia de uso en produccion ni mantenimiento posterior.
- Contexto: la longitud de contexto no esta documentada, lo que impide garantizar el manejo de documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rockerleo/partial-credit-c6-fact-checks
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper de WiCE (Kamoi et al., EMNLP 2023): no disponible en la informacion proporcionada
- Repositorio del codigo `partial_credit` (task.py, eval_ensemble): no disponible en la informacion proporcionada
- White Circle Halo Competition: no disponible en la informacion proporcionada
