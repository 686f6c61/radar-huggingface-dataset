# nenuadrian/nanoMMO-storyteller

## Resumen

nanoMMO-storyteller es un modelo de generacion de texto de 110 millones de parametros (exactamente 110.221.824) desarrollado por nenuadrian como componente narrativo del proyecto nanoMMO, un MMORPG de codigo abierto escrito en C++. Su funcion es la de un PNJ "cuentacuentos": el jugador introduce tres palabras en minuscula separadas por comas y el modelo devuelve un relato breve ambientado en los territorios del juego.

Tecnicamente es un transformer tipo GPTNeoXForCausalLM de 12 bloques, 768 dimensiones de modelo, 12 cabezas de atencion y ventana de contexto de 1.024 tokens, derivado mediante fine-tuning de un checkpoint de mvGPT preentrenado sobre FineWeb-Edu. El fine-tuning se realizo sobre 1.680 relatos sinteticos generados por Qwen3.5-35B-A3B y filtrados por calidad, longitud y palabras clave.

Su relevancia reside en que demuestra un flujo completo de extremo a extremo: preentrenamiento pequeño, destilacion sintetica de un modelo grande, fine-tuning en hardware de consumo (un M4 Pro) y despliegue integrado en un servidor de juego con la API de completions de OpenAI y un limite de 10 segundos por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPTNeoX (transformer decoder-only con posiciones rotatorias, atencion y FFN precedidos de normalizacion) |
| Parametros totales | 110.221.824 (en float32) |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No se especifican en la informacion disponible; los pesos del Hub se distribuyen en safetensors (float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de arquitectura proporcionados por el autor: 12 bloques, atencion con 12 cabezas sobre 768 dimensiones y posiciones rotatorias, capa feed-forward de 3.072 unidades con activacion GELU, vocabulario de 32.768 tokens de BPE a nivel de byte con pesos atados a la capa de salida.

## Arquitectura y entrenamiento

El modelo es un decoder-only clasico de la familia GPTNeoX, con 12 bloques identicos que alternan normalizacion previa a la atencion y previa a la feed-forward, atencion multi-cabeza con posiciones rotatorias y FFN de 3.072 unidades con GELU. El vocabulario es de 32.768 tokens mediante BPE a nivel de byte, atado a la matriz de salida. La implementacion procede de mvGPT, un proyecto de LLM escrito desde cero en PyTorch por el mismo autor.

El entrenamiento Parte de `checkpoints/pretrain-web` del repositorio mvGPT-checkpoints, preentrenado sobre FineWeb-Edu durante una noche en una RTX 4090. El fine-tuning posterior se ejecuto en un Apple M4 Pro con 1.680 relatos de entrenamiento y 120 reservados para evaluacion, lotes de 32 textos de los cuales 8 provenian de TinyStories, optimizador AdamW con weight decay 0,1 y betas 0,9/0,95, tasa de aprendizaje de 0,0001 tras 20 pasos de warmup con decaimiento lineal. Se conservo el paso 125, que obtuvo la menor perdida en el conjunto reservado: 3,626 antes del fine-tuning frente a 2,343 despues. Los relatos son sinteticos: Qwen3.5-35B-A3B genero 6.408 a partir de una descripcion de las tierras del juego y los filtros de palabras, longitud y calidad dejaron 1.800. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de relatos cortos en ingles a partir de exactamente tres palabras en minuscula separadas por comas, con el formato de prompt `Words: a, b, c\nStory:`.
- Aprendizaje de ese unico esquema de prompt: el autor indica que el modelo fue entrenado solo con esa forma y no como modelo conversacional.
- Generacion creativa con coherencia narrativa limitada: los relatos suelen mantener la ambientacion del juego y encadenar frases, aunque pierden el hilo en ocasiones.
- Cierre dentro de 100 tokens en 281 de 300 pruebas.
- Uso de las palabras solicitadas en 620 de 780 casos sobre 300 relatos.
- No soporta tool calling ni function calling, no se documenta modo de razonamiento ni etiquetas think, no tiene capacidades de vision ni audio.
- Multilingue: no; unicamente ingles, y probado con vocabulario del mundo de nanoMMO.

## Casos de uso

- PNJ cuentacuentos dentro del MMORPG nanoMMO: el servidor de mundo consulta al modelo con las tres palabras que introduce el jugador y devuelve un relato en el chat, con un limite de 10 segundos por peticion y hasta 475 MB de memoria en produccion.
- Generacion de descripciones ambientales para localizaciones del juego: usando palabras como el nombre del lugar y dos elementos presentes, se obtienen parrafos breves reutilizables como texto de mundo o de misiones.
- Servicio de texto asincrono en un backend de juego: al exponerse con la API de completions de OpenAI, puede integrarse en un microservicio independiente que se encarga de toda la carga inferencial y aisla al servidor C++ de la latencia del modelo.
- Prototipado de mecanicas narrativas: al ser MIT y de 0,4 GB, permite experimentar con prompts de tres palabras y distintos parametros de muestreo (temperatura 0,8, top_k 50) sin coste de infraestructura.
- Inferencia en CPU en un servidor modesto: con 3,5 a 4,3 segundos por relato en un nucleo de AMD EPYC y menos de 0,5 GB de RAM, es viable desplegarlo junto a un servidor de juego sin GPU dedicada.
- Investigacion educativa sobre preentrenamiento y fine-tuning de LLMs: el repositorio mvGPT y la serie de video documentan el codigo, los checkpoints y la receta de datos, lo que permite reproducir el flujo en una sola GPU de consumo.
- Generacion de datos de entrenamiento de bajo coste: el modelo puede producir variantes de relatos con el formato `Words: .../Story:` que sirvan como datos de destilacion para modelos menores o para pruebas de formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval ni GSM8K). El autor si publica mediciones propias:

