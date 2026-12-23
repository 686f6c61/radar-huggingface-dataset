# pkaniska3000/normspec-4b-lora

## Resumen

NormSpec-4B-LoRA es un adaptador PEFT LoRA (r=16, lora_alpha=32) sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario pkaniska3000 y entrenado con Adaption AutoScientist. Su tarea es especializada y muy concreta: extraer requisitos normativos de los RFC 2119 y RFC 8174 en formato JSON estricto y literal a partir de parrafos en RFCXML v3, sin recurrir a decodificacion con restricciones gramaticales.

El adaptador pesa aproximadamente 0,1 GB y todos sus 256 tensores LoRA han sido remapeados desde el prefijo VLM original (`base_model.model.model.language_model.layers.*`) al prefijo estandar (`base_model.model.model.layers.*`), con paridad verificada de 20/20 salidas exactas en decodificacion greedy frente a los pesos fusionados. La relevancia actual reside en que demuestra que un modelo de 4B con un adaptador pequeno puede superar de forma significativa a su modelo base en una tarea de extraccion estructurada, y competir en fiabilidad de formato con modelos hospedados de cientos de miles de millones de parametros bajo un presupuesto fijo de tokens de salida.

La licencia es Apache-2.0 y el idioma declarado es ingles. Existe tambien una version con pesos fusionados (`pkaniska3000/normspec-4b`), un espejo en Kaggle y un conjunto de evaluacion held-out publicado por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador de 0,1 GB; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA, r=16, lora_alpha=32) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. El adaptador fue producido por la ejecucion `a8ec5bd9-16fb-4a8c-ad71-25d03dc71791` de Adaption AutoScientist. La model card indica que los 256 tensores LoRA fueron exportados originalmente desde un wrapper VLM con prefijos `base_model.model.model.language_model.layers.*` y con `togethercomputer/Qwen3.5-4B` como modelo base en `adapter_config.json`; en este repositorio se han remapeado a `base_model.model.model.layers.*` con `base_model_name_or_path: "Qwen/Qwen3.5-4B"`. La verificacion reportada incluye cero claves faltantes o inesperadas, diferencia de pesos no nula frente al modelo base y paridad exacta de 20/20 en salidas greedy contra el modelo fusionado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de entrenamiento ni el uso de RLHF o DPO. El conjunto de datos asociado en la model card es `pkaniska3000/normspec-rfc-eval`, que corresponde a la evaluacion held-out (120 parrafos de RFCXML v3 de las familias RFC 9000, 9110, 9421 y 9449, anotados por LLM y auditados por humanos con 13 filas limite). La innovacion tecnica destacable no es arquitectonica sino de ingenieria de adaptacion: el remapeo de claves LoRA para hacer compatible el adaptador con el modelo base estandar y la verificacion de paridad funcional. La model card menciona el uso con `enable_thinking=False` en el ejemplo de carga con `peft`.

## Capacidades

- Extraccion de requisitos normativos RFC 2119 / RFC 8174 desde parrafos RFCXML v3 en JSON estricto y literal, con los campos `quote`, `modality`, `actor`, `condition` y `action`.
- Generacion de JSON valido sin decodificacion con restricciones gramaticales: 120/120 salidas JSON validas en el conjunto held-out.
- Manejo de clausulas multiples y de deteccion de condiciones dentro de una misma clausula.
- Distincion de actor activo y pasivo (con valor nulo para actor pasivo).
- Capacidad de conversacion y generacion de texto heredada del modelo base Qwen3.5-4B (pipeline `text-generation`, etiquetas `conversational`).
- Capacidad de razonamiento interno del modelo base, aunque el ejemplo de carga recomienda `enable_thinking=False`.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo thinking especifico del adaptador.

## Casos de uso

- Auditoria automatizada de conformidad en implementaciones de protocolos de red: el modelo extrae las clausulas normativas de un RFC y permite comparar los requisitos MUST/SHOULD/MAY con la implementacion, generando un informe estructurado en JSON.
- Construccion de bases de conocimiento de estandares IETF: extraer requisitos de cientos de RFCXML v3 y almacenarlos en un indice consultable por modalidad, actor y condicion.
- Generacion de pruebas de conformidad: a partir de cada requisito extraido (`quote`, `actor`, `action`), derivar casos de prueba o aserciones verificables en pipelines de certificacion.
- Revision de cambios entre versiones de un RFC: extraer los requisitos de dos versiones y comparar los JSON para detectar requisitos anadidos, modificados o eliminados.
- Integracion en pipelines de documentacion tecnica: procesar documentos RFCXML v3 en un flujo CI/CD y validar que toda clausula normativa esta identificada y clasificada correctamente.
- Asistencia a redaccion de especificaciones: comprobar que un borrador RFCXML usa correctamente las palabras clave RFC 2119 / RFC 8174 y que cada una tiene actor, condicion y accion explicitos.
- Extraccion de requisitos en entornos con presupuesto de computo limitado: al ser un adaptador de 4B, puede ejecutarse en GPU de consumo, a diferencia de modelos hospedados de cientos de miles de millones de parametros.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a un conjunto held-out de 120 parrafos RFCXML v3 de cuatro familias RFC (9000, 9110, 9421, 9449), con decodificacion greedy, sin restricciones gramaticales y 2.000 remuestreos bootstrap pareados. La comparacion frente a Qwen/Qwen3.5-4B base y frente a qwen3.5-397B con un limite de 6.144 tokens de salida es la siguiente:

