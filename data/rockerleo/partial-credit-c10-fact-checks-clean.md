# Rockerleo/partial-credit-c10-fact-checks-clean

## Resumen

partial-credit-c10-fact-checks-clean es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por Rockerleo como uno de los siete miembros del ensemble Partial Credit E7 para la competicion White Circle Halo (pista ft-hf). El modelo esta especializado en verificacion de hechos (fact-checking) y atribucion de evidencia, tareas enmarcadas en el benchmark WiCE. Se entrena con la libreria Halo y el adaptador LoRA resultante se fusiona en los pesos del modelo base.

Arquitectura transformer de tipo decoder-only heredada de la familia Qwen3, con 4.022.468.096 parametros totales (aproximadamente 4 mil millones). El modelo base es una variante Instruct de Qwen3-4B, por lo que conserva las capacidades generales de generacion de texto y conversacion, si bien este ajuste esta orientado especificamente a producir verificaciones estructuradas por hecho con etiqueta JSON final y evidencia.

Su relevancia radica en que aborda una tarea concreta y medible: dado un par de afirmacion y evidencia, emitir comprobaciones individuales por hecho y una etiqueta final de soporte. El autor reporta resultados en el conjunto de test WiCE (358 afirmaciones) con macro-F1 de 0,761 y exactitud de 0,785 en inferencia greedy con una sola semilla de entrenamiento. La licencia Apache 2.0 facilita su reutilizacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4 mil millones de parametros. El ajuste se realiza mediante LoRA sobre el modelo base y posteriormente se fusiona en los pesos finales, de modo que el artefacto distribuido contiene los pesos completos en safetensors (tamano del repositorio de 8,1 GB). El entrenamiento se lleva a cabo con la libreria Halo.

Los datos de entrenamiento son un ajuste supervisado (SFT) de fact-checks sobre datos de entrenamiento limpiados, derivados de WiCE (anotaciones ODC-BY; texto bajo CC BY-SA y terminos de Common Crawl). El modelo emplea un prompt estructurado y produce comprobaciones por hecho seguidas de una etiqueta JSON final con evidencia, con un maximo de 768 tokens nuevos. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Verificacion de hechos: emite comprobaciones individuales por hecho y una etiqueta final estructurada en JSON con evidencia.
- Atribucion de evidencia: asocia cada comprobacion con el fragmento de evidencia correspondiente.
- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct.
- Soporte de prompt estructurado mediante `prompt_messages(..., structured=True)` de `partial_credit/task.py`.
- Participacion en ensemble: pensado para combinarse por voto de mayoria con los otros seis miembros del ensemble Partial Credit E7.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion automatizada de afirmaciones en medios: el modelo recibe una afirmacion y evidencia y devuelve comprobaciones por hecho con etiqueta final, util para pipelines de fact-checking editorial con revision humana posterior.
- Moderacion de contenido informativo: integrado en un flujo que detecte afirmaciones no soportadas por las fuentes citadas, aprovechando la salida estructurada JSON para el filtrado automatico.
- Ensemble de verificacion: al ser miembro del ensemble Partial Credit E7, se puede desplegar junto a los otros seis modelos y combinar por voto de mayoria mediante `python -m partial_credit.eval_ensemble` para reducir la varianza de un unico modelo.
- Investigacion en atribucion de evidencia: sirve como punto de partida para experimentos sobre WiCE y tareas relacionadas de verificacion con atribucion, con resultados de referencia reportados (macro-F1 0,761).
- Asistencia a redaccion con comprobacion de fuentes: el modelo puede verificar cada afirmacion de un borrador contra el material de referencia antes de publicar.
- Evaluacion comparativa de tecnicas de SFT: al estar entrenado con Halo y con LoRA fusionado, resulta util como caso de estudio reproducible de ajuste fino sobre Qwen3-4B para una tarea de clasificacion estructurada.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test WiCE (358 afirmaciones, decodificacion greedy, una sola semilla de entrenamiento):

| Metrica | Valor |
|---|---|
| Macro-F1 | 0,761 |
| Exactitud (accuracy) | 0,785 |
| False assurance | 0,186 |
| Recall de soporte (supported recall) | 0,928 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni en otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 4 mil millones de parametros, en fp16 se requieren aproximadamente 8 GB de pesos, y en cuantizaciones de 8 y 4 bits el requisito baja de forma proporcional (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamano, un modelo de 4B es susceptible de ejecutarse en GPU de consumo con cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: la model card indica compatibilidad con text-generation-inference (tag `text-generation-inference`) y con transformers; otras opciones como vLLM, llama.cpp u Ollama no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| partial-credit-c10-fact-checks-clean | 4,02 B | no disponible | Fact-checking y atribucion (WiCE) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4 B | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Otros miembros del ensemble Partial Credit E7 | no disponible | no disponible | Fact-checking y atribucion | no disponible | no disponible |

La comparacion con alternativas especializadas en verificacion de hechos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (fact-checking con formato estructurado); su rendimiento en tareas generales no se ha evaluado de forma independiente.
- Los resultados reportados (macro-F1 0,761) corresponden a una sola semilla de entrenamiento y a decodificacion greedy, por lo que pueden no ser representativos de otras configuraciones.
- Riesgo de alucinacion: no se documenta en la informacion disponible; como modelo generativo, puede producir evidencia o etiquetas incorrectas.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible; la model card no especifica idiomas soportados ni longitud de contexto.
- La salida depende de un prompt estructurado concreto (`prompt_messages(..., structured=True)`); usos fuera de ese formato pueden degradar el rendimiento.
- Los datos de entrenamiento derivan de WiCE, con anotaciones ODC-BY y texto bajo CC BY-SA y terminos de Common Crawl; conviene revisar las obligaciones de atribucion correspondientes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribucion correspondiente.
- El modelo esta pensado para funcionar en ensemble; su uso aislado puede presentar mayor varianza que el sistema combinado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rockerleo/partial-credit-c10-fact-checks-clean
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper de WiCE (Kamoi et al., EMNLP 2023): no disponible en la informacion proporcionada
- Repositorio o demo del ensemble Partial Credit E7: no disponible en la informacion proporcionada
