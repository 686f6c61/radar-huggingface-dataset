# theorionic/slab-coder-4.5b-32k

## Resumen

slab-coder-4.5b-32k es un modelo de generacion de codigo desarrollado por TheOrionic, un laboratorio de investigacion. Se trata de un fine-tune supervisado del modelo base theorionic/slab-coder-4.5b, al que se ha extendido la ventana de contexto hasta 32.768 tokens mediante YaRN (factor 8) y sobre el que se ha realizado un primer ajuste supervisado orientado a tareas de agente y chat. El modelo emplea una arquitectura poco convencional: un backbone transformer compacto de 0,93B de parametros acoplado a una memoria entrenada de 3,62B de parametros que sustituye el bloque feed-forward en dos capas.

La innovacion principal reside en esa memoria: en lugar de una FFN clasica, un router selecciona 4 slabs (tablas de 4.096 filas entrenadas de clave y valor) por token, y el token atiende sobre las filas de esos slabs. La memoria no contiene texto; sus filas son parametros entrenados. El modelo totaliza 4,5B de parametros, 24 capas, anchura 1.792 y 14 cabezas de atencion, con 8 capas de memoria y 3.072 slabs en total.

Es relevante por su caracter experimental: propone una alternativa a la FFN densa basada en memoria direccionable entrenada, y se distribuye con licencia Apache-2.0. No es un modelo de Transformers: requiere el motor propio mpengine (Rust) para su inferencia, lo que limita su integracion en ecosistemas habituales como vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone compacto y memoria entrenada (slabs) en lugar de FFN en 2 capas |
| Parametros totales | 4,5B (0,93B backbone + 3,62B memoria) |
| Parametros activos | no disponible (no es MoE; el router selecciona 4 slabs por token) |
| Longitud de contexto | 32.768 tokens (YaRN, factor 8) |
| Tipos de cuantizacion | q8 en mpengine (conversion con `--dtype q8`); otros tipos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Flax parameters en `model.msgpack` (11 GB), mas `model.config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura combina un backbone transformer de 24 capas, anchura 1.792 y 14 cabezas con una memoria entrenada que reemplaza el bloque feed-forward en dos capas. La memoria se organiza en 8 capas de memoria y 3.072 slabs en total; cada slab es una tabla de 4.096 filas entrenadas de clave y valor. Para cada token, un router selecciona 4 slabs y el token atiende sobre sus filas. Las filas son parametros, no texto, por lo que la memoria no almacena conocimiento en forma literal. El tokenizador es un BPE byte-level de 65.536 tokens.

El entrenamiento se desarrollo en tres fases: primero el modelo de 4k tokens y despues 13B tokens adicionales a 32k de contexto; a continuacion un fine-tune supervisado sobre 3,06B tokens de datos de agente y chat, con la perdida calculada solo sobre los turnos del asistente; y finalmente 77 pasos adicionales sobre un pequeno conjunto de tareas de shell-agent para que los comandos salgan en el formato correcto. Los datos fueron filtrados por licencia, se redactaron secretos y direcciones de correo, y se eliminaron filas que reclamaban una identidad de modelo. El dataset incluye AgentLogs de RISEN Lab (CC BY 4.0), trayectorias de SWE-agent (MIT), conjuntos de tool-calling (Apache-2.0, CC BY 4.0, MIT) y tareas de shell resueltas por openbmb/MiniCPM5-2B (Apache-2.0). El entrenamiento se apoyo en Cloud TPUs de Google TPU Research Cloud.

## Capacidades

- Generacion de codigo en ingles: el modelo esta especializado en completar y generar codigo, con formato de prompt basado en tokens especiales (`<|system|>`, `<|user|>`, `<|assistant|>`, `<|shell|>`, `<|/shell|>`, `<|end|>`).
- Tool calling y function calling: entrenado sobre conjuntos de tool-calling, con soporte de turnos de shell mediante los tokens `<|shell|>` y `<|/shell|>`.
- Tareas de agente: ajustado sobre trayectorias de SWE-agent y tareas de shell, orientado a la resolucion de comandos y pasos multi-turno.
- Contexto largo: ventana de 32.768 tokens, adecuada para repositorios y conversaciones extensas.
- Chat multi-turno: fine-tune supervisado sobre datos de agente y chat con perdida en los turnos del asistente.
- Lectura parcial de slabs: la opcion `--slab-rows 32` permite leer solo 32 filas de cada slab seleccionado, aunque los pesos no fueron entrenados para ello y su perdida con lectura de filas no se ha medido.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Sin modo thinking, vision ni audio documentados.

## Casos de uso

- Autocompletado de codigo en editor: el modelo puede completar funciones a partir de un prompt como `def fibonacci(n):`, con contexto de 32k tokens para incluir el archivo completo o varios modulos relacionados.
- Generacion de comandos de shell: gracias al ajuste sobre tareas de shell-agent y a los tokens `<|shell|>`, puede producir comandos en el formato esperado dentro de un pipeline de automatizacion.
- Experimentacion en investigacion: util para estudiar arquitecturas con memoria entrenada direccionable frente a FFN densas, comparando calidad y coste de inferencia en el motor mpengine.
- Prototipado de asistentes de codigo con tool calling: integrable en flujos donde el modelo emite llamadas a herramientas definidas por el usuario, aprovechando el entrenamiento sobre conjuntos de tool-calling.
- Analisis de repositorios de tamano medio: la ventana de 32.768 tokens permite procesar varios archivos o un diff extenso en una sola pasada para tareas de resumen o explicacion.
- Evaluacion de motores de inferencia alternativos: sirve como banco de pruebas para mpengine y para medir el rendimiento de la conversion a q8 y de la lectura parcial de slabs.
- Fine-tuning posterior: al estar bajo Apache-2.0, puede servir de base para ajustes especificos en dominios de codigo concretos.

## Benchmarks y rendimiento

Los pesos publicados no fueron evaluados. El checkpoint 77 pasos anterior (fase 2 del entrenamiento) obtuvo los siguientes resultados en el harness propio del autor, con decodificacion greedy:

| Benchmark | Resultado |
|---|---|
| HumanEval | 33,5 |
| MBPP | 36,8 |

En las pruebas de tareas de shell del autor, el modelo resolvio pocas tareas y se describe como debil como agente. No se han publicado resultados de benchmarks para los pesos finales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en Flax ocupan 11 GB; en q8 la huella se reduce aproximadamente a la mitad, en torno a 5-6 GB, aunque no se ha publicado una cifra oficial.
- GPU recomendadas: no disponibles en la informacion proporcionada; el entrenamiento uso Cloud TPUs de Google TRC, no GPU.
- GPU de consumo: probablemente viable en GPUs con 8-12 GB o mas en q8, aunque no hay datos oficiales de compatibilidad ni de rendimiento.
- Despliegue: exclusivamente mediante mpengine (Rust), con los pasos `mpe convert` y `mpe generate`. No es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de los pesos finales ni de comparaciones oficiales con otros modelos. La model card no incluye comparativas. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| slab-coder-4.5b-32k | 4,5B (0,93B backbone + 3,62B memoria) | 32.768 | Apache-2.0 | msgpack (mpengine) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Una sola ejecucion de entrenamiento y una sola semilla; conjuntos de test pequenos, por lo que la robustez de los resultados es limitada.
- Sin entrenamiento ni evaluacion de seguridad: las salidas pueden ser incorrectas, inseguras u ofensivas.
- Riesgo de alucinacion y de generar codigo inseguro o no funcional, especialmente en tareas de agente, donde el propio autor lo describe como debil.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Los datos de entrenamiento provienen de datasets publicos; es responsabilidad del usuario verificar que sus terminos encajan con el uso previsto.
- Requiere mpengine: no es compatible con el ecosistema Transformers, lo que limita herramientas, integraciones y soporte comunitario.
- La lectura parcial de slabs (`--slab-rows 32`) no fue entrenada y su perdida no se ha medido; puede degradar la calidad.
- Licencia Apache-2.0 permite uso comercial, pero al ser un modelo de investigacion sin garantias, no se recomienda en produccion sin evaluacion propia.
- Cero descargas y cero likes en Hugging Face en el momento de la consulta; ausencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theorionic/slab-coder-4.5b-32k
- Modelo base: https://huggingface.co/theorionic/slab-coder-4.5b
- Motor de inferencia mpengine: https://github.com/theorionic/mpengine
- Dataset AgentLogs de RISEN Lab: no disponible (enlace no incluido en la model card)
- Paper o blog tecnico: no disponible
