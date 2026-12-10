# zhiyi-ime/zhiyi-zhen-feather-E28M

## Resumen

Zhiyi Zhen Feather (variante E28M, tambien denominada zhen-feather-1206) es un modelo compacto de motor de entrada (IME, *input method editor*) desarrollado por zhiyi-ime para su proyecto Zhiyi IME. Resuelve tres tareas especificas de la escritura china y mixta chino-ingles: seleccion de palabras candidatas (*word choice*), composicion de frases completas a partir de silabas tecleadas (pinyin, zhuyin, jyutping) y prediccion de palabras siguientes o relleno de huecos en mitad del texto. Esta construido sobre el encoder `jhu-clsp/mmBERT-small` y combina un encoder de 8 capas con un decoder autorregresivo y una tabla de memoria n-grama compartida.

La relevancia del modelo reside en su empaquetado extremadamente eficiente: todo el sistema cabe en un unico archivo ONNX de 37,5 MB, con unos 25 millones de parametros efectivos en la red que se ejecuta y una tabla de memoria n-grama de 64 millones de valores que solo se consulta, sumando unos 89 millones de parametros en total. Esto lo hace apto para ejecucion local en telefonos y equipos de escritorio sin GPU, un escenario donde los IME basados en transformers grandes son inviables.

La version 1206 sustituye a zhen-feather-1127 e introduce un cambio estructural importante: la composicion de frases la escribe el decoder token a token (no un caracter por silaba), el decoder se preentreno como modelo de lenguaje con 46.800 millones de tokens y la tabla n-grama ya no indexa las silabas tecleadas. Zhiyi IME lo distribuye desde la version 1.8.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (8 capas ModernBERT, ancho 256) + decoder autorregresivo (4 capas, ancho 384) + tabla n-grama hasheada compartida |
| Parametros totales | 32.967.361 (safetensors); ~89 M contando la tabla n-grama (64 M valores) |
| Parametros activos | ~25 M efectivos (red que se ejecuta); tabla n-grama solo se consulta |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 4-bit ggml Q4_0 (tabla de tokens, tabla de unidades y decoder), F16 en matrices del encoder y cabeza (cuantizadas a Q8_0 al cargar), PQ16 para la tabla n-grama |
| Idiomas soportados | Chino (zh), ingles (en), cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (archivo unico de 37,5 MB) |
| Vocabulario | 32.000 tokens |
| Modelo base | jhu-clsp/mmBERT-small |

## Arquitectura y entrenamiento

El modelo sigue la estructura de zhen-mini-1203 pero sin bucle: el encoder de 8 capas ModernBERT de ancho 256 se ejecuta una sola vez sobre 128 tokens de contexto y produce un estado por silaba tecleada. Sobre ese estado, un decoder de 4 capas y ancho 384 escribe la frase token a token sobre el vocabulario de 32.000 entradas, restringido en cada paso a los caracteres que la silaba actual permite. Una tabla n-grama hasheada compartida (1.000.003 filas x 64, almacenada como product quantization de 16 MB) se consulta por los tokens del contexto, los candidatos y el decoder; en esta version las claves de silaba tecleada desaparecen respecto a 1127.

El decoder se preentreno como modelo de lenguaje con una pasada sobre 46.800 millones de tokens y conservo esa capacidad durante el entrenamiento conjunto mediante *language-model replay*. Esto permite reordenar las 8 frases del beam con una segunda pasada: `log p(composicion) + w · log P(modelo de lenguaje)`, con w = 0,5 en chino simplificado y 0,3 en tradicional. La innovacion principal es que la composicion se genera de forma autorregresiva en lugar de leerse un caracter por silaba, lo que mejora la precision a costa de mas computo (unos 4.200 millones de multiply-adds por fila web neutra frente a 1.200 millones en 1127).

## Capacidades

- Seleccion de palabras: una puntuacion por candidato en chino simplificado, ingles y chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composicion de frases completas a partir de silabas: pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos y jyutping. Ejemplos: `qu gong yuan san bu` → `去公园散步`, `nei hou maa` → `你好嗎`.
- Prediccion de palabras siguientes tras confirmar una palabra (chino simplificado en modo chino, ingles en modo ingles), incluidos caracteres sueltos (`是`, `我`, `的`).
- Completado de palabras chinas cuyos primeros caracteres ya estan tecleados.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto lee tambien lo que hay despues (`你的作业｜了吗`).
- Reordenacion de frases candidatas mediante el propio decoder como modelo de lenguaje.
- Multilingue en chino, ingles y cantonés.
- No dispone de tool calling, capacidades de agente, vision ni audio: es un modelo especializado de IME con pipeline de clasificacion de texto.

## Casos de uso

