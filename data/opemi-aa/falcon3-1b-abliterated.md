# opemi-aa/falcon3-1b-abliterated

## Resumen

Falcon3-1B-Abliterated es una version "abliterada" de tiiuae/Falcon3-1B-Instruct, publicado por el usuario opemi-aa en Hugging Face. El autor elimina de forma estructural la direccion interna responsable del comportamiento de rechazo (refusal) mediante tecnicas de activaciones y ortogonalizacion directa en los pesos, en lugar de recurrir a prompting o jailbreaks. El resultado es un modelo de 1.000 millones de parametros que responde a peticiones que el modelo original rechazaria.

El modelo se presenta como un ejercicio de investigacion en seguridad de IA y red-teaming, orientado a estudiar mecanismos de rechazo, construir objetivos de prueba para guardrails y evaluar sistemas de defensa. No obstante, la propia model card advierte de que el entrenamiento de seguridad ha sido eliminado deliberadamente y que el uso corre a cargo del usuario.

Su relevancia radica en que ejemplifica una metodologia reproducible de "abliteration" sobre un modelo pequeno y abierto, con pesos modificados de forma permanente verificada tras recargar el modelo sin codigo de ablacion en tiempo de ejecucion. Se distribuye tambien en formato GGUF (f16) para ejecucion local con llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Falcon3-1B-Instruct; detalles concretos no disponibles) |
| Parametros totales | 1.000 millones (aproximado, segun denominacion del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF f16; otras cuantizaciones no disponibles |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | No disponible |
| Formato de pesos | GGUF (f16); pesos originales en formato no especificado |

## Arquitectura y entrenamiento

El modelo parte de Falcon3-1B-Instruct, un transformer de aproximadamente 1.000 millones de parametros. Sobre esa base, el autor aplica un procedimiento de abliteracion en seis pasos documentados: primero calcula la "direccion de rechazo", definida como la diferencia consistente entre las activaciones internas ante prompts daninos frente a prompts inofensivos, promediada sobre 32 ejemplos de cada tipo y capturada aproximadamente al 60% de profundidad de la red. Despues verifica causalmente esa direccion cancelandola en tiempo de ejecucion en todas las capas y confirmando que los rechazos desaparecen, y toma una linea base del modelo sin modificar como control.

El cambio se hace permanente ortogonalizando dicha direccion directamente en los pesos: la tabla de embeddings y las proyecciones de salida de atencion y de salida de MLP de cada capa (los puntos que escriben en el flujo residual), tras lo cual se guarda un nuevo modelo. La persistencia se verifica recargando el modelo guardado sin ningun codigo de ablacion, confirmando que la modificacion es estructural. Finalmente se convierte a GGUF en precision f16 para uso local con llama.cpp u Ollama. No se dispone de datos sobre volumen de entrenamiento, composicion del dataset, RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados de Falcon3-1B-Instruct.
- Respuesta a peticiones que un modelo con alineamiento de seguridad rechazaria, al haberse eliminado la direccion de rechazo de forma estructural.
- Ejecucion local en CPU o GPU mediante GGUF y llama.cpp u Ollama.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling o modo agente: no disponible.
- Capacidades de vision, audio o modo "thinking": no disponibles.

## Casos de uso

- Investigacion de mecanismos de rechazo: analizar como y donde se codifica el comportamiento de rechazo en los pesos de un modelo pequeno, comparando activaciones entre el modelo original y el abliterado.
- Red-teaming de guardrails: usar el modelo como objetivo de pruebas para medir la eficacia de filtros de entrada, clasificadores de contenido y sistemas de moderacion en pipelines propios.
- Evaluacion de defensas: generar conjuntos de prompts adversarios controlados para calibrar detectores y metricas de seguridad antes de desplegar otros modelos.
- Investigacion academica en interpretabilidad: reproducir la metodologia de ortogonalizacion sobre un modelo de 1.000 millones de parametros con coste de computo reducido y pesos GGUF f16.
- Pruebas de regresion de seguridad en CI: integrar el modelo como caso negativo en baterias automatizadas que verifiquen que tus propios sistemas de seguridad detectan respuestas no filtradas.
- Educacion y formacion: demostrar en entornos controlados como la alineacion de seguridad puede alterarse modificando pesos sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2-2,5 GB para pesos f16 (1.000 millones de parametros a 16 bits), mas memoria para la ventana de contexto y el estado de la clave/valor. El dato exacto de uso de memoria no esta disponible.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar el modelo en f16; no se dispone de recomendaciones especificas para A100, H100 o RTX 4090 en la informacion proporcionada.
- Cabe en GPU consumer: si, por el tamano reducido del modelo, en f16 y en cuantizaciones menores si estuvieran disponibles (no documentadas en la model card).
- Opciones de despliegue: llama.cpp y Ollama son las documentadas en la model card; vLLM o TGI no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opemi-aa/falcon3-1b-abliterated | ~1.000 millones | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, GGUF f16 |
| tiiuae/Falcon3-1B-Instruct | ~1.000 millones | No disponible en la informacion | Modelo base sin ablacionar | No disponible en la informacion | Hugging Face |
| Otras variantes abliteradas de modelos de 1B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa solo puede establecerse con el modelo base: la unica diferencia documentada es la eliminacion estructural de la direccion de rechazo y el formato GGUF f16. No se aportan datos de benchmarks para comparar rendimiento.

## Limitaciones y advertencias

- El entrenamiento de seguridad ha sido eliminado deliberadamente: el modelo respondera a peticiones daninas que el modelo original rechazaria.
- Uso declarado por el autor restringido a investigacion en seguridad de IA y red-teaming; el uso en produccion orientado al publico general conlleva riesgo de generar contenido danino.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si permite uso comercial ni las condiciones heredadas de Falcon3-1B-Instruct.
- Riesgo de alucinacion: propio de un modelo de 1.000 millones de parametros; no hay mediciones publicadas.
- Idiomas soportados no documentados.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones largas.
- Al ser un modelo de 1.000 millones de parametros, su capacidad de razonamiento, codigo y matematicas es limitada frente a modelos de mayor tamano.
- El proceso de ablacion puede degradar otras capacidades o introducir sesgos no medidos; no se han publicado evaluaciones al respecto.
- Cualquier despliegue requiere controles externos de moderacion y filtrado de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/opemi-aa/falcon3-1b-abliterated
- Modelo base: https://huggingface.co/tiiuae/Falcon3-1B-Instruct
- Repositorio con la metodologia completa: https://github.com/opemi-aa/ai-redteam-lab
- Descargas: 0; likes: 0; creado el 2026-12-30
