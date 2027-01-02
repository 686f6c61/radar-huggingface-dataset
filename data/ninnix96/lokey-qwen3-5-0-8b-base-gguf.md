# Ninnix96/Lokey-Qwen3.5-0.8B-Base-GGUF

## Resumen

Lokey-Qwen3.5-0.8B-Base-GGUF es una conversion cuantizada en formato GGUF del modelo Qwen3.5 0.8B Base, realizada por el usuario Ninnix96 para su uso en Lokey, una aplicacion de teclado para Android dedicada a sugerencias de siguiente palabra, autocompletado y correccion ortografica. El modelo pesa aproximadamente 752 millones de parametros y se distribuye como un unico archivo Q4_K_M de 534.707.488 bytes, disenado para ejecutarse en CPU local en dispositivos moviles.

La relevancia de esta ficha radica en que ejemplifica el flujo de trabajo de cuantizacion selectiva para despliegue en el borde: parte del checkpoint BF16 de Qwen, elimina la cabeza especulativa MTP y aplica una adaptacion en CPU de las tecnicas GSQ y RCO unicamente sobre las proyecciones down de la capa feed-forward. El resultado son tensores en formatos estandar de llama.cpp, con una licencia Apache 2.0 heredada del modelo base.

El modelo esta orientado a inferencia de continuacion de texto mediante prompts simples de texto plano, y el propio autor advierte que, al ser un modelo base, puede inventar hechos o generar sugerencias inapropiadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5 0.8B; decodificador de texto sin cabeza especulativa MTP) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | no disponible en metadatos; la evaluacion del autor cubre ingles, italiano y espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), archivo unico de 534.707.488 bytes |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint BF16 de Qwen/Qwen3.5-0.8B-Base. El decodificador de texto se convirtio a GGUF en BF16 sin la cabeza especulativa MTP usando llama.cpp (commit b44d81ddf5fb80e6befc4946a67efa901aa51bf0), y posteriormente se cuantizo a Q4_K_M para ajustarse al presupuesto de tamano de Lokey. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica principal de esta conversion es el uso de una adaptacion en CPU de GSQ (IST-DASLab) y RCO (IST-DASLab) aplicada solo a las proyecciones down del feed-forward. Se emplearon seis prompts de calibracion para guiar la asignacion de precision, y se refino un subconjunto de codigos enteros con escalas fijas. Los tensores resultantes usan formatos estandar de llama.cpp, de modo que la inferencia no requiere kernels personalizados. La publicacion solo anadio metadatos de procedencia y licencia sin modificar ningun tensor.

## Capacidades

- Generacion de texto por continuacion de prompts en texto plano, orientada a autocompletado de palabras y frases.
- Sugerencia de siguiente palabra y completado de palabras de dos letras, que es el caso de uso principal declarado por el autor.
- Puntuacion ortografica dentro de la aplicacion Lokey.
- Conversacion basica en modo texto (tag `conversational` en el Hub), sin garantias de seguimiento de instrucciones por tratarse de un modelo base.
- Compatible con endpoints y con llama.cpp.
- Sin capacidades declaradas de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado en teclado movil: integrado en Lokey como modelo descargable desde la seccion Models, ejecuta inferencia local en CPU para sugerir la siguiente palabra y completar palabras mientras el usuario escribe.
- Correccion ortografica en tiempo real: el modelo puntua la palabra o secuencia en curso y Lokey la usa para priorizar correcciones en el teclado.
- Sugerencia de frases cortas en conversaciones: con prompts de continuacion de texto cortos, puede proponer finalizaciones de mensajes de chat en ingles, italiano y espanol.
- Prototipado de asistentes de escritura sin conexion: al pesar 0,5 GB y ejecutarse en llama.cpp sobre CPU, sirve para experimentar con autocompletado en aplicaciones Android sin depender de la nube.
- Evaluacion de cuantizacion selectiva: el repositorio documenta el pipeline GSQ+RCO aplicado a proyecciones down, por lo que es util como referencia reproducible para estudiar asignacion de precision en modelos pequenos.
- Ocupacion de memoria en dispositivos de gama media: con un presupuesto de aproximadamente 0,5 GB en disco y sin requisitos de GPU, permite desplegar generacion de texto en telefonos Android con RAM limitada.
- Filtros de texto y scoring de candidatos: la salida de log-probabilidades de llama.cpp puede usarse para ordenar candidatos en teclados o buscadores locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta una prueba interna de autocompletado en CPU sobre un OnePlus 15:

| Metrica | Variante seleccionada | Q4_K_M estandar |
|---|---|---|
| Siguientes palabras correctas en las 3 primeras posiciones | 269 de 602 | 264 de 602 |
| Completados de dos letras correctos en las 3 primeras posiciones | 279 de 336 | 283 de 336 |

La prueba cubrio 72 respuestas cortas en ingles, italiano y espanol con busqueda nativa de tiempo limitada de Lokey. El propio autor senala que la diferencia es pequena y puede variar segun dispositivo e idioma.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el archivo Q4_K_M ocupa 534.707.488 bytes (aproximadamente 0,5 GB) y se ejecuta en CPU con llama.cpp.
- GPU recomendadas: no disponibles; el despliegue previsto es exclusivamente CPU.
- Compatibilidad con GPU de consumo: no evaluada por el autor; el modelo es lo bastante pequeno para caber en cualquier GPU de consumo, pero no hay datos de rendimiento en GPU.
- Opciones de despliegue: llama.cpp (formato GGUF estandar), aplicacion Lokey en Android y cualquier runtime compatible con GGUF. No hay datos sobre soporte en vLLM, Ollama o TGI.
- Latencia y throughput: no se publican cifras; la unica referencia es la prueba de replay en CPU de un OnePlus 15, sin datos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lokey-Qwen3.5-0.8B-Base-GGUF (esta ficha) | 752.393.024 | no disponible | Prueba interna de autocompletado: 269/602 y 279/336 | Apache 2.0 | Hugging Face, GGUF Q4_K_M |
| Qwen/Qwen3.5-0.8B-Base (modelo original) | no disponible en detalle; formato BF16 | no disponible | No disponible | Apache 2.0 segun el repo del autor | Hugging Face, BF16 |
| Q4_K_M estandar de Qwen3.5 0.8B Base | no disponible | no disponible | 264/602 y 283/336 en la prueba del autor | Apache 2.0 | No disponible como repositorio independiente en la informacion |

No se dispone de datos sobre otros modelos comparables en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo base, puede inventar hechos y producir sugerencias inapropiadas; el autor lo advierte explicitamente.
- Requiere prompts de continuacion en texto plano; Lokey antepone el nombre del idioma, la palabra "text", dos puntos y un salto de linea. Sin ese formato, la calidad puede degradarse.
- La cabeza especulativa MTP fue eliminada en la conversion, por lo que se pierden las ventajas de decodificacion especulativa del checkpoint original.
- La evaluacion se limita a 72 respuestas cortas en ingles, italiano y espanol sobre un unico dispositivo; la ventaja frente al Q4_K_M estandar es marginal (269 frente a 264 y 279 frente a 283) y puede invertirse segun dispositivo e idioma.
- Los metadatos de idiomas no estan declarados en el Hub.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y procedencia del modelo base.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, y fue creado el 1 de enero de 2027, por lo que carece de validacion externa.
- No hay informacion sobre longitud de contexto, sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Ninnix96/Lokey-Qwen3.5-0.8B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base/tree/dc7cdfe2ee4154fa7e30f5b51ca41bfa40174e68
- Lokey en Google Play: https://play.google.com/store/apps/details?id=org.lokey.app
- Lokey en GitHub: https://github.com/Ninnix/lokey
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/commit/b44d81ddf5fb80e6befc4946a67efa901aa51bf0
- GSQ: https://github.com/IST-DASLab/GSQ
- RCO: https://github.com/IST-DASLab/RCO
