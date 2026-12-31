# tismaxxing/Qwen3.5-2B-Local-Max-Mini

## Resumen

Qwen3.5-2B-Local-Max-Mini es un ajuste fino (fine-tune) de Qwen/Qwen3.5-2B publicado por el usuario tismaxxing, distribuido en formato GGUF y orientado a una tarea muy concreta: ayudar a ejecutar modelos de IA en local. El modelo responde preguntas sobre que tamano de modelo puede correr un equipo, si un modelo cabe en una GPU o en la RAM disponible y que comandos usar en Ollama, LM Studio o llama.cpp. Su proposito es ser una guia practica de bolsillo para usuarios de IA local, no un asistente generalista.

Con 1.942.653.248 parametros (aproximadamente 2B) y un archivo cuantizado Q4_K_M de 1,3 GB, el modelo esta disenado para funcionar en portatiles sin tarjeta grafica. Incluye un proyector de vision (mmproj en BF16) que le permite procesar imagenes, aunque el autor advierte que fue entrenado solo con texto y que las capacidades visuales no se han probado en profundidad. La licencia es Apache-2.0, la misma que el modelo base.

Su relevancia actual radica en que cubre un nicho poco atendido: la mayoria de los modelos pequenos estan optimizados para codigo, matematicas o chat general, mientras que este se especializa en conocimiento operativo sobre despliegue local de modelos, un area donde los modelos generalistas suelen alucinar tamanos de archivo, requisitos de VRAM y comandos de aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-2B, vision-language) |
| Parametros totales | 1.942.653.248 (aproximadamente 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal); BF16 (proyector de vision mmproj) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-2B, un modelo vision-language de aproximadamente 2B de parametros. El autor lo entrenó y convirtió a GGUF utilizando Unsloth. No se detalla la arquitectura interna del modelo base en la informacion disponible, aunque los tags indican que se trata de un vision-language-model con capacidad image-text-to-text.

El entrenamiento se realizo exclusivamente con texto, segun indica el autor. Los datos de entrenamiento incluyen listas de modelos y tamanos de archivo reales de Hugging Face, documentacion oficial de aplicaciones de IA local (Ollama, LM Studio, llama.cpp), decenas de notas de velocidad de otros equipos, respuestas cotidianas del modelo del que partio (Local Max) y lecciones adicionales sobre portatiles, Macs y comandos de aplicaciones. El modelo responde directamente, sin etiquetas think, es decir, sin paso de razonamiento intermedio. No se especifica el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada a consultas sobre IA local.
- Responde preguntas sobre tamanos de modelos y requisitos de memoria (VRAM/RAM).
- Recomienda comandos para Ollama, LM Studio y llama.cpp.
- Soporta procesamiento de imagenes mediante el proyector mmproj, aunque el autor indica que no lo ha probado en profundidad.
- Respuesta directa sin paso de razonamiento intermedio (sin etiquetas think).
- Capacidad conversacional multi-turno (tag conversational).
- Compatible con endpoints (tag endpoints_compatible).
- No se menciona soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de configuracion de IA local: el usuario pregunta que modelo puede ejecutar segun su hardware (por ejemplo, "tengo 16 GB de RAM y no tengo GPU") y el modelo responde con recomendaciones de tamano y cuantizacion. Es adecuado porque fue entrenado especificamente con listas de modelos y tamanos reales.
- Generacion de comandos para Ollama, LM Studio y llama.cpp: el modelo puede sugerir la sintaxis correcta para descargar, ejecutar o eliminar modelos. Util para usuarios que no recuerdan los comandos exactos.
- Consulta de compatibilidad de modelos: el modelo evalua si un modelo concreto (por ejemplo, 24B en Q4_K_M) cabe en una GPU de 16 GB, una tarea recurrente para quienes montan entornos locales.
- Formacion de usuarios noveles: sirve como guia interactiva en portatiles sin GPU, ya que su archivo Q4_K_M de 1,3 GB cabe en cualquier equipo moderno.
- Soporte en foros y comunidades: puede integrarse como bot de ayuda en comunidades de IA local para responder dudas frecuentes sobre despliegue.
- Punto de entrada para experimentar con modelos vision-language en local: al incluir proyector mmproj, permite probar flujos image-text-to-text en hardware modesto, aunque con la cautela de que el autor no ha validado esta capacidad.

