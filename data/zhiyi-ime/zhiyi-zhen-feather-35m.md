# zhiyi-ime/zhiyi-zhen-feather-35M

## Resumen

Zhiyi Zhen Feather 35M (denominado internamente como Feather-E25M o zhen-feather-1222) es un modelo especializado en métodos de entrada (IME, Input Method Editor) para chino y ingles, desarrollado por zhiyi-ime como componente del proyecto Zhiyi IME. Resuelve tres tareas concretas: seleccion de palabras candidatas (word choice) a partir de entradas como pinyin, zhuyin, jyutping, cangjie, quick, array 30 y dayi; composicion de frases completas desde silabas tecleadas; y prediccion de siguientes palabras o caracteres, incluyendo puntuacion.

El modelo parte del backbone jhu-clsp/mmBERT-small y lo adapta con una arquitectura de 8 capas ModernBERT de anchura 256, un decodificador de 4 capas de anchura 384, un vocabulario de 32.000 tokens y una tabla de memoria n-gram compartida con hash (1.000.003 filas x 64 valores, almacenada como cuantizacion de producto de 16 MB). El modelo completo se distribuye en un unico archivo de 37,5 MB con unos 25 millones de parametros efectivos en la red que se ejecuta y unos 89 millones en total contando la tabla de memoria.

Su relevancia radica en que empaqueta en un modelo muy pequeno y desplegable en dispositivo capacidades que tradicionalmente requieren modelos de lenguaje grandes o heuristicas manuales: desambiguacion tonal en pinyin, composicion de frases largas, prediccion contextual con lectura bidireccional del texto alrededor del cursor y soporte para multiples esquemas de codificacion china (simplificada y tradicional). La version 1222 anade tonos tecleados en pinyin simplificado y los codigos Array 30 y Dayi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 256) + decodificador de 4 capas (anchura 384) + tabla de memoria n-gram con hash compartida |
| Parametros totales | 32.967.361 (metadatos del Hub); ~89 M contando la tabla n-gram; ~25 M efectivos en la red que se ejecuta |
| Parametros activos | No es MoE; ~25 M efectivos (la tabla n-gram solo se consulta unas pocas filas por posicion) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 8-bit (segun tags); tabla n-gram en product quantization PQ16 |
| Idiomas soportados | zh (chino simplificado y tradicional), en, yue (cantonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX; tamano del repo 0,8 GB; archivo principal de 37,5 MB |

## Arquitectura y entrenamiento

El modelo se construye sobre jhu-clsp/mmBERT-small. La red combina un encoder ModernBERT de 8 capas y anchura 256 que lee 128 tokens de contexto con un decodificador de 4 capas y anchura 384 que genera secuencias (para composicion de frases y prediccion de siguientes palabras). El vocabulario es de 32.000 tokens. Ademas incorpora una tabla de memoria n-gram compartida con hash de 1.000.003 filas por 64 valores, almacenada en product quantization de 16 MB, que se consulta por unas pocas filas en cada posicion con coste computacional minimo.

El entrenamiento de la version 1222 partio del modelo zhen-feather-1212: se realizo una ronda adicional sobre la mezcla original mas las filas nuevas (tonos en pinyin simplificado, codigos Array 30 y Dayi) y se promediaron los pesos con la version 1212 en proporcion 0,7/0,3. La tabla n-gram se volvio a almacenar como PQ16. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Seleccion de palabras (word choice) con una puntuacion por candidato: chino simplificado en pinyin completo con o sin tonos tecleados; ingles; chino tradicional con pinyin, zhuyin, jyutping, cangjie, quick, Array 30 y Dayi.
- Composicion de frases completas a partir de silabas tecleadas (pinyin completo con o sin tonos, iniciales, pinyin tradicional, zhuyin con tonos, jyutping), con reordenacion posterior de las frases generadas como modelo de lenguaje.
- Prediccion de siguientes palabras tras confirmar una palabra (chino en modo chino, ingles en modo ingles), incluyendo caracteres individuales cuando se solicita.
- Prediccion de signos de puntuacion (chino y ingles) como siguiente unidad.
- Completado de palabras chinas cuando ya se han tecleado los primeros caracteres.
- Relleno de huecos en mitad del texto: con el cursor dentro de la frase lee tambien el texto posterior al cursor.
- Desambiguacion tonal: los tonos tecleados en pinyin se interpretan igual que los de zhuyin (unidad de silaba + 3833 x tono, tonos 1-4 o 5 para el neutro).
- Soporte multilingue: chino simplificado, chino tradicional, cantonés (jyutping) e ingles.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Teclado de movil o escritorio en chino simplificado: el modelo puntua candidatos de pinyin completo con o sin tonos y compone frases a partir de silabas, integrándose en el pipeline de Zhiyi IME (v1.8.2 usa aun zhen-feather-1212).
- Teclados en chino tradicional con esquemas de codificacion por forma: soporte de cangjie, quick, Array 30 y Dayi con seleccion de candidatos y prediccion de siguiente palabra, util para usuarios de Taiwán y Hong Kong.
- Entrada en cantonés mediante jyutping: composicion de frases (`nei hou maa` → `你好嗎`) y prediccion de siguientes palabras en yue.
- Prediccion contextual en mitad de una frase: al colocar el cursor dentro del texto, el modelo lee lo que hay despues del cursor y propone la palabra que falta, adecuado para edicion y correccion sobre texto ya escrito.
- Autocompletado de palabras chinas: cuando el usuario ya ha tecleado los primeros caracteres, el modelo propone la palabra completa, reduciendo pulsaciones en vocabulario frecuente.
- Inserción asistida de puntuacion: tras confirmar una palabra china o inglesa, el modelo sugiere signos como `，`, `。`, `？`, `.`, `,` o `!`, mejorando la fluidez de la escritura.
- Despliegue en dispositivo con recursos limitados: con 37,5 MB de archivo y ~25 M de parametros efectivos, es viable en moviles, navegadores (ONNX) y sistemas embebidos donde no cabe un LLM.

## Benchmarks y rendimiento

Resultados publicados en la model card (PyTorch fp32, tabla n-gram como PQ16), comparando zhen-feather-1212 con zhen-feather-1222:

| Prueba | zhen-feather-1212 | zhen-feather-1222 |
|---|---|---|
| Word choice, palabras y pares (4.719), pinyin simplificado sin tonos / con todos los tonos | 90,8 / 91,2 % | 90,7 / 92,6 % |
| Word choice, entrada larga (1.345), sin tonos / con tonos | 85,2 / 86,9 % | 85,8 / 88,2 % |
| Word choice, entrada larga con filtro de lectura, sin tonos / con tonos | 88,9 / 91,0 % | 89,1 / 91,4 % |
| Composicion, pinyin largo (3.000), frase completa: sin tonos / todos / mitad | 59,3 / 64,9 / 62,3 % | 60,0 / 65,9 / 62,7 % |
| Word choice Array 30 (3.000 filas, primer candidato correcto) | 84,4 % | 88,4 % |
| Word choice Dayi (3.000 filas) | 87,0 % | 88,6 % |
| Word choice Cangjie 5 (referencia) | 94,3 % | 94,2 % |
| Word choice Quick 3 (referencia) | 76,3 % | 77,4 % |
| Word choice neutral v2 / v3 / v4 / v5 | 94,38 / 94,31 / 92,56 / 72,49 % | 94,30 / 94,38 / 92,58 / 72,80 % |
| Composicion reordenada, web / chat | 56,7 / 46,3 % | 57,4 / 46,2 % |
| Composicion reordenada, pinyin tradicional / zhuyin / jyutping | 50,5 / 75,7 / 47,1 % | 50,6 / 75,1 / 46,2 % |
| Siguiente palabra chino (modo palabra), primero / en top-5 | 13,9 / 25,9 % | 14,2 / 25,7 % |
| Siguiente unidad incluyendo caracteres individuales (3.548) | 20,3 / 35,5 % | 20,4 / 35,3 % |
| Completado chino | 53,5 / 75,2 % | 53,4 / 75,2 % |
| Siguiente palabra ingles | 22,0 / 41,4 % | 21,9 / 41,2 % |
| Puntuacion en texto web (2.191), primero / en top-5 | 51,8 / 83,5 % | 52,5 / 83,6 % |

No se han publicado resultados de benchmarks generales tipo MMLU, HumanEval o GSM8K, ya que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el archivo principal ocupa 37,5 MB y el repo completo 0,8 GB, con unos 25 M de parametros efectivos en 8 bits.
- GPU recomendadas: no requiere GPU dedicada; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier modelo consumer (integrada, GTX, RTX) es sobrado.
- Cabe en cualquier GPU consumer y en moviles; tambien es viable en navegador via ONNX.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo), PyTorch para los pesos safetensors, y cualquier runtime que cargue safetensors. No se menciona soporte especifico de vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo y el uso de una tabla n-gram con consulta dispersa, se espera inferencia en milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| zhiyi-zhen-feather-35M (1222) | ~25 M efectivos (~89 M con tabla n-gram) | 128 tokens | IME: word choice, composicion, siguiente palabra | Apache 2.0 |
| zhen-feather-1212 | Igual que 1222 | 128 tokens | Igual que 1222, sin tonos en pinyin simplificado ni Array 30/Dayi | Apache 2.0 |
| jhu-clsp/mmBERT-small (modelo base) | No disponible en la informacion | No disponible | Clasificacion de texto multilingue | No disponible en la informacion |

