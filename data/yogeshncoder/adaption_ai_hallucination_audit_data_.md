# yogeshncoder/adaption_ai_hallucination_audit_data_

## Resumen

Adaption AI Hallucination Audit Data es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base mistralai/Mixtral-8x7B-Instruct-v0.1. Lo desarrolla el usuario yogeshncoder mediante la plataforma Adaption Labs y su herramienta AutoScientist, dentro de la Adaptive Intelligence Challenge. El adaptador se presenta bajo la denominacion VeriGuard AI y esta especializado en auditar texto generado por IA para detectar alucinaciones, citas fabricadas, inconsistencias temporales o matematicas y falacias logicas ocultas en dominios de alto riesgo como derecho, medicina, finanzas, ciencia e historia.

El modelo no es un asistente conversacional general, sino un auditor de verificacion de hechos que devuelve un informe estructurado en cinco partes: veredicto (VERIFIED o HALLUCINATION DETECTED), nivel de confianza, tipo de fallo principal, evidencia con el fragmento exacto y correccion con razonamiento. Esta orientado a la deteccion de errores en contenido generado por otros sistemas, un caso de uso creciente en pipelines de control de calidad y publicacion automatizada.

El adaptador tiene un tamano de repositorio de 0,2 GB, se entreno con SFT sobre 5.680 filas de datos aumentados y emplea LoRA con rango 64 sobre los modulos de proyeccion de atencion del modelo base (46,7B parametros totales, arquitectura MoE). La licencia es "other", lo que exige revisar los terminos del autor antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (Mixtral-8x7B-Instruct-v0.1) |
| Parametros totales | 46,7B (modelo base); el adaptador LoRA es un subconjunto adicional |
| Parametros activos | no disponible (el modelo base Mixtral activa 12,9B por token; el adaptador no modifica esta cifra) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mixtral-8x7B-Instruct soporta 32.768 tokens, dato no confirmado en la ficha del adaptador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Mixtral-8x7B-Instruct-v0.1, un transformer con arquitectura de mezcla de expertos (MoE) de 46,7B parametros totales. El entrenamiento emplea LoRA con rango 64, alpha 128, dropout 0,05 y modulos entrenables k_proj, o_proj, q_proj y v_proj. Se aplica SFT (supervised fine-tuning) con formato de datos de chat, 5 epochs, batch size maximo, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01 y max grad norm 1. No se entrena sobre las entradas (train_on_inputs false).

El conjunto de entrenamiento consta de 5.680 filas de datos aumentados con una distribucion de dominios dominada por "other" (43%), tecnologia (16%) y academico-educacion (10%), seguida de entretenimiento, escritura-edicion-comunicacion, legal, arte, carrera-lugar de trabajo, crecimiento personal, codigo, historia, geografia, ciencia, gobernanza, matematicas, medicina, empresa-negocio, how-to, cultura, juegos y marketing, cada uno con porcentajes entre 0% y 5%. El entrenamiento se realizo en 2x NVIDIA H100 80GB segun la model card. No se documenta el uso de RLHF o DPO; la innovacion principal es el uso de AutoScientist de Adaption Labs para la generacion y curacion de datos de auditoria adversarial.

## Capacidades

- Deteccion de alucinaciones: identifica afirmaciones fabricadas, citas inexistentes o referencias legales erroneas en texto generado por IA.
- Deteccion de errores factuales y temporales: senala inconsistencias de fechas, jurisdicciones o atribuciones.
- Deteccion de falacias logicas: reconoce razonamientos invalidos ocultos en pasajes aparentemente plausibles.
- Deteccion de inconsistencias matematicas: verifica calculos y coherencia numerica en el texto auditado.
- Salida estructurada en cinco campos: veredicto, confianza, tipo de fallo principal, evidencia con span exacto y correccion con razonamiento.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico multi-paso en la informacion proporcionada.
- No se documenta soporte de vision, audio ni modo thinking explicito.

## Casos de uso

- Auditoria de articulos juridicos generados por IA: el modelo revisa citas de jurisprudencia, numeros de caso y doctrinas, y senala referencias fabricadas como en el ejemplo de la model card (Hendricks v. United States, 517 U.S. 442), donde detecta que la cita corresponde a otro caso y que la doctrina "reasonable cloud expectation" no existe.
- Control de calidad en publicacion cientifica asistida: se inserta como paso previo a la revision humana para marcar afirmaciones sin respaldo, datos temporales incorrectos o atribuciones erroneas en resumenes y articulos.
- Verificacion de informes financieros generados automaticamente: audita cifras, periodos y referencias regulatorias para evitar inconsistencias matematicas o temporales antes de su distribucion.
- Filtrado de contenido en asistentes medicos: revisa respuestas generadas por otros modelos para detectar afirmaciones clinicas sin sustento o dosis inconsistentes antes de mostrarlas al usuario.
- Pipeline de moderacion de contenido educativo: audita materiales generados por IA en plataformas de formacion para detectar errores historicos o geograficos y falacias en explicaciones.
- Evaluacion de sistemas RAG: se emplea como juez automatico que verifica si las respuestas de un sistema de recuperacion aumentada se apoyan en las fuentes o introducen afirmaciones no respaldadas.
- Red teaming de modelos generativos: genera auditorias adversariales sobre salidas de otros LLM para medir su tasa de alucinacion en dominios de alto riesgo.