| Metrica | Qwen3.5-4B base | NormSpec-4B | qwen3.5-397B (limite 6.144) |
|---|---|---|---|
| Span Strict F1 | 33,7 | 86,7 (+53,0) | 74,2 |
| Clause F1 | 49,1 | 96,6 (+47,6) | 83,3 |
| JSON valido sin restricciones | 88,3 % | 100,0 % (120/120) | 87,5 % |
| Hard-Negative FPR | 0,0 % | 6,7 % (3/45) | 0,0 % |
| Active Actor F1 | no disponible | 92,7 | 70,3 |
| Passive Actor Null | no disponible | 52,4 % | 19,1 % |
| Condition Detection F1 | no disponible | 68,0 | 73,9 |

Las mejoras frente al modelo base tienen intervalos de confianza bootstrap al 95 % que excluyen cero en todos los slices: Action Strict +55,5, Active Actor +52,6, Passive Actor Null +52,4, Condition Det +49,1, Non-Null Condition Token F1 +61,5, Multi-Clause +41,7. El coste es un aumento de falsos positivos en negativos duros (trampas en minusculas) del 0,0 % al 6,7 %. Frente a qwen3.5-397B, el modelo de 4B elimina el agotamiento del presupuesto de razonamiento (100,0 % frente a 87,5 % de JSON valido; los 15 fallos del modelo de 397B emitieron salida vacia tras consumir 6.144 tokens de razonamiento interno). Condicionado a las 105/120 filas con JSON valido del modelo de 397B, este alcanza 97,4 de Clause F1 y 86,7 de Span Strict F1, comparable a NormSpec-4B.

La model card tambien compara con una linea base determinista de regex mas division de clausulas, que obtiene 99,0 de Clause F1, superior a NormSpec-4B en esa metrica. La informacion sobre esa comparativa esta truncada en la documentacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El adaptador pesa 0,1 GB y se suma a los pesos del modelo base Qwen3.5-4B, cuyo requisito de VRAM depende de la precision y de la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no se confirma explicitamente, aunque el modelo base es de 4B y el adaptador es de 0,1 GB.
- Opciones de despliegue: carga con `peft` y `transformers` (`PeftModel.from_pretrained` sobre `AutoModelForCausalLM`, con `torch_dtype=torch.float16` y `device_map="auto"` en el ejemplo de la model card). Tambien existe una interfaz en vivo en `normspec-4b.adaptionlabs.app` y pesos fusionados en `pkaniska3000/normspec-4b`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NormSpec-4B-LoRA | 4B base + LoRA r=16 | no disponible | Span Strict F1 86,7; Clause F1 96,6; JSON valido 100 % | Apache-2.0 | Hugging Face, Kaggle, interfaz en vivo |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Span Strict F1 33,7; Clause F1 49,1; JSON valido 88,3 % | no disponible en la informacion | Hugging Face |
| qwen3.5-397B | 397B | no disponible | Span Strict F1 74,2; Clause F1 83,3; JSON valido 87,5 % (limite 6.144 tokens) | no disponible en la informacion | hospedado |
| Regex + division de clausulas | no aplica | no aplica | Clause F1 99,0 | no aplica | heuristica local |

## Limitaciones y advertencias

- Tasa de falsos positivos del 6,7 % en negativos duros (3/45 trampas en minusculas), frente al 0,0 % del modelo base y del modelo de 397B.
- Deteccion de condiciones inferior a qwen3.5-397B (Condition Detection F1 68,0 frente a 73,9), aunque la diferencia no es concluyente con el intervalo de confianza disponible.
- La linea base de regex obtiene mejor Clause F1 (99,0) que el modelo, por lo que en escenarios donde las palabras clave RFC 8174 en mayusculas son explicitas, una heuristica puede ser preferible o complementaria.
- El adaptador esta especializado en una unica tarea y dominio (RFCXML v3, RFC 2119 / RFC 8174); su comportamiento fuera de ese dominio no esta documentado.
- Idioma declarado: solo ingles. No hay informacion sobre rendimiento en otros idiomas.
- El modelo base Qwen3.5-4B puede emitir razonamiento interno; la model card recomienda `enable_thinking=False` en el ejemplo de carga, pero no se documentan los efectos de no hacerlo.
- La evaluacion se realizo sobre 120 parrafos de cuatro familias RFC, con anotacion por LLM y auditoria humana de 13 filas limite; el tamano de muestra es reducido.
- La licencia Apache-2.0 del adaptador no garantiza por si sola los terminos del modelo base Qwen/Qwen3.5-4B, cuya licencia no se detalla en la informacion proporcionada.
- No se dispone de datos sobre sesgos, alucinacion fuera de dominio ni comportamiento en produccion a escala.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/pkaniska3000/normspec-4b-lora
- Pesos fusionados: https://huggingface.co/pkaniska3000/normspec-4b
- Conjunto de evaluacion held-out: https://huggingface.co/datasets/pkaniska3000/normspec-rfc-eval
- Interfaz en vivo: https://normspec-4b.adaptionlabs.app
- Espejo en Kaggle: https://www.kaggle.com/models/kaniskapraba007/normspec-4b
- Repositorio GitHub: https://github.com/kaniska-praba007/normspec-4b
- Figura comparativa: https://raw.githubusercontent.com/kaniska-praba007/normspec-4b/main/docs/figures/headline_comparison.png
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
