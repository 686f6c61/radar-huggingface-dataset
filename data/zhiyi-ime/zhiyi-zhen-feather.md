# zhiyi-ime/zhiyi-zhen-feather

## Resumen

Zhiyi Feather-E25M (zhen-feather-1206) es un modelo compacto de método de entrada (IME) para chino, inglés y cantonés, desarrollado por zhiyi-ime como pieza central del proyecto Zhiyi IME. Resuelve tres tareas concretas dentro de un teclado predictivo: elección de palabra entre candidatos, composición de frases completas a partir de sílabas tecleadas (pinyin, zhuyin, jyutping, cangjie) y predicción de la siguiente palabra. Se distribuye como un único archivo ONNX de 37,5 MB, lo que lo hace desplegable en entornos de escritorio y móviles sin infraestructura de GPU.

La arquitectura combina un codificador de 8 capas ModernBERT de anchura 256 (herencia de jhu-clsp/mmBERT-small) con una ventana de contexto de 128 tokens, un decodificador de 4 capas y anchura 384, un vocabulario de 32.000 tokens y una tabla de memoria de n-gramas compartida y hasheada de 1.000.003 filas por 64 valores, almacenada con cuantización de producto. El autor distingue entre unos 25 millones de parámetros efectivos (la red que se ejecuta) y unos 89 millones totales contando la tabla de consulta.