| Metrica | Resultado |
|---|---|
| Palabras del prompt usadas en el relato | 620 de 780 sobre 300 relatos |
| Relatos que terminan en 100 tokens o menos | 281 de 300 |
| Tiempo por relato en un nucleo de AMD EPYC | 3,5 a 4,3 segundos |
| Memoria maxima del servicio | 475 MB |
| Perdida en conjunto reservado (antes del fine-tuning) | 3,626 |
| Perdida en conjunto reservado (despues del fine-tuning) | 2,343 |

## Requisitos de hardware

- Vram estimada para inferencia: el modelo pesa 110 millones de parametros en float32, aproximadamente 440 MB de pesos; en fp16 serian unos 220 MB y en cuantizacion de 8 bits, unos 110 MB (estimacion propia, no publicada por el autor).
- GPU recomendadas: no se publican recomendaciones; el autor lo entreno en una RTX 4090 y lo ajusto finamente en un Apple M4 Pro, por lo que cualquier GPU con mas de 1 GB de VRAM es suficiente.
- Cabe holgadamente en GPU de consumo: desde una GTX 1650 o una RTX 3060 hasta tarjetas mas recientes; tambien funciona en CPU, como demuestra la medicion en un entorno sin GPU.
- Opciones de despliegue: transformers (compatible con text-generation-inference y endpoints compatibles segun los tags del Hub), y, para un servicio propio, la API de completions de OpenAI tal y como se documenta en el proyecto nanoMMO. No se menciona compatibilidad con llama.cpp u Ollama.
- Latencia y throughput: 3,5 a 4,3 segundos por relato en un nucleo de AMD EPYC con peticiones de 100 tokens generados; no hay datos de throughput por lotes ni de latencia en GPU.

## Comparativa con modelos similares

No hay comparativas publicadas por el autor. A continuacion se ofrece una seleccion de referencia con datos extraidos de las fichas del propio Hub para los modelos citados, sin mediciones comparativas directas:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanoMMO-storyteller | 110,2 M | 1.024 tokens | Fine-tune de estilo cuentos para un juego | MIT | Repo de 0,4 GB en Hugging Face |
| Modelo base mvGPT-checkpoints | No disponible | No disponible | Preentrenamiento en FineWeb-Edu | No disponible | Hugging Face (nenuadrian) |
| TinyStories (referencia de datos) | No disponible | No disponible | Dataset de cuentos sinteticos usado en el entrenamiento | No disponible | Hugging Face (roneneldan/TinyStories) |
| Qwen3.5-35B-A3B (generador de los datos) | No disponible | No disponible | Modelo mayor que genero los relatos de entrenamiento | No disponible | Hugging Face (Qwen) |

No se dispone de modelos comparables directamente evaluados por el autor.

## Limitaciones y advertencias

- Los relatos pierden el hilo narrativo en ocasiones y pueden omitir alguna de las palabras pedidas; el propio autor lo documenta con un ejemplo.
- El filtro de los datos de entrenamiento excluyo palabras violentas como "blood", pero 3 de 300 relatos aun incluyeron terminos de ese tipo: el filtrado no es hermetico.
- Solo escribe en ingles y se ha probado unicamente con el vocabulario del mundo de nanoMMO; no es un modelo de chat y no ofrece hechos fiables.
- El formato de prompt es estrecho (tres palabras en minuscula separadas por comas); fuera de ese esquema el comportamiento no esta garantizado.
- Licencia MIT: permite uso comercial y modificaciones con atribucion, sin restricciones adicionales documentadas.
- Es un modelo de 110 millones de parametros para generacion creativa: no debe destinarse a tareas que requieran precision factual, matematica o razonamiento complejo.
- La ventana de contexto de 1.024 tokens limita la longitud del relato y el historial de conversacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nenuadrian/nanoMMO-storyteller
- Modelo base (checkpoints): https://huggingface.co/nenuadrian/mvGPT-checkpoints
- Otros modelos mvGPT: https://huggingface.co/nenuadrian/mvGPT
- Web del proyecto: https://nanommo.github.io
- Demo jugable en navegador: https://nanommo.github.io/play/
- Documentacion del cuentacuentos: https://nanommo.github.io/ai/storyteller/
- Discord: https://nanommo.github.io/discord
- Codigo del proyecto nanoMMO: https://github.com/nanoMMO/nanoMMO
- Carpeta storyteller: https://github.com/nanoMMO/nanoMMO/tree/main/storyteller
- Integracion en el servidor: https://github.com/nanoMMO/nanoMMO/blob/main/server/world/storyteller.cc
- mvGPT (implementacion): https://github.com/nenuadrian/mvGPT
- Serie de video de mvGPT: https://mvgpt.nenuadrian.com
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Modelo generador de los relatos: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
