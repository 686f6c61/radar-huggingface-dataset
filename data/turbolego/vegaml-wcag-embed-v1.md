# Turbolego/vegaml-wcag-embed-v1

## Resumen

vegaml-wcag-embed-v1 es un modelo derivado de Qwen/Qwen3.5-0.8B al que se le ha aplicado una edicion de pesos en forma cerrada (closed-form weight editing) para inyectar una "skill" de decision sobre los 63 criterios de exito de WCAG 2.2, el estandar de accesibilidad web del W3C. Lo publica la organizacion Turbolego, que aloja modelos de decision no autorregresivos construidos con su herramienta vegaml y usa este modelo como demostracion tecnica de inyeccion de habilidades directamente en los pesos.

El modelo conserva la arquitectura y el tokenizador del Qwen3.5-0.8B original (familia qwen3_5_text, 752.393.024 parametros segun los pesos en safetensors) y solo modifica la matriz `down_proj` de la capa 23. El repositorio ocupa 1.5 GB e incluye, ademas de los pesos, un fichero `edit_metadata.json` que documenta la edicion aplicada.

La relevancia de esta ficha es acotada y conviene ser honestos: el propio autor reconoce en la model card que el modelo base ya alcanza un 95% de accuracy en preguntas sobre WCAG y que la edicion no mejora e incluso puede degradar el rendimiento en validacion. Es, por tanto, mas un experimento reproducible de edicion de pesos que un modelo listo para produccion en tareas de accesibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B (tag `qwen3_5_text`); edicion de pesos en `down_proj`, capa 23 |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Metodo de edicion | Closed-form weight editing (skill embedding) |
| Dominio de la skill | WCAG 2.2 (63 criterios de exito) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer de la familia Qwen3.5 con 752 millones de parametros. Sobre esa base no se realiza un fine-tuning clasico con descenso de gradiente, sino una edicion en forma cerrada de los pesos: se localiza la matriz `down_proj` de la capa 23 y se modifica directamente para codificar la habilidad de decision sobre WCAG 2.2. El autor describe el resultado como un "closed-form skill embedding", es decir, la skill queda escrita en los pesos en lugar de residir en un prompt o en un adaptador externo.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; el proceso no es un entrenamiento convencional, sino una edicion de pesos guiada por un "teacher" (vegaml). La model card indica que el teacher obtiene un 90% de accuracy en validacion, mientras que el modelo base sin editar ya logra un 95% en test, lo que sugiere que la edicion no aporta mejora neta en este caso concreto. La innovacion tecnica destacable es, precisamente, el metodo de edicion cerrada y su reproducibilidad (repositorio GitHub y metadatos de la edicion incluidos en el repo).

## Capacidades

- Generacion de texto y respuesta a preguntas sobre los 63 criterios de exito de WCAG 2.2, presumiblemente heredando las capacidades generales del Qwen3.5-0.8B base.
- Decision binaria o de clasificacion sobre si un criterio WCAG aplica o se cumple, segun el diseno de la skill.
- Razonamiento de un solo paso orientado a decisiones de accesibilidad; no hay evidencia de soporte de multi-step reasoning especifico.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente: no disponibles.
- Capacidades multilingues: no disponibles; los idiomas no se declaran.
- Capacidad especial: skill de accesibilidad WCAG 2.2 inyectada en pesos; demo con backend wasm disponible.

## Casos de uso

