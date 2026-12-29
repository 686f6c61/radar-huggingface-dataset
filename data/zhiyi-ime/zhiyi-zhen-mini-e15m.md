# zhiyi-ime/zhiyi-zhen-mini-E15M

## Resumen
Zhiyi Mini-E15M (también identificado como zhen-mini-1225) es un modelo compacto de método de entrada (IME) para chino, inglés y cantonés, desarrollado por zhiyi-ime dentro del proyecto Zhiyi IME. Resuelve tres tareas propias de un teclado predictivo en dispositivos móviles: elección de palabra entre candidatos, composición de frases completas a partir de sílabas tecleadas y predicción de la siguiente palabra, incluyendo signos de puntuación y completado a mitad de texto.

Su relevancia radica en la eficiencia: declara unos 15 millones de parámetros efectivos de red neuronal más una tabla de memoria n-gram de 16 millones de valores consultada por búsqueda, para aproximadamente 31 millones en total. El modelo ocupa unos 12 MB con pesos en 4 bits y añade una tabla de memoria n-gram con hashing compartido de 250.007 filas por 64 valores (4 MB, almacenada como cuantización de producto). Deriva del modelo base jhu-clsp/mmBERT-small y se distribuye en safetensors y ONNX, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo Transformer (derivada de mmBERT-small: 4 capas ModernBERT de anchura 256, encoder con bucle de mismo peso) más decodificador de 2 capas y tabla de memoria n-gram con hashing |
| Parametros totales | 12.578.433 (pesos completos segun metadatos del Hub); aproximadamente 31 M contando la tabla n-gram de 16 M valores |
| Parametros activos | No es MoE. Se declaran "E15M": unos 15 M de parametros efectivos de red neuronal más 16 M de valores de tabla consultados por búsqueda |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | 4 bits (pesos), 8 bits (etiqueta), tabla n-gram almacenada como cuantizacion de producto (PQ16) |
| Idiomas soportados | Chino (zh), inglés (en), cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Vocabulario | 32.000 tokens |
| Entradas de IME | Pinyin simplificado (con o sin tonos), pinyin tradicional, iniciales, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi |
| Tarea del pipeline | Clasificación de texto (text-classification) |
| Libreria | ONNX |
| Tamano del repositorio | 0,6 GB |
| Modelo base | jhu-clsp/mmBERT-small |
| Descargas / likes | 316 descargas, 1 like |
| Fecha de creacion / actualizacion | 21-11-2026 / 27-12-2026 |

## Arquitectura y entrenamiento
El modelo emplea un encoder de 4 capas ModernBERT con anchura 256 que se ejecuta dos veces con los mismos pesos (encoder en bucle), sobre una ventana de 32 tokens. A él se suma un decodificador de 2 capas que comparte los 32.000 tokens de vocabulario y dispone de un segundo vector de inicio: cuando arranca con ese vector lee las sílabas codificadas y escribe la frase token a token, recibiendo en cada paso el estado de la sílaba correspondiente. La composición se realiza mediante este decodificador de siguiente palabra, sin cabeza de composición separada, y solo puede emitir los caracteres permitidos por cada sílaba, de modo que la salida siempre respeta la entrada tecleada.

La memoria n-gram es una tabla de 250.007 filas por 64, con hashing compartido y almacenada como cuantización de producto (4 MB), que solo se consulta en unas pocas filas por posición. Los pesos se almacenan en 4 bits y el modelo deriva del modelo base jhu-clsp/mmBERT-small. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste por refuerzo. No se menciona decodificación especulativa ni atención lineal.

En la versión 1225 se introducen mejoras en candidatos largos: la elección del tramo completo sube en chino tradicional (de 60,0 a 80,6 %) y en inglés (de 63,2 a 71,8 %), con chino simplificado sin cambios (78,5 %). Asimismo, el conjunto neutral v5 pasa de 71,25 a 73,43 %. Composición y siguiente palabra se mantienen dentro de 0,6 puntos respecto a 1222.