- Teclados moviles y de escritorio: el modelo entero cabe en 37,5 MB y se ejecuta en ONNX sin GPU, por lo que puede integrarse en aplicaciones de IME para Android, iOS o escritorio con latencia baja y sin conexion.
- Composicion de frases en pinyin: el usuario teclea iniciales o silabas completas y el decoder genera la frase entera, reduciendo el numero de pulsaciones frente a la seleccion caracter a caracter.
- Entrada en chino tradicional con metodos foneticos: soporta zhuyin, jyutping y pinyin tradicional, util para usuarios de Taiwan y Hong Kong que escriben con teclados foneticos.
- Prediccion de siguiente palabra en chat y mensajeria: tras confirmar una palabra, propone las siguientes en chino o ingles, acelerando conversaciones multi-turno.
- Correccion y desambiguacion de homofonos: la cabeza de seleccion de palabras puntua candidatos en funcion del contexto de 128 tokens, reduciendo errores tipicos del pinyin.
- Relleno de texto a medias: en edicion de documentos, permite insertar una palabra en mitad de una frase existente leyendo el contexto posterior al cursor.
- Integracion en pipelines de procesamiento de texto chino: como clasificador de texto ONNX para puntuar candidatos o reordenar hipotesis en sistemas de ASR o traduccion.

## Benchmarks y rendimiento

Resultados publicados en la model card comparando con zhen-feather-1127:

| Tarea | zhen-feather-1127 | zhen-feather-1206 |
|---|---|---|
| Composicion, texto web neutro (2.000 filas, cuatro estilos), primera frase correcta | 39,4% | 57,3% (53,4% antes de reordenar) |
| Composicion, chat neutro (LCCC, 1.800 filas) | 34,7% | 46,8% (44,4%) |
| Composicion, pinyin tradicional / zhuyin / jyutping (3.000 filas cada uno) | 41,5 / 71,9 / 37,2% | 50,8 / 75,8 / 47,4% (49,0 / 74,6 / 45,1%) |
| Seleccion de palabras, v2 / v3 / v4 / v5 | 93,61 / 93,99 / 92,22 / 72,36% | 94,38 / 94,31 / 92,56 / 72,49% |
| Siguiente palabra, chino, primera / en el top 5 | 14,6 / 26,5% | 13,6 / 25,8% |
| Siguiente palabra, ingles, primera / en el top 5 | 22,5 / 41,4% | 21,9 / 41,3% |
| Completado chino, primera / en el top 5 | 55,7 / 78,3% | 53,3 / 75,4% |
| Tamano del archivo ONNX | 39,8 MB | 37,5 MB |

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU sin GPU; el archivo ONNX de 37,5 MB y el uso de cuantizacion 4-bit lo permiten en dispositivos moviles y de escritorio.
- VRAM estimada: practicamente nula; cabe en memoria unificada de telefonos y en cualquier equipo con unos pocos cientos de MB libres.
- GPU: no requiere GPU dedicada; puede ejecutarse en cualquier GPU consumer (GTX 1050, RTX 3050 o superiores) si se desea, aunque no aporta ventaja significativa.
- Despliegue: ONNX Runtime (formato principal), con pesos safetensors disponibles para conversion; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de proposito general.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona unos 4.200 millones de multiply-adds por fila web neutra en composicion con beam y reordenacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-feather-E28M (1206) | ~25 M efectivos (~89 M con tabla) | 128 tokens | IME: seleccion, composicion, prediccion | Apache 2.0 | Hugging Face, ONNX |
| zhen-feather-1127 (version anterior) | no disponible | 128 tokens | IME: seleccion, composicion, prediccion | Apache 2.0 | Historial del repositorio |
| zhen-mini-1203 | ~15 M efectivos | no disponible | IME | Apache 2.0 | Hugging Face (zhiyi-ime/zhiyi-zhen-mini-E15M) |
| mmBERT-small (modelo base) | no disponible | no disponible | Codificacion multilingue | no disponible | Hugging Face (jhu-clsp/mmBERT-small) |

No se dispone de datos de benchmarks de zhen-mini-1203 ni de mmBERT-small en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un modelo especializado de IME, no un modelo generativo de proposito general: no admite tool calling, agentes, vision ni audio.
- Ventana de contexto limitada a 128 tokens, suficiente para la tarea pero insuficiente para documentos largos.
- Regresion respecto a 1127 en prediccion de siguiente palabra (aproximadamente un punto en chino e ingles) y en algunos conjuntos de seleccion de palabras (zhuyin y jyutping tradicionales, hasta medio punto).
- Mayor coste computacional en composicion que 1127 (4.200 millones frente a 1.200 millones de multiply-adds por fila), por el beam del decoder y la segunda pasada de reordenacion.
- Cambio de interfaz respecto a 1127: las entradas y salidas de composicion son distintas, por lo que el codigo escrito para 1127 no funciona directamente.
- Riesgo de alucinacion en la generacion de frases: el decoder puede producir composiciones plausibles pero incorrectas, especialmente con entradas ambiguas o iniciales muy cortas.
- Cobertura limitada a chino, ingles y cantonés; no se documentan sesgos especificos en la informacion disponible.
- Licencia Apache 2.0, que permite uso comercial con atribucion; conviene revisar las condiciones del modelo base mmBERT-small.
- La fecha de creacion indicada (2026-11-21) y la de actualizacion (2026-12-10) figuran en los metadatos del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-E28M
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release 1.8.0 de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime/releases/tag/v1.8.0
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release del modelo zhen-feather-preview-1121: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-zhen-feather-preview-1121
- Modelo zhen-mini-1203: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
