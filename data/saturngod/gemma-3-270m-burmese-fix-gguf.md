# saturngod/gemma-3-270m-burmese-fix-GGUF

## Resumen

`saturngod/gemma-3-270m-burmese-fix-GGUF` es un ajuste fino del modelo `google/gemma-3-270m-it` de Google, publicado por el desarrollador saturngod y distribuido en formato GGUF. Su proposito es concreto: limpiar transcripciones de dictado en birmano antes de que se escriban en pantalla. Dada una transcripcion como unico turno de usuario, el modelo aplica las correcciones que el hablante ha hecho en voz alta, elimina muletillas, tartamudeos y ordenes de borrado, convierte listas habladas en lineas numeradas, escribe marcas y aplicaciones conocidas en ingles, restaura los espacios en birmano (que los reconocedores de voz suelen omitir) y anade puntuacion. No modifica cifras.

El modelo forma parte de la aplicacion de dictado para macOS SagarTan, que lo ejecuta en local con llama.cpp. Con 268.098.176 parametros, es un modelo muy pequeno, disenado para inferencia offline en portatil y con latencia baja (0,75 s por par en la evaluacion del autor). Su relevancia radica en que demuestra un caso de uso de ajuste fino muy especializado: en lugar de un asistente general, es un posprocesador de texto hablado para un idioma de bajos recursos como el birmano, con un mecanismo de seguridad que descarta las salidas que inventan o alteran palabras.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no se dispone de informacion adicional sobre arquitectura interna ni sobre benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Gemma 3 270M instruction-tuned) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | birmano (my), ingles (en) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,5 GB |
| Modelo base | google/gemma-3-270m-it |
| Pipeline | no disponible |
| Descargas / likes | 978 / 1 |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base mas alla de su identificacion como Gemma 3 270M instruction-tuned. El ajuste fino se realizo sobre todos los pesos en Kaggle, partiendo de `google/gemma-3-270m-it`, con 100.000 pares generados de texto escuchado y texto tecleado, mayoritariamente en birmano con algo de ingles, y enmascarando los tokens del prompt durante el entrenamiento. La mitad de las frases en birmano son reales: provienen del dataset FLEURS de Google (CC BY 4.0) y fueron reescritas en estilo hablado con Gemini. El generador de pares esta disponible en la carpeta `Gemma/` del repositorio SagarTan.

El autor publica una evaluacion propia sobre 387 pares (87 de evaluacion, 300 de test no visto). Los resultados son: 78 % exactos en evaluacion, 66 % en test y 69 % en el conjunto total; 93 %, 80 % y 83 % de "mismas palabras" (ignorando espacios y puntuacion); y 97 %, 96 % y 96 % de salidas "seguras" segun la comprobacion de SagarTan (ninguna silaba birmana ni palabra no escuchada, y ninguna repetida mas veces de las escuchadas). La evaluacion se ejecuto a 0,75 s por par.

## Capacidades

- Limpieza de transcripciones de dictado en birmano: aplica correcciones habladas, elimina muletillas, tartamudeos y ordenes de borrado.
- Conversion de listas habladas en lineas numeradas.
- Normalizacion de nombres de marcas y aplicaciones conocidas al ingles (por ejemplo, "ကေဘီဇက်ပေး" a "KBZPay").
- Restauracion de espacios en texto birmano sin espaciado y anadicion de puntuacion.
- No altera cifras.
- Conversacional en un unico turno de usuario; no hay informacion sobre tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Multilingue limitado a birmano e ingles.

## Casos de uso

- Dictado en macOS con SagarTan: el modelo se ejecuta en local con llama.cpp y limpia la transcripcion antes de insertarla en la aplicacion activa; su tamano de 270 M permite inferencia offline con latencia de decimas de segundo.
- Posprocesado de salidas de reconocedores de voz en birmano: los ASR suelen devolver texto sin espacios; el modelo restaura espacios y puntuacion, lo que mejora la legibilidad de subtitulos o notas.
- Normalizacion de entidades en textos dictados: convierte nombres de marcas y aplicaciones a su forma en ingles, util en registros de soporte o formularios rellenados por voz.
- Limpieza de notas de reunion dictadas: elimina muletillas y ordenes de borrado, y estructura listas numeradas, lo que reduce el trabajo manual posterior.
- Filtro de seguridad en pipelines de dictado: la comprobacion de "safe" (96-97 %) permite decidir automaticamente si se pega la salida limpia o se recurre a la transcripcion original.
- Prototipado de ajustes finos para idiomas de bajos recursos: el par de datos generados y el codigo del generador en SagarTan sirven como plantilla para tareas analogas en otros idiomas.
- Entrenamiento o evaluacion de tecnicas de cuantizacion GGUF en modelos pequenos: el repositorio de 1,5 GB permite probar despliegues en CPU y en equipos consumer.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K). La unica evaluacion disponible es la propia de la tarea de limpieza de dictado:

| Conjunto | Pares | Exacto | Mismas palabras | Seguro |
|---|---|---|---|---|
| Evaluacion | 87 | 78 % | 93 % | 97 % |
| Test (no visto) | 300 | 66 % | 80 % | 96 % |
| Total | 387 | 69 % | 83 % | 96 % |

"Exacto" exige que todos los espacios coincidan; "mismas palabras" ignora espacios y puntuacion; "seguro" indica que la respuesta no contiene silabas birmanas ni palabras no escuchadas, ni repetidas mas veces de las escuchadas. La evaluacion se ejecuto a 0,75 s por par.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 268 M de parametros, las cuantizaciones GGUF habituales (Q4-Q8) caben holgadamente en menos de 1 GB de memoria, aunque el autor no publica cifras.
- GPU recomendadas: no disponible; el caso de uso declarado es inferencia offline con llama.cpp, lo que sugiere CPU o GPU integrada.
- Cabe en GPU consumer: si, por el tamano del modelo (268 M de parametros), aunque no hay datos de rendimiento por GPU.
- Opciones de despliegue: llama.cpp (mencionado por el autor); el tag `endpoints_compatible` del Hub sugiere compatibilidad con endpoints de inferencia, sin mas detalle.
- Latencia y throughput: 0,75 s por par en la evaluacion del autor; no se especifica el hardware empleado.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados con modelos de la misma categoria en la informacion proporcionada. Como referencia estructural, el modelo base `google/gemma-3-270m-it` comparte los 268 M de parametros y la licencia Gemma, pero no se han encontrado en la informacion disponible resultados de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo es pequeno y, segun el autor, a veces repite un elemento de lista o entra en bucle; por eso SagarTan solo pega la respuesta si pasa la comprobacion de seguridad y, en caso contrario, usa la transcripcion original.
- Las salidas no seguras (3-4 % del total) pueden inventar o corromper una palabra, conservar palabras que el hablante corrigio o entrar en bucle.
- La tasa de exactitud en test no visto es del 66 %, con un 80 % de coincidencia de palabras; la mayoria de los fallos seguros se deben solo a puntuacion, espacios o mayusculas.
- El modelo no modifica cifras, lo que puede ser una limitacion si se espera normalizacion numerica.
- Soporte linguistico restringido a birmano e ingles.
- Licencia Gemma: el uso esta sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; es necesario revisar ambas antes de un uso comercial.
- No hay informacion sobre sesgos, longitud de contexto maxima ni comportamiento fuera de la tarea de limpieza de dictado.

## Enlaces

- Hugging Face: https://huggingface.co/saturngod/gemma-3-270m-burmese-fix-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Repositorio SagarTan: https://github.com/saturngod/SagarTan
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