## Benchmarks y rendimiento

El autor publica resultados de pruebas propias (no benchmarks estandar) comparando Mini (2B) con Local Max (9B):

| Prueba | Mini (2B) | Local Max (9B) |
|---|---|---|
| "Tengo una GPU de 16 GB. ¿Cabe un modelo 24B en Q4_K_M?" | 344 de 346 | 345 de 346 |
| "Mi portatil tiene 16 GB de RAM y no tiene GPU. ¿Que tamano de modelo puedo ejecutar?" | 41 de 45 | 2 de 45 |
| Cuestionario de opcion multiple sobre IA en casa | 124 de 188 | 171 de 188 |
| Preguntas de chat cotidiano | 42 de 45 | 45 de 45 |

Prueba ciega (abierta una sola vez tras el entrenamiento): 505 de 552 en preguntas de configuracion (como descargar un modelo o cambiar la longitud de contexto) y 109 de 122 en preguntas de tamano.

El autor advierte explicitamente que estas pruebas no son ciegas en su mayoria (las uso durante el entrenamiento) y que no miden la inteligencia general del modelo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 2 GB para el archivo Q4_K_M (1,3 GB) mas el proyector mmproj en BF16 (solo si se usan imagenes).
- GPU recomendadas: no requiere GPU; disenado para portatiles sin tarjeta grafica.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -hf tismaxxing/Qwen3.5-2B-Local-Max-Mini --jinja`), llama-mtmd-cli para imagenes, Ollama y LM Studio (mencionados en la model card).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Local-Max-Mini | ~2B | no disponible | Guia de IA local | Apache-2.0 | Hugging Face (GGUF) |
| Qwen3.8-9B-Local-Max | ~9B (5,8 GB) | no disponible | Guia de IA local | no disponible | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | Vision-language general | Apache-2.0 | Hugging Face |

El modelo base Qwen3.5-2B es una alternativa generalista, pero no esta especializado en consultas de despliegue local. Local Max (9B) es la version grande del mismo autor, recomendada para GPUs de 8 GB o mas, con mejor rendimiento en cuestionarios (171/188 frente a 124/188) pero peor en preguntas de portatiles sin GPU (2/45 frente a 41/45). No se dispone de datos de otros modelos comparables especializados en esta tarea.

## Limitaciones y advertencias

- Es un modelo muy pequeno: falla en matematicas basicas y codigo; el autor recomienda usar uno mayor para esas tareas.
- Alucinacion: puede equivocarse en el fabricante de algunos modelos reales y en el tamano de archivo cuando el nombre del modelo no indica su tamano.
- Macs: en preguntas de "cabe o no cabe" para Mac acerto 27 de 36, un rendimiento inferior al de otros equipos.
- Vision no validada: fue entrenado solo con texto; la capacidad de mirar imagenes no ha sido probada en profundidad.
- Conocimiento con fecha de corte: la informacion sobre modelos es de diciembre de 2026; modelos y actualizaciones de aplicaciones posteriores pueden no estar cubiertos.
- Estimaciones de tamano de archivo: son aproximadas; el autor recomienda verificar el tamano real en la pagina de descarga.
- Asume 1,5 GB para un chat normal; documentos largos requieren mas memoria.
- Comandos peligrosos: puede sugerir `ollama rm` (que borra un modelo) cuando el disco esta lleno, aunque no lo hizo en la prueba ciega a usuarios que no pidieron borrar. El autor recomienda leer cualquier comando antes de ejecutarlo.
- Instrucciones incompletas en algunos casos: al mover modelos de Ollama, indica mover la carpeta de modelos pero no menciona moverla completa (con `blobs` y `manifests`); al configurar `num_ctx` en 8192, puede empeorar el rendimiento si la GPU ya arranca con 32k o mas.
- Idioma: solo ingles; no se garantiza calidad en castellano.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el fine-tune no incluyen garantias.

## Enlaces

- Hugging Face: https://huggingface.co/tismaxxing/Qwen3.5-2B-Local-Max-Mini
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Version grande (Local Max): https://huggingface.co/tismaxxing/Qwen3.8-9B-Local-Max
- Unsloth: https://github.com/unslothai/unsloth
- Documentacion de Ollama sobre longitud de contexto: https://docs.ollama.com/context-length
