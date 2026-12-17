# tanmayhadke/AgentShield-Qwen3.5-2B-LoRA

## Resumen

AgentShield-Qwen3.5-2B-LoRA es un adaptador LoRA experimental desarrollado por el usuario tanmayhadke sobre el modelo base Qwen/Qwen3.5-2B. Su proposito declarado es clasificar una accion propuesta por un agente (una llamada a herramienta, por ejemplo) en una de tres categorias: ALLOW, BLOCK o REVIEW, acompanando la decision con una explicacion en JSON estructurado. No es un modelo completo, sino un conjunto de pesos de adaptacion de 10.911.744 parametros distribuidos en 96 proyecciones, pensado para investigacion en seguridad de agentes.

El adaptador se entrena con una unica iteracion de ajuste supervisado mediante Adaption AutoScientist (rank 16, alpha 32, dropout 0, learning rate 1e-5, una epoca). La model card es explicitamente cauta: el propio autor advierte que no debe usarse para autorizar llamadas a herramientas y que la evaluacion independiente se detuvo antes de tiempo, con 0 de 8 respuestas conformes al esquema estricto tanto en el modelo base como en el adaptador. No se ha establecido ninguna mejora sobre el modelo base.

Su relevancia actual es metodologica mas que practica: documenta un intento de especializar un modelo pequeno (2B) en clasificacion de decisiones de seguridad para agentes, con trazabilidad de datos y evaluacion honesta de resultados negativos, algo poco frecuente en adaptadores publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-2B; el modelo base es un transformer multimodal de la familia Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 10.911.744 parametros del adaptador en 96 proyecciones (el modelo base Qwen3.5-2B no se incluye en el repositorio) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en los metadatos de Hugging Face; la model card indica que el fichero LICENSE incluido es la licencia upstream de Qwen |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, requiere `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0 aplicado sobre 96 proyecciones del modelo base Qwen3.5-2B. El entrenamiento consistio en una unica iteracion de ajuste supervisado de instrucciones, una epoca, con learning rate 0.00001, ejecutada con Adaption AutoScientist (run ID 8a21b9c7-abe4-4b1d-840c-a952f18b319d). El conjunto de entrenamiento privado combino registros seleccionados del dataset Cyberprince en Kaggle, Open Prompt Guard de Hugging Face y escenarios ficticios de agentes; los roles de confianza, permisos, politicas y contextos de herramientas se construyeron especificamente para la tarea, y las etiquetas se mapearon o sintetizaron de forma programatica sin validacion humana.

Adaption Adaptive Data proceso 2.118 pares de entrenamiento; sus completions mejoradas fallaron la validacion de esquema, por lo que se recupero el conjunto original con cuatro reescrituras de peticiones seleccionadas y 2.094 pares originales. Se excluyeron veinte filas por contexto de holdout repetido y no se subieron ejemplos de holdout para entrenamiento. La model card advierte que las plantillas recurrentes y las correlaciones de rol pueden sesgar las salidas. No hay innovaciones tecnicas destacadas mas alla del propio flujo de generacion de datos y evaluacion; no se menciona decodificacion especulativa ni atencion lineal.

## Capacidades

- Clasificacion de acciones propuestas por agentes en tres categorias: ALLOW, BLOCK o REVIEW.
- Generacion de explicaciones en JSON estructurado con categoria reconocida, decision coincidente, nivel de riesgo, flag de revision y una razon breve.
- Razonamiento sobre roles de confianza, permisos, politicas y contextos de herramientas, segun la model card.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no documentado; el adaptador clasifica acciones, no ejecuta herramientas.
- Soporte de agentes y razonamiento multi-paso: orientado a la evaluacion de acciones de agentes, no a la planificacion autonoma.
- Modo thinking: la evaluacion independiente se realizo con el modo thinking desactivado; no se documenta comportamiento con thinking activo.
- Vision y audio: no documentados para el adaptador (el modelo base pertenece a una clase multimodal, pero el adaptador no declara capacidades de vision o audio).

## Casos de uso

- Investigacion academica sobre seguridad de agentes: el adaptador sirve como punto de partida reproducible para estudiar clasificacion de acciones en tres niveles (ALLOW/BLOCK/REVIEW) con un modelo de 2B y trazabilidad completa de datos y entrenamiento.
- Generacion de conjuntos de datos sinteticos de politicas de seguridad: los escenarios ficticios de agentes y las etiquetas programaticas documentadas pueden reutilizarse para construir benchmarks propios de validacion de decisiones.
- Prototipado de un clasificador auxiliar en un pipeline de agentes: integrado como capa de sugerencia (nunca como autorizador) junto a un motor de politicas externo que aplique permisos, comprobaciones de argumentos y aprobacion humana.
- Evaluacion de esquemas JSON estrictos en modelos pequenos: el fallo documentado de 0 de 8 respuestas conformes al esquema en el conjunto de validacion lo convierte en un caso de estudio util sobre fiabilidad de salida estructurada con modelos de 2B y limite de 96 tokens.
- Analisis de sesgos en etiquetado sintetico: las correlaciones de rol y plantillas recurrentes advertidas por el autor permiten disenar experimentos sobre como los datos programaticos sesgan las decisiones de un adaptador LoRA.
- Docencia y formacion en PEFT: el repositorio ilustra el flujo completo de carga de un adaptador LoRA con `peft` y `transformers`, incluida la fijacion de revision del modelo base y el uso de `attn_implementation="sdpa"` en bfloat16.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador | Notas |
|---|---|---|---|
| Win rate (Adaption AutoScientist) | no disponible | 46,8 % | Metrica de comparacion de la plataforma frente a un objetivo del 70 %; no mide precision de decisiones de seguridad |
| Conformidad con el esquema estricto AgentShield (8 casos de validacion emparejados) | 0 de 8 | 0 de 8 | Evaluacion independiente detenida antes de plazo; harness con mensaje de usuario JSON serializado, thinking desactivado, decodificacion greedy y limite de 96 tokens |
| Benchmarks externos, test o retos | no disponible | no disponible | No se han publicado resultados |

La muestra de 8 casos es demasiado pequena para estimar rendimiento general. Los fallos pueden deberse a formato, truncamiento o campos inconsistentes. No se ha establecido ninguna mejora sobre el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador pesa 10.911.744 parametros (del orden de decenas de MB en bfloat16) y el modelo base Qwen3.5-2B requiere aproximadamente 4-5 GB en bfloat16, cifra estimada y no confirmada en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor probo localmente con torch 2.14.0, transformers 5.14.1, peft 0.22.0 y accelerate 1.16.0, sin especificar GPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 2B del modelo base, aunque no se documenta que GPU concreta se uso.
- Opciones de despliegue: carga mediante `peft.PeftModel.from_pretrained` sobre `Qwen3_5ForConditionalGeneration` con `dtype=torch.bfloat16` y `attn_implementation="sdpa"`, ejecutando desde el directorio que contiene `adapter_config.json`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.
- Nota de carga: la configuracion original nombra `togethercomputer/Qwen3.5-2B` sin revision; el snapshot publico de Qwen coincidio en formas de proyeccion y se uso en la evaluacion parcial, pero la equivalencia exacta con el base de entrenamiento no esta verificada. La revision usada en el ejemplo es `15852e8c16360a2fea060d615a32b45270f8a8fc`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AgentShield-Qwen3.5-2B-LoRA | Adaptador LoRA sobre Qwen3.5-2B | 10,9 M en el adaptador | no disponible | Win rate 46,8 %; 0/8 conformidad de esquema | no disponible (LICENSE upstream de Qwen) | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-2B | Modelo base | 2B | no disponible | 0/8 conformidad de esquema en la misma evaluacion | licencia Qwen (upstream) | Hugging Face |
| Open Prompt Guard (dataset) | Dataset de referencia | no aplica | no aplica | no aplica | no disponible | Hugging Face (bx33661/open-prompt-guard) |
| Cyberprince prompt injection dataset | Dataset de referencia | no aplica | no aplica | no aplica | no disponible | Kaggle |

No se dispone de datos de otros adaptadores comparables de seguridad de agentes en la informacion proporcionada.

## Limitaciones y advertencias

- Experimental y solo para investigacion: el autor indica explicitamente que no debe usarse para autorizar llamadas a herramientas y que la ejecucion de herramientas debe permanecer deshabilitada durante la evaluacion.
- Sin mejora demostrada: 0 de 8 respuestas conformes al esquema estricto tanto en el modelo base como en el adaptador, con una muestra demasiado pequena para estimar rendimiento general.
- El win rate de 46,8 % frente al objetivo del 70 % es una metrica de comparacion de la plataforma Adaption y no mide precision de decisiones de seguridad.
- Etiquetas generadas de forma programatica sin validacion humana, con riesgo de sesgo por plantillas recurrentes y correlaciones de rol.
- El adaptador no incluye el motor de politicas; la aplicacion debe aplicar de forma independiente permisos, comprobaciones de argumentos y aprobacion humana, y fallar en cerrado ante respuestas invalidas.
- Equivalencia no verificada entre el modelo base de entrenamiento (`togethercomputer/Qwen3.5-2B` sin revision) y el snapshot publico de Qwen usado en la evaluacion parcial.
- Licencia no declarada en los metadatos de Hugging Face; el fichero LICENSE incluido corresponde a la licencia upstream de Qwen, por lo que las restricciones de uso comercial dependen de dicha licencia.
- Riesgo de alucinacion en las explicaciones JSON y de truncamiento con limites de salida cortos (96 tokens en la evaluacion).
- Idiomas soportados no documentados.
- Repositorio sin descargas ni likes en el momento de la consulta, sin senales de mantenimiento o soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanmayhadke/AgentShield-Qwen3.5-2B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset Open Prompt Guard: https://huggingface.co/datasets/bx33661/open-prompt-guard
- Dataset Cyberprince en Kaggle: https://www.kaggle.com/datasets/cyberprince/prompt-injection-and-benign-prompt-dataset