## Capacidades
- Elección de palabra: asigna una puntuación por candidato para chino simplificado, pinyin completo con o sin tonos tecleados, inglés y chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi.
- Composición de frases: a partir de sílabas tecleadas (pinyin completo con o sin tonos, iniciales, pinyin tradicional, Zhuyin con tonos, Jyutping) escribe la frase entera, por ejemplo `qu gong yuan san bu` a `去公园散步` o `nei hou maa` a `你好嗎`, y después reordena sus propias frases como modelo de lenguaje.
- Predicción de siguiente palabra: el decodificador de 2 capas propone la siguiente palabra tras confirmar un término (palabras en chino en modo chino, palabras en inglés en modo inglés), incluyendo caracteres sueltos cuando se solicita (`是`, `我`, `的`).
- Signos de puntuación como unidades siguientes: `，`, `。`, `？`, `》` tras confirmar en chino; `.`, `,`, `!` tras una palabra en inglés, en la misma lista de candidatos que palabras y caracteres.
- Completado de palabras en chino cuyos primeros caracteres ya están tecleados.
- Relleno de huecos a mitad de texto: con el cursor dentro del texto lee también lo que sigue al cursor (`你的作业｜了吗`, "your homework | yet?").
- Multilingüe: chino simplificado, chino tradicional, inglés y cantonés (Jyutping), con los esquemas de entrada citados.
- Restricción estructural de salida: en composición solo puede emitir los caracteres permitidos por cada sílaba.
- No se declaran capacidades de visión, audio, razonamiento general, matemáticas, agentes ni tool calling; el modelo está especializado en tareas de IME.

## Casos de uso
- Teclados móviles en chino simplificado: integración del modelo para elegir la palabra correcta entre candidatos pinyin con o sin tonos y componer frases completas, aprovechando los 32 tokens de contexto y el tamaño de unos 12 MB en 4 bits, apto para ejecución en el dispositivo.
- Teclados con esquemas de entrada alternativos: soporte de Zhuyin, Jyutping (cantonés), Cangjie, Quick, Array 30 y Dayi mediante un único modelo, reduciendo el número de componentes a mantener en el cliente.
- Predicción de siguiente palabra y puntuación en aplicaciones de mensajería: el decodificador propone palabras o signos tras cada confirmación, incluidos `，`, `。`, `？` y `》` en modo chino y `.`, `,`, `!` en modo inglés, lo que reduce pulsaciones en conversación.
- Completado de palabras chinas parcialmente tecleadas: cuando el usuario ha escrito los primeros caracteres de una palabra, el modelo completa el resto, útil en entrada rápida con abreviaturas iniciales.
- Relleno de texto a mitad de edición: al colocar el cursor en medio de un texto, el modelo lee el contexto posterior y propone la palabra o el hueco adecuado (por ejemplo, `你的作业｜了吗`), mejorando la edición en aplicaciones de notas.
- Reordenación de frases en un motor de IME: las frases generadas por el motor de composición se reordenan como modelo de lenguaje para ofrecer la opción más probable en primer lugar.
- Despliegue en navegador o entornos multiplataforma: la distribución ONNX permite ejecutar inferencia sin marco PyTorch, facilitada por el tamaño reducido y la cuantización a 4 bits.
- Investigación en modelos de IME: la pareja encoder en bucle de 4 capas con decodificador de 2 capas y memoria n-gram con hashing es un caso reproducible para estudiar eficiencia en predicción de texto en dispositivos limitados.

## Benchmarks y rendimiento
Los resultados publicados provienen del conjunto de desarrollo propio del autor, no de un benchmark independiente. En filas con al menos cuatro caracteres de texto precedente, el final del contexto más la respuesta aparece literalmente en el texto de entrenamiento en aproximadamente un 20 % (chino tradicional), 19 % (inglés) y 40 % (chino simplificado), según la model card. Debe leerse como comparación antes/después entre versiones del propio modelo y no como exactitud sobre texto no visto.

| Prueba (PyTorch fp32, tabla como PQ16) | zhen-mini-1222 | zhen-mini-1225 |
|---|---|---|
| Elección de palabra, neutral v2 | 93,40 % | 93,19 % |
| Elección de palabra, neutral v3 | 93,37 % | 93,24 % |
| Elección de palabra, neutral v4 | 92,30 % | 92,21 % |
| Elección de palabra, neutral v5 | 71,25 % | 73,43 % |
| Candidatos largos, tramo completo: chino simplificado | 78,5 % | 78,5 % |
| Candidatos largos, tramo completo: chino tradicional | 60,0 % | 80,6 % |
| Candidatos largos, tramo completo: inglés | 63,2 % | 71,8 % |
| Composición reordenada, web neutral / chat | 47,3 % / 38,7 % | 47,7 % / 38,4 % |
| Composición reordenada, pinyin tradicional / Zhuyin / Jyutping | 42,5 % / 70,1 % / 39,4 % | 43,0 % / 70,3 % / 38,8 % |
| Siguiente palabra, chino, primera / entre las 5 | 10,4 % / 20,0 % | 10,6 % / 20,0 % |
| Siguiente unidad, incluidos caracteres sueltos (3.548 casos) | 16,4 % / 31,4 % | 16,3 % / 30,8 % |
| Completado en chino | 45,7 % / 68,1 % | 45,2 % / 67,6 % |
| Siguiente palabra, inglés | 19,3 % / 36,4 % | 19,1 % / 36,0 % |
| Puntuación en texto web (2.191 casos), primera / entre las 5 | 49,0 % / 82,2 % | 48,7 % / 81,3 % |

