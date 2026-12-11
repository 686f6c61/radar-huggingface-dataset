# qwrt/Swedish1M

## Resumen

Swedish1M es un modelo de lenguaje extremadamente pequeno (1.118.160 parametros) desarrollado por el usuario qwrt, construido sobre la arquitectura Qwen3 y entrenado exclusivamente con texto en sueco. Su particularidad es que utiliza codificacion a nivel de byte UTF-8: el modelo ve y genera caracteres individuales en lugar de subpalabras, lo que significa que caracteres como "å", "ä", "ö" o los emojis se representan con mas de un token. No esta disenado para generar texto con sentido, sino como experimento de investigacion sobre el entrenamiento de modelos muy pequenos.

El objetivo declarado del autor es crear un modelo "muy entrenado": sostiene que muchos modelos grandes estan infraentrenados y que un modelo pequeno con cada parametro bien aprovechado puede ser util como herramienta de analisis. El modelo se entreno durante 10 epocas sobre un corpus de 7.000 millones de caracteres de libros suecos, lo que supone unos 70.000 millones de tokens acumulados, muy por encima de los 20 millones que el paper de Chinchilla (arXiv:2203.15556) consideraria optimos para este tamano.

El modelo se entreno en una RTX 4070 de portatil durante unas 70 horas y se distribuye con licencia Apache 2.0. Ademas de la generacion de texto, el autor incluye una libreria (`textnumberlib.py`) que usa la perplejidad del modelo para convertir texto sueco en un numero entero y viceversa, una aplicacion practica curiosa de un modelo de lenguaje de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen3 |
| Parametros totales | 1.118.160 |
| Longitud de contexto | 1024 tokens (bytes UTF-8) |
| Tipos de cuantizacion | safetensors (pesos originales); repositorio con tag gguf |
| Idiomas soportados | Sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Tokenizacion | Byte-level UTF-8 (un token por byte) |
| Entrenamiento | 10 epocas, ~7.000 millones de caracteres (~70.000 millones de tokens) |
| Hardware de entrenamiento | RTX 4070 Laptop, ~70 horas |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3 (`Qwen3ForCausalLM`) en su configuracion minima, con 1.118.160 parametros totales. La decision tecnica mas relevante es la tokenizacion byte-level UTF-8: en lugar de un vocabulario de subpalabras, el modelo trabaja directamente sobre bytes, de modo que cada caracter (y cada byte de los caracteres multibyte como "å", "ä", "ö" o emojis) actua como unidad de prediccion. Esto simplifica enormemente el vocabulario pero reduce la cantidad de informacion por token.

El entrenamiento consistio en preentrenamiento puro (sin RLHF ni DPO) durante 10 epocas sobre un corpus de 7.000 millones de caracteres de libros en sueco, lo que equivale a unos 70.000 millones de tokens acumulados. El autor senala que la curva de perdida (en escala log-log) seguia mostrando una tendencia descendente hasta la ultima iteracion, lo que interpreta como senal de que el modelo no esta infraentrenado; segun el paper de Chinchilla, 20 millones de tokens bastarian para un rendimiento computacionalmente optimo en este tamano. No se mencionan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto a nivel de caracter en sueco, con coherencia limitada a frases cortas.
- Prediccion del siguiente byte: el autor reporta una tasa de acierto del 70 % en textos suecos ("Rödluvan"), 45 % en texto en ingles y 35 % en archivos MIDI con formato de texto.
- Modelado de vocabulario sueco: el autor estima un vocabulario efectivo de entre 20.000 y 40.000 palabras; el 99,9 % de las 20.000 palabras mas frecuentes generadas son palabras reales.
- Conversion de texto a numero y viceversa mediante la libreria `textnumberlib.py`, basada en la predictibilidad de los caracteres.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue practicamente nula: solo sueco (con cierta transferencia parcial al ingles).

## Casos de uso

