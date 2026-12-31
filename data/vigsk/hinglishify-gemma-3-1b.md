# vigsK/hinglishify-gemma-3-1b

## Resumen

Hinglishify es un modelo de 1.000 millones de parametros derivado de `google/gemma-3-1b-it` mediante un fine-tuning con LoRA, desarrollado por el usuario vigsK. Su tarea es la transliteracion bidireccional entre el hindi escrito en alfabeto devanagari y su representacion en letras latinas (romanizacion o hinglish): convierte las letras, no traduce el contenido. Resuelve un problema practico muy comun en el ecosistema digital indio, donde el hindi se escribe habitualmente en caracteres latinos en mensajeria, redes sociales y chats, pero las herramientas downstream (buscadores, TTS, sistemas de analisis) esperan devanagari.

El modelo se ha entrenado sobre la parte hindi del dataset Dakshina, con listas de palabras, frases y 6.262 pares generados de Roman a Hindi, todo ello en una sola GPU Kaggle T4 en aproximadamente 2 horas y 35 minutos. Los pesos LoRA van ya fusionados en el repositorio principal, de modo que basta descargar el modelo para usarlo; el adaptador separado (104 MB) esta en la carpeta `lora/`.

Su relevancia radica en que demuestra que un modelo muy pequeno, ajustado con LoRA sobre una tarea acotada, puede superar ampliamente a su modelo base en una tarea concreta: la tasa de acierto en palabras Roman a Hindi pasa del 11,7 % al 50,1 %, y el error de caracter en frases baja del 77,6 % al 10,8 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3 text); fine-tuning con LoRA sobre `google/gemma-3-1b-it` |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado; el modelo base es Gemma 3 de 1B) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se publican en safetensors con fp32 recomendado en el ejemplo de uso |
| Idiomas soportados | hindi (hi), en escritura devanagari y romanizada |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | safetensors (pesos fusionados); adaptador PEFT/LoRA en `lora/` (104 MB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 orientado a conversacion. Sobre esa base se aplico un fine-tuning con LoRA de rango 32, alpha 64 y dropout 0,1, entrenado durante 2 pasadas (3.238 pasos) con tamano de lote 64, tasa de aprendizaje 2e-4 y seleccion del mejor paso (2.835) sobre el conjunto de validacion. Todo el entrenamiento se realizo con una unica GPU Kaggle T4 en unas 2 horas y 35 minutos.

Los datos provienen de tres fuentes: las listas de palabras del particionado de entrenamiento de Dakshina (dataset de Google Research), las frases del split de desarrollo de Dakshina (con 500 reservadas), y 6.262 pares generados de Roman a Hindi construidos a partir de frases reales de Wikipedia en hindi, donde una ejecucion previa del modelo genero el lado romano y un filtro fonetico conservo los pares validos. No se uso datos de test para entrenar ni para tomar decisiones. El autor indica que el archivo auxiliar `word_counts.json` utilizado en inferencia se deriva del texto de Wikipedia en hindi de Dakshina (Roark et al., 2020), bajo licencia CC BY-SA 4.0.

## Capacidades

- Transliteracion bidireccional Roman a Hindi y Hindi a Roman, activada mediante prompts del tipo `Roman to Hindi: ...` y `Hindi to Roman: ...`.
- Generacion de texto en formato conversacional propio de un modelo instruct (`apply_chat_template`).
- Operacion en modo deterministico (greedy decoding, `do_sample=False`).
- No traduce: cambia la representacion grafica de las palabras, preservando el idioma.
- Correccion parcial con ayuda externa: el autor reporta que, con el filtro de vocales/dots duplicados y `word_counts.json` para desambiguar palabras Roman sueltas (eligo entre 4 candidatos), mejora la tasa de acierto en palabras de Roman a Hindi del 39,2 % al 50,1 %.
- No dispone de tool calling, function calling ni capacidades de agente.

## Casos de uso

- Normalizacion de texto hinglish a devanagari en pipelines de NLP: envios de mensajes o comentarios escritos en letras latinas pasan a hindi estandar antes de alimentar un analizador morfologico, un buscador o un sistema de TTS que espera devanagari.
- Sistemas de busqueda y recuperacion sobre corpus en hindi: un usuario escribe `kal milte hain` en el buscador y el modelo lo normaliza a कल मिलते हैं antes de consultar el indice, evitando perdidas de documentos por diferencias de escritura.
- Preprocesamiento para traduccion: antes de enviar texto hindi a un traductor automatico (por ejemplo, un sistema que solo maneja devanagari), se translitera la entrada hinglish para garantizar que el traductor reconozca el idioma correctamente.
- Accesibilidad y lectura: convertir mensajes en hindi romanizado a devanagari para que lectores de pantalla o interfaces en hindi lo pronuncien correctamente, o generar romanizacion de nombres y direcciones en devanagari para formularios que solo admiten caracteres latinos.
- Etiquetado de datos en investigacion sociolinguistica: transformar grandes volumenes de mensajes romanizados a devanagari de forma automatica, tomando el modelo como base y con revision humana, para analizar codigo mezclado hindi-ingles.
- Demos interactivas y prototipado rapido: el modelo cabe en una GPU T4 y puede servir en una demo de Gradio (existe una demo publicada) para mostrar transliteracion en aplicaciones de mensajeria o asistentes conversacionales; el autor advierte que no debe usarse sin revision humana en contextos criticos.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test hindi de Dakshina, ignorando mayusculas y puntuacion, y aceptando cualquier romanizacion listada por Dakshina como correcta:

| Tarea | Metrica | Gemma original (5 ejemplos) | Este modelo |
|---|---|---|---|
| Roman a Hindi (palabras) | Exact match (%) ↑ | 11,7 | 50,1 |
| Roman a Hindi (palabras) | Tasa de error por caracter (%) ↓ | 47,9 | 18,2 |
| Hindi a Roman (palabras) | Exact match (%) ↑ | 27,8 | 63,7 |
| Hindi a Roman (palabras) | Tasa de error por caracter (%) ↓ | 29,8 | 10,3 |
| Roman a Hindi (frases) | Word error rate (%) ↓ | 94,4 | 19,3 |
| Roman a Hindi (frases) | Tasa de error por caracter (%) ↓ | 77,6 | 10,8 |
| Hindi a Roman (frases) | Word error rate (%) ↓ | 77,8 | 27,8 |
| Hindi a Roman (frases) | Tasa de error por caracter (%) ↓ | 56,4 | 8,3 |

Nota del autor: sin `word_counts.json`, la tarea Roman a Hindi de palabras baja a 39,2 % de exact match y 22,0 % de tasa de error por caracter. En 30 mensajes de chat con ortografia abreviada, el word error rate es 33,7 con la escritura tal cual (`kl mil rhe h`) y 9,4 con escritura limpia (`kal mil rahe hain`); una version experimental entrenada con abreviaturas obtiene 21,8 en los mismos mensajes sin limpiar.

## Requisitos de hardware

- El repositorio ocupa 4,1 GB, lo que corresponde a un modelo de 1B en precision completa; el ejemplo de la model card carga en fp32 (`dtype=torch.float32`).
- Inferencia en fp32: aproximadamente 4 GB de VRAM para los pesos, mas memoria para el KV cache; el entrenamiento se realizo en una unica Kaggle T4 (16 GB), lo que indica que la inferencia cabe sin problema en GPUs de gama media.
- Con versiones cuantizadas (no publicadas por el autor) seria esperable que quepa en consumer GPUs de 6-8 GB (RTX 3060, RTX 4060, etc.), pero no hay pesos cuantizados disponibles en el repositorio.
- GPU recomendadas: cualquier T4, L4, A10G o superior; tambien RTX 3090/4090.
- Opciones de despliegue: se documenta `transformers` con `attn_implementation="eager"` (importante: la atencion por defecto dio respuestas incorrectas en algunos lotes en una Kaggle T4), y el tag `text-generation-inference` del repositorio sugiere compatibilidad con TGI/endpoints. No se menciona soporte GGUF/llama.cpp/Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Se recomienda usar `max_new_tokens=200` y decoding greedy, y escribir el texto Roman en minusculas tal como se hizo durante el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hinglishify (Gemma-3-1B + LoRA) | 1B (base) | Transliteracion Roman ↔ Hindi | Gemma Terms of Use | Hugging Face (este repo) + demo en Spaces |
| `google/gemma-3-1b-it` (base) | 1B | Generacion de texto, conversacion | Gemma Terms of Use | Hugging Face (requiere acceso) |
| Hinglishify versión chat (experimental) | 1B (base) | Transliteracion de ortografia abreviada | Gemma Terms of Use | https://huggingface.co/vigsK/hinglishify-gemma-3-1b-chat |
| Otros modelos de transliteracion hindi | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las abreviaturas de chat (`kl mil rhe h`) degradan gravemente el resultado (word error rate del 33,7 % frente al 9,4 % con ortografia limpia).
- El modelo falla con palabras nuevas: solo el 23,1 % de las palabras hindi no vistas en entrenamiento se generan correctamente desde su forma Roman dentro de frases de test.
- Las palabras inglesas escritas en Roman suelen aparecer mal escritas en devanagari (por ejemplo, `assignment` se translitera como un termino incorrecto).
- Solo trabaja con hindi: no soporta otros idiomas ni traduccion semantica.
- Requiere incluirlo con `attn_implementation="eager"`: la atencion por defecto produce respuestas incorrectas en algunos lotes.
- El texto de entrada Roman debe ir en minusculas, porque asi se entreno.
- Es imprescindible revisar las salidas antes de usarlas en aplicaciones importantes; el autor lo advierte explicitamente.
- Restricciones de licencia: el uso esta sujeto a los Gemma Terms of Use, incluidas las restricciones de la seccion 3.2 y la Prohibited Use Policy; el archivo `word_counts.json` se distribuye bajo CC BY-SA 4.0, lo que impone obligaciones de atribucion y comparticion si se usa derivado.
- El modelo se publico hace muy poco (0 descargas y 0 likes en el momento de la consulta), por lo que no existe evidencia de uso en produccion ni validacion independiente de sus resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vigsK/hinglishify-gemma-3-1b
- Version chat experimental: https://huggingface.co/vigsK/hinglishify-gemma-3-1b-chat
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kv590/hinglishify
- Codigo, entrenamiento y evaluacion (GitHub): https://github.com/vigsK/hinglishify
- Dataset Dakshina: https://github.com/google-research-datasets/dakshina
- Terminos de Gemma: https://gemma.ai/resources/terms
- Politica de uso prohibido de Gemma: https://gemma.ai/resources/prohibited-use/
