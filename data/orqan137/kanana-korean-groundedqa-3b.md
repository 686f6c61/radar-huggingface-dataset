# orqan137/Kanana-Korean-GroundedQA-3B

## Resumen

Kanana-Korean-GroundedQA-3B es un modelo generativo especializado en question answering con anclaje documental (grounded QA) en coreano, desarrollado por el usuario orqan137 como lanzamiento comunitario independiente. Se construye sobre el modelo base kakaocorp/kanana-2-3b-instruct mediante un ajuste LoRA de 54.001.664 parametros entrenados en las 32 capas del transformer, posteriormente fusionados en pesos BF16 autonomos. El resultado es un modelo de aproximadamente 3.000 millones de parametros que recibe un pasaje en coreano y una pregunta sobre ese pasaje, y devuelve una respuesta estructurada en JSON con la forma `{"answer": "span literal"}` o `{"answer": null}` cuando la respuesta no esta respaldada por el texto.

La propuesta resuelve un problema concreto de produccion: forzar al modelo a extraer un fragmento literal del documento fuente o abstenerse explicitamente, en lugar de generar texto libre potencialmente alucinado. El modelo no realiza recuperacion (retrieval): la aplicacion debe proporcionar el documento. Esta disenado para integrarse en pipelines de extraccion de citas, actas de reunion, comparacion de documentos y verificacion de afirmaciones, con una salida JSON validable por codigo.