- Investigacion educativa sobre entrenamiento de modelos: sirve para estudiar curvas de perdida, tokenizacion byte-level y el efecto del sobrentrenamiento en modelos minimos, ya que se puede entrenar en una GPU de consumo.
- Analisis de predictibilidad de texto sueco: la funcion `text_to_bits` permite asignar una puntuacion numerica a un texto segun lo predecible que resulte para el modelo, util para detectar texto anomalo o fuera de dominio.
- Codificacion de texto en numeros: el esquema texto-a-numero del autor puede emplearse como ejercicio de compresion basada en modelo de lenguaje o como identificador determinista de cadenas.
- Prototipado de pipelines de transformers: al cargarse con `Qwen3ForCausalLM` y ocupar unos pocos MB, es ideal para probar integraciones con Hugging Face Transformers sin requisitos de hardware.
- Demostraciones didacticas de generacion de texto: permite mostrar en clase como un modelo de 1,1 M de parametros produce texto sueco gramaticalmente plausible pero sin coherencia global.
- Pruebas de infraestructura de despliegue: sirve para validar endpoints compatibles (el repo incluye el tag `endpoints_compatible`) y flujos de descarga en entornos con recursos minimos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision de prediccion top byte (texto sueco, "Rödluvan") | 70 % |
| Precision de prediccion top byte (texto en ingles) | 45 % |
| Precision de prediccion top byte (MIDI en texto) | 35 % |
| Vocabulario estimado (palabras suecas reales) | 20.000-40.000 |
| Palabras reales entre las 20.000 mas frecuentes generadas | 99,9 % |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: practicamente despreciable; con 1,1 M de parametros en fp32 el modelo ocupa unos 4,5 MB.
- Cabe en cualquier GPU de consumo (RTX 4070, RTX 3060, incluso integradas) e incluso en CPU sin problemas.
- Entrenamiento reproducible en una RTX 4070 Laptop en unas 70 horas para el regimen descrito.
- Despliegue: compatible con Hugging Face Transformers (`Qwen3ForCausalLM`); el tag `gguf` sugiere conversion disponible para llama.cpp/Ollama, aunque no se detalla en la model card.
- Latencia y throughput: no disponibles; por el tamano, la generacion es practicamente instantanea incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Swedish1M | 1,1 M | 1024 bytes | Sueco | Apache 2.0 | Byte-level, sobrentrenado, experimental |
| TinyStories (variantes ~1-10 M) | 1-10 M | 512-1024 | Ingles | Variable | Enfocado a texto infantil coherente |
| GPT-2 small | 124 M | 1024 | Ingles | MIT | Generacion de texto general |
| Qwen3 (modelos oficiales) | desde 0,6 B | 32k+ | Multilingue | Apache 2.0 | Base arquitectonica del modelo |

No se dispone de comparaciones de rendimiento publicadas frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No esta disenado para generar texto con sentido: el propio autor advierte que su tamano lo hace inutil para produccion de contenido significativo.
- Genera texto sin sentido mas alla de los 1024 bytes de contexto, limite con el que fue entrenado.
- La tokenizacion byte-level provoca que caracteres multibyte ("å", "ä", "ö", emojis) consuman varios tokens, reduciendo la eficiencia efectiva del contexto.
- Soporte exclusivo de sueco; el rendimiento en otros idiomas es bajo (45 % de acierto en ingles).
- Riesgo alto de alucinacion y de deriva incoherente en generaciones largas.
- No soporta tool calling, agentes ni razonamiento; no es apto para tareas de codigo o matematicas.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas hacen inviable cualquier aplicacion productiva real.
- El repositorio tiene muy pocas descargas (31) y ningun "like", por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qwrt/Swedish1M
- Paper Chinchilla (referencia de entrenamiento optimo): https://arxiv.org/pdf/2203.15556
- Paper GPT-3 (referencia de curvas de perdida): https://arxiv.org/pdf/2005.14165
- Paper Llama 2 (referencia de curvas de perdida): https://arxiv.org/pdf/2307.09288
- Grafico de perdida de entrenamiento: https://cdn-uploads.huggingface.co/production/uploads/635e974b0ddaddda094cd868/HWBtJOuOhPd0yEe6m8L2D.png
- Grafico de palabras reales generadas: https://cdn-uploads.huggingface.co/production/uploads/635e974b0ddaddda094cd868/lPeMH1cGQ_Tix6ttX_C6H.png
