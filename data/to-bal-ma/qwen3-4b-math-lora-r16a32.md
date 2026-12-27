# to-bal-ma/qwen3-4b-math-lora-r16a32

## Resumen

Qwen3-4B Math LoRA (r16, α=32) es un adaptador LoRA desarrollado por el usuario to-bal-ma sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, orientado a mejorar el razonamiento aritmetico y combinatorio. El adaptador se ha entrenado sobre un subconjunto depurado de MetaMathQA con 18.934 ejemplos, divididos por pregunta unica para evitar fuga de datos entre entrenamiento y evaluacion.

El modelo resuelve el problema de la baja fiabilidad en la extraccion y el calculo de respuestas numericas en tareas de matematicas elementales y combinatoria. Segun la model card, el adaptador mejora la tasa de extraccion de respuesta del 86,7% al 97,5% y el exact match del 63,0% al 83,4% sobre un conjunto dorado de 1.066 tareas con decodificacion greedy.

Es relevante ahora porque demuestra que un ajuste fino parametrizado eficiente (QLoRA 4-bit NF4 con solo 5,89 millones de parametros entrenables, el 0,27% del total) puede producir mejoras sustanciales en un dominio acotado con un coste de entrenamiento de aproximadamente 88 minutos en una unica RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3-4B-Instruct-2507 (adaptador PEFT) |
| Parametros totales | 5.898.240 parametros entrenables en el adaptador (0,27% del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B-Instruct-2507, no especificada en la ficha) |
| Tipos de cuantizacion | Base entrenado en 4-bit NF4 (QLoRA); inferencia en bf16 segun el ejemplo de uso |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, un transformer de 4.000 millones de parametros. El entrenamiento emplea QLoRA: cuantizacion 4-bit NF4 del modelo base congelado y adaptadores LoRA de rango 16 y alpha 32 (escala 2,0) aplicados unicamente a los modulos `q_proj` y `v_proj`. El numero de parametros entrenables es de 5.898.240, lo que representa el 0,27% del total.

Los datos de entrenamiento provienen de un subconjunto depurado de MetaMathQA con 18.934 ejemplos, divididos por pregunta unica para prevenir fuga de informacion. Se realizo una unica epoca con batch efectivo de 16 (4 x 4 de acumulacion de gradiente), tasa de aprendizaje 2e-4 y precision bf16. El entrenamiento completo requirio aproximadamente 88 minutos en una unica RTX 3090, con un pico de VRAM asignada de 9,45 GB.

## Capacidades

- Razonamiento aritmetico y combinatorio: el adaptador se especializa en problemas de matematicas con respuesta numerica extraible.
- Resolucion de problemas de tipo word problem (problemas narrados), como se aprecia en el ejemplo de la model card sobre Janet y sus patos.
- Generacion de texto conversacional heredada del modelo base Qwen3-4B-Instruct-2507 mediante chat template.
- Extraccion fiable de la respuesta final: la tasa de extraccion sube del 86,7% al 97,5% en el conjunto de evaluacion.
- Decodificacion greedy determinista validada en el conjunto dorado de 1.066 tareas.
- Capacidades adicionales del modelo base (codigo, tool calling, agentes, multilingue) no estan verificadas en la informacion proporcionada para el adaptador.

## Casos de uso

