# piranhap/piranha-dork-2.1-mlx-8bit

## Resumen

Piranha Dork 2.1 (variante MLX 8 bits) es un ajuste fino mediante LoRA de Qwen3-1.7B especializado en la generacion de "Google dorks": consultas de busqueda avanzadas orientadas a reconocimiento y auditoria de seguridad. Lo desarrolla el usuario piranhap y parte del modelo base cuantizado `mlx-community/Qwen3-1.7B-4bit`, sobre el que se aplica un adaptador LoRA de rango 16 entrenado con dorks derivados de la Google Hacking Database (GHDB) y posteriormente se fusiona y recuantiza a 8 bits.

El modelo resuelve un problema muy acotado: dado un objetivo de reconocimiento en lenguaje natural, devuelve un unico dork junto con una justificacion de una linea, respetando restricciones explicitas como dominio o TLD, tipo de fichero, texto entre comillas o titulo. Su relevancia es practica: evita que el usuario tenga que conocer la sintaxis de operadores de busqueda y la combina con un modelo pequeno (1.7B parametros) que cabe en equipos Apple Silicon gracias al backend MLX.

La ficha se centra en la variante MLX de 8 bits, distribuida en formato `safetensors` con libreria `mlx`, con licencia Apache 2.0 y un tamano de repositorio de 1.8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA fusionado |
| Parametros totales | 1.7B (heredados del modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | 8 bits (MLX); el base de partida era 4 bits |
| Idiomas soportados | no disponible (el entrenamiento y el prompt estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano del repositorio | 1.8 GB |
| Modelo base | mlx-community/Qwen3-1.7B-4bit |
| Libreria / runtime | mlx, mlx-lm |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de 1.7B parametros, en su version cuantizada a 4 bits para MLX. Sobre el se entrena un adaptador LoRA de rango 16 con LR coseno y dropout 0.05, usando como datos dorks derivados de la Google Hacking Database (GHDB). En la version 2.1 cada pregunta del conjunto de entrenamiento se deriva de su propio dork (en lugar de reutilizar 158 preguntas genericas como en 2.0) y un 25% de los ejemplos incorpora una restriccion `site:` anadida tanto en la pregunta como en la respuesta.

El adaptador se fusiona con el modelo base despuies de des-cuantizarlo y se recuantiza a 8 bits, un cambio respecto a 2.0 que evitaba el dano al adaptador y los bucles de repeticion observados al fusionar directamente en 4 bits. Se selecciona el mejor checkpoint (iteracion 900, perdida de validacion 0.226) en lugar de la iteracion 1200. El entrenamiento se realiza con el template ChatML de Qwen y con el modo de razonamiento desactivado mediante las etiquetas think correspondientes; el modelo no fue entrenado para emitir cadenas de razonamiento.

## Capacidades

- Generacion de Google dorks a partir de un objetivo de reconocimiento en lenguaje natural.
- Respeto de restricciones explicitas: dominio o TLD (`site:`), tipo de fichero (`filetype:`/`ext:`), titulo (`intitle:`) y texto entre comillas.
- Salida estructurada de un dork por peticion acompanado de una justificacion de una linea.
- Modo de razonamiento desactivado de forma forzada por el template incluido (`chat_template.jinja`).
- Compatibilidad con el servidor OpenAI-compatible de `mlx_lm.server`.
- No dispone de capacidades de vision, audio, tool calling ni agentes multi-paso; el alcance es estrictamente la generacion de consultas de busqueda.

## Casos de uso

- Reconocimiento autorizado en bug bounty: el modelo traduce un objetivo como "paneles de Jenkins expuestos" a un dork concreto (`intitle:"Dashboard [Jenkins]"` o similar), acelerando la fase de enumeracion dentro del alcance permitido.
- Auditoria defensiva de activos propios: un equipo de seguridad puede generar dorks para comprobar que ficheros o directorios de su organizacion no estan indexados publicamente, respetando restricciones `site:`.
- Automatizacion de pipelines de reconocimiento: al devolver un unico dork con justificacion, la salida es facil de parsear e integrar en scripts que ejecutan consultas contra motores de busqueda o APIs de OSINT.
- Formacion y concienciacion en seguridad: el modelo sirve para explicar por que ciertos operadores de busqueda exponen informacion sensible, ya que cada dork viene acompanado de una justificacion breve.
- Prototipado rapido en local sobre Apple Silicon: con `mlx_lm.generate` o `mlx_lm.chat` se puede probar el modelo sin infraestructura GPU dedicada.
- Generacion de consultas para auditorias de exposicion de ficheros (hojas de calculo, PDFs, configuraciones) en dominios concretos mediante restricciones `ext:` y `site:`.
- Integracion en un asistente interno via API OpenAI-compatible: `mlx_lm.server` expone el modelo en `http://localhost:8080/v1` para que otras herramientas lo consulten.

## Benchmarks y rendimiento

La model card reporta una evaluacion propia con 12 peticiones restringidas en modo greedy: la version 2.0 cumplia 15/23 restricciones y la 2.1 cumple 20/23. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Evaluacion | Version 2.0 | Version 2.1 |
|---|---|---|
| Restricciones cumplidas (12 peticiones, greedy) | 15/23 | 20/23 |
| Perdida de validacion (mejor checkpoint) | no disponible | 0.226 (iteracion 900) |

Puntos debiles reconocidos por el autor: falla con "repositorios git expuestos" (deberia producir `inurl:.git/config`) y en ocasiones omite el nombre de producto cuando tambien se impone una restriccion `site:`.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 1.8 GB en 8 bits; la inferencia requiere aproximadamente 2-3 GB de memoria unificada en Apple Silicon, segun el contexto y el overhead de MLX.
- GPU recomendadas: Apple Silicon (series M1, M2, M3 y M4) con al menos 8 GB de memoria unificada; el modelo esta pensado para MLX, no para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con chip de la serie M y 8 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx_lm.generate`, `mlx_lm.chat`, `mlx_lm.server` (API OpenAI-compatible) y el script `dork.py` incluido en el repositorio. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, al estar en formato MLX.
- Latencia y throughput: no disponible en la informacion proporcionada; al tratarse de un modelo de 1.7B en 8 bits sobre Apple Silicon, se espera una generacion interactiva, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Piranha Dork 2.1 MLX 8-bit | 1.7B | no disponible | Google dorks / reconocimiento | Apache 2.0 | MLX |
| Qwen3-1.7B (base) | 1.7B | no disponible | Proposito general | Apache 2.0 | Multiples |
| mlx-community/Qwen3-1.7B-4bit | 1.7B | no disponible | Proposito general cuantizado 4 bits | Apache 2.0 | MLX |

Frente al Qwen3-1.7B base, Piranha Dork 2.1 sacrifica generalidad a cambio de una salida muy especializada y consistente en formato dork. Frente a la variante 4 bits del mismo base, ofrece mayor fidelidad de pesos (8 bits) a costa de duplicar aproximadamente el tamano en disco. No se dispone de otros modelos comparables especializados en generacion de dorks en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: puede generar dorks sintacticamente validos pero poco utiles o con operadores mal combinados; el autor documenta fallos concretos en "repositorios git expuestos" y en la omision del nombre de producto con restricciones `site:`.
- Dependencia estricta del formato de prompt: sin el template ChatML de Qwen y el system prompt incluido en `system_prompt.txt`, las respuestas son basura. El `chat_template.jinja` incluido aplica el system prompt por defecto y desactiva el razonamiento, pero un system prompt propio lo sustituye.
- Idioma: el entrenamiento y el prompt estan en ingles; no hay informacion sobre rendimiento en castellano ni sobre otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso del modelo para generar consultas contra sistemas ajenos sin autorizacion es ilegal en la mayoria de jurisdicciones; el autor limita el uso previsto a pruebas de seguridad autorizadas, bug bounty dentro de alcance y auditorias sobre activos propios.
- Ambito muy acotado: no es un modelo de proposito general; no soporta tool calling, agentes, vision ni razonamiento multi-paso.
- Compatibilidad: al estar en formato MLX, no se puede cargar directamente en vLLM, llama.cpp, Ollama o TGI; requiere hardware Apple Silicon.
- Parametros de muestreo recomendados: temperatura <= 0.3 y `repetition_penalty=1.1`; valores mas altos degradan la calidad de la salida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/piranhap/piranha-dork-2.1-mlx-8bit
- Modelo base en Hugging Face: https://huggingface.co/mlx-community/Qwen3-1.7B-4bit
- Modelo Qwen3-1.7B original: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia Apache 2.0 de Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
