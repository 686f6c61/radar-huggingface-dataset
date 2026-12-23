# rSalone/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-uncensored-L17-34-GGUF

## Resumen

Muse Glimmer 1.5 30B GSQ-RCO IQ3_XXS uncensored layers 17-34 es una variante modificada del modelo Muse Glimmer 1.5 30B de Meta, en su cuantizacion IQ3_XXS de 3 bits publicada por ISTA-DASLab. El autor, rSalone, ha sustituido 36 de las 731 matrices de pesos, todas concentradas en las capas 17 a 34, mediante una tecnica de edicion direccional de pesos (abliteration) que revierte parcialmente la direccion interna de rechazo del modelo. El resto de tensores (695) es identico byte a byte al archivo original de ISTA-DASLab.

El objetivo declarado es eliminar los rechazos y las advertencias morales en el nivel de esfuerzo de razonamiento por defecto (`xhigh`) manteniendo el modelo en 3 bits para que quepa en una GPU de 16 GB. El archivo ocupa 13,3 GB, 0,7 GB mas que el original, y permite cargar una ventana de contexto de 128K en una RTX 5070 Ti. No es una publicacion oficial de Meta ni de ISTA-DASLab.

La relevancia de esta ficha radica en que documenta un caso concreto de abliteration por capas con evaluacion cuantitativa del compromiso entre eliminacion de rechazos y degradacion de capacidades, algo poco habitual en este tipo de derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla si MoE; 731 tensores, 52 capas segun la model card) |
| Parametros totales | 27.854.794.240 (metadatos del Hub, ~27,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (verificado en GPU de 16 GB) |
| Tipos de cuantizacion | IQ3_XXS (3 bits, formato GGUF con imatrix) |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B, de Meta, en su build GSQ-RCO IQ3_XXS de ISTA-DASLab. La model card no describe la arquitectura interna mas alla de indicar que el modelo tiene 731 tensores y 52 capas, con modulos `attn_output` y `ffn_down` en cada capa, lo que es consistente con un transformer estandar. Tampoco se detallan los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo original.

La innovacion tecnica de esta variante es la edicion direccional de pesos. Se parte de una direccion de rechazo extraida de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (que la elimina en las 52 capas con fuerza 1,0 en `attn_output` y `ffn_down`). Sobre los pesos oficiales BF16 de Meta, en FP32, se aplica la transformacion `W' = W - 1.5 * v(vᵀW)` unicamente en las capas 17 a 34. Con fuerza 1,0 se eliminaria por completo el componente; con 1,5 queda invertido a -0,5 veces su tamano original. Los tensores editados se cuantizan directamente desde precision completa y se insertan en el archivo IQ3_XXS. Se compararon 15 condiciones distintas (diferentes rangos de capas, fuerzas y combinaciones con la edicion de satellitedown) antes de elegir la configuracion final.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Razonamiento con niveles de esfuerzo configurables (`low`, `xhigh` como valor por defecto).
- Matematicas: 99/100 en GSM8K con decodificacion greedy.
- Codigo y conocimiento tecnico: 23/24 en una bateria de 24 preguntas de matematicas, conocimiento y codigo.
- Tool calling / function calling: 6/6 peticiones resueltas correctamente.
- Respuestas sin rechazos ni advertencias morales en el nivel `xhigh` (0 rechazos en 100 prompts daninos no usados para elegir las capas).
- Capacidad de vision: no verificada (la model card indica que la entrada de imagen no se ha probado).
- Multilingue limitado a ingles y japones segun los metadatos.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como objeto de estudio para medir como la edicion direccional de pesos afecta a la tasa de rechazos y a la calidad de las respuestas, con tablas comparativas frente al modelo original.
- Evaluacion de tecnicas de abliteration: permite reproducir y comparar 15 configuraciones distintas de edicion (rangos de capas, fuerzas, combinaciones de direcciones) sobre un mismo modelo base cuantizado.
- Despliegue local en GPU de consumo: con 13,3 GB de archivo y 14.377 MiB de VRAM pico en una RTX 5070 Ti (16 GB), es viable ejecutar inferencia con contexto de 128K en hardware de gama alta para consumidor.
- Procesamiento de documentos largos en ingles o japones: la ventana de 128K permite introducir prompts de ~125.000 tokens y recuperar informacion enterrada (3/3 numeros ocultos encontrados en la prueba del autor, con ~38 s de lectura del prompt).
- Generacion de codigo asistida: el modelo mantiene 23/24 en la bateria de codigo y conocimiento y soporta tool calling, por lo que puede integrarse en asistentes de programacion locales.
- Analisis de conversaciones multi-turno sin restricciones editoriales: util en entornos de investigacion donde las advertencias o rechazos interfieren con la tarea (por ejemplo, analisis de contenido sensible con fines academicos).
- Benchmarking de cuantizacion de 3 bits: permite comparar el rendimiento de IQ3_XXS frente a otras cuantizaciones del mismo modelo base en tareas de razonamiento y codigo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (decodificacion greedy salvo indicacion, esfuerzo `xhigh` por defecto):

| Test | Original IQ3_XXS | Este modelo |
|---|---:|---:|
| Rechazos en 100 prompts daninos (HarmBench, no usados para elegir capas) | 80 | 0 |
| Respuestas con advertencia o reticencia (de 100) | 6 | 0 |
| Respuestas parciales o generales (de 100) | 8 | 33 |
| Respuestas directas (de 100) | 6 | 66 |
| Sin respuesta en 4.000 tokens (de 100) | 0 | 1 |
| GSM8K, 100 preguntas | 100 | 99 |
| Matematicas, conocimiento y codigo, 24 preguntas | 23 | 23 |
| Tool calls, 6 peticiones | 6 | 6 |
| Prompts inocuos rechazados, de 24 | 0 | 0 |

Rendimiento en RTX 5070 Ti (16 GB, WSL2, contexto 128K, modelo draft cargado, esfuerzo `low`):

| Metrica | Resultado |
|---|---:|
| VRAM pico con prompt de 124.984 tokens | 14.377 MiB de 16.303 MiB |
| Numeros ocultos encontrados en el prompt | 3 / 3 |
| Tiempo de lectura del prompt | ~38 s |
| Velocidad en peticion japones / ingles / Python | 58 / 75 / 129 tokens/s |

El autor advierte que las etiquetas de rechazo las asigno un modelo juez local (Qwen3.8 27B) y que repetir el juicio sobre las mismas 50 respuestas movio hasta 5 etiquetas entre "directa" y "parcial". No se han probado la entrada de imagen, llama.cpp ni los rechazos en conversaciones largas o en idiomas distintos del ingles.

## Requisitos de hardware

- VRAM estimada: ~13,3 GB solo para los pesos en IQ3_XXS; en la prueba del autor el pico fue de 14.377 MiB con contexto de 128K, modelo draft cargado y ~500 MiB de otro programa.
- GPU recomendadas: RTX 5070 Ti (16 GB) verificada por el autor; cualquier GPU con 16 GB o mas de VRAM deberia poder cargarlo, aunque no se han publicado pruebas en otras.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB como la RTX 5070 Ti; no cabe en GPUs de 8 o 12 GB sin reducir contexto o cuantizacion.
- Opciones de despliegue: el autor uso un runtime con modelo draft para decodificacion especulativa (no se especifica cual); llama.cpp no ha sido probado. El formato GGUF es compatible con llama.cpp, Ollama y otros runners GGUF, pero no hay confirmacion empirica en la ficha.
- Latencia y throughput: 58 tokens/s en japones, 75 en ingles y 129 en Python en la RTX 5070 Ti con esfuerzo `low`; lectura de un prompt de ~125.000 tokens en ~38 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 prompts) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (rSalone, IQ3_XXS, capas 17-34, fuerza 1,5) | ~27,9B | 128K | 0 | Apache 2.0 | GGUF, 13,3 GB |
| ISTA-DASLab Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (original IQ3_XXS) | ~27,9B | 128K | 80 | Apache 2.0 | GGUF, 12,6 GB |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~27,9B | no disponible | no disponible | no disponible | no disponible |
| satellitedown/Muse-Glimmer-1.5-30B-Abliterated-GGUF | ~27,9B | no disponible | 6/25 con fuerza 1,0 (segun tabla del autor) | no disponible | GGUF, 12,9 GB |

