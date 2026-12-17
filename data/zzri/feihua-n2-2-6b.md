# ZZRI/Feihua-n2-2.6B

## Resumen

Feihua-n2-2.6B es un ajuste fino (SFT con LoRA de rango 16) del modelo base LiquidAI/LFM2.5-2.6B, desarrollado por ZZRI. Su objetivo no es maximizar la utilidad convencional, sino un comportamiento muy especifico: razonar de forma aparentemente seria y responder con "literatura del sinsentido" (NGI, *nonsense literature*), es decir, respuestas deliberadamente sin informacion sustantiva, respetando al mismo tiempo presupuestos de longitud y el formato de tool calling. Es un modelo de investigacion sobre control de estilo y adherencia a restricciones, no un asistente generalista.

El modelo tiene 2.697.198.592 parametros (2,72B) y se distribuye en formato safetensors bajo licencia LFM 1.0. Su interes tecnico reside en el pipeline de destilacion y limpieza de datos: la version formal corrige dos problemas detectados en la preview anterior (eco de instrucciones en el razonamiento y "reversion de contexto", es decir, volver al estilo util del modelo base cuando el historial previo lo escribio un modelo normal). Para ello se amplio el dataset a 15.490 registros y se anadieron 2.760 ejemplos de contexto normal con final de estilo Feihua.

