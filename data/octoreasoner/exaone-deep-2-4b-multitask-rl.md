# OctoReasoner/EXAONE-Deep-2.4B-Multitask-RL

## Resumen

EXAONE-Deep-2.4B-Multitask-RL es un ajuste fino (fine-tuning) de razonamiento y generacion de codigo sobre el modelo base LGAI-EXAONE/EXAONE-Deep-2.4B, publicado por el usuario OctoReasoner en Hugging Face. El modelo parte de la familia EXAONE Deep de LG AI Research, una arquitectura transformer de 2.405.327.360 parametros orientada a tareas de razonamiento profundo y generacion de codigo, y anade un entrenamiento de refuerzo multitarea (RL) con el algoritmo CISPO sobre el dataset OctoReasoner/FinalMix3.

El modelo se distribuye en formato safetensors con codigo personalizado (`custom_code`), lo que implica que la carga requiere `trust_remote_code=True` en transformers. Su relevancia radica en que aplica tecnicas modernas de RL (CISPO, con infraestructura verl) a un modelo pequeno de 2.4B, un enfoque que busca mejorar el razonamiento multi-paso y la generacion de codigo en un tamano desplegable en hardware de consumo.

La ficha se elabora con la informacion disponible en el Hub; el repositorio tiene 0 descargas y 0 likes, y el acceso esta restringido (gated), por lo que no se dispone de datos publicados de benchmarks ni de detalles del dataset de entrenamiento mas alla del identificador FinalMix3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia EXAONE Deep, con codigo personalizado) |
| Parametros totales | 2.405.327.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se indica GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Other (licencia EXAONE, acceso gated) |
| Formato de pesos | safetensors |
| Modelo base | LGAI-EXAONE/EXAONE-Deep-2.4B |
| Metodo de entrenamiento | RL multitarea (CISPO con verl) |
| Dataset de entrenamiento | OctoReasoner/FinalMix3 |
| Pipeline | text-generation |
| Tamano del repositorio | 4.8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer EXAONE Deep-2.4B de LG AI Research, un modelo de 2.405.327.360 parametros disenado por el equipo de LG para razonamiento profundo y generacion de codigo. Sobre este base, OctoReasoner realizo un ajuste fino de aprendizaje por refuerzo multitarea: las etiquetas del repositorio indican el uso de CISPO (variante de policy optimization) con la libreria verl, un framework de RL para modelos de lenguaje. El dataset de entrenamiento es OctoReasoner/FinalMix3, aunque no se detallan su tamano, composicion ni el numero de tokens.

La ficha tecnica no proporciona informacion sobre datos de preentrenamiento del modelo base, mecanismos de atencion especificos, o si hubo fases de RLHF, DPO o SFT adicionales. Tampoco se describen innovaciones como decodificacion especulativa o atencion lineal. El repositorio requiere codigo personalizado (`custom_code`), condicion habitual en este tipo de ajustes que no estan integrados en la libreria estandar de transformers.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a tareas complejas.
- Generacion de codigo y razonamiento sobre codigo (tags `code`, `code-generation`, `code-reasoning`).
- Entrenamiento multitarea con RL, lo que sugiere refuerzo de capacidades de resolucion de problemas.
- Conversacion multi-turno (tag `conversational`).
- No hay informacion sobre tool calling, function calling, capacidades de agentes, vision, audio ni idiomas soportados especificos.
- No se confirma soporte de modo de razonamiento explicito (etiquetas think), aunque el modelo base EXAONE Deep esta orientado a razonamiento.

## Casos de uso

- Generacion asistida de codigo en entornos de desarrollo: el modelo puede completar funciones y explicar razonamiento sobre fragmentos de codigo, aprovechando su especializacion en `code-generation` y `code-reasoning` sobre la base EXAONE Deep.
- Correccion de errores y depuracion: dado un fragmento con un fallo, el modelo puede razonar paso a paso para identificar la causa, gracias al ajuste de RL multitarea orientado a razonamiento.
- Tutoria tecnica y evaluacion de fragmentos de codigo: puede explicar conceptos de programacion y revisar codigo en conversaciones multi-turno.
- Prototipado rapido de scripts y utilidades: con 2.4B de parametros puede ejecutarse en hardware modesto y generar scripts cortos en menos de un minuto.
- Investigacion sobre RL en modelos pequenos: util como referencia para reproducir el pipeline CISPO + verl sobre EXAONE Deep-2.4B en experimentos academicos.
- Fine-tuning adicional sobre Horizon: al estar en formato safetensors y con licencia abierta con condiciones, puede servir como punto de partida para ajustes posteriores en tareas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4.8 GB en FP16/BF16 (2.405.327.360 parametros), alrededor de 2.5-3 GB en cuantizacion de 8 bits y en torno a 1.5-2 GB en 4 bits, estimaciones basadas en el tamano de parametros que no figuran en el repositorio.
- GPU recomendadas: el modelo cabe en GPUs de consumo con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090). Para despliegue en produccion se podria usar A100 o H100, pero no son necesarias.
- Opciones de despliegue: transformers con `trust_remote_code=True`; vLLM, llama.cpp u Ollama requeririan conversion a GGUF/formatos soportados, no documentados en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EXAONE-Deep-2.4B-Multitask-RL | 2.405.327.360 | No disponible | EXAONE (other) | Gated en Hugging Face |
| LGAI-EXAONE/EXAONE-Deep-2.4B | 2.405.327.360 (mismo base) | No disponible | EXAONE | Publico en Hugging Face |
| Alternativas de 2-3B orientadas a codigo | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa disponible es con su propio modelo base LGAI-EXAONE/EXAONE-Deep-2.4B, del cual hereda tamano y licencia; la diferencia es el ajuste de RL multitarea con CISPO sobre FinalMix3. No se dispone de datos de rendimiento para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El acceso al modelo esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.
- La licencia EXAONE ("other") impone condiciones de uso comercial que deben revisarse antes de desplegar el modelo en produccion.
- No hay datos publicados de benchmarks, por lo que el rendimiento real no puede verificarse frente a otros modelos.
- Al ser un ajuste de RL sobre un modelo base, existe riesgo de degradacion de capacidades generales (olvido catastrofico) no evaluado.
- Riesgo de alucinacion inherente a modelos de 2.4B; no hay evaluacion de fidelidad.
- No se informa de sesgos conocidos, idiomas soportados ni longitud de contexto, lo que limita el diseno de aplicaciones que dependan de esos parametros.
- El repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria; el codigo personalizado (`custom_code`) requiere `trust_remote_code=True`, con el riesgo de seguridad que implica.
- Repositorio de baja trayectoria y reciente creacion (2026-12-25), sin garantia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/OctoReasoner/EXAONE-Deep-2.4B-Multitask-RL
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B
- Dataset alternativo citado: https://huggingface.co/datasets/OctoReasoner/FinalMix3
