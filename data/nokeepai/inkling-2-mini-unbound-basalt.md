# nokeepai/Inkling-2-Mini-Unbound-Basalt

## Resumen

Inkling-2-Mini-Unbound-Basalt es un empaquetado en un único archivo del modelo multimodal Inkling-2-Mini-Unbound, una variante "abliterated" (sin mecanismos de rechazo) del modelo de razonamiento abierto Inkling 2 Mini de Thinking Machines Lab. El paquete está optimizado para GPUs NVIDIA Blackwell mediante el motor de inferencia Basalt y almacena los pesos principalmente en formato NVFP4, un formato numérico de 4 bits que las GPU Blackwell computan de forma nativa. El archivo resultante ocupa 19,73 GB e incluye pesos, tokenizador, plantilla de chat, la parte de visión y un "drafter" de aceleración.

El modelo subyacente es multimodal (texto e imagen), con modo de razonamiento privado antes de responder, y ha sido modificado para eliminar los rechazos del modelo original. Sobre esa base se añade el "Prime add-on", un adaptador LoRA entrenado únicamente con tareas inocuas para reducir el exceso de razonamiento y los bucles repetitivos (versión v3.1, publicada el 30 de noviembre de 2026). El autor es nokeep (nokeep.ai), que distribuye el modelo bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que combina tres factores poco habituales: cuantización NVFP4 nativa para Blackwell, un motor de inferencia específico (Basalt) y una variante sin censura orientada a investigadores, red-teamers y desarrolladores que aplican sus propias reglas de contenido. No obstante, el propio autor advierte que este archivo concreto no se ha ejecutado en GPU con Basalt antes de su publicación, por lo que el rendimiento real y el comportamiento en contextos largos están sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen) con modo de razonamiento; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la guia de Basalt cubre flags de contexto, pero no se indica el valor) |
| Tipos de cuantizacion | NVFP4 (4 bits) para la mayoria de pesos, con componente q8 en el nombre del archivo; GGUF disponible en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario de Basalt, 19,73 GB); safetensors en el repo base; GGUF en repo alternativo |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini, un modelo de razonamiento de pesos abiertos de Thinking Machines Lab que acepta texto e imágenes y genera un bloque de razonamiento privado antes de la respuesta final. La variante Unbound elimina los rechazos mediante técnicas de "abliteration" (modificación de pesos para suprimir comportamientos de negativa) y añade el Prime add-on, un adaptador LoRA entrenado exclusivamente con tareas inocuas. La versión v3.1 entrena ese adaptador 20 pasos adicionales contra bucles repetitivos, manteniendo el mismo modelo de partida, tamaño y ajustes.

El empaquetado Basalt utiliza el convertidor propio del motor (v0.5.5, commit ff0b978d) para producir un único archivo con pesos NVFP4, tokenizador, plantilla de chat, componente de visión y drafter de decodificación especulativa. Según el autor, cada tensor fue verificado byte a byte contra los pesos v3.1 publicados y el layout oficial de Basalt, pero el archivo no se ejecutó en GPU con Basalt antes de su liberación. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni detalles del proceso de RLHF/DPO del modelo original.

## Capacidades

