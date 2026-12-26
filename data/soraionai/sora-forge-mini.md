# SoraionAI/Sora-Forge-Mini

## Resumen

Sora-Forge-Mini es un ajuste fino de Qwen2.5-Coder (arquitectura Qwen2, licencia Apache 2.0) publicado por SoraionAI, un laboratorio indio orientado a asistentes de codigo en idiomas locales. Su objetivo es actuar como asistente de programacion conversacional en Hinglish (mezcla de hindi e ingles) e ingles, explicando los conceptos paso a paso en lugar de devolver unicamente fragmentos de codigo. El modelo esta distribuido en formato GGUF cuantizado para ejecucion local con llama.cpp, Ollama o LM Studio, sin dependencia de APIs externas.

El checkpoint completo tiene 3.085.938.688 parametros (aproximadamente 3,1 mil millones), lo que lo situa en la categoria de modelos pequenos aptos para GPU de consumo. El repositorio pesa 1,9 GB, coherente con una distribucion cuantizada. El ajuste se realizo con 850 ejemplos de identidad y 2000 ejemplos de codigo, un volumen reducido que debe tenerse en cuenta al evaluar su calidad en tareas de programacion complejas.

Su relevancia actual radica en la combinacion de tres factores: licencia permisiva (Apache 2.0), soporte nativo para ejecucion local con llama.cpp (`--jinja`) y una propuesta diferencial centrada en el idioma de usuario (Hinglish), un nicho poco cubierto por los modelos generalistas. El modelo esta marcado como compatible con endpoints y de tipo conversacional en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (decoder-only), base Qwen2.5-Coder |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card |
| Tipos de cuantizacion | GGUF cuantizado (niveles concretos no disponibles); repo de 1,9 GB |
| Idiomas soportados | Ingles (en) e hindi/Hinglish (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2 de tipo decoder-only con atencion por ventanas deslizantes y RoPE, heredada directamente de Qwen2.5-Coder. Se trata de un fine-tuning, no de un entrenamiento desde cero: el autor indica explicitamente que se parte de Qwen2.5-Coder (Apache 2.0). Las herramientas citadas en las etiquetas del Hub incluyen `unsloth` y `llama.cpp`, lo que sugiere un ajuste fino eficiente en memoria y una posterior conversion a GGUF para inferencia local.

El conjunto de entrenamiento descrito en la model card es de 850 ejemplos de identidad y 2000 ejemplos de codigo, lo que suma 2850 muestras. No se especifica el numero de tokens, la composicion detallada del dataset ni si hubo etapas de RLHF, DPO o aprendizaje por preferencias. Tampoco se documenta el numero de tokens de contexto durante el entrenamiento ni la longitud efectiva de secuencia usada. La model card recomienda ejecutar con `llama-cli -hf SoraionAI/Sora-Forge-Mini --jinja`, lo que implica soporte de plantillas de chat Jinja para el chat template.

## Capacidades

- Generacion de codigo y explicaciones paso a paso, orientada a preguntas de programacion.
- Resolucion de bugs y discusion de conceptos de programacion en lenguaje natural.
- Conversacion multi-turno con plantilla de chat Jinja (marcado como `conversational` en el Hub).
- Multilingue limitado: ingles y hindi/Hinglish.
- Inferencia local via llama.cpp, Ollama y LM Studio; no depende de APIs propietarias.
- Compatibilidad declarada con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, agentes o razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Tutor de programacion en Hinglish: un estudiante indio puede preguntar en hindi mezclado con ingles y recibir codigo funcional con explicacion, ya que el modelo se entreno especificamente con ejemplos bilingues en ese registro.
- Asistente de depuracion de errores en proyectos pequenos: el modelo analiza fragmentos de codigo y devuelve una correccion comentada, adecuado para scripts de Python, JavaScript o SQL de baja complejidad.
- Generacion de ejercicios didacticos: dado un concepto, el modelo puede producir ejemplos comentados y explicacion progresiva, util para plataformas de aprendizaje locales en India.
- Ejecucion completamente offline en portatiles: al estar en GGUF y pesar 1,9 GB, se puede correr con llama.cpp o Ollama sin conexion ni cuotas, escenario relevante para entornos educativos con conectividad limitada.
- Prototipado de chatbots de soporte tecnico internas: el modelo es ligero y sigue un chat template, por lo que sirve para pruebas de concepto de asistentes de helpdesk en dominios de desarrollo.
- Integracion en pipelines de documentacion: generar bloques de ejemplo y comentarios en ingles/hindi para guias internas, aprovechando la licencia Apache 2.0 para uso comercial sin obligacion de compartir cambios.
- Despliegue en entornos con restricciones de red: universidades o empresas con politicas de datos que prohiben enviar codigo a APIs externas pueden servirlo en local con LM Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, MBPP ni GSM8K, ni comparativas con otros modelos o con la base Qwen2.5-Coder.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~3,1 B parametros, se necesitan aproximadamente 2 GB en cuantizacion Q4_K_M (coincide con el tamano del repo, 1,9 GB), ~3,5 GB en Q5_K_M y ~4,5 GB en Q8_0; en FP16 rondaria los 6,2 GB.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM funciona en cuantizaciones bajas; para FP16 se recomienda una GPU con 8 GB o mas (RTX 3060/4060, RTX 4090, A10, L4).
- GPU de consumo: cabe sin problemas en RTX 3060 12GB, RTX 4060, RTX 4090; en formato Q4 puede ejecutarse incluso en iGPU con memoria unificada (Apple Silicon M-series a partir de 8 GB).
- Opciones de despliegue: llama.cpp (`llama-cli -hf SoraionAI/Sora-Forge-Mini --jinja`), Ollama, LM Studio, y cualquier servidor compatible con GGUF (llama-server). vLLM puede servir la base si se obtienen pesos safetensors, pero no esta distribuido en ese formato en este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sora-Forge-Mini | ~3,1 B | no disponible | Apache 2.0 | GGUF en HF | Fine-tune de Qwen2.5-Coder con foco en Hinglish |
| Qwen2.5-Coder 3B | ~3,1 B | no disponible en esta ficha | Apache 2.0 | safetensors y GGUF en HF | Modelo base; el autor declara que Sora-Forge-Mini se deriva de el |
| Qwen2.5-Coder 1.5B | ~1,5 B | no disponible en esta ficha | Apache 2.0 | safetensors y GGUF en HF | Opcion mas ligera, sin soporte especifico de Hinglish |
| Llama 3.2 3B | ~3,2 B | no disponible en esta ficha | Llama 3.2 Community | safetensors y GGUF en HF | Alternativa generalista con contexto amplio, no especializada en codigo |

No se dispone de benchmarks comparativos publicados para Sora-Forge-Mini, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El ajuste se realizo con solo 2850 ejemplos (850 de identidad, 2000 de codigo), por lo que la especializacion es limitada y puede degradar capacidades generales del modelo base.
- Riesgo de alucinacion en APIs, librerias y sintaxis poco comunes, especialmente si el usuario pregunta por frameworks no representados en el dataset de entrenamiento.
- No se documenta la longitud de contexto efectiva; usar contextos largos puede provocar perdida de calidad o errores, ya que no hay datos de entrenamiento en secuencias extensas.
- El soporte multilingue se limita a ingles e hindi/Hinglish; no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- Los sesgos del modelo base persisten: sesgos de genero, culturales y de dominio de codigo (datos de Qwen2.5-Coder, predominantemente en ingles).
- Licencia Apache 2.0: permite uso comercial y modificaciones, con obligacion de conservar avisos de licencia y declarar cambios; no exige compartir derivados.
- Al estar distribuido en GGUF, la cuantizacion introduce perdida de precision; para tareas de codigo sensible puede requerirse Q8_0 o FP16, no disponible en este repo.
- No se documenta soporte de tool calling ni de agentes multi-paso; no conviene usarlo en pipelines que dependan de function calling estructurado sin validar antes el comportamiento.
- Repositorio con 175 descargas y 0 likes: no hay evidencia comunitaria de uso en produccion; conviene evaluar con muestras propias antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/SoraionAI/Sora-Forge-Mini
- Sitio del autor: https://www.soraionai.in
- Modelo base: Qwen2.5-Coder (Apache 2.0), disponible en Hugging Face bajo la coleccion Qwen.
- Herramienta de inferencia: llama.cpp (`llama-cli -hf SoraionAI/Sora-Forge-Mini --jinja`), repositorio oficial en GitHub.
- Herramientas de ajuste mencionadas: Unsloth y llama.cpp.