No se dispone de informacion sobre otros modelos de IME comparables en la busqueda proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en tareas de IME; no es un modelo de proposito general y no debe usarse para generacion libre, razonamiento o codigo.
- La longitud de contexto es de solo 128 tokens, lo que limita la lectura del texto circundante en documentos muy largos.
- La composicion de frases en pinyin tradicional (50,6 %), jyutping (46,2 %) y chat (46,2 %) tiene precisiones bajas; la composicion de pinyin largo sin tonos se queda en 60,0 %.
- La prediccion de siguiente palabra en chino (14,2 % en top-1) y en ingles (21,9 % en top-1) es modesta; el modelo acierta mas en top-5.
- Zhiyi IME v1.8.2 aun distribuye zhen-feather-1212, no la version 1222; los usuarios de la aplicacion no se benefician todavia de las mejoras de 1222.
- Los tonos tecleados en pinyin simplificado solo se han evaluado en filas de prueba especificas; el modelo 1212 nunca fue entrenado con tonos simplificados y los leia solo a traves de los vectores de tono aprendidos con zhuyin.
- No hay datos publicados sobre sesgos, tasas de alucinacion (en el sentido de predicciones erroneas) ni comportamiento fuera de los idiomas zh, en y yue.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base jhu-clsp/mmBERT-small, no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-35M
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release v1.8.2 de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime/releases/tag/v1.8.2
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
