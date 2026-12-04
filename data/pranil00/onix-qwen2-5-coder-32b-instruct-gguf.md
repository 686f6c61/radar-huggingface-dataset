# pranil00/ONIX-Qwen2.5-Coder-32B-Instruct-GGUF

## Resumen

ONIX-Qwen2.5-Coder-32B-Instruct-GGUF es una cuantización en formato GGUF del modelo Qwen2.5-Coder-32B-Instruct, publicada por el usuario pranil00 bajo la etiqueta de comunidad "ONIX". No se trata de un modelo entrenado desde cero, sino de una conversión de pesos del modelo original de Alibaba Qwen a cuantización Q4_K_M mediante llama.cpp, con el objetivo de reducir el espacio en disco y los requisitos de memoria para permitir su ejecución en hardware más modesto.

El modelo base, Qwen2.5-Coder-32B-Instruct, es un transformer denso de 32.763.876.352 parámetros especializado en generación de código, con capacidad conversacional e instrucciones. Esta versión cuantizada ocupa 18,49 GB de pesos GGUF (frente a los aproximadamente 65 GB en precisión completa) y está pensada para despliegues locales con Ollama o llama.cpp.

La relevancia de esta ficha radica en que permite ejecutar un modelo de código de 32B en estaciones de trabajo con GPU de consumo alto o incluso en Apple Silicon, manteniendo la licencia Apache 2.0 del original. El repositorio acumula 1349 descargas y fue creado el 28 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-Coder-32B-Instruct) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 131.072 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (18,49 GB de pesos; repo de 19,9 GB) |

## Arquitectura y entrenamiento

Esta publicacion no entrena ningun modelo: es una conversion de pesos del Qwen2.5-Coder-32B-Instruct original a GGUF con cuantizacion Q4_K_M, realizada segun la model card "en Apple Silicon Metal" y verificada mediante llama.cpp. La arquitectura subyacente es la del transformer denso de Qwen2.5-Coder, con atención por ventanas deslizantes y RoPE, aunque la model card no detalla capas, cabezas ni dimensiones ocultas.

No se proporciona informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, fases de RLHF/DPO) en la informacion disponible. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia cuantizacion Q4_K_M, que aplica cuantizacion de bloques con escalas por grupo para preservar la calidad en las capas mas sensibles.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion, heredadas del modelo base Qwen2.5-Coder-32B-Instruct.
- Razonamiento y resolucion de problemas de programacion, incluyendo explicacion de codigo y depuracion.
- Capacidad conversacional multi-turno (etiqueta "conversational" y pipeline text-generation).
- Soporte de instrucciones y formato chat del modelo base (no se detalla plantilla en la model card).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: ejecutable con Ollama mediante `ollama run pranil00/ONIX-Qwen2.5-Coder-32B-Instruct-GGUF`, adecuado para desarrolladores que quieren un asistente de 32B sin depender de la nube.
- Autocompletado y generacion de funciones en el IDE: el modelo base esta especializado en código, y la cuantizacion Q4_K_M mantiene calidad suficiente para sugerencias en linea con latencia aceptable en GPU de consumo.
- Refactorizacion y explicacion de codigo legacy: se puede alimentar con fragmentos de codigo y pedir explicaciones o reescrituras, aprovechando la ventana de contexto del modelo base.
- Generacion de tests unitarios: útil en pipelines de CI/CD donde se quiera generar pruebas a partir de descripciones o firmas de funciones, ejecutando el modelo en un servidor con llama.cpp.
- Prototipado de agentes de codigo: al ser compatible con endpoints y con llama.cpp, puede integrarse en frameworks de agentes que consuman una API compatible con OpenAI.
- Educacion y formacion: servir como tutor de programacion en entornos sin conexion, gracias a que los pesos son locales y la licencia Apache 2.0 permite uso interno sin restricciones adicionales.
- Despliegue en Apple Silicon: la model card indica que la cuantizacion se realizo en Metal, por lo que es una opcion natural para equipos Mac con memoria unificada suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q4_K_M ocupan 18,49 GB, por lo que se necesitan al menos ~20 GB de VRAM o memoria unificada para cargar el modelo, mas overhead de contexto KV cache.
- GPU recomendadas: A100 40GB, H100, RTX 4090 (24 GB, ajustado), RTX 3090 (24 GB), o Apple Silicon con 32 GB o mas de memoria unificada.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con 24 GB de VRAM (con contexto limitado) y en Mac con 32 GB+ de memoria unificada.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-Qwen2.5-Coder-32B-Instruct-GGUF`), llama.cpp (`llama-cli -m Qwen2.5-Coder-32B-Instruct-Q4_K_M.gguf`), y servidores compatibles con endpoints GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-Qwen2.5-Coder-32B-Instruct-GGUF (este) | 32,76B | no disponible | Q4_K_M | Apache 2.0 | Hugging Face, Ollama |
| Qwen/Qwen2.5-Coder-32B-Instruct | 32,76B | no disponible | safetensors (full) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen2.5-Coder-32B | 32,76B | no disponible | multiples (Q4, Q5, Q8) | Apache 2.0 | Hugging Face (varios autores) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion Q4_K_M, existe una perdida de precision respecto al modelo original en safetensors; puede afectar a tareas de razonamiento complejo o código muy especializado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la model card.
- Riesgo de alucinacion inherente al modelo base, especialmente en APIs y librerias poco comunes.
- La model card no especifica idiomas soportados ni plantilla de chat, lo que puede provocar respuestas inconsistentes si no se usa el formato correcto.
- El autor es un particular (pranil00) y no el equipo oficial de Qwen: conviene verificar la integridad de los pesos antes de usarlos en produccion.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero esta publicacion no anade garantias ni soporte.
- La fecha de creacion (2026) y la falta de actualizaciones recientes deben tenerse en cuenta para despliegues a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Qwen2.5-Coder-32B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- llama.cpp (herramienta de cuantizacion e inferencia): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
