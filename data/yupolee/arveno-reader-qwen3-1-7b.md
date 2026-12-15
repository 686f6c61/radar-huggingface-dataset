# YUPOLEE/arveno-reader-qwen3-1.7b

## Resumen

Arveno Reader (Qwen3-1.7B, 4-bit MLX) es un modelo derivado de Qwen/Qwen3-1.7B, publicado por YUPOLEE, afinado con LoRA y cuantizado a 4 bits para su uso con MLX Swift en un iPhone. Forma parte de Arveno, un asistente para iOS que se ejecuta integramente en el dispositivo, y su funcion es convertir lo que el usuario dice al telefono (mayoritariamente chino tradicional, uso de Taiwan) en un comando JSON pequeno que la app muestra en una tarjeta de confirmacion antes de ejecutar cualquier accion.

El modelo no es conversacional: ante una peticion de chat devuelve `{"a":"none"}` y las preguntas sobre el mundo exterior se traducen en una busqueda web (`{"a":"web",...}`). El modo de razonamiento (etiquetas think) esta siempre desactivado mediante la plantilla de chat. La version v7, de diciembre de 2026, se entreno con unas 7.300 frases, 3.367 de ellas escritas a mano en mandarin hablado natural de Taiwan, y alcanza un 94,4 % de acierto de accion y detalles de extremo a extremo sobre 375 frases retenidas.

Es relevante porque muestra un patron de despliegue muy concreto: un modelo pequeno de 1.700 millones de parametros, cuantizado a 4 bits (unos 0,98 GB), pensado para ejecucion local en movil con un dominio estrecho y una salida estructurada verificable, en lugar de un asistente generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-1.7B), afinado con LoRA, fusionado y cuantizado a 4 bits para MLX Swift |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Chino (zh) e ingles (en); el caso de uso principal es mandarin hablado de Taiwan |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX); el repo ocupa 1,9 GB y el modelo en uso unos 0,98 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer de 1.700 millones de parametros, y se ha adaptado mediante LoRA sobre ese base. Posteriormente los adaptadores se fusionan con los pesos base y el conjunto se cuantiza a 4 bits para MLX Swift, lo que permite la inferencia en el telefono. El modo de razonamiento del modelo base se elimina a nivel de plantilla de chat, de modo que la generacion no produce trazas de pensamiento.

El entrenamiento de la version v7 (14 de diciembre de 2026) utilizo aproximadamente 7.300 frases, de las cuales 3.367 fueron escritas a mano en mandarin hablado natural de Taiwan. No se dispone de informacion sobre el numero de tokens totales, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realizo sobre 375 frases retenidas, con un 94,4 % de acierto de accion y detalles de extremo a extremo.

## Capacidades

- Conversion de lenguaje natural hablado (chino tradicional, uso de Taiwan) en un comando JSON pequeno y estructurado.
- Salida restringida a un esquema de acciones: cuando la entrada no corresponde a ninguna accion, devuelve `{"a":"none"}`; cuando es una pregunta sobre el mundo exterior, devuelve `{"a":"web",...}` para derivar a busqueda web.
- Modo de razonamiento (etiquetas think) siempre desactivado por diseno.
- No es un modelo conversacional: no mantiene chat abierto ni responde preguntas generales por si mismo.
- Soporte bilingue limitado a chino e ingles, con sesgo hacia el mandarin hablado de Taiwan.
- Ejecucion local en dispositivo (on-device) en iOS mediante MLX Swift.
- No se documenta soporte de tool calling generico, agentes multi-paso ni capacidades de vision o audio.

## Casos de uso

- Control por voz de un asistente en iPhone: el modelo traduce una frase hablada en un comando JSON que la app presenta en una tarjeta de confirmacion antes de ejecutar la accion, lo que reduce el riesgo de ejecuciones no deseadas.
- Automatizacion de tareas del telefono con confirmacion previa: abrir apps, crear recordatorios o enviar mensajes se pueden mapear a acciones concretas y verificables por el usuario.
- Enrutado de preguntas hacia busqueda web: las consultas que el modelo detecta como preguntas sobre el mundo exterior se transforman en `{"a":"web",...}` y se delegan a un buscador, evitando respuestas inventadas.
- Asistente offline y privado: al ejecutarse integramente en el dispositivo, no requiere cuenta ni envia texto del usuario en la descarga de los ficheros, lo que encaja en escenarios de privacidad estricta.
- Prototipado de interfaces de voz en movil: sirve como referencia para equipos que quieran construir un parser de intenciones local con un modelo de 1.700 millones de parametros y salida JSON.
- Integracion en pipelines de validacion de comandos: el esquema JSON de salida permite validar la accion antes de ejecutarla y registrar fallos de interpretacion para mejorar el conjunto de entrenamiento.
- Investigacion sobre afinado con LoRA de modelos pequenos para dominios estrechos: el caso documenta un flujo completo de LoRA, fusion y cuantizacion a 4 bits para MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion proporcionado por el autor es el acierto de extremo a extremo sobre 375 frases retenidas:

| Metrica | Valor |
|---|---|
| Acierto de accion y detalles (end to end), 375 frases retenidas | 94,4 % |
| Frases de entrenamiento (v7) | ~7.300 |
| Frases escritas a mano en mandarin hablado de Taiwan | 3.367 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 0,98 GB para los pesos en 4 bits; el consumo real depende del runtime MLX y del contexto, no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el destino declarado es ejecucion en iPhone mediante MLX Swift.
- Cabe en GPU de consumo: si, por tamano (menos de 1 GB en 4 bits), aunque el formato MLX esta orientado a Apple Silicon y a iOS, no a CUDA.
- Opciones de despliegue: MLX Swift en iOS; no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arveno Reader (Qwen3-1.7B, 4-bit MLX) | 1.700 M | No disponible | 94,4 % de acierto de accion en 375 frases retenidas (dominio propio) | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3-1.7B (base) | 1.700 M | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros modelos de 1-2 B para parsing de intenciones | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de la misma categoria no esta documentada en la informacion proporcionada; el unico punto de referencia claro es el modelo base Qwen3-1.7B, del que este es un derivado afinado y cuantizado.

## Limitaciones y advertencias

- Modelo de dominio muy estrecho: no mantiene conversacion; ante chat devuelve `{"a":"none"}`, por lo que no debe usarse como asistente generico.
- Idiomas limitados a chino e ingles, con sesgo hacia el mandarin hablado de Taiwan; el rendimiento fuera de ese registro no esta documentado.
- El 94,4 % de acierto implica aproximadamente un 5,6 % de fallos en la evaluacion del autor, por lo que la confirmacion en tarjeta antes de ejecutar acciones es imprescindible en produccion.
- Riesgo de alucinacion en la interpretacion de comandos: una accion mal parseada podria ejecutar algo no deseado si no se valida el JSON.
- El formato MLX Swift limita su despliegue a Apple Silicon e iOS; no hay pesos GGUF ni safetensors estandar para CUDA documentados.
- Restricciones de licencia: Apache 2.0, igual que el modelo base, permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YUPOLEE/arveno-reader-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
