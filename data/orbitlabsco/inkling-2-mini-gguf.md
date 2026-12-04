# OrbitLabsCo/Inkling-2-Mini-GGUF

## Resumen

Inkling 2 Mini es un modelo multimodal de tipo imagen-texto-a-texto desarrollado originalmente por Thinking Machines, distribuido aqui en formato GGUF por OrbitLabsCo. Se trata de un modelo de mezcla de expertos (MoE) con arquitectura "looped" (con nucleo recurrente), 128 expertos con 8 activos por token y capacidad de recibir imagenes como entrada. Con aproximadamente 26.070 millones de parametros totales, esta pensado para tareas conversacionales y de razonamiento multimodal en entornos de inferencia local o servidores modestos.

La relevancia de esta version GGUF radica en que permite ejecutar el modelo con llama.cpp y herramientas compatibles (como llama.app) mediante cuantizaciones calibradas con imatrix, reduciendo el peso de 52,2 GB en BF16 a 17,6 GB en IQ4_NL con una divergencia KL de solo 0,0095 frente al original. El modelo incorpora un parametro `reasoning_effort` que permite ajustar la profundidad de razonamiento entre `none`, `minimal`, `low`, `medium`, `high` (por defecto), `xhigh`, `max` o un valor numerico entre 0,0 y 0,99.

