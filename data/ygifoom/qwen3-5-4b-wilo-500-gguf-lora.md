# yGifoom/Qwen3.5-4B-Wilo-500-GGUF-LoRA

## Resumen

Qwen3.5-4B-Wilo-500-GGUF-LoRA es un adaptador LoRA publicado por el usuario yGifoom sobre el modelo base Qwen3.5-4B en formato GGUF (concretamente la cuantizacion Q4_K_M distribuida por Unsloth). El adaptador esta orientado a "Wilo", un asistente de acompanamiento para la navegacion en dispositivo ("on-device browsing accountability companion"), es decir, una herramienta que ayuda al usuario a gestionar y justificar su tiempo de navegacion mediante extensiones de tiempo controladas.

El adaptador se entrena sobre 500 ejemplos sinteticos de extension de tiempo y se evalua con escenarios de cuaderno de trabajo de un solo turno calificados por humanos. No se trata de un modelo completo, sino de un delta de pesos que debe cargarse junto al modelo base exacto indicado (revision e87f176479d0855a907a41277aca2f8ee7a09523, archivo Qwen3.5-4B-Q4_K_M.gguf) mediante un runtime GGUF con soporte de LoRA.

La relevancia es limitada y muy especifica: el repositorio no registra descargas ni likes, no documenta idiomas soportados ni pipeline, y el modelo base Qwen3.5-4B no esta descrito en la informacion disponible. El interes principal reside en el patron de despliegue: un adaptador pequeno en GGUF que se aplica sobre una cuantizacion de 4 bits para ejecucion local en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base Qwen3.5-4B en GGUF; arquitectura del base no disponible |
| Parametros totales | 917.504 (dato reportado en safetensors del adaptador); el modelo base Qwen3.5-4B no detalla parametros en la informacion disponible |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; base en Q4_K_M (archivo Qwen3.5-4B-Q4_K_M.gguf); adaptador en wilo-500-lora.gguf |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA y base) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo: se aplica sobre el modelo base Qwen3.5-4B en su cuantizacion Q4_K_M con escala LoRA 1. El entrenamiento se realizo sobre 500 ejemplos sinteticos de extension de tiempo, segun indica la model card. No se especifican hiperparametros de entrenamiento (rango, alpha, modulos objetivo), numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La evaluacion se describe como escenarios de cuaderno de trabajo de un solo turno calificados por humanos.

La innovacion tecnica destacable es el empaquetado: tanto el adaptador como el base se distribuyen en GGUF, lo que permite aplicar el LoRA en runtimes locales con soporte de adaptadores sin necesidad de fusionar pesos. Se proporciona el SHA-256 del adaptador (2d10f498a68f37c3488462f0c8f09fb9e06c94bde5588940df52f114fc6b9e86) para verificacion de integridad.

## Capacidades

- Acompanamiento en la gestion de tiempo de navegacion: el adaptador esta especializado en generar respuestas de extension de tiempo dentro del flujo de "Wilo".
- Razonamiento de un solo turno: la evaluacion se limita a escenarios de cuaderno de trabajo de un solo turno.
- Generacion de texto en el dominio especifico del asistente de accountability.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Asistente local de gestion de tiempo de navegacion: el adaptador se carga junto al base Q4_K_M en un runtime GGUF con LoRA para ofrecer respuestas de extension de tiempo en el dispositivo, sin enviar datos a la nube.
- Extension de navegador con privacidad por diseno: al ejecutarse en local sobre una cuantizacion de 4 bits, permite integrar el asistente en una extension sin depender de una API externa.
- Prototipado rapido de flujos de accountability: los 500 ejemplos sinteticos sirven como referencia para replicar el formato de cuaderno de trabajo en pruebas de concepto.
- Evaluacion de tecnicas de adaptacion LoRA sobre GGUF: el repositorio documenta revision, archivo y SHA-256 del adaptador, lo que facilita reproducir la carga en pipelines de investigacion.
- Despliegue en equipos de bajos recursos: el uso de Q4_K_M reduce la huella de memoria frente a precisiones mayores, adecuado para portatiles sin GPU dedicada.
- Verificacion de integridad en produccion: el hash SHA-256 publicado permite validar el artefacto antes de cargarlo en un runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un base de 4B en Q4_K_M, la huella tipica ronda los 3-4 GB, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; el formato GGUF Q4_K_M sugiere viabilidad en GPU de consumo, pero no se aportan datos.
- Opciones de despliegue: runtime GGUF con soporte de LoRA (requisito explicito de la model card); no se enumeran runtimes concretos como llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El adaptador depende de un base exacto y una revision concreta (e87f176479d0855a907a41277aca2f8ee7a09523, Qwen3.5-4B-Q4_K_M.gguf); cargarlo sobre otra revision o cuantizacion puede degradar o invalidar el comportamiento.
- Requiere un runtime GGUF con soporte de LoRA; no funciona como modelo autonomo.
- Entrenado sobre solo 500 ejemplos sinteticos, lo que limita la generalizacion fuera del dominio de extension de tiempo.
- Evaluacion limitada a escenarios de un solo turno calificados por humanos; no hay evidencia sobre conversaciones multi-turno.
- Riesgo de alucinacion no cuantificado; no se publican metricas de fidelidad.
- Sesgos conocidos: no disponibles.
- Idiomas soportados no declarados; no se garantiza calidad fuera del idioma de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener sus propias condiciones; verificar la licencia de Qwen3.5-4B antes de produccion.
- Repositorio sin descargas ni likes y creado y actualizado el mismo dia (2026-12-05), lo que indica ausencia de validacion por la comunidad.
- El dato de parametros totales (917.504) corresponde al adaptador, no al modelo base; no debe interpretarse como tamano del modelo completo.

## Enlaces

- Hugging Face: https://huggingface.co/yGifoom/Qwen3.5-4B-Wilo-500-GGUF-LoRA
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
