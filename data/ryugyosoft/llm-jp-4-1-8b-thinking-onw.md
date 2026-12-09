# ryugyosoft/llm-jp-4.1-8b-thinking-onw

## Resumen

llm-jp-4.1-8b-thinking-onw es una conversion del modelo llm-jp-4.1-8b-thinking, desarrollado por LLM-jp (National Institute of Informatics, Japon), para el motor de inferencia onw ("Ore no NPU ga konna ni ugoku wake nai"), que permite ejecutar LLMs exclusivamente sobre la NPU integrada de los procesadores Intel Core Ultra. El modelo base es un transformer de tipo Llama con 8.000 millones de parametros y un vocabulario de 197.000 tokens, entrenado desde cero con foco en japones, y en esta version incorpora un modo de razonamiento (thinking) con formato harmony, similar al de la familia gpt-oss.

La relevancia de esta ficha no reside tanto en el modelo base como en su empaquetado: los pesos se han reestructurado en grafos estaticos INT4 (grupos de 128) para 32 capas divididas en cuatro segmentos mas una capa de salida INT8, de modo que la inferencia se ejecuta en la NPU sin depender de GPU. El repositorio ocupa 5,1 GB (descarga de 4,9 GB) e incluye, desde onw 3.10.0, un modelo borrador EAGLE-3 para decodificacion especulativa que acelera la generacion sin alterar la salida.

