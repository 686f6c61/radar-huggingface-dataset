# savealamb/Qwen3.5-4B-Mobile-Lite

## Resumen

Qwen3.5-4B-Mobile-Lite (IQ3_XXS) es una cuantizacion GGUF de bajo peso del modelo base Qwen/Qwen3.5-4B, publicada por el usuario savealamb. Su objetivo es reducir el peso del checkpoint por debajo de los 2 GB (concretamente 1,95 GB) para poder ejecutarlo en dispositivos con recursos limitados, como telefonos moviles, mediante llama.cpp. Se trata de una edicion solo de texto: se ha eliminado el codificador de vision y la capa auxiliar de prediccion multi-token del modelo original, y no se ha aplicado fine-tuning ni abliteration sobre los pesos del modelo de lenguaje.

El modelo conserva los 4.205.751.296 parametros del checkpoint base (segun metadatos del Hub) y se distribuye como un unico archivo GGUF que incluye tokenizer y plantilla de chat. La cuantizacion se realizo con 20 fragmentos de calibracion de 512 tokens cada uno para decidir que pesos preservar con mayor precision. Es relevante para desarrolladores que necesitan un LLM conversacional de ~4B ejecutable en hardware muy modesto, aunque con las limitaciones propias de una cuantizacion agresiva de 3 bits y sin mediciones de rendimiento en dispositivo movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el modelo; la model card sugiere arrancar con 2.048 tokens |
| Tipos de cuantizacion | IQ3_XXS (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (1,95 GB, archivo unico con tokenizer y plantilla de chat) |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del checkpoint Qwen/Qwen3.5-4B. No se ha entrenado desde cero ni ajustado: la model card indica explicitamente que se usan los pesos originales del modelo de lenguaje "sin fine-tuning ni abliteration". Durante la preparacion se omitieron el codificador de vision y una capa auxiliar de prediccion multi-token, de modo que el resultado es una variante solo de texto.

La cuantizacion emplea el esquema IQ3_XXS de llama.cpp, con 20 fragmentos de calibracion de 512 tokens para estimar que pesos conservar con mayor precision. El autor verifico que la limpieza de metadatos preservo los 378 tensores, el tokenizer y la plantilla de chat byte a byte, y cargo el archivo con comprobacion de tensores en llama.cpp build 12870 sobre CPU Linux. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento con modo de pensamiento desactivable: la model card muestra `--reasoning off` en el ejemplo de ejecucion, lo que implica soporte de etiquetas think en la plantilla de chat.
- Formateo de chat con y sin mensaje de sistema (verificado por el autor).
- Aritmetica simple y preguntas factuales basicas (probadas por el autor).
- Capacidad de respuesta a preguntas de opcion multiple (evaluada en ARC-Challenge).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision: eliminada en esta edicion (solo texto).
- Audio: no disponible.

## Casos de uso

- Asistente conversacional en movil: el archivo de 1,95 GB cabe en el almacenamiento de un telefono y puede ejecutarse con llama.cpp o una aplicacion compatible, gestionando conversaciones multi-turno con una ventana inicial recomendada de 2.048 tokens.
- Chat offline en dispositivos sin conectividad: al ser un GGUF autocontenido con tokenizer y plantilla de chat, permite desplegar un asistente local sin llamadas a API externas.
- Clasificacion y respuesta a preguntas de opcion multiple: el autor evaluo el modelo en ARC-Challenge con respuestas restringidas a una letra, un formato adecuado para tareas de seleccion de respuesta.
- Prototipado rapido de aplicaciones de texto: util para desarrolladores que quieren integrar un LLM de ~4B en entornos de desarrollo con CPU y poca memoria antes de escalar a un modelo mayor.
- Generacion de texto en entornos con restricciones de memoria: al ocupar menos de 2 GB en disco, es adecuado para contenedores o dispositivos embebidos donde no caben cuantizaciones de 4 o 8 bits.
- Pruebas de integracion con llama.cpp: el autor valido la carga con comprobacion de tensores y el formateo de chat, por lo que sirve como fixture de pruebas para pipelines basados en llama.cpp.
- Educacion y experimentacion: permite estudiar el efecto de la cuantizacion IQ3_XXS sobre un modelo de 4B en un entorno de bajo coste.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ARC-Challenge (primeras 100 preguntas, test split) | 84/100 | llama.cpp en CPU Linux, thinking desactivado, respuesta restringida a una letra |

No se han publicado otros resultados de benchmarks en la informacion disponible. La muestra de 100 preguntas mide unicamente rendimiento en opcion multiple y no es representativa del rendimiento general del modelo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo pesa 1,95 GB; la model card recomienda dejar memoria adicional para el runtime y la cache. Con contexto de 2.048 tokens, el consumo total depende de la implementacion de llama.cpp y no ha sido medido por el autor.
- GPU recomendadas: no disponible. El autor solo verifico la carga en CPU Linux.
- Compatibilidad con GPU de consumo: no disponible; no se han publicado mediciones.
- Opciones de despliegue: llama.cpp (build 12870 verificado) y aplicaciones compatibles con GGUF. vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. La model card indica explicitamente que no se han medido velocidad, uso de memoria ni bateria en telefono.
- Ejemplo de ejecucion: `llama-cli -m Qwen3.5-4B-Mobile-Lite-IQ3_XXS.gguf -c 2048 --reasoning off`.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Las alternativas naturales serian otras cuantizaciones del mismo Qwen/Qwen3.5-4B (por ejemplo, Q4_K_M o Q5_K_M, de mayor peso) u otros modelos GGUF de ~4B, pero no se han incluido mediciones que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La cuantizacion IQ3_XXS puede alterar las respuestas del modelo base; el autor advierte de que las respuestas pueden ser inexactas.
- No se han medido velocidad, uso de memoria ni consumo de bateria en dispositivos moviles, pese al nombre "Mobile" del modelo.
- La evaluacion se limita a 100 preguntas de ARC-Challenge en opcion multiple; no hay datos de MMLU, HumanEval, GSM8K ni de tareas generativas.
- Se han eliminado el codificador de vision y la capa auxiliar de prediccion multi-token, por lo que no soporta tareas multimodales.
- La ventana de contexto efectiva no esta documentada; la recomendacion de 2.048 tokens es un punto de partida, no un limite confirmado.
- Los idiomas soportados no estan documentados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es una derivacion independiente y no cuenta con el respaldo del equipo Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso que permita validar su fiabilidad en produccion.
- La model card incluye un digest SHA-256 para verificar la integridad del archivo; conviene comprobarlo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/savealamb/Qwen3.5-4B-Mobile-Lite
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
