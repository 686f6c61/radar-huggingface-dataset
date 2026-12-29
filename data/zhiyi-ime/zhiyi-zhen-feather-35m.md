# zhiyi-ime/zhiyi-zhen-feather-35M

## Resumen

Zhiyi Zhen Feather 35M (conocido internamente como zhen-feather-1225) es un modelo especializado en métodos de entrada (IME) para chino y ingles, desarrollado por zhiyi-ime como parte del proyecto Zhiyi IME. Resuelve tres tareas concretas de un motor de entrada: eleccion de palabra entre candidatos (pinyin con o sin tonos, zhuyin, jyutping, cangjie, Quick, Array 30, Dayi), composicion de frases completas a partir de silabas tecleadas y prediccion de siguientes palabras o caracteres tras confirmar una palabra.

El modelo parte del encoder jhu-clsp/mmBERT-small y anade un decoder de 4 capas, una tabla de memoria de n-gramas con hash compartida (1.000.003 filas x 64 valores en cuantizacion de producto) y un vocabulario de 32.000 tokens. Todo cabe en un unico fichero ONNX de 37,5 MB, lo que lo hace apto para despliegue en cliente (escritorio y movil).

Es relevante ahora porque la version 1225 mejora de forma notable la seleccion de candidatos largos en chino tradicional (57,4% a 83,5%) e ingles (65,8% a 73,1%), manteniendo compatibilidad total de interfaz con la version 1222 que reemplaza y una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 256) + decoder de 4 capas (anchura 384) de tipo transformer, con tabla de memoria de n-gramas con hash compartida |
| Parametros totales | 32.967.361 (~33 M); el autor reporta ~89 M contando la tabla de n-gramas (64 M valores) y ~25 M "efectivos" en computo |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 8-bit, cuantizacion de producto PQ16 para la tabla de n-gramas |
| Idiomas soportados | zh (chino simplificado y tradicional), en, yue (cantonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fichero unico de 37,5 MB) y safetensors (el repo ocupa 0,8 GB) |

## Arquitectura y entrenamiento

El modelo combina un encoder de 8 capas ModernBERT de anchura 256 con contexto de 128 tokens, heredado de jhu-clsp/mmBERT-small, y un decoder de 4 capas de anchura 384. La innovacion principal es la tabla de memoria de n-gramas compartida: 1.000.003 filas por 64 valores almacenados como cuantizacion de producto (16 MB), consultada por hash con unas pocas filas por posicion, lo que anade memoria sin coste computacional apreciable. El vocabulario es de 32.000 tokens.

El autor denomina al modelo "E25M" siguiendo la nomenclatura de parametros efectivos de Gemma 3n: unos 25 M de parametros en la red que se ejecuta, mas la tabla de memoria de n-gramas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se empleo RLHF o DPO.

## Capacidades

- Eleccion de palabra: puntua cada candidato de un motor de entrada en chino simplificado (pinyin completo con o sin tonos), ingles, y chino tradicional con pinyin, zhuyin, jyutping, cangjie, Quick, Array 30 y Dayi.
- Composicion de frases: a partir de silabas tecleadas (pinyin completo con o sin tonos, iniciales, zhuyin con tonos, jyutping) genera la frase completa (por ejemplo `qu gong yuan san bu` -> `去公园散步`) y luego reordena sus propuestas como modelo de lenguaje.
- Prediccion de siguientes palabras: propone palabras en chino o ingles y caracteres sueltos tras confirmar una palabra.
- Puntuacion como siguiente unidad: puede ofrecer marcas de puntuacion entre las opciones (`？`, `，`, `！`, `。`, `》`, `.`, `,`, `!`) cuando se solicita explicitamente.
- Autocompletado: completa una palabra china cuyos primeros caracteres ya se han tecleado.
- Relleno en mitad de texto: con el cursor dentro del texto, el modelo lee tambien el texto posterior al cursor para proponer el hueco (por ejemplo `你的作业｜了吗`).
- Soporte multilingue para zh, en y yue.
- Tool calling / function calling: no disponible.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Teclado de escritorio (Windows, macOS, Linux): integrar el ONNX de 37,5 MB en el motor Zhiyi IME para puntuar candidatos de pinyin, zhuyin o cangjie sin salida a red y con una huella de memoria minima (apto incluso para equipos sin GPU).
- Teclado movil en chino simplificado y tradicional: la eleccion de palabra y la prediccion de siguientes palabras en 128 tokens de contexto encajan con el flujo de tecleo en smartphone, y el bajo tamano del modelo reduce el consumo de bateria y almacenamiento.
- Entrada de texto en cantonés (jyutping): el modelo cubre jyutping y yue, por lo que sirve para teclados destinados a usuarios de Hong Kong y Macao que teclean romanizacion cantonésa.
- Autocompletado en editores de texto: la capacidad de rellenar huecos en mitad de texto (leyendo contenido posterior al cursor) permite ofrecer sugerencias en procesadores de texto o editores markdown para usuarios de chino.
- Completado de palabras largas en ingles: la mejora de la version 1225 en candidatos largos (73,1% frente a 65,8%) lo hace adecuado para autocompletado de palabras de 10 o mas letras en contextos de escritura en ingles.
- Inferencia local en navegador o cliente Electron via ONNX Runtime: al distribuirse como un unico fichero ONNX, se puede embeber en aplicaciones de escritorio multiplataforma o en el navegador con WebAssembly, sin servidor.
- Prediccion de puntuacion en herramientas de escritura asistida: el modelo puede insertar marcas de puntuacion automaticamente cuando se le solicita, util en asistentes de composicion de texto en chino e ingles.