- Generación de texto y razonamiento con bloque de pensamiento privado configurable mediante `reasoning_effort` (de `none` a `max`).
- Procesamiento de imágenes y texto (pipeline image-text-to-text).
- Generación de código y uso en herramientas de agentes, con soporte de llamadas a herramientas en sesiones multi-turno.
- Modo "uncensored": responde a solicitudes que el modelo original rechaza, incluyendo contenido peligroso o ilegal.
- Control de esfuerzo de razonamiento por petición, con límite de pensamiento de 4096 tokens en las pruebas del autor.
- Compatibilidad con APIs OpenAI y Anthropic a través del servidor Basalt.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en seguridad y red-teaming: el modelo permite estudiar respuestas a prompts sensibles sin los rechazos del modelo original, lo que facilita análisis de robustez y evaluación de riesgos en entornos controlados.
- Escritura de ficción y narrativa adulta: la ausencia de filtros permite generar diálogos y tramas que el modelo base declinaría, con control de temperatura (1.0 recomendado para escritura creativa) y esfuerzo de razonamiento ajustable.
- Agentes autónomos con tool calling: el soporte de APIs OpenAI y Anthropic y el modo de razonamiento configurable permiten integrarlo en pipelines de agentes multi-paso, aunque el autor advierte de bucles en sesiones largas y recomienda temperatura 0.6 para agentes.
- Análisis de imágenes en flujos internos: al aceptar entrada image-text-to-text, puede emplearse para descripción, extracción o clasificación de contenido visual en sistemas donde el operador controla las políticas de contenido.
- Despliegue en estaciones de trabajo Blackwell: con una RTX 50-series o RTX PRO 6000 y 20 GB o más de memoria, el archivo único permite servir el modelo con un solo comando mediante Basalt, útil para prototipado local.
- Evaluación comparativa de cuantización: investigadores pueden comparar el comportamiento del modelo en NVFP4 frente a las versiones safetensors o GGUF, midiendo degradación en razonamiento y visión.
- Generación de contenido para sistemas cerrados: desarrolladores que aplican sus propias salvaguardas pueden usar el modelo como motor de generación en productos internos donde los usuarios han aceptado explícitamente el uso de un modelo sin censura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona gráficas de tasas de bucles (v3 frente a v3.1) medidas sobre los pesos de precisión completa, no sobre este archivo, pero no se proporcionan valores numéricos en el texto disponible.

## Requisitos de hardware

- VRAM estimada: el archivo ocupa 19,73 GB, por lo que se necesita una GPU con al menos 20 GB de memoria libre para cargarlo; no cabe en tarjetas de 16 GB (RTX 5070 Ti, RTX 5080).
- GPU recomendadas: NVIDIA Blackwell con compute capability 12.0, como RTX 50-series y RTX PRO 6000. Se requiere CUDA 13 y driver de la rama R580 o superior.
- GPU de consumo: solo las Blackwell de gama alta con 20 GB o más; para tarjetas de 16 GB o cualquier otro equipo (Macs, GPUs antiguas, CPUs) el autor remite al repo GGUF.
- Opciones de despliegue: Basalt 0.5.5 (versión obligatoria; Basalt 0.6.0 falla al cargar el pack por un problema de formato en `experts_gate_up`, reportado como issue 859). Para otros entornos, Transformers, SGLang o vLLM con el repo base, o llama.cpp, LM Studio y Ollama con el repo GGUF.
- Latencia y throughput: no disponibles; el autor indica que la velocidad de servicio y los contextos largos con este archivo exacto no se han probado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-Basalt | no disponible | no disponible | `.basalt` NVFP4 | Apache 2.0 | Hugging Face, requiere Basalt 0.5.5 y GPU Blackwell |
| Inkling-2-Mini-Unbound (repo base) | no disponible | no disponible | safetensors | Apache 2.0 | Hugging Face, Transformers/SGLang/vLLM |
| Inkling-2-Mini-Unbound-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Hugging Face, llama.cpp/LM Studio/Ollama |
| Inkling 2 Mini (original) | no disponible | no disponible | safetensors | no disponible | Hugging Face (thinkingmachines) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas y proporciona respuestas detalladas a solicitudes de contenido peligroso o ilegal que el modelo original rechaza; no debe desplegarse a usuarios finales sin salvaguardas propias.
- No tiene entrenamiento de seguridad añadido tras la abliteración.
- Riesgo de bucles: la v3.1 mitiga los bucles en el razonamiento y en llamadas repetidas a herramientas, pero el problema es un hábito del modelo y puede persistir; se recomienda temperatura 1.0 en prompts únicos y 0.6 en agentes, y evitar temperatura 0.
- El archivo no se ha ejecutado en GPU con Basalt antes de su publicación; velocidad y comportamiento en contextos largos sin verificar.
- Basalt 0.6.0 no carga el pack; es necesario usar 0.5.5 hasta que se resuelva el issue 859.
- No cabe en GPUs de 16 GB; requiere hardware Blackwell específico.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar normativas si se usa sin moderación.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-Basalt
- Modelo base Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Versión GGUF: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-GGUF
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Basalt: https://github.com/jesdga95/basalt
- Guía de Inkling 2 Mini en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/inkling2.md
- Sitio del autor: https://nokeep.ai/?ref=huggingface
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
