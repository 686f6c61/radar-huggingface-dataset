# taranek/nib-grammar

## Resumen

nib-grammar es un modelo de correccion gramatical (GEC, *grammar error correction*) obtenido mediante un ajuste fino (*fine-tuning*) de google/gemma-4-E2B-it, desarrollado por el usuario taranek y publicado en Hugging Face. Su proposito es corregir ortografia, gramatica y puntuacion con el minimo numero de cambios posible, preservando el estilo, el tono y el registro del texto original; esta disenado especificamente para funcionar en local, sin conexion, como motor de un asistente de escritura para macOS llamado Nib.

El modelo se distribuye en un unico archivo GGUF cuantizado a Q4_K_M de 1,88 GB, con unos 3.084 millones de parametros en los pesos completos segun los metadatos del Hub, y esta orientado a ingles, aleman y, de forma mas experimental, polaco. Incluye un vocabulario reducido (113.229 de los 262.144 *tokens* del Gemma original) y prescinde de las partes de vision y audio del modelo base. Su relevancia practica radica en que compite con el Gemma 4 E2B original en una tarea concreta (corregir sin reescribir) mejorando tanto la precision como la velocidad (0,23 s frente a 0,51 s por comprobacion en un M1 Max) con un prompt muy corto.

Es un lanzamiento muy reciente (creado el 26 de diciembre de 2026) sin descargas ni *likes* registrados, por lo que los datos provienen exclusivamente de su model card y de los metadatos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en google/gemma-4-E2B-it (familia Gemma 4), ajustado con LoRA |
| Parametros totales | 3.084.438.307 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No se especifica en la model card; el ejemplo de despliegue usa 8.192 tokens (`-c 8192`) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (en), aleman (de), polaco (pl) |
| Licencia | Apache 2.0 (se enlaza tambien la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (`nib-grammar-Q4_K_M.gguf`, 1,88 GB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint instructivo google/gemma-4-E2B-it y se obtiene mediante un LoRA de rango 16 y alpha 32 entrenado con MLX en un Apple M1 Max, que despues se fusiona con los pesos base. El proceso de entrenamiento fue iterativo: primero 21.600 ejemplos, seguidos de una ronda de 5.616 ejemplos centrada en orden de palabras en aleman, uso de *haben/sein*, construcciones del tipo "I'm agree" y textos con comillas, y una tercera ronda de 9.328 ejemplos orientada a errores en aleman (la model card se corta en este punto y no detalla el resto de esa ronda).

Los datasets citados en los metadatos son `juancavallotti/multilingual-gec` y `fahiiim/TypoFormer-Synthetic-Dataset`. La principal innovacion tecnica es la reduccion del vocabulario a 113.229 *tokens* seleccionados para ingles, aleman y polaco, lo que reduce el tamano y la memoria del modelo; ademas se excluyen las capacidades de imagen y audio de Gemma. El modelo se entrena para emitir una respuesta JSON con la clave `corrected` y se recomienda activar el marcador "etiquetas think" en el prompt (`enable_thinking: true`) aunque no genera cadena de razonamiento visible. No se indica en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Correccion gramatical, ortografica y de puntuacion en ingles y aleman, con ediciones minimas que respetan el estilo del autor.
- No modifica textos ya correctos: segun la model card, dejo intactos 92 de 95 textos correctos de un conjunto de evaluacion (frente a 68 del Gemma 4 E2B original).
- Correccion de polaco a nivel basico y mejora de transliteraciones de polaco sin diacriticos hacia su forma correcta.
- Salida estructurada en JSON (`{"corrected": "..."}`) y compatibilidad con *grammar* de llama.cpp para forzar el formato.
- Modelo solo de texto: sin vision ni audio.
- Soporte multilingue limitado a ingles, aleman y polaco; otros idiomas funcionan caracter a caracter con resultados previsiblemente peores.
- Capacidad conversacional gracias a la herencia del checkpoint instructivo, aunque esta especializado en la tarea de correccion.

## Casos de uso

- Asistentes de escritura de escritorio: el modelo cabe en 2,08 GB de memoria y se ejecuta con llama.cpp sin red, lo que permite ofrecer correccion de gramatica e idioma en tiempo real en un Mac u otro equipo de consumo sin enviar texto a la nube.
- Revision de correos y mensajes profesionales en ingles: al emitir JSON con la version corregida y conservar el registro, puede integrarse en flujos de revision previa al envio para eliminar erratas y errores de concordancia sin reescribir el mensaje.
- Correccion de documentacion tecnica en ingles: sus ejemplos incluyen mensajes de desarrolladores ("i cant repro it localy"), lo que encaja con la revision de *issues*, *pull requests* o notas de version antes de publicarse.
- Correccion de textos en aleman: destaca en errores tipicos de aleman (casos gramaticales, *haben/sein*, orden de palabras), util para comunicaciones internas, soporte o notas de producto escritas por equipos no nativos.
- Preprocesado linguistico para corpus en polaco: su uso en tareas de transliteracion sin diacriticos ("sprawdzic" -> "sprawdzić") puede servir como paso previo de normalizacion en pipelines de datos en polaco.
- Herramientas de educacion y aprendizaje de idiomas: puede mostrar correcciones minimas sobre frases escritas por estudiantes, marcando solo el error sin restilizar la frase, gracias a su tendencia a no cambiar texto correcto.
- Integracion en plugins de editores o extensiones de navegador mediante un servidor llama-server local (API compatible con endpoints OpenAI), para revisar cada parrafo o frase antes de publicar.

## Benchmarks y rendimiento

Resultados publicados en la model card (el "Gemma 4 E2B" de comparacion es el modelo base a 4 bits con un prompt largo ajustado manualmente; nib-grammar usa un prompt de un parrafo):

| Prueba | Gemma 4 E2B | nib-grammar |
|---|---|---|
| Mensajes en ingles (84) | 77 | **81** |
| Mensajes en aleman (47) | 34 | **45** |
| Texto correcto dejado intacto (95) | 68 | **92** |
| Pares held-out, F0.5 (primeros 300) | 0,42 | **0,85** |
| Conjunto de regresion de Nib (52) | **52** | 49 |
| Polaco a ingles, chrF (200 frases) | 71,5 | **73,2** |
| Polaco a ingles sin letras polacas, chrF (100) | 58,6 | **68,7** |
| Tiempo tipico por comprobacion | 0,51 s | **0,23 s** |

Advertencias del propio autor: los tres conjuntos escritos a mano son pequenos, los pares *held-out* provienen de las mismas fuentes que los datos de entrenamiento (favorecen al modelo ajustado), y el prompt ajustado del modelo base se desarrollo sobre el conjunto de regresion de Nib (favorece al base en esa prueba). No hay datos de benchmarks estandar tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria: 2,08 GB en uso medidos con llama.cpp en un M1 Max, con contexto de 8.192 tokens, cuatro slots y tras 35 mensajes; el archivo pesa 1,88 GB.
- GPU recomendadas: no se indican de forma explicita; el autor lo midio en Apple M1 Max con aceleracion Metal. Por tamano, cabe en practicamente cualquier GPU con 3-4 GB de VRAM, incluidas GTX 1650/RTX 3050, RTX 3060, RTX 4090 o cualquier A100/H100, aunque en estas ultimas no se proporcionan cifras de latencia.
- Cabe en GPU de consumo: si, incluido hardware integrado de Apple Silicon.
- Opciones de despliegue: llama.cpp/llama-server (con `-ngl 999 -c 8192 --cache-ram 0 --reasoning-budget 0 --jinja`), el formato GGUF es compatible con Ollama y otros runners basados en llama.cpp; vLLM y TGI no estan documentados para esta distribucion.
- Latencia estimada: 0,23 s por comprobacion como mediana en el conjunto de regresion de Nib sobre M1 Max, con prompts cortos (un parrafo). El autor senala que la mayor parte de la mejora en velocidad respecto al base proviene de necesitar un prompt mucho mas corto.
- Nota operativa: en servidores de larga ejecucion conviene usar `--cache-ram 0` para que llama.cpp no retenga prompts antiguos en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nib-grammar | 3.084 M (GGUF Q4_K_M) | No especificado (ejemplo a 8.192) | Correccion gramatical minimalista en en/de/pl, on-device | Apache 2.0 | Hugging Face, GGUF para llama.cpp |
| google/gemma-4-E2B-it (base) | No disponible en la informacion | No disponible | Instructivo generalista, multimodal (vision/audio) | Licencia Gemma 4 | Hugging Face |
| Modelos GEC genericos (no identificados en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos cuantitativos es frente al modelo base: nib-grammar gana en precision de correccion, en tasa de falsos cambios (92/95 textos correctos intactos frente a 68/95), en F0.5 (0,85 frente a 0,42) y en latencia (0,23 s frente a 0,51 s), pero pierde ligeramente en el conjunto de regresion de Nib (49 frente a 52), donde el prompt del base estaba optimizado. No hay modelos comparables con datos publicados en la informacion disponible.

## Limitaciones y advertencias

- Puede corregir una errata a la palabra equivocada: el autor documenta que "i have thee roommates" paso a "I have the roommates" en lugar de "three".
- No acorta ni reescribe frases largas o poco claras; es intencionado, pero limita su utilidad como asistente de estilo.
- El polaco es mas debil que el ingles y el aleman; las traducciones de polaco a ingles a veces son erroneas y deben revisarse.
- El vocabulario reducido degrada el rendimiento en idiomas distintos de en/de/pl.
- Riesgo de alucinacion del modelo base: no comprende la intencion del autor, por lo que las correcciones deben revisarse antes de enviar textos importantes.
- Los conjuntos de evaluacion publicados son pequenos y parcialmente sesgados hacia el propio modelo ajustado (pares held-out de las mismas fuentes que el entrenamiento).
- La licencia es Apache 2.0 en el repo, pero se enlaza la licencia de Gemma 4 de Google; conviene verificar las condiciones de uso comercial de Gemma 4 en el contexto del modelo derivado.
- Limitacion de formato: con el chat format de Gemma 4 de llama.cpp (build b9158), `response_format` con esquema JSON no permite que la respuesta empiece por `{`; hay que usar el parametro `grammar` para forzar el JSON.
- Es necesario mantener `enable_thinking: true` en la llamada aunque el modelo no razona internamente, porque se entreno con ese marcador en el prompt.
- La model card no recoge los datos completos de la ultima ronda de entrenamiento (9.328 ejemplos) ni el numero total de tokens de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/taranek/nib-grammar
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio del asistente Nib: https://github.com/taranek/nib
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset `juancavallotti/multilingual-gec`: https://huggingface.co/datasets/juancavallotti/multilingual-gec
- Dataset `fahiiim/TypoFormer-Synthetic-Dataset`: https://huggingface.co/datasets/fahiiim/TypoFormer-Synthetic-Dataset