Tamaño de los conjuntos de candidatos largos: 4.534 casos en chino simplificado, 1.861 en chino tradicional y 2.853 en inglés. Los tramos tradicionales tienen entre 6 y 19 caracteres (pinyin, Zhuyin, Jyutping) procedentes de FineWeb-2; los objetivos ingleses son palabras de 10 o más letras, mayoritariamente tecleadas por sus primeras letras, procedentes de C4, SODA, Tatoeba y una pequeña muestra web y de diálogo. Si se cuenta también como correcto un prefijo más corto, en chino simplificado la cifra baja de 85,7 a 84,5 % y en chino tradicional sube de 84,8 a 86,6 %. En los conjuntos completos de elección de palabra, 3 de 17 suben y 13 bajan, ninguna más de 0,7 puntos. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: unos 12 MB de pesos en 4 bits, más 4 MB de tabla n-gram almacenada como cuantización de producto; el repositorio completo ocupa 0,6 GB, por lo que el conjunto de archivos descargados es mucho mayor que el modelo en ejecución.
- Cabe con holgura en GPU de consumo y también en CPU; no requiere GPU de centro de datos para inferencia.
- Opciones de despliegue: el autor distribuye el modelo en ONNX y safetensors; se puede ejecutar con ONNX Runtime en móvil o escritorio. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- La variante PyTorch fp32 se usa en las mediciones de la model card; la tabla n-gram se evalúa como PQ16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Mini-E15M (zhen-mini-1225) | 12,58 M en pesos; aproximadamente 31 M con la tabla n-gram | 32 tokens | IME: elección de palabra, composición, siguiente palabra | Apache 2.0 | ONNX y safetensors en Hugging Face |
| jhu-clsp/mmBERT-small (modelo base) | No disponible en la información proporcionada | No disponible | Modelo de lenguaje multilingüe general | No disponible en la información proporcionada | Hugging Face |
| zhen-mini-1222 (versión anterior del mismo autor) | Misma estructura y mismos archivos que 1225 | 32 tokens | IME: elección de palabra, composición, siguiente palabra | Apache 2.0 | Sustituido por 1225 en el mismo repositorio |

No se dispone de datos de terceros sobre modelos de IME comparables (parámetros, contexto, rendimiento) en la información proporcionada.

## Limitaciones y advertencias
- Ventana de contexto muy corta (32 tokens): no es apto para tareas de lenguaje general, razonamiento largo ni documentos extensos.
- Especializado exclusivamente en tareas de método de entrada (elección de palabra, composición, siguiente palabra, puntuación): no se declaran capacidades de código, matemáticas, agentes ni tool calling.
- Los benchmarks publicados son propios del autor, no independientes, y una parte del conjunto de desarrollo tiene coincidencia literal con texto de entrenamiento (aproximadamente 20 % en chino tradicional, 19 % en inglés y 40 % en chino simplificado en filas con cuatro caracteres o más de contexto previo). No deben interpretarse como exactitud sobre texto no visto.
- El conjunto neutral v5 es el más difícil, con 73,43 % en la versión 1225, sensiblemente inferior a v2-v4 (por encima del 92 %).
- En candidatos largos de chino simplificado el tramo completo se elige en 78,5 %; si no se eligiera, se plantea el riesgo de completar solo un prefijo correcto más corto.
- Idiomas soportados limitados a chino (simplificado y tradicional), inglés y cantonés; no se declara soporte de otros idiomas.
- La cifra de "15 M efectivos" corresponde a la red neuronal; la tabla n-gram añade 16 M valores consultados por hashing, lo que debe tenerse en cuenta al estimar memoria y almacenamiento (el repositorio ocupa 0,6 GB).
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos; no se indican restricciones adicionales en la información proporcionada.
- No se documentan sesgos conocidos ni datos de entrenamiento detallados, lo que impide auditar la composición del dataset.
- No se dispone de medidas de latencia ni de throughput publicadas, ni de integraciones verificadas con servidores de inferencia estándar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
