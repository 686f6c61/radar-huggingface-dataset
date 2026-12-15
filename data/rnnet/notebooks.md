# rnnet/notebooks

## Resumen

El repositorio `rnnet/notebooks` no contiene un modelo de lenguaje, sino un conjunto de cuadernos Jupyter (notebooks) que forman parte del Hugging Face Agents Course, el curso oficial de Hugging Face sobre construccion de agentes basados en modelos de lenguaje. El propietario del repositorio es el usuario `rnnet`, que actua como espejo o copia del repositorio original `agents-course/notebooks` mantenido por Hugging Face.

El contenido cubre las unidades 1 y 2 del curso (agentes con smolagents, LlamaIndex y LangGraph) y dos unidades bonus (ajuste fino supervisado de Gemma con funcion de llamada a herramientas y monitorizacion/evaluacion de agentes). No incluye pesos, tokenizador ni configuracion de inferencia; es material didactico y de referencia para desarrolladores que quieren aprender a implementar agentes.

Su relevancia radica en que sirve como punto de entrada practico al ecosistema de agentes de Hugging Face (smolagents, LlamaIndex, LangGraph) y muestra patrones concretos de tool calling, agentes de codigo, agentes multimodales y flujos multi-agente. La licencia es Apache 2.0, lo que permite reutilizar y adaptar el codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de notebooks, no un modelo) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (cuadernos `.ipynb` y un script `.py`) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. Se trata de un conjunto de 16 cuadernos Jupyter y un script Python organizados por unidades del Hugging Face Agents Course. Los cuadernos cubren, entre otros temas, una libreria de agente "dummy" (Unit 1), agentes de codigo, multi-agente, recuperacion, tool calling, vision y navegador web con smolagents (Unit 2.1), agentes, componentes, herramientas y workflows con LlamaIndex (Unit 2.2), y agentes y clasificacion de correo con LangGraph (Unit 2.3). Las unidades bonus incluyen ajuste fino supervisado (SFT) de Gemma con funcion de llamada a herramientas y monitorizacion y evaluacion de agentes.

No se dispone de informacion sobre datos de entrenamiento, proceso de RLHF/DPO ni innovaciones tecnicas propias, porque el repositorio no entrena ningun modelo. Las tecnicas que se muestran (tool calling, agentes de codigo, flujos multi-agente) son patrones de uso sobre modelos externos, no caracteristicas de un modelo concreto.

## Capacidades

- Cuadernos ejecutables en Jupyter para aprender a construir agentes con smolagents, LlamaIndex y LangGraph.
- Ejemplos de agentes de codigo, agentes de recuperacion (RAG) y agentes con tool calling.
- Ejemplos de agentes multimodales (vision) y de navegador web con vision.
- Ejemplos de flujos multi-agente y de clasificacion de correo con LangGraph.
- Unidad bonus sobre ajuste fino supervisado de Gemma con funcion de llamada a herramientas.
- Unidad bonus sobre monitorizacion y evaluacion de agentes.
- No es un modelo: no genera texto, codigo ni realiza inferencia por si mismo.

## Casos de uso

- Formacion de desarrolladores en agentes: los cuadernos permiten seguir el curso oficial de Hugging Face paso a paso, ejecutando cada ejemplo en local o en Colab para entender como se construye un agente desde cero.
- Prototipado rapido de agentes con smolagents: la unit 2.1 ofrece plantillas de agentes de codigo, multi-agente, recuperacion y tool calling que se pueden adaptar a un caso propio copiando el cuaderno.
- Implementacion de pipelines RAG: el cuaderno de retrieval agents y los de LlamaIndex (components, tools, workflows) sirven como base para montar un sistema de recuperacion aumentada sobre documentos propios.
- Orquestacion de flujos con LangGraph: los cuadernos de LangGraph (agent y mail sorting) muestran como modelar un grafo de estados para tareas como clasificacion y enrutado de correo.
- Agentes multimodales: los cuadernos de vision agents y vision web browser permiten experimentar con agentes que interpretan imagenes y navegan por la web.
- Evaluacion y monitorizacion de agentes en produccion: la unidad bonus 2 proporciona patrones para medir el comportamiento de un agente antes de desplegarlo.
- Ajuste fino de modelos pequenos: la unidad bonus 1 muestra como hacer SFT de Gemma para que emita llamadas a herramientas, util como referencia para adaptar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable, por lo que no hay metricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- No aplica para el repositorio en si: los cuadernos se ejecutan en un entorno Jupyter local o en la nube y no requieren GPU para abrirse.
- La ejecucion de los ejemplos que invocan modelos externos (por ejemplo, Gemma en la unidad bonus 1) depende del modelo que se cargue en cada cuaderno; no se especifica en la informacion disponible.
- Para los cuadernos de smolagents, LlamaIndex y LangGraph que llaman a APIs de modelos, basta con CPU y conexion a internet, salvo que se sustituyan por modelos locales.
- Opciones de despliegue: Jupyter Notebook, JupyterLab, Google Colab o entornos equivalentes. No se documentan opciones de servido tipo vLLM, llama.cpp u Ollama porque el repositorio no contiene pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, por lo que no procede compararlo con modelos de lenguaje. Como referencia de material didactico equivalente podria compararse con el repositorio original `agents-course/notebooks` de Hugging Face, del que este parece ser una copia, pero no se dispone de datos suficientes para una comparativa tecnica.

