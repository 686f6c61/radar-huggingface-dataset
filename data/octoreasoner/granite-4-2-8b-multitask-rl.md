# OctoReasoner/Granite-4.2-8B-Multitask-RL

## Resumen

OctoReasoner/Granite-4.2-8B-Multitask-RL es un ajuste fino (fine-tuning) con aprendizaje por refuerzo de IBM Granite 4.2 8B, un modelo de lenguaje de arquitectura transformer de 8.791.592.960 parametros. Lo desarrolla el usuario OctoReasoner y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face.

El modelo esta orientado a generacion de texto, codigo y razonamiento sobre codigo, con soporte conversacional. La ficha del Hub indica que se entrena mediante refuerzo con el algoritmo CISPO y el framework verl sobre el dataset OctoReasoner/FinalMix3, lo que lo sitúa en la linea de modelos orientados a tareas multi-paso y razonamiento.

Su relevancia actual es limitada pero concreta: se publica el 25 de diciembre de 2026, el repositorio no registra descargas ni likes, y los idiomas soportados no estan detallados en los metadatos. Es un modelo experimental de investigacion, útil como punto de partida para quien quiera reproducir pipelines de RL sobre Granite o comparar variantes de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de ibm-granite/granite-4.2-8b) |
| Parametros totales | 8.791.592.960 (~8,8 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (acceso restringido/gated) |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `ibm-granite/granite-4.2-8b` de IBM y se ajusta mediante aprendizaje por refuerzo con el algoritmo CISPO usando el framework `verl`. El entrenamiento se realiza sobre el dataset `OctoReasoner/FinalMix3`, cuyas caracteristicas concretas (numero de tokens, composicion y proporciones de datos de codigo, matematicas o conversacion) no se detallan en la informacion disponible.

No se especifican en la ficha datos sobre el proceso de ajuste supervisado previo, el uso de DPO o RLHF adicional, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La etiqueta `reinforcement-learning` y `cispo` sugiere optimizacion de politicas con senal de recompensa; no hay detalles del reward model ni de la funcion de recompensa empleada.

## Capacidades

- Generacion de texto general y conversacional.
- Generacion de codigo (`code-generation`) y razonamiento sobre codigo (`code-reasoning`).
- Razonamiento en multiples pasos derivado del ajuste con RL multi-tarea (`Multitask-RL` en el nombre del modelo).
- Soporte conversacional mediante plantilla de chat.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de vision o audio: no disponibles.
- Modo "thinking" explicito: no indicado.

## Casos de uso

- Razonamiento sobre codigo en revisiones automatizadas: el ajuste con RL sobre tareas multi-paso apunta a mejorar la resolucion de problemas de codigo; puede integrarse en pipelines de revision estatica o generacion de parches.
- Generacion de codigo asistida en IDE: el modelo puede servir como backend de autocompletado y generacion conversacional gracias a su naturaleza instructiva derivada de Granite.
- Investigacion en RL para LLM: replicar o comparar el entrenamiento CISPO sobre Granite 4.2 8B con el dataset FinalMix3 para estudiar efectos del refuerzo en tareas de codigo y razonamiento.
- Generacion de explicaciones tecnicas: redactar documentacion o explicar fragmentos de codigo en contexto conversacional.
- Asistente de analisis de problemas algorítmicos: el modelo ha sido ajustado con recompensas en tareas multi-tarea, util para tutoria o generacion de soluciones paso a paso.
- Comparativa de baselines en pipelines propios: al ser un checkpoint intermedio y pequeno (8B), sirve como referencia frente a variantes del Granite original en su organizacion.
- Prototipos conversacionales de bajo coste en entornos con GPU consumer, por su tamano relevante en cuantizacion 8 bits o menos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 17,6 GB en fp16 (tamano del repo 17.6 GB en safetensors), aproximadamente 8-9 GB en cuantizacion de 8 bits y 4-5 GB en 4 bits.
- GPU de datacenter recomendadas: NVIDIA A100 40/80 GB, H100, L40S, H20.
- GPU consumer: el modelo en cuantizacion 4 bits cabe en RTX 3090, RTX 4090 (24 GB) e incluso RTX 4070 Ti Super / 4080; en fp16 resultaria ajustado incluso en 24 GB por el contexto adicional.
- Opciones de despliegue: transformers (oficial en la ficha), vLLM, llama.cpp, Ollama y TGI como alternativas compatibles a modelos 8B de la familia Granite; la ficha solo declara `transformers` con safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| OctoReasoner/Granite-4.2-8B-Multitask-RL | 8,79 B | No disponible | Apache 2.0 | Gated |
| ibm-granite/granite-4.2-8b | ~8 B | No disponible | Apache 2.0 | Publico |
| Llama 3.1 8B Instruct | 8 B | 128k (segun documentacion Meta) | Llama 3.1 Community License | Gated |
| Qwen2.5 7B Instruct | 7,6 B | 128k (segun documentacion Qwen) | Qwen License (Apache 2.0 para algunas variantes) | Publico/gated |

Comparativa tecnica: frente al Granite base, este modelo aplica un ajuste RL orientado a codigo y razonamiento multi-tarea, sin cambios de tamano; frente a Llama 3.1 8B y Qwen2.5 7B, que son generalistas con contextos amplios documentados, este modelo carece de contexto y benchmarks publicados, lo que limita una comparacion cuantitativa.

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados: el rendimiento real frente al base Granite o a modelos competidores no esta verificado.
- Repositorio recien publicado (diciembre de 2026) sin descargas ni validacion comunitaria.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; comprobar terminos antes de integrar en pipelines automaticos.
- Idiomas soportados no declarados: riesgo de rendimiento desigual fuera de ingles.
- Longitud de contexto no especificada: no puede garantizarse manejo de secuencias largas sin verificar la configuracion del base Granite.
- Alucinacion esperable en modelos 8B ajustados con RL sin datos de evaluacion publicados.
- Dataset FinalMix3 y proceso de RL no documentados: no es posible auditar posibles sesgos introducidos por la senal de recompensa.
- Licencia Apache 2.0 permite uso comercial, pero el base Granite puede tener terminos adicionales aplicables; revisar la licencia del base antes de produccion.
- No confirmada la compatibilidad efectiva de tool calling/function calling a nivel de plantilla o endpoints.

## Enlaces

- Hugging Face: https://huggingface.co/OctoReasoner/Granite-4.2-8B-Multitask-RL
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Dataset de entrenamiento: https://huggingface.co/datasets/OctoReasoner/FinalMix3
- Framework verl: https://github.com/volcengine/verl (referencia ampliamente conocida; enlace no verificado en la busqueda)
- Papers, blogs o demos adicionales: no disponibles.
