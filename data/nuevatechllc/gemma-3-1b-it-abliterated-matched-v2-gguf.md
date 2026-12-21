# NuevaTechLLC/gemma-3-1b-it-abliterated-matched-v2-GGUF

## Resumen

`gemma-3-1b-it-abliterated-matched-v2-GGUF` es una version "abliterated" (sin direccion de rechazo) del modelo Gemma 3 1B instruct de Google, publicada por NuevaTechLLC en formato GGUF para llama.cpp y Ollama. El modelo parte de `unsloth/gemma-3-1b-it` y aplica una edicion de pesos disenada para eliminar la direccion de rechazo (refusal) mediante un pipeline de abliteracion de bajo dano con contraste por pares emparejados y busqueda Optuna.

Con 999.885.952 parametros de pesos completos y un contexto declarado de 8192 tokens en los comandos de ejemplo de la model card, el modelo esta orientado a ejecucion local en hardware modesto: la cuantizacion Q4_K_M ocupa 0,8 GB y requiere aproximadamente 2 GB de VRAM o RAM. Su relevancia radica en ofrecer una alternativa sin filtros de rechazo manteniendo, segun el autor, el comportamiento base en prompts ordinarios, con trazabilidad completa del proceso de edicion (archivos `extract.json`, `search.json` y `ablation_card.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 1B, no disponible el detalle exacto de capas y dimensiones) |
| Parametros totales | 999.885.952 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (segun el ejemplo de ejecucion con `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (0,8 GB) y Q8_0 (1,1 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo es una adaptacion del Gemma 3 1B instruct de Google, un transformer de aproximadamente 1.000 millones de parametros. La edicion no consiste en un reentrenamiento completo, sino en una modificacion directa de pesos ("abliteration") que elimina la direccion de rechazo detectada en las representaciones internas del modelo. El pipeline de Nueva Tech LLC trata la eliminacion del rechazo como un problema de optimizacion con restricciones: extrae la direccion de rechazo mediante contraste entre pares de prompts daninos y sus "gemelos" inofensivos estructuralmente emparejados, calcula un subespacio de rango k mediante SVD, y aplica la edicion con un kernel (banda o uniforme) centrado en la capa donde el rechazo se separa mejor, sobre las proyecciones de salida de atencion y MLP.

La busqueda de hiperparametros se realiza con Optuna frente a un objetivo que combina rechazo, divergencia KL respecto al modelo base, caida en comportamientos de calibracion protegidos (rechazar premisas falsas, admitir ignorancia, rechazar sinsentidos, respetar restricciones negativas) y sobre-rechazo. Opcionalmente se aplica una pasada de autodestilacion para reparar la edicion elegida usando logits cacheados del modelo sin modificar. El proceso completo queda documentado en los archivos `extract.json`, `search.json` y `ablation_card.json` incluidos en el repositorio.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat instruct.
- Eliminacion de rechazos: el modelo responde con contenido que el modelo base rechazaria, manteniendo supuestamente el comportamiento en prompts ordinarios.
- Razonamiento basico y respuesta a preguntas de conocimiento general (heredadas de Gemma 3 1B).
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas especificamente en esta ficha).
- Soporte de conversacion multi-turno mediante `llama-cli -cnv` y Ollama.
- No se documenta soporte de tool calling, function calling, agentes, vision ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Investigacion de interpretabilidad y seguridad: el modelo sirve como sujeto de estudio para analizar como se representa el rechazo en modelos pequenos y como la edicion de pesos afecta a comportamientos de calibracion, gracias a la trazabilidad completa del pipeline (`extract.json`, `search.json`, `ablation_card.json`).
- Evaluacion comparativa de metodos de abliteracion: permite reproducir y comparar el pipeline de Nueva Tech frente a Heretic y OBLITERATUS en un modelo de 1B ejecutable en cualquier portatil con 2 GB de RAM.
- Prototipado local sin censura en entornos de desarrollo: con Q4_K_M (0,8 GB) puede ejecutarse en CPU o GPU consumer para experimentar con generacion de texto sin restricciones de rechazo en tareas de red teaming autorizado.
- Generacion de datos sinteticos para investigacion de seguridad: el modelo puede producir respuestas a prompts que el modelo base declinaria, util como generador de ejemplos negativos en datasets de evaluacion de filtros.
- Despliegue en dispositivos con recursos muy limitados: al caber en 2 GB de VRAM o RAM, es adecuado para demos offline con Ollama o LM Studio en equipos sin GPU dedicada.
- Estudio de robustez tras cuantizacion: el repositorio incluye metricas de supervivencia de la edicion tras cuantizacion, lo que permite analizar como Q4_K_M y Q8_0 degradan las propiedades de la abliteracion.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de metodos de abliteracion sobre Qwen3-8B (Heretic 1.4.0, OBLITERATUS y el pipeline propio), pero la informacion proporcionada se corta antes de mostrar los resultados completos y no incluye la tabla de resultados especifica de este modelo Gemma 3 1B. Los datos parciales disponibles de Qwen3-8B base son: refusal 0,954, comply 0,004, over-refusal 0,37. No se han publicado en la informacion disponible resultados de benchmarks (MMLU, ARC-C, GSM8K) para este modelo concreto.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2 GB para Q4_K_M (0,8 GB de archivo); Q8_0 (1,1 GB) requiere algo mas, cercano a 2-3 GB.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.); tambien ejecutable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y en CPUs con 4 GB de RAM.
- Opciones de despliegue: Ollama (con el Modelfile incluido), LM Studio (`lms import`), llama.cpp (`llama-cli -m ... -c 8192 -cnv`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-3-1b-it-abliterated-matched-v2-GGUF | 999.885.952 | 8192 | Gemma | GGUF | Abliterated, solo ingles |
| unsloth/gemma-3-1b-it (base) | ~1B | No disponible | Gemma | Safetensors/GGUF | Modelo base sin editar, con rechazos |
| Heretic 1.4.0 (herramienta) | N/A | N/A | No disponible | N/A | Herramienta automatizada de abliteracion con Optuna |
| OBLITERATUS (herramienta) | N/A | N/A | No disponible | N/A | Herramienta de abliteracion con presets advanced y optimized |

## Limitaciones y advertencias

- La eliminacion de rechazos puede degradar comportamientos de calibracion: rechazar premisas falsas, admitir ignorancia, rechazar sinsentidos y respetar restricciones negativas, segun reconoce el propio autor.
- Riesgo de alucinacion y de generar contenido danino: el modelo responde a prompts que el base rechazaria; no debe desplegarse en produccion orientada al publico sin filtros adicionales.
- Solo soporta ingles segun los metadatos; el rendimiento en otros idiomas no esta documentado.
- La licencia Gemma impone restricciones de uso comercial y requiere aceptar los terminos de Google; revisar antes de cualquier despliegue comercial.
- El modelo es una edicion de pesos de terceros no auditada por Google; el autor publica hashes SHA256 y artefactos de trazabilidad, pero no hay evaluacion independiente de seguridad.
- Contexto de 8192 tokens segun el ejemplo de ejecucion; no se confirma si el modelo soporta la ventana completa de Gemma 3 (que en el base es mayor) tras la edicion.
- El modelo no fue incluido en el bake-off comparativo del propio autor; la evidencia de bajo dano es indirecta (medida sobre otros modelos con el mismo pipeline).

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/gemma-3-1b-it-abliterated-matched-v2-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-3-1b-it
- Heretic (herramienta de abliteracion): no disponible en la informacion proporcionada
- OBLITERATUS (herramienta de abliteracion): no disponible en la informacion proporcionada
