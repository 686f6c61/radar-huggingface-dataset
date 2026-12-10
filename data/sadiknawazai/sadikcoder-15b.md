# SadikNawazAI/sadikcoder-15b

## Resumen

SadikCoder 15B es un reempaquetado del modelo DolphinCoder StarCoder2 15B, un modelo de generacion de codigo desarrollado originalmente por Cognitive Computations a partir de StarCoder2-15B de BigCode. El autor, SadikNawazAI, publica el mismo blob Q4_0 GGUF que la version oficial de Ollama, sin ninguna modificacion de pesos, fine-tuning ni recuantizacion; el unico cambio es un Modelfile con un system prompt corregido y un contexto por defecto reducido a 4096 tokens. Se trata, por tanto, de una redistribucion, no de un modelo nuevo.

El modelo subyacente es un transformer denso de tipo StarCoder2 con 15.957.913.600 parametros (aproximadamente 16B) y 6144 dimensiones ocultas, especializado en generacion de codigo y con un contexto nativo de 16.384 tokens. La version publicada aqui esta cuantizada a Q4_0 en formato GGUF, ocupa 9,1 GB y esta pensada para ejecucion local mediante Ollama, LM Studio o llama.cpp.

Su relevancia es practica: ofrece una via sencilla para ejecutar un modelo de codigo de 15B en hardware de consumo, con instrucciones de despliegue para las herramientas locales mas habituales. Conviene tener presente que DolphinCoder es un modelo sin censura (uncensored), por lo que sus respuestas deben tratarse como no confiables y revisarse antes de usarlas en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StarCoder2 (transformer denso), 6144 dimensiones ocultas |
| Parametros totales | 15.957.913.600 (~16B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens nativos; 4.096 recomendados por el autor |
| Tipos de cuantizacion | Q4_0 (GGUF); no se ofrecen otras en este repositorio |
| Idiomas soportados | Ingles (en) |
| Licencia | BigCode OpenRAIL-M v1 |
| Formato de pesos | GGUF (9.065.417.952 bytes) |

## Arquitectura y entrenamiento

El modelo base es StarCoder2-15B, un transformer decoder-only denso desarrollado por BigCode, con 6144 dimensiones ocultas y un contexto nativo de 16.384 tokens. Sobre esa base, Cognitive Computations aplico un fine-tuning qLoRA para producir DolphinCoder StarCoder2 15B, orientado a generacion de codigo y con el caracteristico enfoque sin censura de la familia Dolphin. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO.

SadikCoder 15B no introduce ninguna innovacion arquitectonica ni de entrenamiento: es el blob oficial `dolphincoder:15b` de Ollama, identico byte a byte (SHA-256 `338f3218c250672ae8a00677fc1cf879b675ae786322d57f80ca6dfb1f88b76d`), reempaquetado con un Modelfile que corrige el system prompt (indica "packaged by Sadik Nawaz" en lugar de "created by Sadik Nawaz") y fija un contexto por defecto de 4096 tokens. El GGUF incluye una plantilla de chat ChatML.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion, heredada de StarCoder2 y del fine-tuning de DolphinCoder.
- Generacion de texto general y conversacion, con plantilla ChatML.
- Razonamiento sobre codigo: explicacion, refactorizacion y correccion de fragmentos.
- Capacidad conversacional multi-turno limitada por el contexto configurado (4096 tokens por defecto).
- Ejecucion local en CPU o GPU mediante Ollama, LM Studio y llama.cpp.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de codigo local sin conexion: el modelo puede ejecutarse en un portatil o estacion de trabajo con 10-12 GB de RAM o VRAM libres, respondiendo a peticiones de generacion de funciones y scripts sin enviar datos a servicios externos.
- Prototipado rapido de scripts: util para generar esqueletos de codigo en Python, JavaScript u otros lenguajes durante fases de exploracion, revisando siempre el resultado antes de integrarlo.
- Educacion y aprendizaje: sirve para explicar fragmentos de codigo o proponer ejercicios en un entorno controlado, con la advertencia de que puede alucinar APIs inexistentes.
- Automatizacion de tareas de refactorizacion sencillas: con contexto de 4096 tokens puede procesar funciones y ficheros pequenos para renombrar variables, simplificar logica o anadir comentarios.
- Laboratorio de investigacion sobre modelos sin censura: permite estudiar el comportamiento de un modelo sin alineacion y disenar capas de seguridad propias antes de exponerlo.
- Despliegue en entornos con requisitos de privacidad: al ser un GGUF ejecutable con llama.cpp, puede integrarse en pipelines internos donde no se permite el uso de APIs en la nube.
- Base para experimentos de cuantizacion y evaluacion: al ser un Q4_0 estandar, sirve como referencia para comparar calidad frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento aportado por el autor es una prueba en Windows 11 con Ollama y CPU unicamente, que respondio correctamente a un prompt de Python a aproximadamente 1,8 tokens por segundo.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q4_0 ocupa 9,1 GB; se necesitan aproximadamente 10-12 GB libres de RAM o VRAM, mas espacio adicional para el contexto.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, encaja en GPUs con 12 GB o mas de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo con 12 GB o mas de VRAM; con menos memoria puede ejecutarse parcialmente en CPU, con penalizacion de velocidad.
- Opciones de despliegue: Ollama (`ollama run hf.co/SadikNawazAI/sadikcoder-15b`), LM Studio, llama.cpp (`llama-cli` y `llama-server`). No se documenta soporte de vLLM ni TGI para este formato GGUF.
- Latencia y throughput: en CPU, aproximadamente 1,8 tokens/s segun la prueba del autor; no hay datos publicados para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SadikCoder 15B | ~16B | 16.384 nativo (4.096 recomendado) | GGUF Q4_0 | BigCode OpenRAIL-M v1 | Repack sin modificaciones de DolphinCoder |
| DolphinCoder StarCoder2 15B | ~16B | 16.384 | safetensors / GGUF | BigCode OpenRAIL-M v1 | Modelo original de Cognitive Computations |
| StarCoder2-15B | ~16B | 16.384 | safetensors | BigCode OpenRAIL-M v1 | Modelo base de BigCode, sin fine-tuning Dolphin |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: puede generar contenido inseguro, sesgado o ilegal; los autores originales recomiendan anadir una capa de alineacion antes de servirlo.
- Riesgo alto de alucinacion en codigo: puede inventar APIs, ignorar instrucciones o producir codigo roto; es imprescindible ejecutar tests.
- No es un modelo entrenado por Sadik Nawaz: es un reempaquetado de DolphinCoder, sin fine-tuning ni recuantizacion.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Contexto recomendado de 4096 tokens, muy por debajo del nativo de 16.384, lo que limita conversaciones y ficheros largos.
- Licencia BigCode OpenRAIL-M v1: permite uso comercial con restricciones de uso (clausulas de uso aceptable); conviene revisar los terminos antes de desplegar en produccion.
- Rendimiento en CPU muy lento (1,8 tokens/s); se recomienda GPU.
- Repositorio sin descargas ni likes en el momento de la consulta, sin validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SadikNawazAI/sadikcoder-15b
- Modelo base: https://huggingface.co/dphn/dolphincoder-starcoder2-15b
- Showcase del autor: https://huggingface.co/spaces/SadikNawazAI/sadik-ai
- Coleccion de modelos del autor: https://huggingface.co/collections/SadikNawazAI/sadik-ai-portable-local-models-6b1a5e75bf53a610288ea1ad
