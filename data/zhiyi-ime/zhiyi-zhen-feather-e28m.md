# zhiyi-ime/zhiyi-zhen-feather-E28M

## Resumen
Zhiyi Zhen Feather E28M (tambien referido como zhen-feather-1225) es un modelo compacto de eleccion de palabras y composicion de frases para metodos de entrada (IME) desarrollado por el proyecto Zhiyi IME. Cubre chino simplificado, chino tradicional (con pinyin, zhuyin, jyutping, cangjie, quick, Array 30 y Dayi), ingles y cantonés, y se distribuye en un unico archivo ONNX de 37,5 MB pensado para ejecutarse en dispositivos con recursos limitados.

Deriva del modelo base jhu-clsp/mmBERT-small y combina 8 capas de estilo ModernBERT de anchura 256 con una ventana de contexto de 128 tokens, un decodificador de 4 capas de anchura 384, un vocabulario de 32.000 tokens y una tabla de memoria de n-gramas compartida con hash (1.000.003 filas x 64, almacenada en cuantizacion por producto de 16 bits, unos 16 MB). El modelo realiza tres tareas: puntuar candidatos (word choice), componer frases completas a partir de silabas escritas y proponer palabras, caracteres o signos de puntuacion siguientes.

Es relevante ahora porque demuestra que un modelo de menos de 100 millones de parametros totales (unos 25 millones efectivos en la red que se ejecuta) puede ofrecer funciones de IME inteligente en local, sin nube, con latencia baja y bajo huella de memoria, gracias al uso de una memoria n-grama dispersa que solo se consulta y apenas consume computo. La version 1225 introduce mejoras notables en candidatos largos de chino tradicional (del 57,4 % al 83,5 %) y en el conjunto neutral v5 (del 72,80 % al 74,54 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT + decodificador + tabla de memoria n-grama con hash (hibrida) |
| Parametros totales | 32.967.361 en pesos del Hub; ~89 M contando la tabla n-grama; ~25 M efectivos en la red que se ejecuta |
| Parametros activos | No aplica (no es MoE); ~25 M efectivos mas consulta dispersa de la tabla n-grama |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 8-bit; tabla n-grama en cuantizacion por producto de 16 bits (PQ16); pesos en fp32 para evaluacion PyTorch |
| Idiomas soportados | chino (simplificado y tradicional), ingles, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors; archivo ONNX unico de 37,5 MB |
| Modelo base | jhu-clsp/mmBERT-small |
| Vocabulario | 32.000 tokens |
| Tamano del repo | 0,8 GB |
| Pipeline (Hub) | text-classification |

## Arquitectura y entrenamiento
El modelo se construye sobre jhu-clsp/mmBERT-small, con 8 capas tipo ModernBERT de anchura 256 que leen hasta 128 tokens de contexto. A continuacion, un decodificador de 4 capas de anchura 384 genera secuencias (composicion de frases y propuesta de siguientes unidades) y re-puntua sus propios resultados como modelo de lenguaje. Como innovacion destacada, incorpora una tabla de memoria n-grama compartida con hash de 1.000.003 filas por 64 valores, almacenada en cuantizacion por producto de 16 bits (~16 MB), que solo se consulta (unas pocas filas por posicion) y por tanto anade muy poco computo.

En cuanto a los datos de entrenamiento, la model card menciona FineWeb-2, C4, SODA, Tatoeba y muestras de web y dialogo para la evaluacion de candidatos largos, pero no detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO. El modelo se distribuye en 8 bits y con la tabla en PQ16, lo que reduce drasticamente el tamano del artefacto (37,5 MB en un unico archivo ONNX).

## Capacidades
- Eleccion de palabras: puntua un candidato (chino simplificado con pinyin completo con o sin tonos; ingles; chino tradicional con pinyin, zhuyin, jyutping, cangjie, quick, Array 30 y Dayi).
- Composicion de frases: a partir de silabas escritas (pinyin completo con o sin tonos, iniciales, pinyin tradicional, zhuyin con tonos, jyutping) el decodificador escribe la frase completa y luego la re-puntua como LM. Ejemplos: `qu gong yuan san bu` -> `去公园散步`, `w m ming tian jian` -> `我们明天见`, `nei hou maa` -> `你好嗎`.
- Prediccion de palabras siguientes: tras confirmar una palabra propone la siguiente (en chino o en ingles segun el modo), incluye caracteres sueltos cuando se solicita y signos de puntuacion cuando se pide (por ejemplo `，`, `。`, `？`, `》` tras una confirmacion china, o `.`, `,`, `!` tras una palabra inglesa).
- Autocompletado de palabras chinas cuando ya se han tecleado los primeros caracteres.
- Relleno a mitad de texto: lee tambien el texto a continuacion del cursor (por ejemplo `你的作业|了吗`, "your homework | yet?").
- Soporte de candidatos largos: selecciona spans completos en chino tradicional (83,5 %) y en ingles (73,1 %).
- Multilingue: chino simplificado y tradicional, ingles y cantonés.
- No soporta tool calling, ni agentes, ni vision, ni audio segun la informacion disponible.

## Casos de uso
- Teclados de metodo de entrada en movil y escritorio: el modelo puntua candidatos y propone palabras o caracteres siguientes en local, con un unico archivo ONNX de 37,5 MB y 8 bits, lo que lo hace apto para dispositivos con poca memoria y sin conexion a nube.
- Entrada de chino tradicional en multiples esquemas: al soportar pinyin, zhuyin, jyutping, cangjie, quick, Array 30 y Dayi, sirve para usuarios de Taiwan, Hong Kong y comunidades de la diaspora con el mismo modelo.
- Composicion de frases en lugar de conversion silaba a silaba: para usuarios que escriben pinyin o iniciales completas, el decodificador escribe toda la frase (`qu gong yuan san bu` -> `去公园散步`) y la re-puntua, reduciendo el esfuerzo de seleccion manual.
- Prediccion de siguiente palabra y puntuacion: acelera la escritura en chino e ingles proponiendo la siguiente unidad en la lista de sugerencias del teclado, incluidos signos de puntuacion cuando se piden.
- Relleno a mitad de edicion: en editores de texto con cursor dentro de una frase (`你的作业|了吗`), el modelo lee el texto posterior al cursor y propone la continuacion, util para aplicaciones de notas y correo.
- Aplicaciones de chat y mensajeria multilingues: al manejar chino simplificado, chino tradicional, cantonés e ingles, es adecuado para el campo de entrada de aplicaciones de mensajeria con usuarios mixtos.
- Investigacion sobre IME compactos: sirve como punto de partida reproducible (Apache 2.0, ONNX y safetensors) para estudiar memoria n-grama dispersa y modelos efectivos pequenos, con la posibilidad de extender el esquema a nuevos idiomas o dialectos.

## Benchmarks y rendimiento
Los resultados proceden de conjuntos de desarrollo propios del autor, no de benchmarks independientes. Las cifras corresponden a PyTorch en fp32 con la tabla en PQ16.

| Prueba | zhen-feather-1222 | zhen-feather-1225 |
|---|---|---|
| Eleccion de palabra, neutral v2 | 94,30 % | 94,13 % |
| Eleccion de palabra, neutral v3 | 94,38 % | 94,21 % |
| Eleccion de palabra, neutral v4 | 92,58 % | 92,42 % |
| Eleccion de palabra, neutral v5 | 72,80 % | 74,54 % |
| Candidatos largos, span completo (simplificado) | 79,0 % | 78,6 % |
| Candidatos largos, span completo (tradicional) | 57,4 % | 83,5 % |
| Candidatos largos, span completo (ingles) | 65,8 % | 73,1 % |
| Composicion re-puntuada, neutral web / chat | 57,4 % / 46,2 % | 56,5 % / 45,9 % |
| Composicion re-puntuada, pinyin trad. / zhuyin / jyutping | 50,6 % / 75,1 % / 46,2 % | 50,0 % / 75,8 % / 45,9 % |
| Siguiente palabra (chino, modo palabra), primero / en top-5 | 14,2 % / 25,7 % | 13,9 % / 25,5 % |
| Siguiente unidad, con caracteres sueltos (3.548 casos) | 20,4 % / 35,3 % | 20,4 % / 35,9 % |
| Completado de chino | 53,4 % / 75,2 % | 52,7 % / 74,5 % |
| Siguiente palabra, ingles | 21,9 % / 41,2 % | 21,6 % / 40,3 % |
| Puntuacion: web, la siguiente unidad es un signo (2.191), primero / en top-5 | 52,5 % / 83,6 % | 51,7 % / 82,6 % |

El propio autor advierte de que alrededor del 20 % (tradicional), 19 % (ingles) y 40 % (simplificado) de las filas del conjunto de candidatos largos comparten literalmente el final del contexto y la respuesta con el texto de entrenamiento, por lo que estos numeros deben leerse como comparacion antes/despues entre sus modelos y no como precision sobre texto no visto. En el conjunto completo de word choice (17 pruebas) suben 5 y bajan 12, la mayoria menos de 1 punto; la mayor caida es en texto web en ingles (1,1 puntos).

## Requisitos de hardware
- Inferencia: el archivo ONNX es de 37,5 MB y el modelo esta en 8 bits, por lo que cabe con holgura en CPU, GPU integrada o GPU de consumo; la tabla n-grama ocupa unos 16 MB y solo se consulta.
- GPU recomendadas: no se indica ninguna en la documentacion; por tamano, cualquier GPU de consumo reciente (por ejemplo RTX 3060 o superior) o incluso CPU moderna son suficientes.
- Cabe en GPU de consumo: si, sin requisitos especiales de VRAM por el tamano del modelo (por debajo de 1 GB de pesos).
- Opciones de despliegue: ONNX Runtime (formato principal), PyTorch (evalua en fp32), llama.cpp, Ollama o vLLM no estan confirmados en la informacion; el ejemplo oficial es `example.py` del repositorio.
- Latencia y throughput: no se publican cifras en la informacion disponible. El diseno (consulta dispersa de la tabla n-grama, 128 tokens de contexto, 37,5 MB) apunta a latencias de milisegundos en inferencia local, pero es una estimacion, no un dato medido.

## Comparativa con modelos similares
No se dispone de modelos comparables publicados con estos datos (IME compacto con memoria n-grama y soporte de varios esquemas de entrada en chino). Las alternativas habituales de IME en codigo abierto, como librime o los motores de teclado basados en reglas, no se evaluan en la informacion y no se ofrecen cifras. La comparacion de mayor valor es interna: antes y despues de la version 1225, reflejada en la tabla de benchmarks.

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-feather-E28M | mmBERT-small | 32,97 M en pesos; ~25 M efectivos; ~89 M con tabla | 128 tokens | Apache 2.0 | ONNX, safetensors (Hugging Face, ~345 descargas) |
| zhen-feather-1222 | mmBERT-small | igual (version historica) | 128 tokens | Apache 2.0 | misma repo, historial |
| Alternativas de IME comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Ventana de contexto corta: 128 tokens. Si el texto circundante supera ese limite, el modelo no podra usar el contexto mas lejano.
- Cobertura idiomática limitada: chino (simplificado y tradicional), ingles y cantonés. Otros idiomas no estan soportados.
- Los benchmarks son propios del autor, no independientes, y en el conjunto de candidatos largos hay alrededor del 20 % (tradicional), 19 % (ingles) y 40 % (simplificado) de coincidencia con el texto de entrenamiento, por lo que los numeros sobreestiman la precision en texto no visto.
- Riesgo de alucinacion y de seleccion incorrecta de candidatos, especialmente en contextos ambiguos o en el conjunto neutral v5 (74,54 %).
- La version 1225 baja ligeramente en composicion re-puntuada (0,9 puntos en web neutral y 0,3 en chat) y en prediccion de siguiente palabra (hasta 0,9) respecto a 1222; conviene validar en produccion por caso de uso.
- Licencia Apache 2.0: uso comercial permitido, con atribucion y cumplimiento de la licencia del modelo base (jhu-clsp/mmBERT-small).
- La tabla n-grama esta cuantizada en PQ16 y el modelo en 8 bits, lo que introduce ruido de cuantizacion; la evaluacion completa en fp32 no es identica a la produccion.
- La model card no documenta sesgos especificos ni datos de entrenamiento detallados que permitan auditar la composicion del dataset.

## Enlaces
- Pagina del modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-E28M
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base jhu-clsp/mmBERT-small (referenciado en los metadatos): https://huggingface.co/jhu-clsp/mmBERT-small
- Paper o blog adicionales: no disponible
- Demo: no disponible
