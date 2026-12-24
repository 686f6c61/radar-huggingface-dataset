# tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-8bit

## Resumen

`tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-8bit` es una cuantizacion en 8 bits para el framework MLX de Apple del modelo `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`, un modelo de tipo mixture-of-experts (MoE) de la familia Qwen4 con aproximadamente 35 000 millones de parametros totales y unos 3 000 millones activos por token (segun la nomenclatura A3B del identificador). El autor de la cuantizacion es el usuario `tuhoiisa`, mientras que el modelo base pertenece a OS-Software.

Se trata de una variante "uncensored" o "abliterated", es decir, con el comportamiento de rechazo reducido mediante tecnicas de modificacion de pesos, orientada a generacion de texto y conversacion en ingles y japones. La relevancia de esta publicacion reside en que ofrece el modelo en formato MLX de 8 bits, pensado para ejecutarse en hardware Apple Silicon (Mac con chips M-series) mediante la libreria MLX de Apple, lo que facilita la inferencia local en equipos de escritorio sin GPU dedicada NVIDIA.

El repositorio ocupa 59,9 GB y esta licenciado bajo Apache 2.0. No hay informacion publicada sobre datos de entrenamiento, benchmarks ni detalles arquitectonicos mas alla de los tags de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), familia Qwen4; detalles internos no disponibles |
| Parametros totales | No disponible (el identificador indica 35B; el recuento de parametros aparece sin verificar en la ficha de Hugging Face) |
| Parametros activos | No disponible (el identificador indica A3B, aproximadamente 3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

La informacion disponible unicamente indica que se trata de un modelo MoE de la familia Qwen4 (tag `qwen4_moe`), con una cuantizacion de 8 bits realizada para la libreria MLX de Apple. El identificador sugiere 35 000 millones de parametros totales y 3 000 millones activos, pero no hay documentacion tecnica en la model card que confirme dimensiones de capas, numero de expertos, funcion de activacion, ni mecanismos de atencion.

No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento. La variante es del tipo "abliterated"/"uncensored", lo que implica una modificacion post-entrenamiento para reducir los rechazos, pero el metodo especifico no esta documentado en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables en la familia Qwen4, aunque no documentadas explicitamente en la informacion disponible.
- Soporte multilingue limitado a ingles y japones segun los metadatos.
- Comportamiento "uncensored": el modelo esta modificado para reducir rechazos ante solicitudes que otros modelos alineados rechazarian.
- Soporte de tool calling, function calling, agentes o modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como referencia para estudiar el efecto de la ablacion de pesos sobre el comportamiento de rechazo, comparando respuestas con la version alineada del modelo base.
- Generacion creativa sin restricciones de contenido: escritura de ficcion, guiones o narrativa donde el autor necesita un modelo que no introduzca rechazos sistematicos por motivos de contenido sensible.
- Desarrollo local en Apple Silicon: ejecucion de un modelo MoE de gran tamano en un Mac con chip M-series mediante MLX, sin necesidad de GPU NVIDIA ni conexion a la nube.
- Prototipado de asistentes conversacionales en japones o ingles: conversaciones multi-turno en entornos de desarrollo donde se controla el hardware local.
- Red teaming y evaluacion de robustez: generacion de contenido adversarial controlada para probar sistemas de moderacion o filtros de seguridad.
- Experimentacion con cuantizacion en MLX: comparacion de la calidad de la cuantizacion 8 bits frente al modelo base en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 59,9 GB, lo que da una cota superior del espacio en disco necesario.
- Hardware recomendado: Apple Silicon (Mac con chips M-series) con memoria unificada suficiente para alojar los pesos, dado que el formato es MLX y la libreria esta disenada para ejecucion en GPU/ANE de Apple.
- Cabeza en GPU consumer: no aplica directamente, ya que MLX no es el formato habitual para GPU NVIDIA; para esas GPUs habria que convertir o descargar una cuantizacion GGUF/safetensors del modelo base.
- Opciones de despliegue: MLX (libreria indicada en la model card). No se documentan opciones adicionales como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni documentacion de modelos comparables de la misma familia o tamano.

## Limitaciones y advertencias

- Alucinacion: al ser una variante "uncensored" con el alineamiento reducido, es esperable una menor tendencia a declinar peticiones, pero tambien un mayor riesgo de respuestas factualmente incorrectas o inapropiadas en dominios sensibles.
- Sesgos: no hay documentacion sobre evaluaciones de sesgo; el proceso de abliteration puede alterar el comportamiento del modelo de formas no controladas.
- Idiomas: solo ingles y japones segun los metadatos; el espanol no esta oficialmente soportado.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base original (Qwen4) y las implicaciones de la modificacion "abliterated".
- Caveat para produccion: la ausencia de benchmarks y de documentacion tecnica hace arriesgado desplegar el modelo en entornos productivos sin una evaluacion propia previa.
- El recuento de parametros aparece sin verificar en la ficha de Hugging Face, por lo que el tamano real de los pesos no puede confirmarse a partir de la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-8bit
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
