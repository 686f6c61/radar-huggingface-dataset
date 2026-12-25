# sunai-10/notebooks

## Resumen

`sunai-10/notebooks` no es un modelo de inteligencia artificial, sino un repositorio de Hugging Face que contiene una coleccion de notebooks (cuadernos Jupyter) asociados al curso de agentes de Hugging Face ("Hugging Face Agents Course"). El autor del repositorio es el usuario `sunai-10`, y la licencia declarada es Apache 2.0.

El contenido consiste en una tabla de indice que enlaza a notebooks alojados en otro repositorio (`huggingface.co/agents-course/notebooks`), organizados por unidades del curso: agentes basicos, smolagents, LlamaIndex, LangGraph y unidades extra sobre ajuste fino (SFT) y evaluacion de agentes. El repositorio no contiene pesos, configuracion de arquitectura ni datos de entrenamiento.

Por tanto, no existe informacion tecnica sobre arquitectura, parametros, contexto, cuantizacion o rendimiento. La ficha se completa indicando "no disponible" en todos los campos propios de un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no contiene pesos) |

## Arquitectura y entrenamiento

No disponible. El repositorio `sunai-10/notebooks` no describe ninguna arquitectura de red neuronal ni proceso de entrenamiento. Su contenido es una coleccion de cuadernos Jupyter con enlaces a materiales didacticos sobre agentes, herramientas (tool calling), agentes de codigo, agentes de recuperacion (retrieval), agentes multi-agente, vision en agentes, y frameworks como smolagents, LlamaIndex y LangGraph. Tampoco se documenta ningun dataset, numero de tokens ni tecnica de alineacion (RLHF, DPO, etc.).

## Capacidades

El repositorio no implementa un modelo con capacidades de inferencia propias. Los notebooks referenciados cubren, como material formativo, las siguientes areas:

- Construccion de agentes con una libreria dummy (Unit 1).
- Agentes de codigo, multi-agente, de recuperacion y de tool calling con smolagents (Unit 2.1).
- Definicion de herramientas (tools) y agentes con vision (Unit 2.1).
- Agentes, componentes, herramientas y workflows con LlamaIndex (Unit 2.2).
- Agentes y clasificacion de correo con LangGraph (Unit 2.3).
- Ajuste fino supervisado (SFT) y function calling con etiquetas think sobre Gemma (Bonus Unit 1).
- Monitorizacion y evaluacion de agentes (Bonus Unit 2).

## Casos de uso

- Formacion practica en agentes: usar los notebooks como material de estudio para aprender a construir agentes con smolagents, LlamaIndex y LangGraph.
- Prototipado de agentes de codigo: reutilizar el notebook de code agents como plantilla para experimentar con generacion y ejecucion de codigo.
- Implementacion de tool calling: emplear el notebook de tool calling agents como referencia para conectar un LLM con funciones externas.
- Construccion de agentes de recuperacion (RAG): partir del notebook de retrieval agents para montar un pipeline de recuperacion aumentada.
- Orquestacion multi-agente: usar el notebook multi-agente como base para disenar sistemas con varios agentes colaborando.
- Evaluacion y monitorizacion: aplicar el notebook de la Bonus Unit 2 para instrumentar y medir el comportamiento de agentes en produccion.
- Ajuste fino de modelos: seguir la Bonus Unit 1 para realizar SFT y function calling sobre Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene un modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el contenido son notebooks Jupyter, ejecutables en entornos como Google Colab, JupyterLab o localmente con Python.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, por lo que no existe una categoria de modelos comparables. Como referencia de repositorios de caracter didactico, podria compararse con el repositorio oficial `huggingface/agents-course`, al que de hecho enlazan los notebooks de este repositorio.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado ni pesos; no puede usarse para inferencia.
- Los enlaces apuntan a notebooks alojados en el repositorio `huggingface/agents-course`, por lo que su disponibilidad depende de ese repositorio externo.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-25), lo que sugiere que es un espejo o copia sin actividad.
- No se especifican idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero al no haber modelo ni codigo propio mas alla de los enlaces, la licencia aplica solo al contenido del repositorio.
- Cualquier uso en produccion requeriria seleccionar un modelo real distinto de este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sunai-10/notebooks
- Curso de agentes de Hugging Face: https://huggingface.co/learn/agents-course/unit0/introduction
- Repositorio de notebooks del curso: https://huggingface.co/agents-course/notebooks