## Benchmarks y rendimiento

Los resultados publicados son de desarrollo propio del autor, no un benchmark independiente, y se obtuvieron en PyTorch fp32 con la tabla en PQ16. La tabla siguiente compara zhen-feather-1222 con zhen-feather-1225:

| Metrica | zhen-feather-1222 | zhen-feather-1225 |
|---|---|---|
| Eleccion de palabra, neutral v2 | 94,30% | 94,13% |
| Eleccion de palabra, neutral v3 | 94,38% | 94,21% |
| Eleccion de palabra, neutral v4 | 92,58% | 92,42% |
| Eleccion de palabra, neutral v5 | 72,80% | 74,54% |
| Candidatos largos, todo el span (Simplificado) | 79,0% | 78,6% |
| Candidatos largos, todo el span (Tradicional) | 57,4% | 83,5% |
| Candidatos largos, todo el span (Ingles) | 65,8% | 73,1% |
| Composicion reordenada, web neutral | 57,4% | 56,5% |
| Composicion reordenada, chat | 46,2% | 45,9% |
| Composicion reordenada, pinyin tradicional | 50,6% | 50,0% |
| Composicion reordenada, zhuyin | 75,1% | 75,8% |
| Composicion reordenada, jyutping | 46,2% | 45,9% |
| Siguiente palabra, chino (primera / en el top 5) | 14,2% / 25,7% | 13,9% / 25,5% |
| Siguiente unidad incluyendo caracteres sueltos | 20,4% / 35,3% | 20,4% / 35,9% |
| Completado en chino | 53,4% / 75,2% | 52,7% / 74,5% |
| Siguiente palabra, ingles | 21,9% / 41,2% | 21,6% / 40,3% |
| Puntuacion, texto web (primera / en el top 5) | 52,5% / 83,6% | 51,7% / 82,6% |

El autor advierte que en el conjunto de candidatos largos (Simplificado) alrededor del 40% de las filas aparece literalmente en el texto de entrenamiento, y un 20% en Tradicional y un 19% en Ingles, por lo que los numeros deben leerse como comparativa interna entre versiones, no como precision sobre texto no visto.

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero ONNX ocupa 37,5 MB en cuantizacion de 8 bits; en fp32 el modelo completo (32,97 M parametros) rondaria los 130 MB, mas los 16 MB de la tabla de n-gramas.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU sin problemas. Cualquier GPU consumer (RTX 3060, RTX 4090, incluso iGPU) es sobrada para el modelo.
- Cabe en cualquier GPU consumer y en practicamente cualquier dispositivo con CPU moderna, incluidos moviles y navegadores.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo), y al ser un transformer estandar con pesos safetensors podria convertirse a formatos como GGUF para llama.cpp u Ollama, aunque el autor no publica conversiones. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada, aunque el diseno (25 M parametros efectivos, contexto de 128 tokens) apunta a inferencia en unos pocos milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-feather-35M | ~33 M (25 M efectivos + tabla n-gramas) | 128 tokens | IME chino/ingles (eleccion, composicion, siguiente palabra) | Apache 2.0 | Hugging Face (ONNX + safetensors) |
| zhiyi-zhen-feather-1222 | ~33 M | 128 tokens | IME (version anterior, misma interfaz) | Apache 2.0 | Historial del repo |
| jhu-clsp/mmBERT-small | ~45 M (modelo base) | no disponible | Clasificacion de texto multilingue | no disponible | Hugging Face |

No se dispone de comparativas publicadas frente a otros modelos de IME (como los de RIME o motores propietarios de teclados moviles) en la informacion proporcionada. La comparativa mas relevante es contra su predecesor, zhen-feather-1222, donde la version 1225 muestra mejoras en candidatos largos (Tradicional +26,1 puntos, Ingles +7,3 puntos) y en eleccion neutral v5 (+1,74 puntos), con ligeras perdidas en composicion y siguiente palabra.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta analisis de sesgos. Al estar entrenado principalmente con corpus web en chino e ingles, es probable que herede sesgos de esos corpus.
- Riesgo de alucinacion: limitado por el contexto de 128 tokens y la tarea acotada de eleccion y prediccion, pero las metricas de prediccion de siguiente palabra (13,9% en primera posicion, 25,5% en el top 5) indican una precision moderada: el modelo acierta aproximadamente una de cada cuatro veces en el top 5.
- Limitaciones de contexto e idioma: solo 128 tokens de contexto; cubre zh, en y yue, pero no otros idiomas. La composicion y prediccion en chino simplificado y en ingles muestran retrocesos menores en la version 1225 respecto a 1222.
- Restricciones de licencia: Apache 2.0, permite uso comercial y modificacion siempre que se conserve la licencia y los avisos de copyright.
- Caveat de produccion: los benchmarks publicados son de desarrollo propio y algunos incluyen filtraje del conjunto de entrenamiento (hasta un 40% en candidatos largos de chino simplificado), por lo que no deben tomarse como rendimiento garantizado en texto no visto. La interfaz de entrada y salida se mantiene compatible con 1222, pero los usuarios deben validar la caida en composicion y prediccion de puntuacion antes de reemplazar la version anterior en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-35M
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
