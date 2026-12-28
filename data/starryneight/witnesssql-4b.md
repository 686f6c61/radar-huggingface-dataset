# starryneight/WitnessSQL-4B

## Resumen

WitnessSQL-4B es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario starryneight en Hugging Face. Segun los metadatos del repositorio, esta orientado a tareas de text-to-SQL, tool calling y generacion conversacional de consultas SQL, con pipeline declarado de image-text-to-text, lo que sugiere que conserva la capacidad multimodal del modelo base. El repositorio tiene un tamano de 9,1 GB y 4.539.265.536 parametros segun los metadatos del Hub.

El modelo es relevante como ejemplo de ajuste especializado de un modelo de 4B para generacion de SQL asistida por herramientas, un caso de uso frecuente en pipelines de analitica y agentes de datos. Sin embargo, la informacion publicada es muy escasa: no consta licencia, no se declaran idiomas soportados, no hay model card detallada ni resultados de benchmarks, y el acceso esta restringido (gated), por lo que cualquier evaluacion en produccion requiere aceptar las condiciones en Hugging Face y validar el comportamiento de forma empirica.

El modelo fue creado el 25 de diciembre de 2026 y actualizado el 28 de diciembre de 2026; cuenta con 10 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la del modelo base Qwen/Qwen3.5-4B; no se detalla en la informacion proporcionada) |
| Parametros totales | 4.539.265.536 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 9,1 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura especifica del ajuste. Los metadatos indican que se trata de un fine-tune de Qwen/Qwen3.5-4B con la etiqueta `base_model:finetune`, lo que implica que parte de los pesos del modelo base y ha sido ajustado para tareas de text-to-SQL, tool calling y conversacion SQL. El pipeline declarado, image-text-to-text, indica que el modelo mantiene la entrada multimodal (imagen y texto) del base, aunque no se especifica como se ha entrenado esa parte.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del ajuste. Tampoco se detalla si se ha aplicado decodificacion especulativa, atencion lineal u otras optimizaciones. Toda esta informacion figura como no disponible en la fuente consultada.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun las etiquetas `conversational` y el pipeline declarado.
- Generacion de consultas SQL a partir de lenguaje natural (text-to-SQL), segun la etiqueta `text-to-sql`.
- Soporte de tool calling / function calling, segun la etiqueta `tool-calling`.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), heredado del modelo base.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su despliegue en la infraestructura gestionada de Hugging Face.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo de razonamiento explicito (etiquetas think) u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de consultas SQL para analistas: el modelo recibe una pregunta en lenguaje natural y un esquema de base de datos, y devuelve una consulta SQL. Es adecuado porque el ajuste esta etiquetado explicitamente como text-to-sql y tool-calling.
- Agente de datos integrado en un chatbot: combinaria la generacion conversacional con la llamada a herramientas para ejecutar consultas y presentar resultados en un flujo multi-turno.
- Generacion de SQL en pipelines de analitica: el modelo puede actuar como componente de un sistema mayor que valide y ejecute las consultas generadas, aprovechando su soporte de function calling.
- Automatizacion de informes sobre bases de datos: a partir de una imagen de un esquema o de una pregunta textual, el modelo genera consultas para extraer metricas y alimentar informes periodicos.
- Extraccion de datos estructurados desde capturas o documentos: gracias al pipeline image-text-to-text, el modelo puede recibir una imagen con una tabla o esquema y proponer la consulta correspondiente.
- Prototipado de interfaces de consulta para desarrolladores: util como backend en herramientas internas donde se necesite traducir preguntas de producto a SQL con contexto de varias tablas.
- Evaluacion de bases de datos mediante preguntas en lenguaje natural: el modelo puede servir como capa de interaccion para usuarios no tecnicos que necesitan consultar datos sin escribir SQL.
- Integracion con endpoints gestionados de Hugging Face: la etiqueta endpoints_compatible permite desplegar el modelo como API sin infraestructura propia para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia general para un modelo de ~4,5B parametros en safetensors, la inferencia en bf16 requeriria del orden de 9-10 GB de VRAM, y en cuantizacion de 8 bits o 4 bits se reduciria aproximadamente a 5-6 GB y 3-4 GB respectivamente; estos valores son estimaciones orientativas, no datos proporcionados por el autor.
- GPU recomendadas: no disponibles en la fuente. Por tamano, modelos de 4B suelen ejecutarse en GPUs consumer de gama alta y en GPUs de datacenter, pero el autor no publica requisitos.
- Compatibilidad con GPU consumer: probable en GPUs con 8 GB o mas de VRAM si se cuantiza, aunque no hay confirmacion oficial.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles de Hugging Face (etiqueta `endpoints_compatible`). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| WitnessSQL-4B | 4.539.265.536 | No disponible | No disponible | Restringido (gated) | Fine-tune de Qwen/Qwen3.5-4B para text-to-SQL y tool calling |
| Qwen/Qwen3.5-4B (modelo base) | No disponible en la fuente | No disponible | No disponible en la fuente | No disponible en la fuente | Modelo base del que deriva; capacidades generales |
| Alternativas de text-to-SQL de tamano similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados para comparar |

No se dispone de informacion suficiente para una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar o usar el modelo.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse en la pagina del repositorio antes de cualquier despliegue en produccion.
- Idiomas no declarados: no hay garantia de soporte multilingue ni de calidad en castellano.
- Sin benchmarks publicados: no existen datos objetivos de rendimiento (precision de SQL, MMLU, HumanEval, etc.) que permitan validar su calidad frente al modelo base.
- Riesgo de alucinacion: como todo modelo generativo, puede producir consultas SQL sintacticamente validas pero semanticamente incorrectas o referencias a tablas y columnas inexistentes; es imprescindible validar y ejecutar las consultas en un entorno controlado.
- Contexto no disponible: se desconoce la ventana maxima, lo que limita el diseno de prompts con esquemas de bases de datos grandes.
- Modelo base y ajuste: al ser un fine-tune de un modelo de 4B, puede degradar capacidades generales del base; conviene comparar su comportamiento con el original en tareas fuera de SQL.
- Sin informacion sobre sesgos: no hay estudios publicados sobre sesgos del ajuste.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/starryneight/WitnessSQL-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
