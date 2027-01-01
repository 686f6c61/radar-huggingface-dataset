# NerdManLLC/agentic-workflow-router-v1

## Resumen

`agentic-workflow-router-v1` es un clasificador de texto de cinco clases desarrollado por NerdMan LLC (West Allis, Wisconsin) y publicado bajo licencia Apache-2.0. Se trata de un ajuste fino de `distilbert/distilbert-base-uncased` que, dada una peticion empresarial en ingles, predice cual de cinco patrones de arquitectura de IA es el mas adecuado: RAG sobre base de conocimiento, orquestacion agentica con herramientas, automatizacion determinista de flujos, modelo especialista ajustado o flujo con aprobacion humana.

El modelo resuelve un problema de triaje: en lugar de enviar cualquier solicitud a un agente autonomo costoso, clasifica la peticion en milisegundos y en CPU, actuando como primera etapa de un pipeline de diseno de soluciones o de formularios de admision. Con 66.957.317 parametros y un repositorio de 0,3 GB, es lo bastante pequeno para ejecutarse en hardware convencional sin GPU.

Su relevancia actual radica en que sirve como capa de enrutado previa a sistemas agenticos, reduciendo coste y latencia al derivar cada peticion a la arquitectura adecuada. El autor reporta una precision de 0,9821 y un macro-F1 de 0,9826 sobre un conjunto de test reservado de 56 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, ajuste fino de `distilbert-base-uncased`) |
| Parametros totales | 66.957.317 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (base DistilBERT: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT, un transformer encoder de 66 millones de parametros obtenido por destilacion de BERT-base, y se ajusta para clasificacion de texto con etiqueta unica entre cinco clases. La salida es una distribucion de probabilidad sobre las etiquetas `rag_knowledge_base`, `agentic_tool_use`, `workflow_automation`, `fine_tuned_specialist` y `human_in_the_loop`.

El ajuste fino se realizo sobre el dataset `NerdManLLC/enterprise-agentic-eval-suite`. El checkpoint seleccionado corresponde a la epoca 4 de 6, elegido por macro-F1 de validacion. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; al tratarse de un clasificador, no se documentan etapas de alineacion por preferencias.

## Capacidades

- Clasificacion de texto en ingles con etiqueta unica entre cinco patrones de arquitectura de IA empresarial.
- Enrutado de peticiones de negocio hacia RAG, orquestacion agentica, automatizacion determinista, especialista ajustado o flujo con aprobacion humana.
- Inferencia en CPU con latencia de milisegundos, adecuada como etapa de triaje en pipelines.
- Integracion con la libreria `transformers` y con Text Embeddings Inference (etiqueta `text-embeddings-inference`), ademas de compatibilidad con endpoints.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es exclusivamente un clasificador.
- Capacidades multilingues: no disponibles; solo ingles.

## Casos de uso

- Triaje en formularios de admision de proyectos de IA: el modelo clasifica cada solicitud entrante y la deriva a la arquitectura adecuada antes de asignar recursos de diseno o desarrollo.
- Talleres de estrategia de IA: durante una sesion, se introducen peticiones de clientes y el modelo sugiere de forma inmediata el patron recomendado, acelerando la fase de descubrimiento.
- Pre-filtrado en pipelines de soluciones: como primera etapa, evita que peticiones simples de consulta documental entren en un agente autonomo, reduciendo coste por peticion.
- Deteccion de necesidad de aprobacion humana: identifica solicitudes de alto riesgo (legal, financiero, RR. HH., medico) y las enruta a un flujo con firma obligatoria antes de ejecutar acciones.
- Clasificacion de alto volumen en CPU: al ejecutarse sin GPU, permite procesar lotes grandes de peticiones en servidores convencionales para inventariar y etiquetar solicitudes historicas.
- Seleccion de automatizacion determinista: distingue peticiones de ETL programado o reglas fijas (por ejemplo, exportar oportunidades de CRM a CSV y subirlas por SFTP) de las que requieren razonamiento agentico.
- Enrutado previo a sistemas RAG: detecta consultas sobre politicas o manuales que deben responderse con recuperacion documental y cita de fuente.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre un conjunto de test estrictamente reservado (56 ejemplos, nunca usados en entrenamiento ni seleccion):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9821 (55/56) |
| Macro-F1 | 0,9826 |

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| `rag_knowledge_base` | 1,0000 | 0,9167 | 0,9565 | 12 |
| `agentic_tool_use` | 1,0000 | 1,0000 | 1,0000 | 11 |
| `workflow_automation` | 1,0000 | 1,0000 | 1,0000 | 11 |
| `fine_tuned_specialist` | 0,9167 | 1,0000 | 0,9565 | 11 |
| `human_in_the_loop` | 1,0000 | 1,0000 | 1,0000 | 11 |

El unico error de test fue una peticion de estilo RAG ("una herramienta que responda que dice nuestro SLA sobre creditos de uptime usando los documentos firmados del SLA") clasificada como `fine_tuned_specialist`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; con ~67 millones de parametros en precision completa ocupa aproximadamente 0,27 GB de pesos, por lo que cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: innecesarias; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobrada y no aporta ventaja significativa frente a CPU para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: `transformers` (pipeline de `text-classification`), Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints compatibles; no se documentan soportes especificos de vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: el autor indica latencia de milisegundos en CPU; no se proporcionan cifras concretas de throughput.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para establecer una comparativa numerica. Como referencia estructural:

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| `NerdManLLC/agentic-workflow-router-v1` | 66,96 M | no disponible (base 512 tokens) | Clasificacion 5 clases, enrutado de arquitecturas | Apache-2.0 |
| `distilbert/distilbert-base-uncased` (base) | 66,96 M | 512 tokens | Modelo base encoder, sin ajuste de tarea | Apache-2.0 |
| Otros clasificadores de enrutado de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La comparativa de rendimiento frente a alternativas especificas queda como no disponible al no existir datos publicados en la informacion suministrada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de BERT-base en ingles, hereda los sesgos del corpus de preentrenamiento.
- Riesgo de alusion: se trata de un clasificador, no de un generador; el riesgo principal es la clasificacion erronea entre categorias (por ejemplo, confundir una peticion RAG con un especialista ajustado, como ocurrio en el unico error de test).
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada en la ficha, aunque la base DistilBERT admite 512 tokens.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial con atribucion y aviso de cambios; sin restricciones adicionales documentadas.
- Caveats para produccion: el conjunto de test tiene solo 56 ejemplos, por lo que las metricas publicadas tienen alta varianza; conviene validar sobre datos propios antes de desplegar. El modelo solo cubre cinco patrones de arquitectura predefinidos y no debe usarse fuera de ese dominio de enrutado.

## Enlaces

- Hugging Face: https://huggingface.co/NerdManLLC/agentic-workflow-router-v1
- Dataset de evaluacion: https://huggingface.co/datasets/NerdManLLC/enterprise-agentic-eval-suite
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Demo (Agentic Workflow ROI Studio): https://huggingface.co/spaces/NerdManLLC/agentic-workflow-roi-studio
- Walkthrough educativo relacionado: https://huggingface.co/nerdmanai/ai-task-complexity-router-edu
- Sitio del autor: https://nerdmanai.com
- LinkedIn del autor: https://www.linkedin.com/in/anthony-horton-024689457/
