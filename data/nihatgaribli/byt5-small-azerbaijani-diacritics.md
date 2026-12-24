# nihatgaribli/byt5-small-azerbaijani-diacritics

## Resumen

ByT5-small para la restauracion de letras especiales del azerbaiyano es un ajuste fino de google/byt5-small, desarrollado por el usuario nihatgaribli, especializado en reponer las siete letras diacriticas del alfabeto azerbaiyano (ə, ı, ş, ç, ğ, ö, ü) en textos escritos sin ellas. El modelo resuelve un problema muy concreto del procesamiento del azerbaiyano: buena parte del texto digital circula en forma plegada a ASCII (por ejemplo, "Bu gun hava cox gozeldir" en lugar de "Bu gün hava çox gözəldir"), lo que degrada tareas posteriores de busqueda, normalizacion, sintesis de voz o deteccion de idioma.

Se trata de un modelo encoder-decoder de la familia T5 basado en ByT5, que opera directamente sobre bytes UTF-8 en lugar de tokens de subpalabras, con 299.637.760 parametros y una ventana de entrada recomendada de 256 bytes. El ajuste se realizo durante 15.000 pasos con lotes de 8 sobre 120.000 pares generados por reglas a partir de frases de la Wikipedia en azerbaiyano (instantanea del 1 de noviembre de 2023). Es relevante porque ofrece una solucion ligera, de licencia Apache 2.0 y ejecutable en hardware modesto, para una lengua de bajos recursos donde la normalizacion ortografica suele hacerse con heuristicas insuficientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5 (encoder-decoder Transformer, modelo base google/byt5-small) |
| Parametros totales | 299.637.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto formal; el autor recomienda dar como maximo 256 bytes por fragmento |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors de transformers admite cuantizacion a 8 y 4 bits en herramientas externas |
| Idiomas soportados | azerbaiyano (az) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/byt5-small (revision 68377bdc18a2ffec8a0533fef03b1c513a4dd49d), un Transformer encoder-decoder entrenado por Google sobre secuencias de bytes en bruto con una escala de ruido inspirada en T5. Al no usar un vocabulario de subpalabras, la entrada y la salida son bytes UTF-8, lo cual encaja de forma natural con una tarea de reescritura a nivel de caracter: la outoput debe diferir de la entrada solo en las siete letras diacriticas del azerbaiyano.

El ajuste fino se realizo durante 15.000 actualizaciones con lotes de 8 sobre 120.000 pares entrada-salida generados por reglas a partir de oraciones de la Wikipedia en azerbaiyano (instantanea del 1 de noviembre de 2023). No se menciona uso de RLHF ni DPO. El codigo de entrenamiento esta publicado en el repositorio del autor. Un detalle practico documentado por el autor es que transformers 5 avisa de que los pesos enlazados difieren y no se enlazaran, comportamiento esperado.

## Capacidades

- Restauracion de diacriticos: repone ə, ı, ş, ç, ğ, ö y ü en texto azerbaiyano plegado a ASCII.
- Generacion de texto tipo seq2seq mediante la tarea text2text-generation de transformers.
- Operacion a nivel de byte (ByT5), por lo que no requiere tokenizador de subpalabras y es robusto frente a caracteres fuera de vocabulario.
- Procesamiento por fragmentos: el autor recomienda no superar 256 bytes por fragmento y descartar la salida cuando el modelo modifica cualquier caracter que no sea una de las siete letras.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible, no forman parte del proposito del modelo.
- Multilingue: no disponible; el modelo esta entrenado y evaluado solo para azerbaiyano.

## Casos de uso

- Normalizacion de corpus antes de entrenar modelos de lenguaje: el modelo se aplicaria como paso previo de limpieza sobre textos scrapeados de foros o redes escritos sin diacriticos para reconstruir la ortografia canonica del azerbaiyano.
- Busqueda y recuperacion de informacion: reponer las letras especiales permitiria indexar articulos con la ortografia correcta y mejorar la coincidencia de consultas escritas de ambas formas.
- Preprocesamiento para sintesis de voz (TTS): un motor de voz azerbaiyano necesita la forma con diacriticos para pronunciar correctamente "gözəldir" frente a "gozeldir"; el modelo serviria como etapa previa en un pipeline de TTS.
- Limpieza de entradas de usuario en aplicaciones: formularios o chats donde los usuarios teclean sin caracteres azerbaiyanos pueden normalizarse antes de guardar en base de datos o mostrar en interfaces.
- Deteccion de idioma y clasificacion de texto: la libreria del autor (azerbaijani-ai-text-detection) emplea la restauracion como paso previo para distinguir de forma fiable texto azerbaiyano de turco o de otras lenguas turquicas.
- Enriquecimiento editorial de contenido historico: digitalizaciones o archivisticas introducidas en ASCII pueden reprocesarse en lote con fragmentos de 256 bytes para recuperar los diacriticos de manera automatica.
- Corrector ortografico asistido: integrado como sugerencia en editores de texto, aplicando la salvaguarda de descartar cambios que no afecten solo a las siete letras.

