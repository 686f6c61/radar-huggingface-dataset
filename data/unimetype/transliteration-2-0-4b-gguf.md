# UnimeType/Transliteration-2.0-4B-GGUF

## Resumen

UnimeType Transliteration 2.0 4B (GGUF, revision v2.6) es un modelo de generacion de texto afinado para transliteracion determinista en el dispositivo, es decir, convertir texto escrito en alfabeto latino o ASCII (pinyin, romaji, hinglish, arabizi, etc.) a la escritura nativa correspondiente. Lo desarrolla UnimeType y parte de `Qwen/Qwen3.5-4B` en BF16 sin cuantizar, con 4.205.751.296 parametros segun los metadatos del Hub.

Su problema objetivo es el cambio de teclado en el sistema operativo: mantiene una disposicion ASCII limpia para atajos de una tecla, comandos LaTeX, controles WASD o terminales, y convierte solo cuando el usuario lo pide, preservando terminos en ingles, menciones `@`, URLs, fragmentos de codigo, rutas de archivo, numeros y saltos de linea. La version v2.6 cubre 12 idiomas y 13 modos de salida mediante el protocolo `unimetype-convert-short-v3`, con prompt de sistema vacio (0 tokens de sobrecarga).

Es relevante ahora porque la model card marca este repositorio como una version superada conservada por compatibilidad hacia atras: existe Transliteration 3.0 y las variantes 3.4 y 3.5, que segun el autor mejoran la precision y reducen el consumo de RAM. Este 4B sigue siendo una opcion equilibrada (~2,6-3,5 GB) para escritorios y portatiles sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de decodificacion (base Qwen/Qwen3.5-4B); detalles internos de capas y atencion no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits k-quant) y Q8_0 (8 bits casi sin perdida) |
| Idiomas soportados | 12 idiomas: chino (pinyin), japones (romaji, modos natural y kana), hindi (hinglish), arabe (arabizi), ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano; los metadatos del Hub listan en, zh, ja, hi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 16,2 GB con ambos ficheros) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino especifico de tarea sobre `Qwen/Qwen3.5-4B`, distribuido en GGUF con dos niveles de cuantizacion. La model card no detalla la arquitectura interna de la base ni el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon RLHF o DPO; unicamente cita un dataset interno `dataset_v5.1` y afirma que el ajuste parte de pesos BF16 sin cuantizar.

La innovacion practica esta en el protocolo de conversion `unimetype-convert-short-v3`: mensaje de usuario en JSON compacto de una sola linea y prompt de sistema vacio para eliminar sobrecarga de prefijo. El comportamiento descrito es determinista y de ambito acotado: convierte solo el texto romanizado y deja intactos terminos en ingles, `@handles`, URLs, spans de codigo, rutas, numeros y saltos de linea. La model card declara compatibilidad directa con todos los clientes de `Transliteration-2.0`.

## Capacidades

- Transliteracion de texto romanizado a escritura nativa en 12 idiomas y 13 modos de salida, incluido japones en modo natural y modo kana.
- Preservacion de elementos no transliterables: terminos en ingles intercalados, menciones `@`, URLs, fragmentos de codigo, rutas de archivo, numeros y saltos de linea.
- Recuperacion de erratas en escritura a ciegas (blind-typing typo recovery), segun la model card de v2.6.
- Formato de tarea mediante JSON compacto de una linea con prompt de sistema vacio.
- Pipeline de text-generation, con etiqueta conversational en los metadatos.
- Multilingue: chino, japones, hindi, arabe, ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento extendido; no disponible.

## Casos de uso

- Metodo de entrada en escritorio: el modelo se ejecuta localmente con llama.cpp, LM Studio u Ollama y convierte el texto ASCII en la escritura nativa cuando el usuario pulsa la tecla de conversion, manteniendo una sola disposicion de teclado en todas las aplicaciones.
- Edicion tecnica en LaTeX, terminal o IDE: al preservar comandos, rutas, codigo y numeros, permite introducir comentarios o prosa en hindi, ruso o pinyin sin romper las estructuras sintacticas del documento o del comando.
- Atajos de una tecla y controles de juego: mantener ASCII como entrada por defecto conserva atajos de teclado en Figma o Blender y los controles WASD, mientras la transliteracion se aplica solo a demanda.
- Mensajeria multiaplicacion: al cubrir 12 idiomas con un unico perfil, un usuario que reparte conversaciones entre Slack, WhatsApp, WeChat o LINE no necesita cambiar de disposicion al alternar entre aplicaciones.
- Soporte a usuarios de hinglish y arabizi: el modelo convierte romanizaciones informales del hindi y del arabe a devanagari y a escritura arabe, un caso habitual en mensajeria movil.
- Redaccion en idiomas con teclado latino para hispanohablantes: los modos de espanol, frances, portugues, aleman e italiano permiten generar acentos y caracteres propios desde una entrada ASCII sin teclado dedicado.
- Despliegue offline con requisitos de privacidad: el modelo completo cabe en 2,6-3,5 GB y funciona sin red, por lo que es adecuado en entornos con datos que no deben salir del dispositivo.
- Escritorio Linux y terminal: uso con llama.cpp y un demonio local ligero que intercepta el texto seleccionado o el buffer de entrada y devuelve la conversion en sitio.

