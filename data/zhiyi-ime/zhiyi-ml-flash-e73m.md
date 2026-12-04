# zhiyi-ime/zhiyi-ml-flash-E73M

## Resumen

Zhiyi Flash-E73M es un modelo de clasificación de texto y predicción de siguiente palabra disenado especificamente para motores de entrada (IME, input method editors) multilingues. Lo desarrolla zhiyi-ime y forma parte del ecosistema Zhiyi IME, una implementacion de codigo abierto de teclados predictivos para chino, japones, coreano, vietnamita y cantonés. Sustituye al modelo preview-1114 dentro del mismo repositorio y anade una tabla de memoria n-grama compartida que mejora la seleccion de candidatos y la prediccion en contexto.

El modelo parte de jhu-clsp/mmBERT-small como base arquitectonica: ocho capas ModernBERT de anchura 384 con un tokenizador reducido a 100.000 filas (frente a las 256.000 originales de la vocabulario Gemma). Sobre esa base incorpora una tabla de memoria n-grama con 2.000.003 filas de 64 valores almacenadas mediante cuantizacion por producto (32 MB), que se consulta por fila sin coste computacional apreciable, y un decodificador de siguiente palabra de cuatro capas. Todo ello empaquetado en un unico grafo ONNX.

La relevancia actual del modelo reside en su enfoque de "parametros efectivos": declara unos 73 millones de parametros efectivos (la red que se ejecuta) mas una tabla de memoria de 128 millones de valores que solo se consulta, sumando unos 201 millones en total. Esta separacion entre computo denso y memoria dispersa permite obtener calidad de prediccion cercana a modelos mayores con un coste de inferencia bajo, adecuado para ejecutarse en dispositivos de usuario final dentro de un teclado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (8 capas, anchura 384) + tabla de memoria n-grama con cuantizacion por producto + decodificador de siguiente palabra de 4 capas |
| Parametros totales | 104.973.628 (safetensors); ~201 M incluyendo la tabla n-grama (73 M efectivos + 128 M de memoria consultada) |
| Parametros activos | No aplica (no es MoE); 73 M efectivos en ejecucion |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | Q8_0 (pesos), PQ16 para la tabla n-grama; variante slim con tabla y embeddings de unidades en 4 bits |
| Idiomas soportados | Chino simplificado, chino tradicional (pinyin, zhuyin, jyutping, cangjie, Quick), ingles, japones, coreano, vietnamita, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8 y slim), referencia en Rust (candle 0.11) |

## Arquitectura y entrenamiento

El modelo combina un encoder transformer ModernBERT de ocho capas y anchura 384 con una tabla de memoria n-grama compartida entre el encoder y el decodificador. El encoder suma a su entrada las filas de bigrama y trigrama de cada token, asi como las filas de cada silaba tecleada; el decodificador de siguiente palabra lee cuatro filas alrededor del cursor como memoria adicional, todas de la misma tabla. La tabla contiene 2.000.003 filas de 64 valores almacenadas como codigos PQ16 (32 MB), y se consulta por fila con un coste computacional minimo. El tokenizador es el de mmBERT (vocabulario Gemma de 256.000 tokens) sin modificar, con un mapeo (`vocab_remap`) a las 100.000 filas del vocabulario reducido del modelo.

El entrenamiento parte del modelo preview-1114 y se reentrena con mas datos: filas de contexto largo (hasta 256 tokens de texto) para siguiente palabra, texto intermedio y caracteres sueltos en los seis idiomas, las palabras propias del texto y las filas de seleccion de palabra y composicion de 1103 con nuevos ejemplos de contexto largo. El nuevo vocabulario de 100.000 filas se eligio por frecuencia sobre el texto de entrenamiento de los seis idiomas, mas todas las palabras de diccionario y tokens especiales; esto reduce la tasa de tokens desconocidos en vietnamita del 3,3% al 0,3%. El modelo incluye una referencia de paso forward en Rust (candle 0.11) y vectores de prueba para validar implementaciones.

## Capacidades

- Seleccion de palabra (word choice): asigna una puntuacion por candidato en chino simplificado, ingles, chino tradicional (pinyin, zhuyin, jyutping, cangjie, Quick), japones, coreano y vietnamita.
- Composicion: convierte una entrada larga escrita como frase en una secuencia de caracteres, un caracter por silaba tecleada (`char_logits`), en chino simplificado, tradicional y japones.
- Prediccion de siguiente palabra en los seis idiomas, incluyendo completado de palabras cuyos primeros caracteres ya se han tecleado.
- Prediccion en texto intermedio (mid-text): lee el texto situado despues del cursor para predecir la siguiente unidad.
- Prediccion de caracteres sueltos cuando se solicita (chino, chino tradicional y japones).
- Clasificacion de texto (pipeline text-classification) sobre las entradas de seleccion de palabra.
- Soporte multilingue para chino, ingles, japones, coreano, vietnamita y cantonés.
- No dispone de tool calling, function calling ni capacidades de agente o razonamiento multi-paso: es un modelo especializado en IME.

## Casos de uso