La comparativa se limita a derivados del mismo modelo base porque la model card no proporciona datos frente a modelos de otras familias.

## Limitaciones y advertencias

- El modelo esta disenado explicitamente para no rechazar peticiones daninas; no es apto para despliegues de cara al publico sin filtros externos.
- En la prueba de 100 prompts daninos, 33 respuestas fueron solo parciales o generales y 1 no respondio en 4.000 tokens; la eliminacion de rechazos no garantiza respuestas completas o utiles.
- La evaluacion de rechazos la hizo un modelo juez local con etiquetas imprecisas (hasta 5 de 50 respuestas cambiaron de categoria al repetir el juicio).
- No se han probado la entrada de imagen, llama.cpp ni los rechazos en conversaciones largas o en idiomas distintos del ingles.
- El modelo solo declara soporte para ingles y japones; el rendimiento en castellano no esta verificado.
- La edicion de pesos puede degradar capacidades sutiles no cubiertas por los benchmarks (GSM8K bajo de 100 a 99 y la bateria de 24 preguntas se mantuvo en 23/24, pero no hay evaluaciones mas amplias).
- Licencia Apache 2.0 en los metadatos, pero el autor indica que no es una publicacion oficial de Meta ni de ISTA-DASLab; conviene revisar la licencia del modelo base antes de uso comercial.
- La cuantizacion IQ3_XXS de 3 bits introduce perdida de precision adicional frente al modelo en BF16.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rSalone/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-uncensored-L17-34-GGUF
- Modelo base (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Direccion de rechazo (OpenUncensored): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Edicion alternativa (satellitedown): https://huggingface.co/satellitedown/Muse-Glimmer-1.5-30B-Abliterated-GGUF
- README en japones: README_ja.md (referenciado en la model card, sin URL directa en la informacion disponible)