## Limitaciones y advertencias

- No es un modelo: no debe usarse como sustituto de un LLM en ninguna tarea de inferencia.
- El repositorio pertenece al usuario `rnnet`, no a Hugging Face; conviene verificar que el contenido coincide con el repositorio oficial `agents-course/notebooks` antes de confiar en el.
- El numero de descargas y likes es 0, lo que sugiere que es una copia poco difundida y sin mantenimiento comunitario.
- Los cuadernos pueden depender de versiones concretas de librerias (smolagents, LlamaIndex, LangGraph, transformers) que cambien con el tiempo; no se especifican versiones fijadas en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero no se ofrece garantia alguna sobre el contenido.
- No se dispone de informacion sobre idiomas, sesgos ni riesgos de alucinacion porque no hay modelo.
- Algunos cuadernos llaman a APIs externas o cargan modelos de terceros; el cumplimiento de sus licencias y terminos es responsabilidad del usuario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rnnet/notebooks
- Curso oficial Hugging Face Agents Course: https://huggingface.co/learn/agents-course/unit0/introduction
- Repositorio original de cuadernos del curso: https://huggingface.co/agents-course/notebooks
- Cuaderno Unit 1 (Dummy Agent Library): https://huggingface.co/agents-course/notebooks/blob/main/unit1/dummy_agent_library.ipynb
- Cuaderno Unit 2.1 smolagents (Code Agents): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/code_agents.ipynb
- Cuaderno Unit 2.1 smolagents (Multi-agent): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/multiagent_notebook.ipynb
- Cuaderno Unit 2.1 smolagents (Retrieval Agents): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/retrieval_agents.ipynb
- Cuaderno Unit 2.1 smolagents (Tool Calling Agents): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/tool_calling_agents.ipynb
- Cuaderno Unit 2.1 smolagents (Tools): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/tools.ipynb
- Cuaderno Unit 2.1 smolagents (Vision Agents): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/vision_agents.ipynb
- Script Unit 2.1 smolagents (Vision Web Browser): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/vision_web_browser.py
- Cuaderno Unit 2.2 LlamaIndex (Agents): https://huggingface.co/agents-course/notebooks/blob/main/unit2/llama-index/agents.ipynb
- Cuaderno Unit 2.2 LlamaIndex (Components): https://huggingface.co/agents-course/notebooks/blob/main/unit2/llama-index/components.ipynb
- Cuaderno Unit 2.2 LlamaIndex (Tools): https://huggingface.co/agents-course/notebooks/blob/main/unit2/llama-index/tools.ipynb
- Cuaderno Unit 2.2 LlamaIndex (Workflows): https://huggingface.co/agents-course/notebooks/blob/main/unit2/llama-index/workflows.ipynb
- Cuaderno Unit 2.3 LangGraph (Agent): https://huggingface.co/agents-course/notebooks/blob/main/unit2/langgraph/agent.ipynb
- Cuaderno Unit 2.3 LangGraph (Mail Sorting): https://huggingface.co/agents-course/notebooks/blob/main/unit2/langgraph/mail_sorting.ipynb
- Cuaderno Bonus Unit 1 (Gemma SFT & Thinking Function Call): https://huggingface.co/agents-course/notebooks/blob/main/bonus-unit1/bonus-unit1.ipynb
- Cuaderno Bonus Unit 2 (Monitoring & Evaluating Agents): https://huggingface.co/agents-course/notebooks/blob/main/bonus-unit2/monitoring-and-evaluating-agents.ipynb