## Benchmarks y rendimiento

La model card reporta una tasa de victorias (win rate) frente al modelo base, evaluada en un conjunto de test retenido y en un conjunto de dominios especificos:

| Version | Modelo base | Win rate vs. base | Notas |
|---|---|---|---|
| v1 | Qwen3.5-2B + LoRA | 58% vs 42% | Primera iteracion |
| v2 | Mixtral-8x7B-Instruct-v0.1 + LoRA (46,7B) | 89% vs 11% | Ganancia relativa del +88,8%; entrenado con 6.000+ ejemplos adversariales en 2x H100 80GB |

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 84% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de win rate son evaluaciones internas del autor y no comparaciones con modelos de referencia externos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se fusiona con el modelo base Mixtral-8x7B-Instruct, que en precision completa (fp16/bf16) requiere aproximadamente 90-95 GB de VRAM. Con cuantizacion de 4 bits puede reducirse a unos 25-30 GB, aunque no se documentan cuantizaciones oficiales del adaptador.
- GPU recomendadas: el autor entreno en 2x NVIDIA H100 80GB. Para inferencia en precision completa se recomienda A100 80GB, H100 80GB o multiples GPU. Con cuantizacion 4-bit podria caber en una RTX 4090 24GB o A6000 48GB, aunque no esta verificado en la informacion disponible.
- Cabe en GPU de consumo: solo con cuantizacion agresiva (4-bit o inferior) y posiblemente con offloading a CPU; el adaptador en si ocupa 0,2 GB, pero el modelo base es el que determina los requisitos.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card, con merge_and_unload para fusionar el adaptador), vLLM, TGI y llama.cpp son opciones tecnicas para el modelo base, aunque no se documenta compatibilidad explicita del adaptador con todas ellas. Ollama no esta documentado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaption AI Hallucination Audit Data (VeriGuard AI) | 46,7B (base) + LoRA | no disponible | Auditoria de alucinaciones y falacias logicas | other | Hugging Face |
| Mixtral-8x7B-Instruct-v0.1 (base) | 46,7B (12,9B activos) | 32.768 tokens (segun documentacion del modelo base) | Asistente general | Apache 2.0 | Hugging Face, amplia disponibilidad |
| Qwen3.5-2B + LoRA (v1 del mismo autor) | 2B aprox. | no disponible | Auditoria de alucinaciones | no disponible | no disponible |

No se dispone de comparaciones con otros auditores de alucinaciones especializados en la informacion proporcionada. La comparativa se limita al modelo base y a la version previa del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se realizo unicamente en ingles y con una distribucion de dominios muy desequilibrada (43% "other"), lo que puede degradar el rendimiento en dominios poco representados como matematicas, medicina o gobernanza (1% cada uno).
- Riesgo de alucinacion: el modelo es un auditor, pero sigue siendo un LLM y puede producir veredictos incorrectos, especialmente en afirmaciones fuera de su distribucion de entrenamiento o en areas con baja representacion en los datos.
- Limitaciones de idioma: solo soporta ingles segun la model card; su uso en castellano no esta validado.
- Limitaciones de contexto: no se documenta la longitud de contexto efectiva del adaptador; se hereda del modelo base, pero no se confirma en la ficha.
- Restricciones de licencia: la licencia es "other", lo que exige revisar los terminos del autor y del modelo base (Mixtral-8x7B-Instruct-v0.1 usa Apache 2.0) antes de cualquier uso comercial. No se especifican restricciones adicionales en la informacion disponible.
- Caveat para produccion: los win rates reportados (89% vs 11%, 84% en general) son evaluaciones internas del autor sin comparacion con benchmarks estandar ni con auditores de referencia; deben interpretarse con cautela.
- El adaptador requiere fusionarse con el modelo base para inferencia eficiente; el uso directo con PeftModel sin merge es mas lento.
- No se documenta soporte de tool calling ni comportamiento agentico, lo que limita su integracion en pipelines automatizados complejos sin capas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yogeshncoder/adaption_ai_hallucination_audit_data_
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Adaption Labs: https://adaptionlabs.ai
- Aplicacion web interactiva VeriGuard AI Enterprise: https://adaptionlabs.app
- Dashboard de evaluacion: https://adaptionlabs.app
