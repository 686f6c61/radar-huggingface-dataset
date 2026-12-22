# orqan137/Kanana-Korean-GroundedQA-3B

## Resumen

Kanana-Korean-GroundedQA-3B es un modelo generativo especializado en respuesta a preguntas con fundamento documental (grounded QA) en coreano, desarrollado por el usuario orqan137 como lanzamiento comunitario independiente. Se construye sobre el modelo base kakaocorp/kanana-2-3b-instruct (familia Kanana 2 de Kakao, con arquitectura tipo Qwen3) mediante un ajuste LoRA de 54.001.664 parametros entrenados en las 32 capas del transformer, posteriormente fusionado en pesos BF16 independientes.

El modelo resuelve una tarea acotada: dado un pasaje en coreano y una pregunta sobre ese pasaje, devuelve una respuesta estructurada en JSON como `{"answer": "span del texto fuente"}` o `{"answer": null}` cuando la respuesta no esta respaldada por el documento. No realiza recuperacion ni verificacion de hechos en vivo; la aplicacion debe proporcionar el contexto. Su relevancia radica en que ofrece una salida estructurada y verificable para pipelines de QA documental en coreano, con un formato de contrato claro y sin necesidad de codigo de modelo personalizado (se carga con `AutoModelForCausalLM`).

El modelo se distribuye con pesos fusionados, tokenizador, CLI, definiciones de tarea, ejemplos grabados y codigo de entrenamiento/evaluacion. Su licencia es la kanana-open-license, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (`Qwen3ForCausalLM`), ajustada con LoRA y fusionada |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Coreano (ko) |
| Licencia | kanana-open-license (licencia "other" heredada de Kanana) |
| Formato de pesos | safetensors (BF16 fusionado), libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de kakaocorp/kanana-2-3b-instruct, un transformer de la familia Qwen3, y aplica un ajuste LoRA que entrena 54.001.664 parametros distribuidos en las 32 capas del transformer. Tras el entrenamiento, los adaptadores se fusionan en pesos BF16 independientes, de modo que el artefacto final se carga directamente con `AutoModelForCausalLM` sin adaptador separado ni codigo de modelo personalizado.

El entrenamiento se orienta a la tarea de grounded QA sobre el dataset klue/klue (seccion MRC, validacion publica). El prompt de evaluacion y la plantilla de chat sin modo think se documentan en `tasks.py` del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo genera salidas JSON estructuradas y admite abstenerse con `{"answer": null}` cuando la respuesta no esta respaldada por el pasaje.

## Capacidades

- Generacion de texto en coreano orientada a respuesta de preguntas sobre un pasaje proporcionado.
- Salida estructurada en JSON con un contrato fijo: `{"answer": "span"}` o `{"answer": null}`.
- Abtencion controlada cuando la respuesta no esta respaldada por el contexto suministrado.
- Extraccion de citas textuales del documento fuente para actas de reunion y comparacion de documentos.
- Integracion como herramienta (tool) en agentes y aplicaciones web mediante el paquete SDK `or137` (`Tool`, `invoke`, `ainvoke`).
- Compatibilidad con el pipeline de text-generation de transformers y con text-generation-inference.
- No dispone de busqueda, indice de recuperacion ni verificacion de hechos en vivo: la aplicacion debe aportar el documento.
- Capacidades multilingues limitadas al coreano.
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido.

## Casos de uso

- Atencion al cliente automatizada sobre documentacion: el modelo responde preguntas de usuarios a partir de un pasaje de politicas o FAQ en coreano, devolviendo la cita exacta del texto fuente para que el sistema pueda mostrar la evidencia.
- Extraccion de citas para actas de reunion: a partir de transcripciones o notas, el modelo localiza el fragmento que responde a una pregunta concreta, facilitando la redaccion de resumenes verificables.
- Comparacion de documentos: se le suministran pasajes de dos versiones de un contrato o politica y preguntas sobre diferencias, devolviendo spans textuales que el revisor puede contrastar.
- Generacion de guiones o copys a partir de material revisado: el modelo extrae fragmentos respaldados que luego alimentan una etapa posterior de redaccion o produccion de video.
- Pipelines de QA documental en coreano: integrado como herramienta en un agente mediante el SDK `or137`, el modelo responde sobre el contexto que el orquestador recupera y devuelve JSON validable.
- Validacion de contratos de salida en produccion: al devolver JSON estricto con `answer` o `null`, el sistema puede validar la estructura y comprobar que la cita aparece en la fuente antes de aceptar la respuesta.
- Moderacion o revision de contenido documental: el modelo señala cuando una pregunta no puede responderse con el pasaje disponible, evitando respuestas inventadas en flujos sensibles.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Grounded QA | KLUE MRC public validation (split validation) | Character ROUGE-W (referencia KLUE, generacion JSON) | 83,4072 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parametros no esta confirmado y no se infiere del tamano del repo (6,4 GB). Los pesos se publican en BF16.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), text-generation-inference (tag `text-generation-inference`), CLI incluida (`run.py`) y SDK `or137` para agentes y aplicaciones web. El repositorio incluye un lock de dependencias para CPU en Linux x86-64 con Python 3.12.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-Korean-GroundedQA-3B | No disponible (base 3B) | No disponible | ROUGE-W 83,4072 en KLUE MRC val | kanana-open-license | Hugging Face (orqan137) |
| kakaocorp/kanana-2-3b-instruct (modelo base) | 3B (segun nombre) | No disponible | No disponible en la informacion | kanana-open-license | Hugging Face (kakaocorp) |
| Kanana-Korean-RequestJSON-3B (orqan137) | No disponible | No disponible | No disponible | kanana-open-license | Hugging Face (orqan137) |
| Kanana-Korean-NLI-3B (orqan137) | No disponible | No disponible | No disponible | kanana-open-license | Hugging Face (orqan137) |

Los modelos hermanos de orqan137 (RequestJSON, News, NLI) comparten base y licencia, pero no se dispone de datos comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el propio autor advierte que las respuestas no respaldadas siguen siendo posibles; una coincidencia literal de la cita no garantiza por si sola la correccion.
- Alcance limitado: es un modelo de QA sobre pasaje, sin indice de busqueda ni verificacion de hechos en vivo; la aplicacion debe aportar el documento.
- Idioma: solo coreano; no se documenta soporte para otros idiomas.
- Restricciones de licencia: kanana-open-license (licencia "other"); revisar el archivo LICENSE antes de uso comercial.
- Dependencias: el stack de reproduccion de benchmarks tiene avisos de seguridad conocidos en dependencias upstream y no es una base de despliegue endurecida; se recomienda entorno aislado y no cargar repositorios, codigo Python, pickle o artefactos PT2 no confiables.
- Validacion: el CLI imprime `raw_output` y `parsed_output`; debe conservarse `raw_output` para validacion, ya que el parseo por si solo no constituye validacion.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio.
- La salida JSON debe validarse y comprobarse que la cita aparece en la fuente antes de usarla en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Perfil del autor: https://huggingface.co/orqan137
- Modelo hermano Request JSON: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B
- Modelo hermano News Topics: https://huggingface.co/orqan137/Kanana-Korean-News-3B
- Modelo hermano Text Inference (NLI): https://huggingface.co/orqan137/Kanana-Korean-NLI-3B
- Agent decisions: https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions
- Agent skills: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B/blob/main/skills/README.md
- README en coreano: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B/blob/main/README_KO.md
- Guia de integracion SDK: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B/blob/main/sdk/README.md
- Seguridad: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B/blob/main/SECURITY.md
- Contribucion: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B/blob/main/CONTRIBUTING.md
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