Es relevante porque combina un modelo base coreano moderno (familia Kanana 2, arquitectura Qwen3) con un contrato de salida estricto y reproducible, publicado junto con codigo de entrenamiento, evaluacion, CLI y un SDK ligero. El autor reporta un Character ROUGE-W de 83,4072 sobre la validacion publica de KLUE MRC, aunque la metrica figura como no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM), modelo base kanana-2-3b-instruct con LoRA fusionado |
| Parametros totales | Aproximadamente 3.000 millones (modelo base de 3B; 54.001.664 parametros LoRA entrenados y fusionados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el autor no documenta cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | Coreano (ko) |
| Licencia | kanana-open-license (licencia "other" con nombre propio; enlace a LICENSE en el repositorio) |
| Formato de pesos | safetensors (BF16, pesos fusionados standalone) |

## Arquitectura y entrenamiento

El modelo parte de kakaocorp/kanana-2-3b-instruct, un modelo de la familia Kanana 2 de Kakao que utiliza la arquitectura Qwen3 (clase `Qwen3ForCausalLM` estandar de transformers, sin codigo de modelo personalizado). Sobre esa base se entreno un adaptador LoRA de 54.001.664 parametros distribuido en las 32 capas del transformer, que despues se fusiono en los pesos BF16 para producir un checkpoint autonomo cargable con `AutoModelForCausalLM`. El ajuste se realizo con el dataset klue/klue, concretamente sobre la tarea de Machine Reading Comprehension (MRC) en su particion de validacion publica, y se orienta a un contrato de salida JSON estricto con extraccion de span literal o absteccion.

La innovacion principal no es arquitectonica sino de contrato: el modelo se entrena para responder exclusivamente con un fragmento literal del contexto proporcionado o con `null` si la respuesta no esta respaldada. El autor advierte explicitamente que la validacion debe comprobar que el texto citado aparece en la fuente, y que una coincidencia literal no garantiza por si sola la correccion. No se documentan en la informacion disponible datos sobre numero total de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni tecnicas de decodificacion especulativa o attention lineal.

## Capacidades

- Question answering anclado a documento en coreano: recibe un pasaje y una pregunta, y devuelve un span literal del pasaje o una absteccion.
- Salida estructurada en JSON con el esquema `{"answer": "..."}` o `{"answer": null}`, pensada para validacion programatica.
- Absteccion controlada: el modelo puede declarar que la respuesta no esta respaldada por el contexto en lugar de inventarla.
- Generacion de texto en coreano dentro del dominio de QA documental.
- Integracion como herramienta (tool) en agentes y aplicaciones web mediante el SDK `or137` incluido en el repositorio, con `tool.schema`, `tool.invoke` y `await tool.ainvoke`.
- Modo de chat sin etiquetas think: la plantilla de chat original y el prompt de evaluacion estan en `tasks.py`.
- No se documentan capacidades de vision, audio, codigo, matematicas avanzadas ni tool calling generico fuera del contrato de QA.

## Casos de uso

- Extraccion de citas para actas de reunion: dado el texto de una transcripcion o documento, el modelo devuelve el fragmento literal que responde a preguntas como "que se decidio sobre el presupuesto", permitiendo construir actas con citas verificables.
- Comparacion de documentos: se pregunta por diferencias o cambios entre dos versiones de un texto y el modelo extrae los spans relevantes de cada uno, con absteccion cuando la informacion no aparece.
- Verificacion de afirmaciones (fact-checking) sobre una fuente: la aplicacion pasa el documento y la afirmacion como pregunta, y el modelo devuelve el span que la respalda o `null` si no hay evidencia, lo que permite marcar afirmaciones no soportadas.
- Atencion al cliente sobre base de conocimiento: con el articulo o la politica proporcionada como contexto, el modelo responde preguntas frecuentes extrayendo el fragmento exacto, reduciendo el riesgo de respuestas inventadas.
- Extraccion de campos en formularios y contratos: preguntas del tipo "cual es la fecha de vencimiento" sobre un contrato devuelven el span literal correspondiente, util para pipelines de extraccion estructurada.
- Asistente de busqueda documental interna: integrado como tool en un agente, el modelo responde sobre el pasaje recuperado por el sistema de busqueda, que es quien aporta el contexto.
- Generacion de guiones o copy a partir de material revisado: segun la model card, el flujo de agent skills permite extraer citas para actas y comparaciones y despues convertir el material revisado en copy o guion de video.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Grounded QA | KLUE MRC public validation (split validation) | Character ROUGE-W (referencia KLUE, generacion JSON) | 83,4072 | No |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 6,4 GB y los pesos se publican en BF16, lo que orienta a un consumo de memoria del orden de varios GB, pero el autor no documenta cifras de VRAM.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible; el autor no confirma compatibilidad con GPU consumer concretas.
- Opciones de despliegue: inferencia local con transformers (`AutoModelForCausalLM`) y el CLI `run.py` incluido; el repositorio declara compatibilidad con text-generation-inference y endpoints compatibles. El quick start documentado usa un lock de dependencias para CPU en Linux x86-64 con Python 3.12.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-Korean-GroundedQA-3B | ~3B (LoRA fusionado sobre Kanana 2 3B) | No disponible | Character ROUGE-W 83,4072 en KLUE MRC validation (no verificado) | kanana-open-license | Hugging Face, pesos safetensors BF16 |
| kakaocorp/kanana-2-3b-instruct (modelo base) | ~3B | No disponible | No disponible | Licencia Kanana (no detallada en la informacion) | Hugging Face |
| Kanana-Korean-RequestJSON-3B (mismo autor) | ~3B | No disponible | No disponible | kanana-open-license | Hugging Face |
| Kanana-Korean-News-3B (mismo autor) | ~3B | No disponible | No disponible | kanana-open-license | Hugging Face |
| Kanana-Korean-NLI-3B (mismo autor) | ~3B | No disponible | No disponible | kanana-open-license | Hugging Face |

Los tres modelos hermanos del mismo autor (RequestJSON, News y NLI) comparten base y licencia, y se diferencian por la tarea especializada. No se dispone de datos comparativos de rendimiento frente a alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta analisis de sesgos.
- Riesgo de alucinacion: el modelo puede producir respuestas no soportadas por el contexto; el autor advierte que "unsupported answers remain possible" y que una coincidencia literal del span no garantiza correccion. La validacion debe comprobar que el texto citado aparece en la fuente.
- Alcance limitado: es un modelo de QA sobre pasaje, sin indice de busqueda ni verificacion de hechos en vivo; la recuperacion del documento es responsabilidad de la aplicacion.
- Limitacion de idioma: solo coreano (ko); no se documenta soporte multilingue.
- Restricciones de licencia: licencia kanana-open-license ("other"); deben revisarse los terminos del archivo LICENSE antes de uso comercial.
- Dependencias: el stack de reproduccion de benchmarks tiene avisos de seguridad conocidos en dependencias upstream y no es una base de despliegue endurecida; el autor recomienda entorno aislado y no cargar repositorios, codigo Python, pickle o artefactos PT2 no confiables.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar pasajes largos sin validacion previa.
- Entorno de ejecucion del quick start: el lock de CPU esta fijado a Linux x86-64 y Python 3.12.
- Metrica no verificada: el unico resultado de benchmark declarado figura como no verificado en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Modelo hermano Request JSON: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B
- Modelo hermano News Topics: https://huggingface.co/orqan137/Kanana-Korean-News-3B
- Modelo hermano Text Inference (NLI): https://huggingface.co/orqan137/Kanana-Korean-NLI-3B
- Agent skills: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B/blob/main/skills/README.md
- README en coreano: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B/blob/main/README_KO.md
- Guia de integracion del SDK: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B/blob/main/sdk/README.md
- Seguridad: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B/blob/main/SECURITY.md
- Contribucion: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B/blob/main/CONTRIBUTING.md
- Licencia: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B/blob/main/LICENSE
- Ejemplos de salida grabados: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B/blob/main/examples/outputs.json
- Visor de ejemplos: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B/blob/main/examples/viewer.html
- Definiciones de tareas y prompt de evaluacion: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B/blob/main/tasks.py
- Requisitos de reproduccion: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B/blob/main/requirements.txt
