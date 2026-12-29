# OctoReasoner/EXAONE-Deep-2.4B-Multitask-RL

## Resumen

OctoReasoner/EXAONE-Deep-2.4B-Multitask-RL es un ajuste fino (fine-tune) del modelo LGAI-EXAONE/EXAONE-Deep-2.4B, publicado por el usuario OctoReasoner. Se trata de un modelo de lenguaje de 2.405.327.360 parametros orientado a generacion de texto, codigo y razonamiento, entrenado mediante aprendizaje por refuerzo (RL) con el algoritmo CISPO sobre el framework verl, usando el dataset OctoReasoner/FinalMix3.

El modelo parte de la arquitectura EXAONE de LG AI Research y hereda su licencia EXAONE, de acceso restringido (gated) en Hugging Face. Su relevancia reside en que aplica RL multietapa para mejorar capacidades de razonamiento y generacion de codigo sobre un modelo base compacto de ~2.4B parametros, lo que permite desplegarlo en GPU de consumo.

La informacion disponible en Hugging Face es limitada: no se publican datos sobre longitud de contexto, idiomas soportados ni resultados de benchmarks, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia EXAONE, no se detalla variante concreta) |
| Parametros totales | 2.405.327.360 (~2.4B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/INT4 no publicada) |
| Idiomas soportados | no disponible |
| Licencia | EXAONE (acceso gated, requiere aceptar condiciones) |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo deriva de LGAI-EXAONE/EXAONE-Deep-2.4B, un modelo de la familia EXAONE de LG AI Research con aproximadamente 2.4B parametros. El ajuste fino se realizo con aprendizaje por refuerzo, segun las etiquetas del repositorio, empleando el algoritmo CISPO y el framework verl. El dataset de entrenamiento es OctoReasoner/FinalMix3, cuyo contenido y composicion no estan detallados en la informacion disponible.

El modelo se carga con la libreria transformers y requiere codigo personalizado (custom_code). No se especifican innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni detalles del proceso de RL (recompensas, numero de pasos, datos de preferencia). Tampoco se indica si hubo etapas de SFT o DPO previas al RL. El modelo base EXAONE-Deep incorpora, por su nombre, capacidades de razonamiento profundo, similares a un modo de pensamiento, pero la model card del fine-tune no detalla su funcionamiento.

## Capacidades

- Generacion de texto conversacional en formato chat (tag conversational).
- Generacion de codigo y razonamiento sobre codigo (tags code, code-generation, code-reasoning).
- Razonamiento mejorado mediante aprendizaje por refuerzo (tag reinforcement-learning).
- Capacidad de mantener conversaciones multi-turno segun el formato conversacional del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el entrenamiento RL sugiere refuerzo de cadenas de razonamiento.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo de pensamiento con etiquetas think, vision, audio): el modelo base EXAONE-Deep sugiere razonamiento profundo, pero no se confirma en la ficha del fine-tune.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y revisar codigo en un entorno de desarrollo integrado o editor, ejecutandose en una GPU de consumo gracias a sus ~2.4B parametros.
- Generacion de fragmentos de codigo en pipelines de CI/CD: util para sugerir parches o tests unitarios; su tamano permite inferencia rapida en entornos con recursos limitados.
- Razonamiento asistido en tareas de matematicas y logica: el RL sobre el modelo base busca mejorar la precision en tareas de razonamiento paso a paso.
- Prototipado rapido de chatbots: el formato conversacional permite integrarlo en aplicaciones de chat multi-turno con requisitos modestos de hardware.
- Investigacion en RL para LLM: sirve como referencia reproducible del algoritmo CISPO sobre verl con un modelo de 2.4B, util para experimentos academicos.
- Educacion y tutoria de programacion: puede explicar conceptos y resolver ejercicios de codigo en entornos locales sin depender de APIs externas.
- Evaluacion comparativa de fine-tunes: como punto de partida para comparar el efecto del RL sobre el modelo base EXAONE-Deep-2.4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 4.8 GB solo para pesos (coincide con el tamano del repo de 4.8 GB), mas overhead de activaciones y KV cache; en la practica se recomienda al menos 6-8 GB para contexto corto.
- VRAM estimada con cuantizacion INT8: ~2.4 GB de pesos; INT4 (si se genera con herramientas como llama.cpp o bitsandbytes): ~1.2-1.5 GB, no publicado oficialmente.
- GPU recomendadas: cualquier GPU con >=8 GB de VRAM en FP16, como RTX 3060 Ti, RTX 4070, RTX 4090; en datacenter, A100/H100 con amplio margen.
- Cabe en GPU de consumo (RTX 30/40 series) siempre que se use BF16 con contexto moderado o cuantizacion.
- Opciones de despliegue: transformers con custom_code (metodo soportado oficialmente); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible, aunque la arquitectura EXAONE suele tener soporte en vLLM y llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OctoReasoner/EXAONE-Deep-2.4B-Multitask-RL | ~2.4B | no disponible | EXAONE (gated) | Hugging Face, gated |
| LGAI-EXAONE/EXAONE-Deep-2.4B (base) | ~2.4B | no disponible | EXAONE (gated) | Hugging Face |
| Otros fine-tunes RL de ~2-3B | no disponible | no disponible | variable | no disponible |

No se dispone de datos de rendimiento comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; los modelos ajustados con RL pueden heredar sesgos del modelo base y del dataset FinalMix3, cuya composicion no se detalla.
- Riesgo de alucinacion: presente como en cualquier LLM de 2.4B; el entrenamiento RL no garantiza factualidad.
- Limitaciones de contexto o idioma: no se especifican idiomas ni longitud de contexto; no asumir soporte multilingue amplio.
- Restricciones de licencia: licencia EXAONE con acceso restringido (gated); es necesario aceptar condiciones en Hugging Face y revisar los terminos de uso comercial de la licencia EXAONE antes de desplegar en produccion.
- El modelo requiere custom_code en transformers, lo que puede complicar la integracion en algunos frameworks.
- Repositorio con muy pocas descargas (10) y creado recientemente (diciembre de 2026); no hay validacion comunitaria ni benchmarks publicados.
- El modelo base es EXAONE-Deep, que puede generar etiquetas think en sus salidas; los parsers de produccion deben gestionarlas adecuadamente.

## Enlaces

- Hugging Face: https://huggingface.co/OctoReasoner/EXAONE-Deep-2.4B-Multitask-RL
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B
- Dataset: https://huggingface.co/datasets/OctoReasoner/FinalMix3
- Framework verl: https://github.com/volcengine/verl (referencia del framework citado en las etiquetas)
- Paper CISPO: no disponible en la informacion proporcionada
