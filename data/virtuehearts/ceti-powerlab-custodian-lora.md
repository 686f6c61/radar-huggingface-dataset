# virtuehearts/ceti-powerlab-custodian-lora

## Resumen

CETI: PowerLab Custodian LoRA es un adaptador LoRA de bajo rango entrenado sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario virtuehearts. Su proposito es destilar el comportamiento de Mya, la IA custodiana del juego CETI: PowerLab, en un adaptador ligero que puede ejecutarse en el navegador mediante llama.cpp y wllama. El adaptador se entrena con 3.000 filas de destilacion fundamentadas (bloque STATE mas TASK como entrada, respuesta de Mya como salida), donde cada numero citado en la respuesta se valida contra su propio bloque STATE.

La relevancia de este modelo radica en su enfoque de despliegue: un LoRA de aproximadamente 0,1 GB sobre un modelo de 0,8B de parametros, pensado para inferencia local en navegador con cuantizacion Q4_K_M. El adaptador se distribuye tanto en formato GGUF LoRA (compatible con llama.cpp y wllama) como en el adaptador PEFT original. El entrenamiento se realizo con QLoRA y Unsloth (r=32, alpha=64) en una GPU Kaggle T4 durante 537 pasos y 3 epocas, alcanzando un eval_loss final de 0,090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (el adaptador LoRA tiene r=32, alpha=64; el recuento de parametros del adaptador no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-0.8B, no especificada en la ficha) |
| Tipos de cuantizacion | GGUF LoRA (para usar con base GGUF Q4_K_M de unsloth/Qwen3.5-0.8B-GGUF); adaptador PEFT original |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (LoRA para llama.cpp / wllama) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA con la libreria Unsloth sobre el modelo base Qwen/Qwen3.5-0.8B, con rango r=32 y alpha=64. El conjunto de datos consta de 3.000 filas de destilacion fundamentadas: cada ejemplo contiene un bloque STATE (estado del juego) seguido de una tarea (TASK), y la respuesta esperada de Mya. Durante la validacion del dataset, cada numero citado en la respuesta se comprueba contra su propio bloque STATE para garantizar la fundamentacion.

El entrenamiento se ejecuto en una GPU Kaggle T4 durante 537 pasos y 3 epocas, con un eval_loss final de 0,090. El adaptador resultante se exporta en dos formatos: un archivo GGUF LoRA (custodian.gguf) para su uso con llama.cpp y wllama, y el adaptador PEFT original. No se especifica si se emplearon tecnicas de RLHF o DPO; el proceso descrito es de destilacion supervisada sobre datos fundamentados.

## Capacidades

- Generacion de texto en el dominio especifico del juego CETI: PowerLab (briefings diarios, consejos de pipeline, avisos de contratos y facturas).
- Respuestas fundamentadas en el estado del juego: el modelo recibe un bloque STATE y una TASK, y genera respuestas cuyos numeros citados deben aparecer en el STATE o ser constantes del juego.
- Chat multi-turno dentro del contexto del juego, con respuestas ancladas al estado en vivo.
- Capacidad de operar bajo guardrails deterministicos: cada accion generada se valida antes de tocar la simulacion.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento (etiquetas think).
- Capacidades multilingues: no disponibles (los idiomas soportados no se especifican).

## Casos de uso

- Asistente in-game en el navegador: el adaptador se carga junto con la base GGUF Q4_K_M mediante wllama con loraUrls apuntando a custodian.gguf, permitiendo que el jugador reciba briefings diarios y consejos de pipeline sin salir del navegador.
- Generacion de avisos de contratos y facturas: el modelo recibe el STATE con los datos economicos y genera alertas cuyos numeros se validan contra el estado antes de mostrarse, evitando cifras inventadas.
- Chat contextual con estado en vivo: integrado en el bucle del juego, el modelo responde preguntas del jugador usando el bloque STATE actualizado como contexto, con una puerta de fundamentacion que descarta respuestas con numeros no presentes en el estado.
- Validacion de acciones antes de la simulacion: las respuestas generadas pasan por guardrails deterministicos que comprueban cada accion antes de aplicarla al motor del juego, reduciendo el riesgo de alucinacion operativa.
- Prototipado de asistentes de dominio acotado: sirve como ejemplo reproducible de destilacion de un personaje o asistente sobre un modelo de 0,8B con LoRA, entrenado en una T4 y desplegable en navegador.
- Evaluacion de tecnicas de grounding: el dataset de 3.000 filas con validacion numerica contra el STATE puede reutilizarse como referencia para estudiar fundamentacion en modelos pequenos.
- Despliegue en entornos con recursos muy limitados: al ser un LoRA de 0,1 GB sobre una base de 0,8B cuantizada a Q4_K_M, es adecuado para demos web y entornos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es el eval_loss final de 0,090 tras 537 pasos y 3 epocas en una GPU Kaggle T4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,1 GB y la base es Qwen/Qwen3.5-0.8B en GGUF Q4_K_M, por lo que el consumo depende de la cuantizacion de la base.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una Kaggle T4.
- Cabe en GPU de consumo: si, al tratarse de un modelo base de 0,8B en Q4_K_M; no se detallan modelos concretos de GPU.
- Opciones de despliegue: llama.cpp y wllama (carga de base GGUF Q4_K_M con loraUrls apuntando a custodian.gguf); adaptador PEFT original para uso con la libreria PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CETI: PowerLab Custodian LoRA | Adaptador LoRA r=32 sobre base de 0,8B | No disponible | eval_loss 0,090 (537 pasos, 3 epocas) | MIT | Hugging Face (virtuehearts/ceti-powerlab-custodian-lora) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| unsloth/Qwen3.5-0.8B-GGUF | 0,8B (cuantizado Q4_K_M) | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: el propio diseno del modelo asume riesgo de alucinacion numerica; por eso el juego aplica una puerta de fundamentacion que exige que los numeros citados aparezcan en el bloque STATE o sean constantes del juego antes de mostrar la respuesta.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se especifican; el modelo esta especializado en el dominio del juego CETI: PowerLab y no se documenta su comportamiento fuera de ese dominio.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: el modelo depende de un prompt de sistema especifico (custodian system prompt) y de un formato concreto de bloque STATE seguido de TASK; sin la puerta de fundamentacion externa, las respuestas pueden contener cifras no verificadas. Los creditos, vatios y puntuaciones de evaluacion en PowerLab son simulados.
- El recuento de parametros del adaptador no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/virtuehearts/ceti-powerlab-custodian-lora
- Juego CETI: PowerLab: https://ceti.darknet.ca/powerlab/
- Labs: https://labs.darknet.ca
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Base GGUF: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Dataset card: dataset_card.md (referenciado en el repositorio del modelo)