Esta ficha se centra en la version cuantizada publicada por OrbitLabsCo, si bien la mayor parte de la informacion tecnica procede de la model card del autor original y del repositorio GGUF de referencia (ggml-org).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con nucleo recurrente ("looped MoE"), transformer con vision encoder |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | 8 expertos activos por token de 128 totales (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, IQ4_NL (calibrada con imatrix); mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Inkling 2 Mini es un modelo de mezcla de expertos con 128 expertos, de los cuales 8 se activan por token. Su rasgo distintivo es la estructura "looped": consta de 24 capas, pero las capas 6 a 17 forman un nucleo recurrente que se ejecuta 3 veces por token. En la practica, cada token atraviesa 48 evaluaciones de capa utilizando los pesos de solo 24, y cada pasada mantiene su propia cache KV y de convolucion. Esta combinacion de recurrencia y MoE busca aumentar la profundidad efectiva de computo sin incrementar proporcionalmente el numero de parametros.

El checkpoint original almacena los expertos enrutados de las capas 0 a 19 en NVFP4 y los de las capas 20 a 23 en MXFP8; la version BF16 los conserva en BF16. En la cuantizacion IQ4_NL de esta ficha, los expertos NVFP4 (`ffn_gate_up_exps` y `ffn_down_exps` de las capas 0-19) se cuantizan a IQ4_NL y el resto de matrices se mantienen en Q8_0, mientras que los pesos del controlador del bucle permanecen en F32. La calibracion imatrix se calculo a partir del modelo BF16 sobre los datos de calibracion v6 de bartowski, con las conversaciones renderizadas mediante la plantilla de chat del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada de imagenes (pipeline image-text-to-text) mediante el vision encoder incluido en los ficheros mmproj.
- Razonamiento con profundidad configurable mediante `reasoning_effort` (`none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max` o un valor numerico de 0,0 a 0,99).
- Mezcla de expertos con 8 expertos activos por token, lo que reduce el coste de computo respecto a un modelo denso del mismo tamano.
- Nucleo recurrente que ejecuta 3 pasadas sobre las capas 6-17, con cache KV y de convolucion independiente por pasada.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque el control de `reasoning_effort` sugiere capacidad de razonamiento extendido.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional multimodal local: el modelo acepta imagenes y texto, por lo que puede emplearse para describir capturas, responder preguntas sobre diagramas o extraer informacion de documentos escaneados en un equipo con GPU de consumo, usando la cuantizacion IQ4_NL de 17,6 GB.
- Razonamiento con coste ajustable: gracias a `reasoning_effort`, se puede configurar en `low` o `minimal` para tareas simples de clasificacion o respuesta directa, y en `high` o `max` para problemas que requieran cadenas de razonamiento largas, equilibrando latencia y calidad.
- Despliegue en servidores modestos: la version Q8_0 (27,8 GB) permite servir el modelo en una unica GPU de 40-48 GB con perdida casi nula (KL de 0,0030 frente a BF16), adecuado para entornos de produccion con requisitos de fidelidad alta.
- Procesamiento de documentacion tecnica con imagenes: al combinar vision y contexto conversacional, puede integrarse en pipelines que reciban capturas de pantalla, graficos o tablas y generen resumenes o respuestas en lenguaje natural.
- Prototipado e investigacion en arquitecturas MoE recurrentes: el modelo sirve como banco de pruebas para estudiar el comportamiento de nucleos recurrentes con cache KV por pasada, comparando resultados entre niveles de `reasoning_effort`.
- Inferencia en estaciones de trabajo con llama.cpp: mediante `llama serve -hf ggml-org/Inkling-2-Mini-GGUF:IQ4_NL` o cargando los ficheros de OrbitLabsCo, se puede levantar un endpoint compatible con la API de llama.cpp para integraciones locales.
- Evaluacion comparativa de cuantizaciones: los datos de divergencia KL publicados (Q8_0 0,0030; IQ4_NL 0,0095 sobre wikitext-2) permiten usar el modelo para estudiar el impacto de la cuantizacion en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad proporcionada es la divergencia KL frente al BF16 sobre wikitext-2 (40 x 512 tokens):

| Cuantizacion | KL divergence | Coincidencia top-1 |
|---|---|---|
| Q8_0 | 0,0030 | 97,6 % |
| IQ4_NL | 0,0095 | 95,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,6 GB para IQ4_NL, 27,8 GB para Q8_0 y 52,2 GB para BF16, a los que hay que sumar la cache KV y de convolucion (cada pasada del nucleo recurrente mantiene su propia cache) y el vision encoder (642 MB en BF16 o 346 MB en Q8_0 para mmproj).
- GPU recomendadas: para IQ4_NL, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar los pesos, aunque el margen para cache KV es limitado; para Q8_0 se recomienda A100 40 GB, A6000 48 GB o H100; para BF16, A100 80 GB o H100 80 GB.
- Cabe en GPU de consumo: si, en IQ4_NL cabe en GPUs de 24 GB (RTX 4090, RTX 3090) con margen ajustado; en Q8_0 no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: llama.cpp (via `llama serve`), llama.app, y cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de la misma categoria con los que comparar de forma rigurosa.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible, por lo que no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base (thinkingmachines/Inkling-2-Mini) antes de usarlo en produccion.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni datos de entrenamiento, lo que limita la evaluacion de riesgos.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual.
- La longitud de contexto no esta documentada, lo que impide planificar casos de uso con documentos largos.
- El modelo es una cuantizacion: IQ4_NL introduce una divergencia KL de 0,0095 frente a BF16 (95,5 % de coincidencia top-1), por lo que puede degradar ligeramente tareas sensibles a precision.
- El nucleo recurrente mantiene una cache KV y de convolucion por cada una de las 3 pasadas, lo que incrementa el consumo de memoria respecto a un transformer convencional del mismo tamano.
- El repositorio de OrbitLabsCo registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validacion externa de esta cuantizacion concreta.
- La fecha de creacion del repositorio (2026-12-04) es posterior a la fecha actual de referencia habitual; conviene verificar la integridad de los ficheros antes de su uso.

## Enlaces

- Repositorio Hugging Face (OrbitLabsCo): https://huggingface.co/OrbitLabsCo/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GGUF de referencia: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Runtime recomendado: https://llama.app
- Datos de calibracion imatrix (bartowski v6): https://gist.github.com/bartowski1182/e26453c0404e24eb317543ec5360f87a