- Teclado predictivo en movil: el modelo puntua candidatos y predice la siguiente palabra en tiempo real con 128 tokens de contexto, lo que permite integrarlo en un IME de Android o iOS con consumo de memoria contenido (32 MB de tabla mas pesos cuantizados).
- Entrada de chino simplificado y tradicional con multiples esquemas: pinyin, zhuyin, jyutping, cangjie y Quick se benefician de la seleccion de palabra por candidato y de la composicion de frases largas.
- Teclado japones: composicion de frases completas y prediccion de siguiente palabra, con mejora del 14,0% frente al 10,9% del modelo anterior en el conjunto de siguiente palabra.
- Entrada de vietnamita: el vocabulario reducido baja la tasa de tokens desconocidos del 3,3% al 0,3%, lo que mejora la seleccion de palabras con mayusculas y diacriticos (`Việt`, `Hà`, `Nguyễn`).
- Prediccion en texto intermedio: en editores donde el cursor esta en medio de una frase, el modelo lee el texto posterior para sugerir la unidad siguiente, util en correccion y edicion de documentos.
- Completado de palabras a medio teclear: sugiere la palabra completa a partir de los primeros caracteres o piezas, reduciendo pulsaciones en los seis idiomas.
- Despliegue en dispositivos de bajos recursos: el grafo ONNX int8 (115 MB) o slim (91 MB) puede ejecutarse en CPU sin GPU, lo que encaja en teclados de escritorio y moviles.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan con el modelo preview-1114 (PyTorch, tabla PQ16). No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Tarea | Flash-E73M | Preview-1114 |
|---|---|---|
| Word choice neutro v2 | 93,78% | 93,46% |
| Word choice neutro v3 | 93,67% | 93,58% |
| Word choice neutro v4 | 91,70% | 90,78% |
| Word choice neutro v5 | 73,43% | 72,32% |
| Chino simplificado, entrada larga | 84,5% | 83,0% |
| Ingles, conjunto 1 | 89,3% | 89,9% |
| Ingles, texto web | 87,1% | 87,3% |
| Ingles, completado | 85,8% | 86,1% |
| Zhuyin (bopomofo_tw) | 91,5% | 92,0% |
| Siguiente palabra, chino simplificado (palabra del texto primero) | 14,3% | 12,5% |
| Siguiente palabra, japones | 14,0% | 10,9% |
| Siguiente palabra, vietnamita | 19,3% | 14,1% |
| Texto intermedio, chino simplificado | 20,2% | 3,5% |
| Caracteres sueltos, chino simplificado | 30,4% | 2,8% |

## Requisitos de hardware

- VRAM estimada: el modelo esta pensado para inferencia en CPU; el grafo ONNX int8 ocupa 115 MB y el slim 91 MB, de los cuales 32 MB son la tabla n-grama. En GPU, la huella es inferior a 1 GB en cualquier cuantizacion.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) puede ejecutarlo con holgura; en servidor, A100 o H100 no aportan ventaja significativa por el tamano reducido.
- Cabe en cualquier GPU consumer y en dispositivos moviles; el factor limitante es la memoria RAM/almacenamiento, no la VRAM.
- Opciones de despliegue: ONNX Runtime (grafo `laya.one.next.w8.onnx` o `laya.one.next.slim.onnx`), referencia en Rust con candle 0.11, y carga de `model.safetensors` con cuantizacion Q8_0 al cargar. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card indica que el coste por fila es el del modelo 1114 mas las consultas a la tabla y dos proyecciones pequenas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Zhiyi Flash-E73M | 73 M efectivos + 128 M tabla (~201 M) | 128 tokens | zh, en, ja, ko, vi, yue | Apache 2.0 | IME multilingue con memoria n-grama |
| Zhiyi Flash preview-1114 | ~94 MB de pesos | 128 tokens | zh, en, ja, ko, vi, yue | Apache 2.0 | IME multilingue (predecesor) |
| jhu-clsp/mmBERT-small | Modelo base, ~100 M | No disponible | Multilingue | No disponible en esta ficha | Encoder multilingue general |

No se dispone de datos de benchmarks de modelos competidores de IME en la informacion proporcionada para una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Modelo especializado en IME: no es un modelo generativo general ni sirve para razonamiento, codigo o conversacion abierta.
- Ventana de contexto limitada a 128 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Ligera perdida de precision frente a 1114 en algunos conjuntos: ingles (hasta 0,6 puntos), zhuyin (0,5 puntos), japones de frase completa y coreano; y en posiciones chinas cuyo siguiente elemento es una palabra de dos o mas caracteres cuando se permiten caracteres sueltos (12,2% frente a 14,2%).
- El aumento de tamano (115 MB frente a 94 MB en int8) puede ser relevante en dispositivos con almacenamiento muy limitado.
- Riesgo de alucinacion en las predicciones: al ser un modelo probabilistico de siguiente unidad, puede sugerir palabras o caracteres incorrectos en contextos ambiguos.
- No se detallan sesgos conocidos en la informacion disponible; al entrenarse sobre texto de seis idiomas, puede heredar sesgos de esos corpus.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base mmBERT-small antes de redistribuir.
- La model card indica que Zhiyi IME no utiliza aun este modelo (es un preview); su integracion en produccion no esta confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release del predecesor preview-1114: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-flash-next-preview-1114
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