## Benchmarks y rendimiento

La model card incluye cifras parciales: el tier 9B alcanza un 92,09 % de precision estricta en el conjunto "v4-aligned" de 708 casos, y la version 3.4 se cita con un 74,0 % en 12 idiomas. No se publican resultados especificos para este 4B en la informacion disponible, ni comparativas contra modelos como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

| Modelo | Metrica | Resultado |
|---|---|---|
| Transliteration-2.0-4B (v2.6, este repo) | Precision estricta | No disponible |
| Transliteration-2.0-9B (v2.6) | Precision estricta, conjunto v4-aligned de 708 casos | 92,09 % |
| Transliteration-3.4-4B | Precision, 12 idiomas | 74,0 % (segun la model card de este repo) |

## Requisitos de hardware

- VRAM/RAM estimada: 2,6-3,5 GB segun cuantizacion; Q4_K_M para el mejor equilibrio entre velocidad y memoria en portatiles, moviles y WebAssembly; Q8_0 para maxima fidelidad en escritorio.
- GPU recomendadas: no se especifican modelos concretos; por el tamano, cualquier GPU consumer de 8 GB o mas (por ejemplo RTX 3060, RTX 4060, RTX 4090) puede alojar la version Q8_0 sin problemas.
- Cabe en GPU consumer: si; el repo incluye tambien peso en 0,8B para moviles y navegador y una variante 9B de ~5,6-7,4 GB para equipos con mas memoria.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (con Modelfiles publicados en el repositorio de GitHub), Apple Silicon con mlx-lm en variante MLX 6-bit, y BF16 safetensors para PyTorch o vLLM; tambien inferencia en navegador via WebAssembly en el Space de playground.
- Latencia y throughput: no disponibles para este 4B; la model card cita 197 ms para la variante 3.5-zh-4B, no aplicable a este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| UnimeType Transliteration-2.0-4B (este repo) | 4,2B | GGUF (Q4_K_M, Q8_0) | No disponible | Apache 2.0 | Superado, conservado por compatibilidad |
| UnimeType Transliteration-2.0-0.8B | No disponible | GGUF, MLX 6-bit, BF16 | No disponible | Apache 2.0 | Misma familia, tier ultraligero |
| UnimeType Transliteration-2.0-9B | No disponible | GGUF, MLX 6-bit, BF16 | No disponible | Apache 2.0 | Misma familia, 92,09 % en el conjunto v4 |
| UnimeType Transliteration-3.4-4B | 4B (segun nombre) | GGUF | No disponible | Apache 2.0 | Sucesor recomendado para 12 idiomas |
| UnimeType Transliteration-3.5-zh-4B | 4B (segun nombre) | GGUF | No disponible | Apache 2.0 | Sucesor para chino e ingles |

No se identifican modelos de transliteracion comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio superado: la model card recomienda migrar a Transliteration-3.4-4B-GGUF (12 idiomas), o a Transliteration-3.5-zh-4B y 3.5-zh-9B para chino e ingles; el propio autor informa de hasta +16 puntos de precision en la serie 3.0.
- Tarea acotada: es un modelo de transliteracion, no un asistente general; no hay evidencia de tool calling, agentes o razonamiento multi-paso.
- La model card no documenta el contexto maximo, la temperatura recomendada ni los parametros de muestreo; en un motor determinista de conversion conviene fijar decodificacion codiciosa.
- No constan analisis de sesgos; al tratarse de un ajuste de tarea, la fecha y calidad de la conversion dependen del dataset interno `dataset_v5.1` no publicado.
- Riesgo de alucinacion acotado por el dominio, pero posible en entradas ambiguas o fuera de las 12 lenguas soportadas; el protocolo exige prompt de sistema vacio y JSON de una linea, por lo que el formato es estricto.
- La licencia Apache 2.0 permite uso comercial; se deben conservar avisos y atribuciones del modelo base Qwen/Qwen3.5-4B.
- El repo ocupa 16,2 GB por incluir dos cuantizaciones; el despliegue debe descargar solo el fichero necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Herramientas de inferencia local, Modelfiles de Ollama y especificacion Short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Aplicacion de teclado UnimeType: https://unimetype.com/download?utm_source=huggingface&utm_medium=referral&utm_campaign=transliteration_2_6
- Metodologia de evaluacion: https://unimetype.com/blog/how-we-evaluate-transliteration-models?utm_source=huggingface&utm_medium=referral&utm_campaign=transliteration_2_6
- Sucesor para 12 idiomas: https://huggingface.co/UnimeType/Transliteration-3.4-4B-GGUF
- Sucesores para chino e ingles: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF y https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-GGUF
- Coleccion Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Version 3.0 4B: https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF
- Variante 0.8B: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Variante 9B: https://huggingface.co/UnimeType/Transliteration-2.0-9B
- Ficha de producto: https://unimetype.com/?utm_source=huggingface&utm_medium=referral&utm_campaign=transliteration_2_6
