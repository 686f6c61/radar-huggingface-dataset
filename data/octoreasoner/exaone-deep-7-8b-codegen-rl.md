# OctoReasoner/EXAONE-Deep-7.8B-CodeGen-RL

## Resumen

EXAONE-Deep-7.8B-CodeGen-RL es un modelo de generacion de texto de 7.818.448.896 parametros publicado por OctoReasoner en Hugging Face, obtenido mediante ajuste fino por aprendizaje por refuerzo sobre el modelo base LGAI-EXAONE/EXAONE-Deep-7.8B de LG AI Research. El objetivo declarado en las etiquetas del repositorio es la generacion y el razonamiento sobre codigo, con un entrenamiento por RL que emplea CISPO (una variante de optimizacion con importancia clipping) y el framework verl, sobre un conjunto de datos propio denominado OctoReasoner/FinalMix3.

Su relevancia radica en que combina la capacidad de razonamiento de la familia EXAONE-Deep con un ajuste especifico de RL orientado a codigo, un enfoque poco frecuente en modelos abiertos de este tamano. Al estar construido sobre un modelo con modo de razonamiento explicito (etiquetas think en la model card del base), resulta interesante para evaluar si el RL mejora la calidad del codigo generado frente al modelo base sin RL.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, se publico el 25 de diciembre de 2026 y esta restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos. El tamano del repositorio es de 15,6 GB, coherente con pesos en precision completa o de 16 bits de un modelo de 7.818.448.896 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia EXAONE-Deep; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 7.818.448.896 |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (campo de idiomas vacio en los metadatos) |
| Licencia | exaone (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (tambien compatible con transformers; codigo personalizado, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer LGAI-EXAONE-Deep-7.8B, un modelo de 7.818.448.896 parametros con capacidad de razonamiento explicito mediante etiquetas think. No se dispone de datos detallados sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni mecanismos de atencion alternativos en la informacion proporcionada.

El ajuste fino se ha realizado mediante aprendizaje por refuerzo usando CISPO (clipped importance sampling policy optimization) sobre el framework verl, segun las etiquetas del repositorio. El dataset de entrenamiento es OctoReasoner/FinalMix3, de elaboracion propia del autor OctoReasoner. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases previas de SFT/DPO ni sobre innovaciones tecnicas adicionales como decodificacion especulativa. Tampoco se documenta si el RL se aplico tambien sobre la traza de razonamiento (etiquetas think) o solo sobre la respuesta final.

## Capacidades

- Generacion de texto conversacional (`text-generation`, `conversational`).
- Generacion de codigo y razonamiento sobre codigo, segun las etiquetas `code`, `code-generation` y `code-reasoning`.
- Razonamiento explicito en modo think, heredado del modelo base EXAONE-Deep (etiquetas think).
- Ajuste por RL orientado a mejorar la calidad de las respuestas de codigo (CISPO + verl).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (el razonamiento think del base sugiere cierta capacidad, pero no se documenta).
- Capacidades multilingues: no disponible (campo de idiomas vacio).
- Capacidades de vision o audio: no disponibles.
- Modo de pensamiento (thinking mode): si, heredado del modelo base EXAONE-Deep.

## Casos de uso

- Asistente de generacion de codigo en IDE: el modelo puede completar funciones y explicar decisiones de diseno, incluyendo una traza de razonamiento previa a la respuesta. Su ajuste por RL especifico en codigo lo hace candidato para evaluaciones A/B frente al base EXAONE-Deep-7.8B en tareas de programacion.
- Revision y correccion de codigo en pull requests: integrado en un pipeline de CI/CD, puede generar parches y justificar los cambios mediante razonamiento paso a paso antes de proponer el diff.
- Generacion de tests unitarios: dado un fragmento de codigo y su firma, el modelo puede producir casos de prueba y explicar los casos limite considerados en su traza de razonamiento.
- Traduccion entre lenguajes de programacion: util para migraciones puntuales (por ejemplo, scripts de Python a TypeScript) con razonamiento sobre diferencias semanticas, aunque la calidad multilingue de codigo no esta documentada.
- Agente de soporte tecnico de codigo: en un sistema conversacional multi-turno, el modelo puede mantener contexto de una sesion de depuracion y proponer hipotesis de fallo; requiere validar el soporte real de tool calling porque no esta documentado.
- Educacion y tutoria en programacion: el modo think permite mostrar el razonamiento intermedio al estudiante, algo util en explicaciones de algoritmos y depuracion guiada.
- Evaluacion de investigacion en RL para codigo: el modelo sirve como referencia reproducible de CISPO + verl sobre un base conocido, para comparar curvas de mejora frente a otros metodos de RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay datos de MMLU, HumanEval, GSM8K, MBPP ni de evaluaciones comparativas en la ficha del repositorio ni en los metadatos consultados. Tampoco se documenta la mejora obtenida por el RL respecto al modelo base LGAI-EXAONE-Deep-7.8B.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 15,6 GB solo para pesos, mas overhead de activaciones y KV cache, por lo que se recomienda un minimo de 24 GB de VRAM para contexto corto y 32-48 GB para contextos largos (estimacion basada en el tamano de 7.818.448.896 parametros; la longitud de contexto no esta disponible).
- En cuantizacion de 8 bits: unos 8 GB de pesos, viable en GPUs de 16 GB como RTX 4080 o RTX 4090 con margen para el KV cache.
- En cuantizacion de 4 bits: unos 4-5 GB de pesos, viable en GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070), aunque no hay versiones GGUF publicadas oficialmente en el repo.
- GPU recomendadas para produccion: A100 40/80 GB, H100 80 GB o L40S para despliegues en BF16 con lotes concurrentes.
- Consumer GPU: si cabe en RTX 4090 (24 GB) en BF16 con contexto moderado y en cualquier GPU de 16 GB si se cuantiza a 8 bits.
- Opciones de despliegue: transformers (libreria declarada, con `trust_remote_code` por el codigo personalizado), vLLM o TGI para servidor compatible con la arquitectura EXAONE, y llama.cpp/Ollama solo si se generan conversiones GGUF propias, ya que no se publican en el repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OctoReasoner/EXAONE-Deep-7.8B-CodeGen-RL | 7.818.448.896 | no disponible | RL sobre codigo (CISPO + verl) | exaone | Gated en HF, 0 descargas |
| LGAI-EXAONE/EXAONE-Deep-7.8B | 7,8B (aprox.) | no disponible | Base con razonamiento think | exaone | Publico en HF |
| Qwen2.5-Coder-7B | 7,6B (aprox.) | no disponible en esta ficha | Code-specialized base + instruct | Apache 2.0 (segun distribucion estandar) | Publico en HF |
| DeepSeek-R1-Distill-Qwen-7B | 7,6B (aprox.) | no disponible en esta ficha | Razonamiento destilado | MIT (segun distribucion estandar) | Publico en HF |

Los datos del modelo principal son los unicos verificados en la informacion proporcionada; las filas de los modelos comparables se incluyen solo como referencia de categoria y deben contrastarse con sus respectivas fichas, ya que sus cifras exactas no se han consultado para esta ficha.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia EXAONE con clausula de uso comercial: la familia EXAONE no permite uso comercial sin autorizacion previa de LG AI Research; hay que revisar los terminos exactos antes de cualquier despliegue en produccion.
- Requiere codigo personalizado (`custom_code`): no funciona con un `AutoModelForCausalLM` estandar sin `trust_remote_code=True`, lo que implica ejecutar codigo no auditado en el servidor de inferencia.
- Riesgo de alucinacion en codigo: no hay evaluacion publicada de HumanEval ni MBPP, por lo que no se puede cuantificar la tasa de codigo incorrecto o inventado de APIs.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no documentados; el campo de idiomas del Hub esta vacio, por lo que no se garantiza calidad en castellano ni en otros idiomas distintos del ingles del dataset de entrenamiento.
- Longitud de contexto no documentada: no se puede planificar el uso para repositorios grandes ni conversaciones largas sin medirla empiricamente.
- Modelo muy reciente y sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad ni reportes independientes de calidad.
- El dataset de RL (OctoReasoner/FinalMix3) es propio y su composicion no esta documentada, lo que dificulta evaluar posibles contaminaciones o sesgos de dominio.
- La informacion disponible no aclara si el modo think del modelo base sigue activo tras el ajuste por RL.

## Enlaces

- Hugging Face: https://huggingface.co/OctoReasoner/EXAONE-Deep-7.8B-CodeGen-RL
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/OctoReasoner/FinalMix3
- Framework de RL: https://github.com/volcengine/verl (repositorio oficial de verl)
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
