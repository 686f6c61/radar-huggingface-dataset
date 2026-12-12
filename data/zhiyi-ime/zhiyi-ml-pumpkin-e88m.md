# zhiyi-ime/zhiyi-ml-pumpkin-E88M

## Resumen

Zhiyi pumpkin-E88M (identificador de repositorio `zhiyi-ml-pumpkin-E88M`, tambien llamado `ml-pumpkin-1202`) es un modelo especializado en entrada de texto multilingue (input method engine, IME) desarrollado por zhiyi-ime. No es un modelo generativo de proposito general: es un clasificador y predictor de bajo nivel disenado para resolver tres tareas concretas dentro de un teclado o IME, la seleccion de palabras candidatas, la composicion de texto a partir de silabas tecleadas y la prediccion de la siguiente palabra o caracter.

El modelo parte de `jhu-clsp/mmBERT-small` y lo reestructura como un encoder ModernBERT de 16 capas y anchura 384, con un tokenizador reducido a 100.000 entradas, una tabla de memoria de n-gramas con hash compartida y un decodificador de siguiente palabra de 4 capas, todo empaquetado en un unico grafo ONNX. Cubre seis idiomas (chino simplificado y tradicional, ingles, japones, coreano, vietnamita y yue/cantonés) y varios esquemas de entrada fonetica y estructural: pinyin, Zhuyin, Jyutping, Cangjie y Quick.