- Tutoria matematica automatizada: el adaptador mejora la tasa de acierto en problemas aritmeticos y combinatorios (exact match 83,4% frente a 63,0% del base), lo que lo hace adecuado para sistemas de resolucion de ejercicios con verificacion automatica de la respuesta final.
- Correccion y generacion de problemas de word problems: puede emplearse para resolver problemas narrados de tipo MetaMathQA en bancos de ejercicios o plataformas educativas.
- Evaluacion comparativa de tecnicas LoRA: al documentar configuracion, hiperparametros y conjunto de evaluacion, sirve como referencia reproducible para estudiar el efecto de rango, alpha y modulos objetivo.
- Prototipado de bajo coste en una unica GPU consumer: el entrenamiento completo cabe en una RTX 3090 con 9,45 GB de pico, lo que permite experimentar con ajustes de dominio sin infraestructura de cluster.
- Integracion como capa especializada sobre Qwen3-4B: el adaptador puede cargarse con PEFT sobre el modelo base en pipelines existentes sin sustituir el modelo completo.
- Generacion de conjuntos de datos sinteticos de matematicas: puede usarse para producir soluciones candidatas con respuesta final extraible en procesos de destilacion o aumento de datos.
- Investigacion sobre mitigacion de fuga de datos: la division por pregunta unica del conjunto de entrenamiento constituye un protocolo replicable para evaluaciones mas rigurosas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto dorado reservado (n=1.066, decodificacion greedy):

| Metrica | Base (Qwen3-4B-Instruct-2507) | Con adaptador |
|---|---|---|
| Respuesta extraida | 86,7% | 97,5% |
| Exact match | 63,0% | 83,4% |

Comparacion emparejada: el adaptador es mejor en 288 tareas, el base es mejor en 71 tareas y ambos fallan en 106 tareas. La metrica de exact match evalua unicamente la respuesta final, no el proceso de razonamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para entrenamiento: 9,45 GB de pico asignado con QLoRA 4-bit NF4 en una RTX 3090 (segun la model card).
- VRAM para inferencia: no especificada en la informacion disponible; el ejemplo de uso carga el modelo base en bf16, lo que requiere aproximadamente 8 GB para los pesos de 4B mas el overhead de activaciones y KV cache.
- GPU recomendadas: el ejemplo de inferencia usa `device_map="auto"` con bf16, apto para GPU con 16 GB o mas; el rango LoRA anadido es minimo (5,89 millones de parametros).
- Cabe en GPU consumer: si, el modelo base en cuantizacion 4-bit y el adaptador pueden ejecutarse en GPU de 8-16 GB; el entrenamiento cabe en una RTX 3090.
- Opciones de despliegue: transformers + PEFT (mostrado en la model card); no se documentan conversiones a GGUF, vLLM, TGI o Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el conjunto dorado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 4.000 millones | no disponible | Exact match 63,0%; respuesta extraida 86,7% | no disponible en esta ficha | Hugging Face |
| qwen3-4b-math-lora-r16a32 (este adaptador) | 5,89 millones entrenables sobre base | no disponible | Exact match 83,4%; respuesta extraida 97,5% | MIT | Hugging Face |

No se dispone en la informacion proporcionada de otros adaptadores comparables de matematicas sobre Qwen3-4B ni de resultados de modelos de la misma categoria (Mistral, Llama, Gemma) en el mismo conjunto de evaluacion.

## Limitaciones y advertencias

- La evaluacion se limita a un conjunto dorado de 1.066 tareas derivado de MetaMathQA; no hay datos de generalizacion a otros benchmarks de matematicas (GSM8K, MATH, AIME) ni a dominios externos.
- El exact match mide solo la respuesta final, no la validez del razonamiento intermedio; soluciones con proceso incorrecto pueden contabilizarse como acierto.
- El adaptador solo modifica `q_proj` y `v_proj`; capacidades del modelo base fuera de aritmetica y combinatoria no han sido reentrenadas ni verificadas.
- Riesgo de alucinacion y sesgos no evaluados en la model card.
- Idiomas soportados no especificados; el conjunto de entrenamiento parece orientado al ingles (ejemplo en ingles), por lo que el rendimiento en castellano no esta validado.
- La licencia MIT se declara en la ficha del adaptador, pero las condiciones de uso del modelo base Qwen/Qwen3-4B-Instruct-2507 no se detallan en la informacion disponible y deben verificarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0,0 GB; no consta validacion independiente de los resultados publicados.
- Requiere cargar el modelo base completo ademas del adaptador; el despliegue no es autonomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/to-bal-ma/qwen3-4b-math-lora-r16a32
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