- Auditoria asistida de accesibilidad web: usar el modelo para clasificar si una pagina o componente cumple criterios WCAG 2.2 concretos, aprovechando la skill inyectada en la capa 23.
- Triaje de incidencias de accesibilidad: dado un listado de hallazgos, el modelo puede ayudar a mapearlos a los criterios de exito correspondientes y priorizar.
- Formacion y documentacion interna: generar explicaciones de criterios WCAG para equipos de desarrollo, siempre con revision humana dada la tasa de error.
- Prototipado de asistentes de accesibilidad: integrar el modelo en un chatbot de consulta sobre WCAG 2.2 para entornos de bajo recurso, dado su tamano reducido (752 M de parametros).
- Investigacion en edicion de pesos: servir como caso reproducible para estudiar si la inyeccion cerrada de skills mejora o no frente al modelo base; el propio autor documenta que no mejora.
- Despliegue en el navegador: la demo oficial usa backend wasm, lo que sugiere viabilidad de inferencia local en cliente para tareas de accesibilidad de baja latencia.
- Evaluacion comparativa de tecnicas de skill embedding: usar el par base/editado como control en experimentos de edicion de pesos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Question answering sobre criterios de exito WCAG 2.2 | wcag-63-questions (`turbolego/wcag-63-questions`) | accuracy | 0.95 |

La model card anade que el modelo base sin editar ya obtiene un 95% en test y que el teacher vegaml logra un 90% en validacion, por lo que la edicion no mejora el rendimiento y puede degradarlo. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,5 GB solo para pesos, mas overhead de activaciones y KV cache; con contexto corto cabe comodamente en GPUs de 4-6 GB.
- En cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF, no publicados oficialmente) el modelo cabria en GPUs consumer de 2-4 GB, aunque no hay cuantizaciones oficiales en el repo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegue en servidor, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, con holgura en fp16 en tarjetas de 8 GB o mas.
- Opciones de despliegue: transformers con safetensors; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible (no hay GGUF ni configuracion de servidor publicada). La demo oficial usa backend wasm.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vegaml-wcag-embed-v1 | 752 M | no disponible | Skill WCAG 2.2 por edicion de pesos | Apache-2.0 | Hugging Face (95 descargas) |
| Qwen/Qwen3.5-0.8B | ~0,8 B | no disponible | Modelo base generalista | segun Qwen3.5 (no confirmado aqui) | Hugging Face |
| Modelos de embeddings de accesibilidad especializados | no disponible | no disponible | Embeddings densos para recuperacion | no disponible | no disponible |

No se dispone de datos de benchmarks comparables de terceros en la informacion proporcionada; la unica comparacion directa posible es contra su propio modelo base, que segun el autor rinde igual o mejor (95% frente a la edicion, sin mejora demostrada).

## Limitaciones y advertencias

- La edicion no mejora al modelo base y puede degradar la validacion, segun reconoce el propio autor; no debe presentarse como una mejora de rendimiento.
- El resultado de accuracy 0.95 no esta verificado (`verified: false`) y procede de un dataset propio del autor (`turbolego/wcag-63-questions`), lo que limita su comparabilidad.
- No se declaran idiomas soportados; el uso en castellano no esta garantizado.
- No se especifica la longitud de contexto; no es seguro asumir ventanas largas.
- Riesgo de alucinacion inherente a un modelo de 752 M de parametros; en un dominio normativo como WCAG conviene revision humana.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B antes de redistribuir o desplegar en produccion.
- No hay cuantizaciones oficiales ni integracion confirmada con vLLM, llama.cpp u Ollama; el despliegue en produccion requeriria trabajo adicional.
- El modelo es un experimento de investigacion sobre edicion de pesos, no un producto de accesibilidad validado.

## Enlaces

- Hugging Face: https://huggingface.co/Turbolego/vegaml-wcag-embed-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio WCAG Skill: https://github.com/turbolego/wcag-skill
- Skill en ClawHub: https://clawhub.ai/turbolego/skills/wcag-skill
- Blog sobre decision skill: https://www.embedding.in/blog/a-decision-skill-written-into-the-weights
- Notebook Fast Edits Decision Model: https://www.kaggle.com/code/nandakishorconvai/fast-edits-decsion-model
- Repositorio del proyecto: https://github.com/turbolego/vegaml-wcag
- Demo: https://turbolego.github.io/vegaml-wcag/wcag-demo/?backend=wasm
