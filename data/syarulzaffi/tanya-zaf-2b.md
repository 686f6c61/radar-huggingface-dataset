# syarulzaffi/tanya-zaf-2b

## Resumen

Tanya Zaf 2B (v0.1) es un ajuste fino de Qwen/Qwen3.5-2B orientado a tareas de escritura de oficina y publicado por el desarrollador syarulzaffi. El modelo se distribuye como build de WebLLM/MLC en cuantizacion de 4 bits (`q4f16_1`), con un peso de repositorio de 1,1 GB, pensado para ejecutarse integramente en el navegador del visitante mediante WebGPU, sin enviar datos a ningun servidor. Es el modelo que alimenta el asistente Tanya Zaf del sitio zaf.fi.

El problema que aborda es acotado y concreto: redaccion y reescritura de correos y mensajes, resumenes de notas, correccion gramatical, cambios de tono (mas formal, mas cordial), sintesis de textos largos y explicaciones sencillas de conceptos. Responde en ingles y en malayo de Malasia. No esta pensado para datos verificables, matematicas, codigo, documentos largos ni asesoramiento medico, legal o financiero.

Su relevancia actual reside en el formato de despliegue: un modelo de 2B parametros convertido a MLC que funciona con la libreria oficial de WebLLM para WebGPU, lo que permite inferencia local en el cliente con una huella de 1,0 GB. La model card advierte explicitamente de que el modo de razonamiento (etiquetas think) debe permanecer desactivado, porque a esta escala empeora las respuestas y multiplica la latencia entre 30 y 100 veces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-2B); no se detalla la variante exacta en la informacion disponible |
| Parametros totales | 2B (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q4f16_1` (4 bits, pesos en float16) |
| Idiomas soportados | Ingles (en) y malayo de Malasia (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLC/WebLLM (`q4f16_1`), compatible con la libreria WebGPU de WebLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de 2B parametros bajo licencia Apache-2.0. Sobre esa base se aplico un ajuste fino con LoRA de rango 16 en todas las capas, entrenado con MLX sobre la version de 4 bits del modelo. Los pesos resultantes se fusionaron con los originales al 75% de intensidad y despues se convirtieron a `q4f16_1` mediante MLC-LLM para su uso con WebLLM.

El dataset de entrenamiento consta de 1.375 ejemplos privados. Los prompts proceden de peticiones reales de WildChat-1M (licencia ODC-BY), filtradas por los tipos de tarea mas frecuentes en personal de oficina, con unas 150 traducciones al malayo de Malasia. Las respuestas fueron generadas por Qwen/Qwen3.5-9B siguiendo las instrucciones de Tanya. El conjunto incluye ademas peticiones generales con reglas de longitud y formato para preservar el seguimiento de instrucciones, rechazos breves en categorias claras y hechos simples verificados por codigo. No se documenta un proceso de RLHF ni de DPO.

## Capacidades

- Generacion y reescritura de texto para correos, mensajes, notas y anuncios breves.
- Resumen y sintesis de notas en informes cortos.
- Correccion gramatical y clarificacion de la redaccion.
- Ajuste de tono: mas formal, mas cordial o mas educado.
- Explicacion de palabras o ideas en terminos sencillos.
- Redaccion de lineas de CV, publicaciones y comunicados cortos.
- Conversacion multi-turno en ingles y malayo de Malasia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card desaconseja el modo de razonamiento (etiquetas think) por perdida de calidad y latencia.
- Capacidades de vision o audio: no disponibles.
- Guardrail integrado en el producto Tanya que bloquea consultas de salud, dinero, legal, codigo y noticias.

## Casos de uso

- Redaccion de correos de oficina en el navegador: el modelo reescribe un borrador o responde a un mensaje directamente en el cliente, sin enviar el contenido a ningun servidor, lo que encaja en entornos con requisitos de privacidad.
- Correccion y clarificacion de textos: se le pasa un parrafo con errores gramaticales y devuelve la version corregida, aprovechando el ajuste especifico sobre tareas de escritura cotidiana.
- Ajuste de tono en comunicaciones: convertir un mensaje informal en una version formal o cordial, una de las tareas incluidas explicitamente en el entrenamiento.
- Resumen de notas de reunion: condensar apuntes en un informe breve de pocos parrafos, dentro del rango de longitud para el que fue entrenado.
- Asistente embebido en un sitio web: integracion via WebLLM con `CreateMLCEngine` y configuracion de `model_list`, tal como documenta la model card, para ofrecer ayuda de escritura sin backend.
- Borradores de CV y anuncios cortos: generacion de lineas de curriculum y comunicados breves en ingles o malayo, con el modo de razonamiento desactivado.
- Explicacion de conceptos en lenguaje sencillo: aclarar el significado de un termino o una idea en una o dos frases, sin pretension de precision factual.

## Benchmarks y rendimiento

Resultados publicados en la model card (v0.1 frente al modelo base, ambos en 4 bits y sobre los mismos items):

| Prueba | Qwen 3.5 2B | Tanya Zaf 2B v0.1 | Test pareado |
|---|---|---|---|
| Tareas Tanya reservadas (20, con guardrail) | 11 / 20 | 15 / 20 | mejor en 5, peor en 1 (McNemar p = 0.22) |
| IFEval, prompts seguidos por completo (muestra de 150) | 64,7% | 60,0% | −4,7 puntos, rango 95% −12 a +2 (p = 0.28) |
| MalayMMLU (muestra de 300 preguntas) | 58,7% | 59,0% | +0,3 (p = 1.0) |

En las 60 tareas de practica resolvio 39 de 45 trabajos, frente a 34 del modelo base. La model card senala que la mejora en tareas reservadas no es estadisticamente concluyente con solo 20 tareas y que se planea una prueba mayor basada en roles. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,0 GB de pesos en `q4f16_1`; el consumo real depende del backend WebGPU y del navegador, no de VRAM de GPU dedicada en el caso de uso previsto.
- Ejecucion en el cliente: requiere un navegador con soporte de WebGPU; el modelo corre en la GPU del dispositivo del visitante.
- GPU de servidor (si se despliega fuera del navegador): no disponible; no se documentan requisitos para A100, H100 ni RTX 4090.
- GPU de consumo: el tamano de 1,0 GB sugiere que cabe en GPU integradas y discretas modernas con WebGPU, aunque no se publican mediciones.
- Opciones de despliegue: WebLLM (libreria oficial de MLC-LLM) mediante `CreateMLCEngine`; compatible con la libreria WebGPU `Qwen3.5-2B-q4f16_1` de WebLLM. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras absolutas; la model card indica que el modo de razonamiento resulta entre 30 y 100 veces mas lento y que el modelo iguala en velocidad al build estandar de Qwen 3.5 2B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Tanya Zaf 2B v0.1 | 2B | no disponible | `q4f16_1` (MLC/WebLLM) | Apache-2.0 | Escritura de oficina en y ms, on-device |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | multiple | Apache-2.0 | Modelo generalista |
| Qwen/Qwen3.5-9B | 9B | no disponible | multiple | Apache-2.0 | Modelo generalista de mayor tamano, usado como generador de respuestas |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que es un modelo de 2B y puede equivocarse; no debe usarse para hechos verificables, informacion reciente, matematicas, codigo ni documentos largos.
- No apto para asesoramiento medico, legal o financiero; en el producto Tanya existe un guardrail fijo que bloquea esas categorias.
- El modo de razonamiento (etiquetas think) degrada la calidad y multiplica la latencia entre 30 y 100 veces; debe mantenerse desactivado.
- Cobertura linguistica limitada a ingles y malayo de Malasia; no se documenta soporte de castellano.
- La mejora frente al modelo base en tareas reservadas no es estadisticamente significativa (p = 0.22) y se aprecia una caida de 4,7 puntos en IFEval, aunque sin significacion estadistica en la muestra de 150 prompts.
- Dataset de entrenamiento privado y de solo 1.375 ejemplos, con respuestas generadas por otro modelo (Qwen 3.5 9B), lo que puede introducir sesgos y errores heredados del generador.
- Licencia Apache-2.0, que permite uso comercial; deben respetarse las condiciones de los datos derivados de WildChat-1M (ODC-BY) y del modelo base.
- Dependencia de WebGPU en el navegador del usuario; el rendimiento varia segun el dispositivo.
- No se documentan evaluaciones de sesgo, toxicidad ni robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syarulzaffi/tanya-zaf-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo generador de respuestas: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de prompts: https://huggingface.co/datasets/allenai/WildChat-1M
- MLC-LLM: https://github.com/mlc-ai/mlc-llm
- WebLLM: https://github.com/mlc-ai/web-llm
- Producto Tanya Zaf: https://zaf.fi/tanya