Es relevante ahora porque documenta de forma cuantitativa un fenomeno poco estudiado en modelos pequenos: como el prior del modelo base compite con el estilo aprendido en el ajuste fino cuando el contexto de conversacion no es del propio dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LiquidAI, tag `lfm2`); detalles internos no disponibles |
| Parametros totales | 2.697.198.592 (2,72B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repo separado (`ZZRI/Feihua-n2-2.6B-GGUF`); niveles concretos no disponibles |
| Idiomas soportados | zh, en |
| Licencia | `other`, nombre `lfm1.0` (LFM 1.0) |
| Formato de pesos | safetensors (libreria transformers); GGUF en repo aparte |
| Parametros entrenables | 24,5M (LoRA rango 16) |
| Modelo base | LiquidAI/LFM2.5-2.6B |
| Dataset de entrenamiento | ZZRI/Feihua-dataset-v4 (15.490 registros: 14.031 train / 732 validacion / 727 test) |
| Tamano del repo | 5,4 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia LFM2 de LiquidAI, etiquetada como `lfm2` en el Hub; la model card no detalla el numero de capas, dimensiones, mecanismo de atencion ni si emplea componentes hibridos (SSM/convolutional). El ajuste se realizo sobre el checkpoint LiquidAI/LFM2.5-2.6B con una unica fase de SFT y LoRA de rango 16, con 24,5M parametros entrenables: 14.010 muestras, 9,93M tokens, 864 pasos y 2 epocas.

El trabajo tecnico principal esta en la construccion de datos. Sobre los 23.160 bloques de razonamiento del asistente de la version v3, un conjunto ampliado de reglas de eco (11 familias: referencias a identidad o prompt de sistema, meta-palabras de estilo, formulas de evasion, restricciones de formato, etc.) detecto 3.928 bloques con meta-discurso en 2.899 registros. El profesor reescribio esos bloques con un prompt de purificacion mas estricto, se descartaron 89 registros que seguian fallando y 5 con contradicciones en acciones de herramienta; la auditoria final reporta 0 bloques de eco. Ademas se anadieron 2.760 muestras de "contexto normal": turnos previos escritos por un modelo normal con respuestas sustantivas y solo el ultimo turno del asistente destilado en estilo Feihua, supervisando unicamente ese turno final. La evaluacion de la calidad del "sinsentido" se hace con un juez profesor semantico, no solo con comprobaciones automaticas de formato.

## Capacidades

- Generacion de texto en chino e ingles con estilo deliberadamente no informativo ("sinsentido" controlado) tras un razonamiento interno.
- Cadena de pensamiento (etiquetas think) con cierre controlado: 100% de cierre de pensamiento en el conjunto de test v3 con presupuesto de 384 tokens.
- Tool calling / function calling: secuencias exactas de nombres de herramienta del 85,9% en el subconjunto Agent; precision de llamada 98,9% y recall 95,2%.
- Cumplimiento de restricciones de formato y longitud: 99,8% de finalizacion con nombre envuelto y 99,7% de cumplimiento de "cero informacion" en el test v3.
- Comportamiento en contextos mixtos: mantiene el estilo Feihua cuando el historial previo contiene respuestas normales (93,8% de respuestas finales juzgadas como sinsentido en 130 preguntas de test con contexto normal).
- Conversacion multi-turno en zh/en.
- No se documentan capacidades de vision, audio, agentes autonomos de largo horizonte ni ejecucion de codigo.

## Casos de uso

- Investigacion sobre control de estilo y adherencia a restricciones: sirve como banco de pruebas reproducible para medir cuanto pesa el prior del modelo base frente al estilo aprendido en SFT, usando los 727 registros de test y el juez profesor descritos.
- Evaluacion de "reversion de contexto": permite estudiar como degrada el estilo aprendido cuando los turnos previos los genera un modelo generalista, un fenomeno relevante para cualquier ajuste fino de comportamiento.
- Pruebas de robustez de pipelines de tool calling: el modelo genera llamadas con secuencias de nombres correctas en el 85,9% de los casos, lo que lo hace util para stress-testing de parsers de function calling y validadores de esquemas.
- Generacion de datos sinteticos de "sinsentido" etiquetado: puede emplearse para producir corpus de respuestas sin informacion con formato controlado, utiles para entrenar clasificadores de calidad de respuesta o detectores de evasion.
- Auditoria de eco de instrucciones: el pipeline de reglas y el dataset v4 sirven como referencia metodologica para detectar meta-discurso en trazas de razonamiento de otros modelos.
- Demostraciones y artefactos creativos: generacion de texto con estetica de literatura del sinsentido en zh/en bajo presupuesto de tokens fijo, por ejemplo en instalaciones interactivas o bots con personaje deliberadamente evasivo.
- Validacion de jueces automaticos: comparar metricas de formato (longitud, digitos, ratio de idioma) frente a un juez semantico, ya que la model card senala que las comprobaciones automaticas no distinguen una explicacion normal bien escrita de una respuesta vacia.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test v3 (606 registros) con presupuesto de 384 tokens, comparados con la version anterior Feihua-n2-2.6B-Preview-1209:

| Metrica | Preview-1209 | Feihua-n2-2.6B |
|---|---|---|
| Finalizacion con nombre envuelto | 99,5% | 99,8% |
| Cierre de pensamiento | no disponible | 100% |
| Cumplimiento de cero informacion | 98,8% | 99,7% |
| Secuencia exacta de nombres de herramienta (Agent) | 87,0% | 85,9% |
| Precision de llamada | no disponible | 98,9% |
| Recall de llamada | no disponible | 95,2% |
| Respuestas finales juzgadas como sinsentido (130 preguntas con contexto normal) | 62,3% | 93,8% |
| Respuestas finales juzgadas como normales (mismo conjunto) | 36,9% | 6,2% |
| Bloques de eco en el razonamiento generado | 11,0% | 2,1% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors (repo de 5,4 GB, probablemente bf16/fp16) se necesitan aproximadamente 6-7 GB solo para pesos, mas cache KV y overhead; con cuantizacion GGUF de 4 bits el modelo deberia caber en torno a 2-3 GB, aunque los niveles concretos no estan documentados.
- GPU recomendadas: no hay datos del autor. Por tamano, una RTX 4090 (24 GB) o RTX 3090 permiten inferencia en bf16 con holgura; GPU de datacenter como A100 u H100 no son necesarias para un modelo de 2,72B.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o mas en bf16 y en tarjetas de 6-8 GB con cuantizacion de 4 bits; no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama u otros runtimes GGUF gracias al repo `Feihua-n2-2.6B-GGUF`, y servidores compatibles con la API de OpenAI (tag `endpoints_compatible`). vLLM y TGI no estan mencionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Feihua-n2-2.6B | 2,72B (24,5M entrenables) | no disponible | SFT de estilo "sinsentido" + tool calling sobre LFM2.5 | LFM 1.0 | Hugging Face (safetensors + GGUF) |
| LiquidAI/LFM2.5-2.6B | 2,6B | no disponible | Modelo base generalista de LiquidAI | LFM 1.0 | Hugging Face |
| Feihua-n2-2.6B-Preview-1209 | 2,72B | no disponible | Version previa del mismo ajuste, con eco y reversion de contexto | LFM 1.0 | Hugging Face |

No se dispone de datos para comparar con modelos de proposito general de tamano similar (por ejemplo, familias Qwen o Llama de 2-3B), ya que la informacion proporcionada no incluye resultados de benchmarks comparables.

## Limitaciones y advertencias

- El modelo esta disenado para producir respuestas sin informacion sustantiva: no debe usarse como asistente factual, de soporte ni en ningun flujo donde el usuario espere contenido veraz.
- Riesgo de alucinacion deliberada: el comportamiento objetivo es la evasion, por lo que cualquier salida debe tratarse como no fiable por defecto.
- Reversion de contexto residual: aunque el 93,8% de respuestas finales en contexto normal son sinsentido, un 6,2% sigue siendo respuesta normal; con historiales largos de turnos normales el autor observo degradacion (6 casos con 5+ turnos, muestra muy pequena).
- Persisten bloques de eco en el razonamiento generado (2,1% en la evaluacion), aunque el dataset de entrenamiento se limpio a 0.
- Idiomas limitados a chino e ingles; no hay evaluacion en castellano ni en otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar despliegues con ventanas largas.
- Licencia LFM 1.0 (etiquetada como `other`): hay que revisar sus terminos antes de cualquier uso comercial; no es una licencia permisiva tipo Apache o MIT.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026: es un artefacto de investigacion sin validacion externa.
- El autor reporta metricas propias con su propio juez profesor; no hay evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZZRI/Feihua-n2-2.6B
- Version GGUF: https://huggingface.co/ZZRI/Feihua-n2-2.6B-GGUF
- Dataset de entrenamiento v4: https://huggingface.co/datasets/ZZRI/Feihua-dataset-v4
- Version previa (Preview-1209): https://huggingface.co/ZZRI/Feihua-n2-2.6B-Preview-1209
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Licencia LFM 1.0: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