El modelo esta pensado para despliegues locales en portatiles con Intel Core Ultra (Meteor Lake, Arrow Lake, Lunar Lake y Panther Lake), con soporte de tool calling compatible con la API de OpenAI. Su licencia Apache 2.0 y su enfoque en japones e ingles lo hacen adecuado para asistentes locales y agentes con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama, con modo de razonamiento (thinking); grafos estaticos para NPU Intel |
| Parametros totales | 8.000 millones (aproximado, modelo base 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (grupos de 128) en cuerpo; INT8 en capa de salida; existe variante INT8 separada (8,2 GB) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos XML + binarios propietarios de onw (`seg*_S*.xml`, `seg*.bin`, `shared.bin`, `eagle3.*`); no safetensors ni GGUF |
| Vocabulario | 197.000 tokens |
| Tamano del repositorio | 5,1 GB (descarga 4,9 GB) |
| Libreria / motor | onw (exclusivo) |
| Modelo base | llm-jp/llm-jp-4.1-8b-thinking |

## Arquitectura y entrenamiento

El modelo base llm-jp-4.1-8b-thinking es un transformer denso de tipo Llama con 8.000 millones de parametros y un vocabulario de 197.000 tokens, entrenado desde cero por LLM-jp con enfasis en japones. Incorpora un modo de razonamiento con formato harmony (el mismo esquema que emplea gpt-oss), en el que el modelo razona siempre en ingles antes de responder, y expone el razonamiento en el campo `reasoning_content` solo cuando el modo thinking esta activo. El nivel de esfuerzo de razonamiento se controla mediante `reasoning_effort` (low, medium, high). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Esta version concreta no ha sido reentrenada: los pesos son una reestructuracion y recuantizacion del modelo original. Las 32 capas se agrupan en cuatro segmentos de 8 capas mas un segmento de salida, todos como grafos estaticos INT4; la capa de salida (197.000 vocabulos) es un segmento INT8 independiente que se omite durante el preprocesamiento de prompts cuando los logits no son necesarios. El tokenizador es identico al del repositorio original. Ademas, se incluye un borrador EAGLE-3 (una capa de atencion, aproximadamente 490 millones de parametros, Apache 2.0) que predice los siguientes 3 tokens a partir de las salidas de las capas 2, 16 y 29, y el modelo principal verifica 4 tokens en un unico grafo; segun el autor, la salida es identica bit a bit a la de la inferencia sin especulacion.

## Capacidades

- Generacion de texto en japones e ingles con calidad destacada en japones (MT-Bench japones 7,58).
- Razonamiento explicito en modo thinking, con control de esfuerzo (low, medium, high) y salida separada en `reasoning_content`.
- Tool calling y function calling mediante el parametro `tools` de la API compatible con OpenAI, incluida la llamada paralela a varias herramientas.
- Uso como agente con razonamiento multi-paso y consumo de resultados de herramientas.
- Seguimiento de instrucciones en japones, superior a Qwen3.5-9B segun la model card (aunque este ultimo supera en matematicas, codigo y uso de herramientas multi-turno).
- Decodificacion especulativa EAGLE-3 integrada (onw 3.10.0 o superior) en NPU 3720, 4000 y 5010.
- Servidor local con API compatible con OpenAI en `http://localhost:8000/v1`.
- No dispone de vision ni audio.

## Casos de uso

- Asistente de escritorio local en japones: ejecucion sobre la NPU de un portatil Intel Core Ultra sin GPU dedicada, con una velocidad de 4,2 a 4,7 tok/s (hasta 6,6 con EAGLE-3 en texto japones e ingles) suficiente para chat interactivo y resumenes.
- Atencion al cliente en japones con privacidad de datos: el modelo corre en local y no envia conversaciones a la nube, lo que encaja en entornos con requisitos de confidencialidad; el soporte multi-turno y de herramientas permite consultar sistemas internos.
- Agentes con tool calling en flujos de trabajo: integracion via API compatible con OpenAI para que el modelo invoque funciones (busqueda, calculo, acceso a bases de datos) y razone sobre los resultados, con llamadas paralelas.
- Procesamiento de documentos largos en local: con onw 2.0 o superior, el preprocesamiento de prompts alcanza unos 111 tok/s para 1.024 tokens, y el resumen de un documento de 2.200 tokens se acelera de 2,9 a 5,7 tok/s con EAGLE-3.
- Generacion de codigo y razonamiento tecnico asistido: el modo thinking con esfuerzo alto y la decodificacion especulativa (hasta unos 10 tok/s en codigo y tareas de razonamiento en NPU 3720) permiten usarlo como asistente de programacion local, aunque la model card advierte que Qwen3.5-9B es superior en codigo.
- Despliegue en equipos sin GPU para investigacion y evaluacion: investigadores que necesiten probar un LLM japones de 8B en hardware de consumo pueden usar el modelo con la NPU y comparar su comportamiento con el original en CPU.
- Sustitucion de motores en produccion ligera: al exponer una API compatible con OpenAI, se puede integrar en pipelines existentes que ya consuman ese formato, con la limitacion de que solo funciona sobre onw y NPU Intel.

## Benchmarks y rendimiento

Datos de rendimiento en inferencia publicados en la model card (no son benchmarks academicos, sino medidas de velocidad y calidad de la conversion):

| Metrica | Valor |
|---|---|
| Generacion, NPU 3720 (Core Ultra 9 285HX), sin especulacion | 4,2 a 4,7 tok/s |
| Generacion, NPU 3720, con EAGLE-3 (texto ja/en) | aproximadamente 6,6 tok/s |
| Generacion, NPU 3720, con EAGLE-3 (codigo y razonamiento) | aproximadamente 10 tok/s |
| Resumen de documento de 2.200 tokens, sin/con EAGLE-3 | 2,9 / 5,7 tok/s |
| Generacion, Lunar Lake (NPU 4000), sin/con EAGLE-3 (ja/en) | 7,2 a 7,8 / 8,2 a 10,4 tok/s |
| Generacion, Lunar Lake (NPU 4000), con EAGLE-3 (codigo/razonamiento) | 13,3 a 13,6 tok/s |
| Generacion, Panther Lake (NPU 5010), con EAGLE-3 (ja/en) | 10,7 a 11,1 tok/s |
| Generacion, Panther Lake (NPU 5010), con EAGLE-3 (codigo/razonamiento) | 15,7 a 16,8 tok/s |
| Preprocesamiento de prompt de 1.024 tokens (onw 2.0+) | aproximadamente 111 tok/s |
| Coincidencia con el modelo original (teacher forcing, thinking low) | 24/24 tokens |
| Coincidencia con el modelo original (thinking medium) | 23/24 tokens |
| Coincidencia del primer token en 20 preguntas en japones | 19/20 |

Benchmarks del modelo base citados en la model card: MT-Bench japones 7,58 (frente a 7,33 de gpt-oss-20b); supera a Qwen3.5-9B en seguimiento de instrucciones centradas en japones, pero queda por debajo en matematicas, codigo y uso de herramientas multi-turno. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en la NPU. Memoria de trabajo tras la carga: aproximadamente 10 GB; con el modo de ahorro de memoria, aproximadamente 5 GB en reposo y aproximadamente 9 GB durante el intercambio (medido en un equipo Lunar Lake de 16 GB).
- NPU requerida: Intel Core Ultra con NPU de las series 1 y 2 (Meteor Lake, Arrow Lake, Lunar Lake) y serie 3 (Panther Lake). Probado en NPU 3720 (Core Ultra 9 285HX), NPU 4000 (Lunar Lake) y NPU 5010 (Panther Lake).
- Sistemas operativos: Windows 11 o Ubuntu 22.04 o superior.
- GPU: no se utiliza GPU; no es compatible con CUDA ni con aceleracion por GPU convencional.
- Despliegue: exclusivamente mediante el motor onw (instalacion con un comando en PowerShell o `curl | bash` en Ubuntu), con ventana grafica, servidor local y API compatible con OpenAI. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Tiempo de primera carga: aproximadamente 11 minutos de compilacion para la NPU (unos 20 segundos en cargas posteriores desde cache); con EAGLE-3 el primer arranque se alarga unos 100 segundos en NPU 3720 y hasta 380 segundos en Panther Lake.
- Latencia de prompt: menos de 1 segundo para preguntas cortas; aproximadamente 111 tok/s para prompts de 1.024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm-jp-4.1-8b-thinking-onw | 8B | no disponible | LLM japones con thinking, optimizado para NPU Intel via onw | Apache 2.0 | Hugging Face (formato onw) |
| llm-jp/llm-jp-4.1-8b-thinking (base) | 8B | no disponible | LLM japones con thinking, pesos bf16 para CPU/GPU | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | 9B (aproximado) | no disponible | LLM multilingue con thinking y tool use | no disponible en la informacion | no disponible en la informacion |
| gpt-oss-20b | 20B (aproximado) | no disponible | LLM con razonamiento y formato harmony | no disponible en la informacion | no disponible en la informacion |

Segun la model card, el modelo base supera a Qwen3.5-9B en seguimiento de instrucciones en japones y a gpt-oss-20b en MT-Bench japones (7,58 frente a 7,33), mientras que Qwen3.5-9B es superior en matematicas, codigo y uso de herramientas multi-turno. La diferencia clave de esta version es el formato: solo puede ejecutarse con onw sobre NPU Intel, lo que limita su portabilidad frente al modelo base en bf16.

## Limitaciones y advertencias

- Dependencia total del motor onw y de hardware Intel con NPU; no funciona en GPU, AMD ni Apple Silicon.
- No es un modelo reentrenado: es una recuantizacion INT4 del original, con pequenas diferencias de salida (23 de 24 tokens identicos en thinking medium).
- El razonamiento se produce siempre en ingles, aunque la respuesta sea en japones, lo que consume tokens y puede requerir `max_tokens` de al menos 300.
- Riesgo de alucinacion inherente a un modelo de 8B; no se han publicado evaluaciones de fiabilidad factual en la informacion disponible.
- Sesgos no documentados en la informacion disponible; el entrenamiento esta centrado en japones, por lo que el rendimiento en castellano no esta garantizado ni evaluado.
- La longitud de contexto no se especifica en la informacion disponible; el rendimiento de prompt processing medido se limita a 1.024 tokens.
- El modo de ahorro de memoria degrada la velocidad durante el intercambio (4 a 5 segundos por sentido) y desactiva EAGLE-3.
- El primer arranque requiere compilacion de aproximadamente 11 minutos (hasta 380 segundos adicionales con EAGLE-3 en Panther Lake).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el borrador EAGLE-3 deben conservar sus avisos de atribucion a LLM-jp.
- No usar `git clone` sin Git LFS: los pesos no se descargan y onw detiene la ejecucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/llm-jp-4.1-8b-thinking-onw
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Documentacion tecnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- Variante INT8: https://huggingface.co/ryugyosoft/llm-jp-4.1-8b-thinking-int8-onw
- Modelo borrador EAGLE-3: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking-eagle3
- Script de instalacion (Windows): https://huggingface.co/ryugyosoft/onw/resolve/main/install.ps1
