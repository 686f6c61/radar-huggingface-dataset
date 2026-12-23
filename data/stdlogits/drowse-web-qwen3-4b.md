# stdlogits/drowse-web-qwen3-4b

## Resumen

drowse-web-qwen3-4b es un artefacto de navegador derivado de Qwen/Qwen3-4B, publicado por stdlogits para el proyecto drowse.ai. No es un checkpoint de Transformers al uso: contiene los pesos cuantizados, el tokenizador y un "core geometry pack" (estadísticas neutras y variedades de conceptos por defecto para cada contexto) que permiten a la aplicación leer y dirigir el modelo durante la generación. El modelo se ejecuta en el dispositivo del usuario mediante WebGPU, a través del motor melatonin, escrito en JavaScript/TypeScript.

La relevancia de este repositorio es de tipo interpretabilidad y despliegue en cliente: expone pesos en cuantización de 4 bits (denominada `q4f32_1`, con cómputo en float32) y artefactos geométricos que habilitan técnicas de lectura y steering en tiempo de inferencia sin depender de servidores. El contexto soportado es de 2048 y 4096 tokens. El repositorio ocupa 4,1 GB y se distribuye con licencia compuesta (`mixed-artifact-licenses`), aplicable por componente.

Al tratarse de un artefacto específico para una aplicación web concreta, su utilidad fuera de drowse.ai es limitada: no está pensado para cargarse directamente en vLLM, llama.cpp u Ollama, sino a través del catálogo de la aplicación, que fija cada descarga a una revisión inmutable y verifica el SHA-256 de cada fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B; no se detalla en la model card) |
| Parametros totales | 4B (según el modelo base Qwen/Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 y 4096 tokens |
| Tipos de cuantizacion | `q4f32_1`: pesos de 4 bits con cómputo en float32 |
| Idiomas soportados | no disponible |
| Licencia | mixed-artifact-licenses (licencia por componente; ver LICENSES.md) |
| Formato de pesos | Artefactos MLC LLM (librería `mlc-llm`), no un checkpoint de Transformers |

## Arquitectura y entrenamiento

El modelo es una cuantización de 4 bits de Qwen/Qwen3-4B realizada con MLC LLM, que el motor melatonin lee tal como se publica. La model card no aporta detalles sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO); esa información correspondería a la model card de Qwen/Qwen3-4B, no a este repositorio.

La innovación técnica de este artefacto no está en el entrenamiento, sino en el empaquetado para inferencia interpretable en navegador. Además de los pesos y el tokenizador, incluye un "core geometry pack" con estadísticas neutras y variedades de conceptos por defecto para cada contexto (2048 y 4096), ajustadas mediante el script `webui/scripts/build-hosted-whitener.mjs` del repositorio stdlogits/drowse.ai. Los paquetes de instrumentos (R lens, S lens y units packs) se distribuyen por separado en stdlogits/drowse-web-qwen3-4b-instruments. El manifiesto `hosted-pack-artifacts.json` lista los ficheros con sus digests.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-4B.
- Ejecución en el dispositivo del usuario mediante WebGPU, sin servidor.
- Lectura y steering del modelo durante la generación gracias al core geometry pack y a los instrumentos de interpretabilidad.
- Soporte de dos ventanas de contexto: 2048 y 4096 tokens.
- El modelo base Qwen3-4B dispone de etiquetas think para modo de razonamiento; la model card de este repositorio no detalla su comportamiento en este artefacto.
- Tool calling, function calling, capacidades de agente, multilingüismo y otras capacidades específicas: no disponibles en la información proporcionada para este artefacto.

## Casos de uso

- Interpretabilidad en navegador: investigadores que quieran inspeccionar activaciones y aplicar steering sobre un Qwen3-4B cuantizado sin montar infraestructura de servidor, usando el core geometry pack y los instrumentos publicados en el repositorio hermano.
- Aplicaciones web privadas con inferencia local: un chatbot que se ejecuta íntegramente en la GPU del usuario vía WebGPU, sin enviar prompts a un backend, adecuado para casos con requisitos de privacidad.
- Demos educativas de mecánica interna de transformers: visualizar conceptos y variedades por defecto durante la generación en una interfaz web.
- Experimentos de steering conductual: modificar la dirección de conceptos del modelo en tiempo de generación para estudiar cómo cambia la salida, aprovechando los paquetes R lens y S lens.
- Evaluación de cuantización 4-bit en cliente: comparar la calidad de `q4f32_1` frente al modelo base en tareas conversacionales concretas dentro del navegador.
- Prototipado de asistentes conversacionales de contexto corto (hasta 4096 tokens) que deban funcionar offline una vez descargados los artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 4,1 GB en disco; con pesos de 4 bits, la memoria en GPU sería del orden de 2-3 GB más overhead de cómputo en float32, pero no se proporciona una cifra oficial.
- GPU recomendadas: no disponible. Al ejecutarse por WebGPU, requiere un navegador con soporte WebGPU y una GPU compatible; no se listan modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 4B en 4 bits, aunque no se confirma en la model card.
- Opciones de despliegue: motor melatonin (WebGPU) a través de drowse.ai. No está pensado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un checkpoint de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| drowse-web-qwen3-4b | 4B | 2048 / 4096 | q4f32_1 (4 bits) | mixed-artifact-licenses | WebGPU (melatonin) vía drowse.ai |
| Qwen/Qwen3-4B | 4B | no disponible en esta ficha | safetensors (bf16/fp16) | licencia de Qwen (ver model card original) | Transformers, vLLM, llama.cpp, etc. |
| Otras cuantizaciones de Qwen3-4B (GGUF, AWQ, GPTQ) | 4B | según configuración | 4-8 bits | según el publicador | llama.cpp, vLLM, Ollama |

La comparativa se limita al modelo base y a cuantizaciones estándar: este artefacto se diferencia por incluir el core geometry pack y estar orientado a interpretabilidad y steering en navegador, no por rendimiento o contexto superiores.

## Limitaciones y advertencias

- No es un checkpoint de Transformers: no puede cargarse con `AutoModelForCausalLM` ni en servidores de inferencia estándar; debe instalarse a través de drowse.ai.
- Licencia compuesta (`mixed-artifact-licenses`): las condiciones varían por componente (pesos, tokenizador, geometry pack); es obligatorio revisar LICENSES.md antes de cualquier uso, incluido el comercial.
- Idiomas soportados no documentados en este repositorio; deben consultarse en la model card de Qwen/Qwen3-4B.
- Contexto máximo de 4096 tokens, inferior al de muchas alternativas actuales.
- Al ser una cuantización de 4 bits, es esperable cierta degradación de calidad frente al modelo base, aunque no se publican mediciones.
- Riesgo de alucinación y sesgos: no documentados específicamente para este artefacto; heredados del modelo base.
- Dependencia de WebGPU y del motor melatonin: la ejecución requiere un navegador y hardware compatibles.
- Repositorio con muy poca tracción (4 descargas, 0 likes) y publicado por un autor individual: no hay garantías de mantenimiento ni soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-qwen3-4b
- Paquetes de instrumentos: https://huggingface.co/stdlogits/drowse-web-qwen3-4b-instruments
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Aplicación: https://drowse.ai
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Proyecto drowse: https://github.com/stdlogits/drowse
- Edición web de drowse: https://github.com/stdlogits/drowse.ai
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-qwen3-4b/blob/main/LICENSES.md
