# onicai/Julia-1-GGUF

## Resumen

Julia-1-GGUF es la conversion a formato GGUF del modelo SupersonicLabs/Julia-1, un modelo de decision multilingue de 144 millones de parametros basado en la arquitectura ModernBERT. Lo publica onicai, que actua como conversor no oficial del modelo original de Supersonic Labs. Su proposito no es generar texto, sino clasificar y enrutar: se le entrega un estado (un texto breve), una o varias preguntas y entre 2 y 20 opciones, y devuelve una probabilidad para cada opcion.

El modelo resuelve tareas de enrutamiento, clasificacion de temas e identificacion de intenciones sobre textos cortos en multiples idiomas, con una interfaz de "decision" que devuelve probabilidades en lugar de continuaciones de texto. Es relevante porque ofrece una alternativa ligera (144 M de parametros) frente a modelos generativos de gran tamano para tareas de clasificacion determinista, y porque la conversion GGUF permite ejecutarlo en llama.cpp, en llama-server mediante la API `/v1/systemone` y en el Internet Computer a traves de `llama_cpp_canister`.

La ficha se centra en la conversion GGUF; los benchmarks y limites detallados del modelo original remiten a la model card de SupersonicLabs/Julia-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (modelo de decision, no generativo) |
| Parametros totales | 144.192.769 (144 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en los ejemplos de carga; `head_length` de 512 en la evaluacion de la conversion |
| Tipos de cuantizacion | f32, f16 y Q8_0 |
| Idiomas soportados | multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es SupersonicLabs/Julia-1, un modelo de decision de 144 M de parametros construido sobre ModernBERT, una arquitectura de transformer encoder optimizada para eficiencia en secuencias largas. No es un modelo generativo: no produce texto, sino una probabilidad por cada opcion propuesta para cada pregunta. La conversion GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp en la revision b13298, con `--outtype f32`, `f16` o `q8_0`, a partir del fichero `model.safetensors` con sha256 `df853bf7fe424420011f3d0c47a05d7341aa9eefa7fb9f203ea4aada4ad95b72`.

Antes de convertir, el autor anadio dos valores a `julia_config.json` que el conversor necesita: `head_max_len` 512 (procedente de `inference-policy.json`) y `temperature` 1.0 para cada tipo de pregunta (procedente de los pesos). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si hubo RLHF o DPO; esos detalles corresponden al modelo original y no aparecen en la informacion proporcionada.

## Capacidades

- Clasificacion de texto y enrutamiento: devuelve una probabilidad por cada opcion (de 2 a 20) para una pregunta dada.
- Tipos de pregunta soportados: `noul` (si/no) y `choice` (eleccion entre opciones con criterios), segun los ejemplos de la model card.
- Evaluacion de multiples preguntas sobre un mismo estado en una sola llamada (ejemplo `run_decision_full` con `refund` y `team`).
- Multilingue: el modelo esta etiquetado como multilingue.
- No genera texto: es un modelo de decision, no un generador.
- Soporte de function calling / tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; su uso es de clasificacion de una entrada.
- Capacidades especiales: no se mencionan modos de pensamiento, vision ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: se pasa el mensaje del cliente como estado y una pregunta de tipo `choice` con los equipos como opciones (por ejemplo, `billing` o `tech`). En el ejemplo de la model card, el modelo asigno el ticket a `billing` con una probabilidad del 99,97 %.
- Clasificacion de intencion en un chatbot: con una pregunta de tipo `noul` ("¿el cliente pregunta por un cargo duplicado?") el modelo devolvio una probabilidad del 66 % en el ejemplo publicado. Es adecuado porque la salida es una probabilidad calibrada que se puede usar como umbral.
- Moderacion o triaje de contenido en varias lenguas: al estar etiquetado como multilingue y aceptar hasta 20 opciones por pregunta, se puede usar para etiquetar textos breves en varios idiomas con una sola llamada.
- Ejecucion en el Internet Computer: la model card documenta el despliegue con `llama_cpp_canister` (v0.26.0) usando el fichero f32, lo que permite clasificacion on-chain sin salir de la cadena.
- Integracion en pipelines de CI/CD o servicios locales: con `llama-server` y la API `/v1/systemone` se puede exponer el modelo como endpoint HTTP para clasificacion determinista en un backend.
- Clasificacion de bajo coste en CPU: la evaluacion de la conversion se hizo con `llama-server` en CPU, lo que indica que el modelo puede ejecutarse sin GPU para volumenes moderados.
- Pre-filtrado antes de un modelo generativo: usar Julia-1 para decidir si una consulta va a un agente, a un equipo humano o a un flujo automatico, y reservar el modelo grande solo para los casos que lo requieran.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de SupersonicLabs/Julia-1 para benchmarks y limites.

La unica evaluacion cuantitativa disponible es la fidelidad de la conversion frente al runtime PyTorch original, comparada en 105 preguntas con `llama-server` en CPU y `head_length=512`:

| Fichero | Tamano | Mismas respuestas | Mayor diferencia de probabilidad | sha256 |
|---|---|---|---|---|
| `Julia-1-f32.gguf` | 592 MB | 105 de 105 | 0,005 | `935e54377f4b2e1db24ba6be0c5c60ee00b84ab97deca295d2de755ec661c5f5` |
| `Julia-1-f16.gguf` | 303 MB | 105 de 105 | 0,016 | `38df782548a7b4c76059cfba23fa8ada864c682572366ba34bf08704f210c203` |
| `Julia-1-Q8_0.gguf` | 168 MB | 100 de 105 | 0,48 | `fce642b3d225f6141ecca00fbff1404637c4b12d8a4d6a9d0b96fae687aa64a1` |

Segun la model card, f32 y f16 coinciden con el original, mientras que Q8_0 cambia decisiones ajustadas y debe probarse con datos propios antes de usarlo. En el Internet Computer solo se ha ejecutado el fichero f32.

## Requisitos de hardware

- VRAM estimada: no aplica de forma estricta; el modelo esta pensado para ejecutarse en CPU. El fichero f32 ocupa 592 MB, el f16 303 MB y el Q8_0 168 MB, por lo que el consumo de memoria es del orden de esas cifras mas el overhead de llama.cpp.
- GPU recomendadas: no se especifican; la evaluacion publicada se hizo en CPU con `llama-server`.
- Cabe en GPU consumer: si, cualquier GPU con al menos ~1 GB de memoria libre puede cargar el fichero f32; con Q8_0 basta con ~200-300 MB.
- Opciones de despliegue: `llama-server` de llama.cpp (con la API `/v1/systemone`), `llama_cpp_canister` en el Internet Computer y, por extension del formato GGUF, otras herramientas de llama.cpp.
- Latencia y throughput: no disponibles. La model card solo indica que la comparacion se hizo en CPU con `llama-server`.
- En el Internet Computer: la model card indica que hay que dar al canister memoria y cycles (ejemplo: `--wasm-memory-limit 4026531840` y `top-up` de 20000000000000) y cargar el modelo con `-c 2048 -b 2048 -ub 2048`.

## Comparativa con modelos similares

No hay datos de benchmarks del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales. El propio autor menciona a Julia-1.5 como sucesor recomendado para reglas escritas y negaciones.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Julia-1-GGUF (esta ficha) | 144 M | 2048 en los ejemplos; `head_length` 512 | Clasificacion / decision multilingue | Apache 2.0 | GGUF en Hugging Face, llama.cpp, Internet Computer |
| SupersonicLabs/Julia-1 | 144 M | no disponible | Clasificacion / decision multilingue | Apache 2.0 | Modelo base en Hugging Face (safetensors) |
| Julia-1.5-GGUF | no disponible | no disponible | Clasificacion / decision, recomendado para reglas y negaciones | no disponible en la informacion | GGUF en Hugging Face (onicai) |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo probabilidades por opcion. No debe usarse para generacion, resumen ni dialogo abierto.
- Q8_0 cambia decisiones ajustadas (100 de 105 respuestas identicas y diferencia maxima de 0,48 en la probabilidad). La model card recomienda probarlo con datos propios antes de usarlo en produccion.
- En el Internet Computer solo se ha ejecutado el fichero f32; f16 y Q8_0 no se han probado alli.
- Para reglas escritas y negaciones, el autor recomienda el sucesor Julia-1.5 en lugar de Julia-1.
- Es una conversion no oficial de Supersonic Labs; los benchmarks y limites del modelo original deben consultarse en su model card.
- No hay informacion sobre sesgos, riesgo de alucinacion (no aplica del mismo modo al no generar texto), cobertura exacta de idiomas ni datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base y de la conversion.
- El contexto practico esta limitado a textos breves: la evaluacion usa `head_length` 512 y los ejemplos cargan el modelo con `-c 2048`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onicai/Julia-1-GGUF
- Modelo base: https://huggingface.co/SupersonicLabs/Julia-1
- Sucesor Julia-1.5-GGUF: https://huggingface.co/onicai/Julia-1.5-GGUF
- Repositorio llama_cpp_canister: https://github.com/onicai/llama_cpp_canister
- Guia de Julia-1.5 para llama_cpp_canister: https://github.com/onicai/llama_cpp_canister/blob/main/docs/README-decision-model-julia-1.5.md