La relevancia actual del modelo esta en su eficiencia: aproximadamente 88 millones de parametros efectivos en la red que se ejecuta, mas una tabla de 128 millones de valores que solo se consulta, con un total de unos 216 millones y un fichero cuantizado a 8 bits de 131 MB. Esto lo hace desplegable en dispositivos de consumo y moviles, un nicho donde los LLM genericos resultan inviables por latencia y coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (16 capas, anchura 384) + tabla de memoria de n-gramas con hash (PQ16) + decodificador de siguiente palabra de 4 capas, en un unico grafo ONNX |
| Parametros totales | 120.315.196 (safetensors); ~88 M efectivos en la red + 128 M valores de tabla de n-gramas (216 M en total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens para seleccion de palabras; 282 tokens para composicion (incluye prefijo) |
| Tipos de cuantizacion | Q8_0 (matrices F16 cuantizadas al cargar); tabla de n-gramas en PQ16; fichero w8 de 131 MB y version slim de 106 MB |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (213 MB), ONNX (int8), ficheros auxiliares JSON |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo ModernBERT de 16 capas y anchura 384, derivado de `jhu-clsp/mmBERT-small`. Las capas no son contiguas: se toman las capas 0-4, 6, 8, 9, 11, 13, 14, 16 y 18-21 de un modelo de 22 capas de la misma familia, y se reentrenan para seleccion de palabras y composicion con contextos de hasta 256 tokens (frente a 128 de la version anterior 1103). El tokenizador es el de mmBERT (vocabulario Gemma de 256.000 entradas), sin modificar, pero con un `vocab_remap` que lo reduce a 100.000 filas, corrigiendo la falta de palabras vietnamitas con mayuscula (`Việt`, `Hà`, `Nguyễn`) que tenia la version previa.

La innovacion principal es la tabla de memoria de n-gramas compartida: 2.000.003 filas de 64 dimensiones almacenadas como product quantization (32 MB). El encoder suma a su entrada las filas de bigramas, trigramas y silabas tecleadas de cada token, y el decodificador de siguiente palabra lee cuatro filas alrededor del cursor como memoria adicional, todo desde la misma tabla. El decodificador de 4 capas se entrena junto con el resto del modelo en las filas de siguiente palabra, texto intermedio (mid-text) y caracteres sueltos. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Seleccion de palabras (word choice): asigna una puntuacion a cada candidato en chino simplificado, ingles, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japones, coreano y vietnamita.
- Composicion: convierte entrada larga escrita como frase, un caracter por silaba tecleada, en texto final en chino simplificado, tradicional y japones, mediante `char_logits`.
- Prediccion de siguiente palabra en los seis idiomas, incluyendo completado de palabras cuyos primeros caracteres o piezas se han tecleado.
- Prediccion mid-text: con el cursor dentro del texto, el modelo lee tambien el texto posterior al cursor (ejemplo `你的作业｜了吗`).
- Prediccion de caracteres sueltos bajo peticion (`就`, `要`, `的` en chino, tradicional y japones), como ofrecen los teclados de movil.
- Clasificacion de texto (pipeline `text-classification`) y soporte multilingue en seis idiomas.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio.

## Casos de uso

- Teclados de movil y escritorio: integracion del grafo ONNX en un IME para ofrecer seleccion de candidatos y prediccion de siguiente palabra con latencia baja y un fichero de 106-131 MB, adecuado para dispositivos con recursos limitados.
- Entrada de chino simplificado y tradicional: seleccion entre candidatos pinyin, Zhuyin, Cangjie y Quick con precision medida del 89,1% en palabras simplificadas y 87,8% en pinyin tradicional, util para usuarios que alternan entre ambos sistemas.
- Entrada de cantonés (yue) mediante Jyutping: seleccion de candidatos con una precision del 90,7%, para comunidades que escriben en chino tradicional con romanizacion cantonesa.
- Entrada de japones: prediccion y composicion de frases completas (93,0% en el conjunto de frase completa), para IME japoneses que necesitan conversion kana-kanji asistida.
- Entrada de vietnamita: correccion del problema de palabras con mayuscula y completado por primeras letras (75,6%), para teclados vietnamitas con tonos.
- Prediccion mid-text en editores de texto: el modelo lee el contexto posterior al cursor, lo que permite sugerir palabras cuando el usuario edita en medio de una frase ya escrita, un escenario frecuente en correccion y redaccion.
- Composicion de frases largas: conversion de silabas tecleadas a texto completo en chino y japones (85,6% en entrada larga simplificada), para escribir frases enteras sin seleccion manual palabra a palabra.

## Benchmarks y rendimiento

Los datos publicados en la model card son comparaciones contra las versiones anteriores del propio autor (1103 y Flash 1130), no contra modelos de terceros:

| Conjunto | pumpkin-E88M | 1103 (referencia) |
|---|---|---|
| Word choice neutral v2 | 94,90% | 93,53% |
| Word choice neutral v3 | 94,22% | 93,84% |
| Word choice neutral v4 | 92,03% | 90,89% |
| Word choice neutral v5 | 76,48% | 72,47% |
| Chino simplificado (palabras) | 89,1% | 88,5% |
| Entrada larga simplificada | 85,6% | 85,1% |
| Pinyin tradicional | 87,8% | 86,4% |
| Quick 3 | 81,9% | 79,5% |
| Prediccion japonesa | 86,4% | 85,5% |
| Vietnamita primeras letras | 75,6% | 73,4% |
| Ingles (completado) | 85,6% | 87,1% |
| Texto web simplificado largo | 90,7% | 91,0% |
| Jyutping | 90,7% | 91,0% |
| Frase completa japonesa | 93,0% | 93,3% |

Frente a Flash 1130 (version menor): todos los conjuntos neutrales superiores (v5 +3,0), todos los de siguiente palabra superiores (chino simplificado 14,9% frente a 14,3%; japones 15,2% frente a 14,0%), composicion +1,9 a +4,3 puntos, seleccion de palabras hasta 1,7 puntos superior; completado en ingles inferior (29,5% frente a 31,8%). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero w8 ocupa 131 MB y el slim 106 MB, de los cuales 32 MB son la tabla; la inferencia cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso CPU; el modelo esta pensado para ejecucion en dispositivo.
- Cabe en GPU consumer: si, en practicamente todas; tambien en moviles y sistemas embebidos por su tamano.
- Opciones de despliegue: ONNX Runtime (formato principal `onnx/int8/`), Rust con candle (referencia `candle_ref/`, version 0.11.0), y cualquier runtime que cargue ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 1,8 veces el tiempo por tecla de Flash 1130; no se publican cifras absolutas de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zhiyi pumpkin-E88M | ~88 M efectivos (216 M con tabla) | 256 / 282 tokens | Apache 2.0 | Version mayor de la familia, 16 capas, siguiente palabra |
| Zhiyi Flash-E73M | ~73 M efectivos | No disponible | Apache 2.0 | Version menor, 8 capas, misma arquitectura y tokenizador |
| Zhiyi ML-pumpkin-1103 | No disponible | 128 tokens | Apache 2.0 | Version anterior, 12 capas, sin prediccion de siguiente palabra |
| jhu-clsp/mmBERT-small | No disponible | No disponible | No disponible | Modelo base del que deriva el encoder |

No se dispone de comparaciones con modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un componente de IME, no un asistente conversacional: no genera texto libre ni responde preguntas.
- El contexto es corto (256-282 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Rendimiento inferior al de la version 1103 en completado en ingles (85,6% frente a 87,1%), texto web simplificado largo (90,7% frente a 91,0%), Jyutping (90,7% frente a 91,0%) y frase completa japonesa (93,0% frente a 93,3%).
- El conjunto neutral v5 muestra una precision notablemente menor (76,48%) que el resto, lo que sugiere dificultad en ese tipo de casos.
- Mayor coste computacional: ~1,8 veces el tiempo por tecla de Flash 1130 y fichero mas grande (131 MB frente a 115 MB).
- No se documentan sesgos conocidos, riesgo de alucinacion ni restricciones adicionales de licencia; la licencia Apache 2.0 permite uso comercial.
- Es un preview: la aplicacion Zhiyi IME no lo utiliza todavia, por lo que su validacion en produccion es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-E88M
- Repositorio de modelos: https://github.com/dd1000001000/zhiyi_models
- Aplicacion Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release de la version anterior 1103: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-pumpkin-1103
- Modelo hermano Flash: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Modelo base: jhu-clsp/mmBERT-small (referencia en Hugging Face)