## Benchmarks y rendimiento

La model card reporta evaluacion a nivel de palabra completamente correcta, sobre texto de test al que se le quitaron las letras por regla:

| Texto de test | Palabras | Palabras totalmente correctas |
|---|---|---|
| FLORES-200 devtest | 19.051 | 98,7 % |
| Frases de Wikipedia reservadas | 33.430 | 97,9 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB de pesos (299 M de parametros), mas activaciones y buffers segun el lote y la longitud de secuencia.
- GPU recomendadas: no hay especificaciones oficiales; por tamano es apto para GPU consumer como RTX 3060, RTX 4070 o RTX 4090, y tambien para GPU de datacenter (A100, H100) si se despliega en lote.
- Cabe en GPU consumer e incluso en CPU: con cuantizacion a 8 bits o 4 bits en herramientas externas (no documentada por el autor) el consumo baja por debajo de 1 GB, aunque el autor no certifica precision en ese formato.
- Opciones de despliegue: transformers (codigo de ejemplo incluido en la model card); la etiqueta endpoints_compatible y text-generation-inference aparece en los metadatos de Hugging Face; llama.cpp, vLLM u Ollama no estan documentados por el autor.
- Latencia y throughput: no disponible. Como referencia practica, el autor fija 256 bytes por fragmento, lo que implica invocar el modelo una vez por cada bloque de ese tamano.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados con la misma tarea especifica (restauracion de diacriticos en azerbaiyano). Como referencia estructural del modelo base:

| Modelo | Parametros | Contexto | Rendimiento en esa tarea | Licencia |
|---|---|---|---|---|
| nihatgaribli/byt5-small-azerbaijani-diacritics | 299.637.760 | 256 bytes por fragmento (recomendado) | 98,7 % palabras correctas en FLORES-200 devtest | apache-2.0 |
| google/byt5-small | 299.637.760 | no disponible | no disponible para esta tarea | apache-2.0 |
| Otros modelos de restauracion de diacriticos en azerbaiyano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y medido sobre texto editado al que se le quitaron las letras por regla; no deshace otras convenciones informales, como escribir "sh" por "ş" o usar "w".
- La precision sobre texto informal real no ha sido medida por el autor.
- Ambiguedad en homografos: el modelo adivina cuando una grafia tiene dos lecturas, por ejemplo "oldu" frente a "öldü".
- El modelo no deberia recibir fragmentos de mas de 256 bytes segun el autor; hacerlo puede degradar la calidad.
- Conviene aplicar la salvaguarda de descartar la salida si el modelo modifica cualquier caracter que no sea una de las siete letras del azerbaiyano.
- En transformers 5 se emite un aviso sobre pesos enlazados que no se enlazaran; es un comportamiento esperado segun la model card.
- Licencia Apache 2.0: permite uso comercial, con la obligacion de mantener el aviso de licencia y el archivo NOTICE.
- Sesgos conocidos: no disponible; al proceder de la Wikipedia en azerbaiyano de 2023, probablemente hereda el sesgo editorial de ese corpus.
- Riesgo de alucinacion: no disponible; el autor solo documenta comportamiento en una tarea de transformacion acotada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nihatgaribli/byt5-small-azerbaijani-diacritics
- Modelo base google/byt5-small: https://huggingface.co/google/byt5-small
- Codigo de entrenamiento: https://github.com/nihatgaribli/ascii-folded-azerbaijani
- Script de restauracion con salvaguardas: https://github.com/nihatgaribli/azerbaijani-ai-text-detection/blob/main/src/restore.py
- Perfil del autor en Hugging Face: https://huggingface.co/nihatgaribli