La relevancia actual del modelo está en su enfoque: sustituye la lectura carácter a carácter por sílaba de la versión anterior (1127) por un decodificador entrenado como modelo de lenguaje que escribe la frase token a token y luego la reordena con una segunda pasada de re-ranking. Esto eleva la precisión de la primera frase correcta del 39,4 % al 57,3 % en texto web neutral, a costa de un mayor coste computacional (unos 4.200 millones de multiplicaciones-suma por fila frente a 1.200 millones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ModernBERT (8 capas, anchura 256) + decodificador (4 capas, anchura 384) + tabla de memoria de n-gramas hasheada compartida |
| Parametros totales | 32.967.361 (safetensors); ~89 M contando la tabla de n-gramas (64 M valores); ~25 M efectivos según el autor |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | Pesos del decodificador y tablas en ggml Q4_0 (4 bits); matrices del codificador y cabeza en F16, cuantizadas a Q8_0 al cargar; tabla de n-gramas en PQ16; resto en F32 |
| Idiomas soportados | Chino (simplificado y tradicional), inglés, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo sigue una estructura híbrida de codificador y decodificador. El codificador es un ModernBERT de 8 capas y anchura 256 que procesa 128 tokens de contexto; sobre él se sitúa una cabeza de elección de palabra que puntúa cada candidato. El decodificador, de 4 capas y anchura 384, opera sobre un vocabulario de 32.000 tokens y se encarga tanto de la composición de frases como de la predicción de siguientes palabras. La tabla de n-gramas (1.000.003 filas × 64, en cuantización de producto de 16 MB) se consulta por los tokens del contexto y de los candidatos, sin claves de sílabas tecleadas como en la versión 1127.

El decodificador se preentrenó como modelo de lenguaje con una pasada sobre 46.800 millones de tokens y conservó esa capacidad durante el entrenamiento conjunto mediante repetición de datos de lenguaje. Gracias a ello, la composición puede generar 8 frases con haz de búsqueda 8 y reordenarlas con la fórmula `log p(composición) + w · log P(modelo de lenguaje)`, con w = 0,5 para simplificado y 0,3 para tradicional. La innovación principal respecto a 1127 es que la composición la escribe el decodificador token a token, restringido a los caracteres que permite cada sílaba, en lugar de leer un carácter por sílaba. No se detallan en la información disponible datos sobre RLHF o DPO.

## Capacidades

- Elección de palabra: una puntuación por candidato para chino simplificado, inglés y chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composición de frases completas a partir de sílabas tecleadas: pinyin completo o iniciales (`w m ming tian jian` → `我们明天见`), pinyin tradicional, zhuyin con tonos y jyutping (`nei hou maa` → `你好嗎`).
- Re-ranking de las frases compuestas con el propio decodificador como modelo de lenguaje.
- Predicción de siguientes palabras tras confirmar una palabra, en chino o inglés según el modo.
- Predicción de caracteres sueltos cuando se solicitan (`是`, `我`, `的`).
- Completado de palabras chinas con los primeros caracteres ya tecleados.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto, lee también lo que hay después del cursor (`你的作业｜了吗`).
- Soporte multilingüe limitado a chino, inglés y cantonés.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Teclados predictivos de escritorio y móviles: el modelo cabe en 37,5 MB y se ejecuta en ONNX sin GPU, por lo que puede integrarse directamente en un IME local con latencia baja y sin conexión.
- Composición asistida de frases en pinyin: un usuario que teclea solo iniciales (`w m` para `我们`) obtiene la frase completa gracias al decodificador restringido por sílaba, útil en escritura rápida en móvil.
- Entrada en chino tradicional para usuarios de zhuyin, jyutping o cangjie: el modelo cubre los cuatro sistemas de entrada con precisión de primera frase del 50,8 %, 75,8 % y 47,4 % respectivamente en las pruebas del autor.
- Predicción de siguiente palabra en herramientas de escritura: tras confirmar una palabra, el decodificador propone las siguientes (13,6 % de acierto en primera posición y 25,8 % en el top 5 en chino), lo que acelera la redacción en chats y documentos.
- Relleno de texto con el cursor en medio: útil en editores donde el usuario vuelve a una frase incompleta y el modelo completa el hueco leyendo el contexto posterior.
- Corrección y desambiguación en motores de búsqueda o formularios: la cabeza de elección de palabra puntúa candidatos con precisión superior al 92 % en los conjuntos neutrales v2, v3 y v4, adecuada para desambiguar homófonos en consultas.
- Sustitución de motores de IME propietarios en distribuciones Linux o aplicaciones de código abierto: la licencia Apache 2.0 permite redistribución y modificación sin restricciones de uso comercial.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando con zhen-feather-1127:

| Tarea | zhen-feather-1127 | zhen-feather-1206 |
|---|---|---|
| Composición, texto web neutral (2.000 filas, cuatro estilos), primera frase correcta | 39,4 % | 57,3 % (53,4 % antes del re-ranking) |
| Composición, chat neutral (LCCC, 1.800 filas) | 34,7 % | 46,8 % (44,4 %) |
| Composición, pinyin tradicional | 41,5 % | 50,8 % (49,0 %) |
| Composición, zhuyin | 71,9 % | 75,8 % (74,6 %) |
| Composición, jyutping | 37,2 % | 47,4 % (45,1 %) |
| Elección de palabra, neutral v2 | 93,61 % | 94,38 % |
| Elección de palabra, neutral v3 | 93,99 % | 94,31 % |
| Elección de palabra, neutral v4 | 92,22 % | 92,56 % |
| Elección de palabra, neutral v5 | 72,36 % | 72,49 % |
| Siguiente palabra, chino, primera / en el top 5 | 14,6 % / 26,5 % | 13,6 % / 25,8 % |
| Siguiente palabra, inglés, primera / en el top 5 | 22,5 % / 41,4 % | 21,9 % / 41,3 % |
| Completado chino, primera / en el top 5 | 55,7 % / 78,3 % | 53,3 % / 75,4 % |
| Tamaño del archivo ONNX | 39,8 MB | 37,5 MB |

El autor señala que la predicción de siguientes palabras pierde alrededor de un punto respecto a 1127 (incluido el inglés en mitad de texto, 33,5 % en primera posición frente a 36,3 %) y que algunos conjuntos de elección de palabra bajan hasta medio punto (zhuyin y jyutping tradicionales con los candidatos reales del IME). No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye como ONNX de 37,5 MB y está pensado para ejecutarse sin GPU en equipos de escritorio y dispositivos móviles.
- VRAM estimada: no disponible; el despliegue de referencia no requiere GPU.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU moderna podría ejecutarlo, pero no se documentan requisitos.
- Cabe en GPU de consumo: sí, por tamaño, aunque el diseño está orientado a CPU.
- Opciones de despliegue: ONNX Runtime (formato principal); existe además `model.safetensors` para carga en PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma absoluta; el autor indica un coste de unos 4.200 millones de multiplicaciones-suma por fila de texto web neutral en composición (frente a 1.200 millones en 1127).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-feather (1206) | ~25 M efectivos / ~89 M con tabla | 128 tokens | IME: elección de palabra, composición, siguiente palabra | Apache 2.0 | Hugging Face, ONNX y safetensors |
| zhiyi-zhen-feather-1127 | No disponible | No disponible | IME: composición por lectura carácter a carácter | Apache 2.0 | Historial del repositorio |
| zhiyi-zhen-mini-E15M (1203) | ~15 M efectivos (según nombre) | No disponible | IME con estructura de bucle | No disponible | Hugging Face |
| jhu-clsp/mmBERT-small (modelo base) | No disponible | No disponible | Codificador multilingüe de propósito general | No disponible | Hugging Face |

La comparación con modelos de propósito general no es significativa: Feather está especializado en una tarea de IME y no compite en benchmarks de razonamiento o generación abierta. Frente a su predecesor 1127, la mejora en composición es sustancial (hasta 18 puntos en texto web neutral) a cambio de un coste computacional unas 3,5 veces mayor.

## Limitaciones y advertencias

- El contexto es de solo 128 tokens, insuficiente para documentos largos; está diseñado para frases y ventanas de texto cortas.
- La predicción de siguientes palabras empeora ligeramente respecto a 1127 (aproximadamente un punto en chino, inglés y completado).
- Algunos conjuntos de elección de palabra bajan hasta medio punto, en particular zhuyin y jyutping tradicionales con los candidatos reales del IME.
- La interfaz de composición cambió respecto a 1127: un llamador escrito para la versión anterior no funciona con 1206, lo que exige adaptar la integración.
- El modelo está especializado en IME y no es adecuado para generación de texto abierta, razonamiento, código o matemáticas; no se documentan esas capacidades.
- Riesgo de alucinación en la composición: el decodificador escribe frases probables, no necesariamente lo que el usuario pretendía, especialmente con iniciales ambiguas.
- Cobertura lingüística limitada a chino, inglés y cantonés; no se documentan otros idiomas.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base jhu-clsp/mmBERT-small, no indicada en la información disponible.
- El proyecto depende de un único autor y de un repositorio pequeño (203 descargas, 0 likes en el momento de la consulta), lo que implica menor soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather
- Repositorio del IME: https://github.com/dd1000001000/zhiyi_ime
- Release 1.8.0 del IME (incluye zhen-feather-1206): https://github.com/dd1000001000/zhiyi_ime/releases/tag/v1.8.0
- Repositorio de todos los modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release del modelo zhen-feather-preview-1121: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-zhen-feather-preview-1121
- Modelo zhen-mini-1203: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
