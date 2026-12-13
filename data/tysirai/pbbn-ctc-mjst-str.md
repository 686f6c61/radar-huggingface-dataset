# tysirai/PBBN-CTC-MJST-STR

## Resumen

PBBN-CTC-MJST-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) desarrollado por el usuario tysirai y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un modelo de vision-lenguaje especializado y de reducido tamano (2.140.773 parametros segun los pesos en safetensors) que resuelve la tarea de image-to-text: dada una imagen recortada que contiene una palabra o linea de texto, devuelve la cadena de caracteres correspondiente. Su nombre sugiere una arquitectura basada en CTC (Connectionist Temporal Classification) entrenada sobre los datasets sinteticos MJSynth y SynthText.

El modelo es relevante por su caracter especializado y ligero: frente a los grandes modelos multimodales, aqui se opta por una red compacta orientada exclusivamente al reconocimiento de texto, lo que facilita su despliegue en entornos con recursos limitados. El autor mantiene ademas un leaderboard propio (TysirAI str board) con evaluaciones sobre los benchmarks clasicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, entre otros), lo que permite situar el modelo en el contexto de la investigacion en reconocimiento de texto.

La informacion publica disponible es escasa: no se detallan la arquitectura exacta, el numero de tokens de entrenamiento ni los idiomas soportados. La model card se limita a declarar la tarea, los datasets de entrenamiento y los resultados de benchmarks, por lo que varias especificaciones tecnicas deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre indica CTC; detalles no publicados) |
| Parametros totales | 2.140.773 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento, no generativo de contexto libre) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos y codigo); datos de entrenamiento con restricciones (ver limitaciones) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna. El identificador del modelo (PBBN-CTC-MJST-STR) apunta a un reconocedor basado en CTC, un esquema habitual en STR que evita la necesidad de alineamiento caracter a caracter y permite decodificar secuencias de longitud variable directamente desde las caracteristicas visuales. El prefijo "PBBN" no se explica en la informacion disponible. Con 2,14 millones de parametros, se trata de una red muy compacta, coherente con un diseno orientado a inferencia rapida y bajo coste computacional.

El entrenamiento se realizo sobre dos datasets sinteticos declarados en la model card: MJSynth (MJST) y SynthText (STR). No se especifican el numero de tokens, la composicion exacta del dataset, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO (estos ultimos no tendrian sentido en una tarea de reconocimiento). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto en imagen (image-to-text): dada una imagen recortada con texto, devuelve la transcripcion.
- Reconocimiento de palabras y lineas cortas de texto en escena, segun los benchmarks evaluados.
- Especializacion en texto de escena (scene text), no en documentos estructurados ni OCR de pagina completa.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- No se documentan modos especiales (thinking mode, vision adicional, audio).

## Casos de uso

- Digitalizacion de carteles y rotulos: el modelo puede transcribir recortes de texto en fotografias de calle o carteleria, aprovechando su entrenamiento sobre SynthText y su evaluacion en benchmarks como SVT e IC03.
- Lectura de matriculas y senalizacion en imagenes controladas: adecuado para recortes de texto relativamente limpios, donde el modelo alcanza precisiones de palabra en torno al 55-70 % en los benchmarks clasicos.
- Preprocesado en pipelines de OCR: puede actuar como etapa de reconocimiento de palabras aisladas tras un detector de texto, integrándose en un sistema mayor de extraccion de informacion.
- Indexacion de imagenes con texto: para etiquetar automaticamente imagenes que contienen palabras (productos, letreros) y hacerlas buscables.
- Prototipado e investigacion en STR: su tamano reducido (2,14 M de parametros) y su licencia Apache-2.0 lo hacen util como linea base reproducible en experimentos academicos.
- Aplicaciones embebidas o de bajo consumo: al ser un modelo muy pequeno, puede desplegarse en dispositivos con recursos limitados para tareas de lectura de texto puntual.
- Verificacion de calidad en datasets sinteticos: util para comprobar la legibilidad de texto renderizado en pipelines de generacion de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el TysirAI str board 2026.6:

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 63,87 | 84,80 |
| SVT | 55,64 | 82,37 |
| IC03 | 70,90 | 84,77 |
| IC13 | 68,86 | 85,05 |
| IC15 | 34,04 | 66,52 |
| SVTP | 34,26 | 69,25 |
| CUTE80 | 33,68 | 64,33 |
| SVHN | 26,65 | 27,77 |
| COCO-Text-V2 (valid) | 26,21 | 50,99 |
| TextZoom | 59,51 | 77,95 |
| Union14M-L curve | 0,74 | 18,10 |
| Union14M-L multi-oriented | 0,37 | 4,16 |

Los resultados muestran un rendimiento aceptable en datasets de texto relativamente limpio y horizontal (IC03, IC13, IIIT5K) y un deterioro notable en escenarios dificiles: texto curvo, multi-orientado, artistico o de escenas complejas (Union14M-L, IC15, SVTP, CUTE80). No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado el tamano del modelo (2,14 M de parametros, unos pocos MB en safetensors).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos de bajos recursos.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de vision especializado con libreria propia (`tysirai`), requeriria el codigo del autor o un wrapper personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros modelos de STR en la informacion proporcionada. Como referencia cualitativa, los reconocedores de texto en escena de la literatura (por ejemplo, basados en CRNN+CTC o en arquitecturas con atencion) suelen manejar ordenes de magnitud mas de parametros, pero no se han publicado en esta ficha cifras comparables verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PBBN-CTC-MJST-STR | 2,14 M | No disponible | Apache-2.0 | Hugging Face |
| Alternativas STR | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en texto curvo, multi-orientado y artistico (word accuracy inferior al 1 % en los benchmarks curve y multi-oriented de Union14M-L).
- Deterioro acusado en escenas complejas (IC15, SVTP, CUTE80 con precisiones de palabra del 33-34 %).
- No se declaran idiomas soportados; probablemente entrenado con texto latino sintetico, pero no esta confirmado.
- Riesgo de errores en palabras con caracteres similares o en imagenes con ruido, desenfoque o baja resolucion.
- Restriccion de licencia de datos: aunque los pesos son Apache-2.0, SynthText se distribuye bajo VGG Terms of Access (grupo 2, solo investigacion, sin uso comercial); MJSynth tiene licencia desconocida. Esto puede limitar el uso comercial derivado del entrenamiento.
- Los resultados de benchmarks son declarados por el autor y no estan verificados.
- Modelo muy pequeno: no debe esperarse robustez propia de sistemas OCR de produccion.
- No se documenta el preprocesado de imagen requerido, lo que puede afectar a la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/PBBN-CTC-MJST-STR
- Resultados del leaderboard: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset MJSynth-STR: https://huggingface.co/datasets/tysirai/MJSynth-STR
- Dataset SynthText-STR: https://huggingface.co/datasets/tysirai/SynthText-STR
