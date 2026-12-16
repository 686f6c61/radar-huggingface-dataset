# zhiyi-ime/zhiyi-ml-pumpkin-0.2B

## Resumen

Zhiyi ml-pumpkin-0.2B (nombre interno pumpkin-E92M, compilación ml-pumpkin-1214) es un modelo especializado en métodos de entrada (IME) multilingüe desarrollado por zhiyi-ime. No es un modelo de chat generalista: es un clasificador y generador de secuencias pensado para integrarse en un motor de teclado predictivo, donde puntúa candidatos de palabra, compone frases a partir de sílabas tecleadas y predice la siguiente unidad de texto.

Se construye sobre el encoder jhu-clsp/mmBERT-small, con 16 capas ModernBERT de anchura 384 y un vocabulario reducido a 100.000 tokens, al que se añade una tabla de memoria de n-gramas compartida y con hash (2.000.003 filas × 64, almacenada como cuantización de producto de 32 MB) y un decoder de 8 capas: 4 con self-attention y 4 capas ligeras con cross-attention coseno y bloque feed-forward. El conjunto pesa unos 124 millones de parámetros en el Hub, con un tamaño de repositorio de 1,6 GB (incluye safetensors y ONNX).

Su relevancia actual radica en que cubre seis idiomas y múltiples esquemas de entrada (pinyin, zhuyin, jyutping, cangjie, japonés, coreano y vietnamita) en un único archivo ONNX, con una ventana de contexto de 256 tokens para selección de palabra y 282 para composición, lo que permite despliegue en dispositivo con latencia baja sin depender de modelos generativos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (16 capas, anchura 384) + tabla de memoria de n-gramas con hash (2.000.003 × 64, cuantización de producto) + decoder de 8 capas (4 con self-attention, 4 ligeras con cross-attention coseno) |
| Parametros totales | 124.022.665 (metadatos del Hub); ~220 M contando la tabla de n-gramas; ~92 M efectivos (E92M) |
| Parametros activos | No es MoE. El autor denomina "efectivos" a los ~92 M que se ejecutan, ya que la tabla de n-gramas solo se consulta |
| Longitud de contexto | 256 tokens para selección de palabra; 282 tokens para composición (`choice_context_tokens`, `composition_context_tokens`) |
| Tipos de cuantizacion | Q8_0 al cargar (matrices F16 cuantizadas); tabla de n-gramas en códigos PQ16 + codebooks; variantes int8 (136 MB) y slim (111 MB) |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 220 MB) y ONNX (un único archivo) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small como encoder, con 16 capas de tipo ModernBERT y anchura 384, conservando 100.000 tokens del tokenizador original. Sobre el encoder se añade una tabla de memoria de n-gramas compartida y con hash de 2.000.003 filas de 64 valores, almacenada mediante cuantización de producto (32 MB), que se consulta en unas pocas filas por posición con coste de cómputo mínimo. El decoder tiene 8 capas: las cuatro primeras usan self-attention convencional y las cuatro restantes son capas ligeras sin self-attention, con cross-attention coseno (q y k normalizados, temperatura aprendida por cabeza, limitada a 100) y un bloque feed-forward. Todo el grafo se exporta en un único archivo ONNX, lo que facilita la integración en motores de IME.

El entrenamiento parte de los pesos de ml-pumpkin-1202 y se reentrena sobre los mismos datos. La innovación principal respecto a 1202 es la composición generada por el decoder: este arranca desde su propio vector de composición, lee las sílabas tecleadas a través del encoder y escribe la frase token a token (un carácter por sílaba, o un kana en japonés); genera 8 hipótesis con beam 8 y luego el mismo decoder, leído como modelo de lenguaje con un tercer vector de inicio y su propio sesgo de salida, las reordena. También se añade la predicción de signos de puntuación como unidad completa y un vector de inicio para listas de palabras (`dec_word`). El coste de cómputo de composición es de 23,7 millardos de multiplicaciones-suma por fila web (8,1 para escribir las 8 frases y 15,6 para reordenarlas), frente a 7,6 de 1202 y 11,2 de Flash 1213.

## Capacidades

- Selección de palabra (word choice): puntúa un candidato por palabra en chino simplificado, inglés, chino tradicional (pinyin, zhuyin, jyutping, cangjie, Quick), japonés, coreano y vietnamita.
- Composición de frases: convierte una entrada larga en una frase generada token a token, un carácter por sílaba tecleada (un kana por unidad en japonés), en chino simplificado, chino tradicional y japonés.
- Predicción de siguientes palabras: completa palabras tras confirmar una, a mitad de texto (leyendo también el texto posterior al cursor), con caracteres individuales cuando se solicita.
- Predicción de puntuación: puede emitir marcas como `，`, `。`, `！`, `.`, `,` y el resto de signos de cada idioma como unidad propia.
- Soporte multilingüe en seis idiomas (zh, en, ja, ko, vi, yue) con máscaras específicas por idioma en `next_rows.json`.
- Reordenación tipo modelo de lenguaje: el propio decoder puntúa sus hipótesis de composición.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido: es un modelo de clasificación y generación restringida a tareas de IME.

## Casos de uso

- Motor de teclado predictivo en escritorio y móvil: el modelo puntúa candidatos de palabra para pinyin, zhuyin, jyutping, cangjie y japonés en un único archivo ONNX, lo que permite sustituir varios modelos específicos por uno solo con contexto de 256 tokens.
- Composición de frases largas en chino y japonés: cuando el usuario teclea una secuencia de sílabas sin confirmar, el decoder genera 8 hipótesis de frase completa y las reordena como modelo de lenguaje; en los conjuntos de prueba del autor la precisión de frase completa es del 56,1 % en pinyin tradicional, 79,8 % en zhuyin, 51,2 % en jyutping y 77,8 % en kana japonés.
- Autocompletado de siguiente palabra en aplicaciones de mensajería: tras confirmar una palabra, el modelo propone la siguiente unidad en los seis idiomas soportados, con un 15,6 % de acierto en primera posición en chino simplificado y un 31,4 % en finalización coreana.
- Inserción automática de puntuación: el modelo puede emitir el signo correcto como siguiente unidad en el 39,2 % de los casos en chino simplificado, 62,2 % en inglés y 68,7 % en coreano, y situarlo en el top 5 entre el 71 % y el 89 % de las veces, lo que permite a un IME decidir si insertar el signo o ponderarlo frente a palabras.
- Teclado vietnamita con predicción a mitad de texto: con un 76,7 % de acierto en primeras letras y un 38,2 % en predicción a mitad de texto, resulta adecuado para idiomas con marcadores de tono y alta ambigüedad de prefijos.
- Despliegue en dispositivo con recursos limitados: al exportarse como un único ONNX y disponer de variantes int8 (136 MB) y slim (111 MB), puede ejecutarse en portátiles y dispositivos móviles sin GPU dedicada.
- Integración en editores y terminales con IME personalizado: el modelo expone puntuaciones por candidato y predicciones de siguiente unidad, de modo que un motor propio puede aplicar sus propias penalizaciones y reglas de presentación.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (comparados con ml-pumpkin-1202 y, en composición, con Flash 1213):

| Tarea / conjunto | pumpkin-1214 | Referencia |
|---|---|---|
| Composición, pinyin tradicional (frase completa) | 56,1 % | 49,4 % (1202) |
| Composición, zhuyin (frase completa) | 79,8 % | 76,2 % (1202) |
| Composición, jyutping (frase completa) | 51,2 % | 43,0 % (1202) |
| Composición, kana japonés (frase completa) | 77,8 % | 71,4 % (1202) |
| Composición neutra, simplificado (web / chat) | 58,6 / 46,5 % | 47,9 / 41,6 % (1202); 55,5 / 44,6 % (Flash 1213) |
| Selección de palabra, conjuntos neutros v2-v5 | 94,97 / 94,53 / 91,92 / 76,88 % | 94,90 / 94,22 / 92,03 / 76,48 % (1202) |
| Primeras letras en vietnamita | 76,7 % | 75,6 % (1202) |
| Siguiente palabra, chino simplificado (primera) | 15,6 % | 14,9 % (1202) |
| Finalización coreana | 31,4 % | 27,5 % (1202) |
| Predicción a mitad de texto en vietnamita | 38,2 % | 36,4 % (1202) |
| Finalización de palabra en inglés (primera) | 27,9 % | 29,5 % (1202) |
| Finalización en japonés (top 5) | 75,2 % | 76,5 % (1202) |
| Puntuación, primera posición (zh simplificado / en / ko) | 39,2 / 62,2 / 68,7 % | no disponible |
| Puntuación, top 5 | 71-89 % | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo safetensors pesa 220 MB y se cuantiza a Q8_0 al cargar; las variantes int8 (136 MB) y slim (111 MB) reducen aún más el consumo. La tabla de n-gramas ocupa 32 MB en cuantización de producto.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con 1-2 GB de memoria libre es suficiente, incluidas RTX 3050, RTX 4060 o iGPU modernas.
- Cabe en GPU de consumo y en CPU: el modelo está pensado para ejecutarse en dispositivo; el autor indica que el motor de Zhiyi IME todavía no ejecuta las capas ligeras del decoder, por lo que la composición no está integrada en producción en ese motor.
- Opciones de despliegue: ONNX Runtime (formato principal, un único archivo), carga de safetensors con cuantización Q8_0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor informa del coste computacional por fila web: 23,7 millardos de multiplicaciones-suma para composición (8,1 escribiendo las 8 frases, 15,6 reordenándolas), frente a 7,6 de 1202 y 11,2 de Flash 1213.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-ml-pumpkin-0.2B (1214) | 124 M (220 M con tabla de n-gramas; ~92 M efectivos) | 256 / 282 tokens | IME multilingüe: selección, composición, siguiente palabra, puntuación | Apache 2.0 | Hugging Face (ONNX + safetensors) |
| zhiyi-ml-pumpkin-1202 | No disponible en la información | No disponible | IME multilingüe | Apache 2.0 | Historial del mismo repositorio |
| zhiyi-ml-flash-E73M (Flash 1213) | ~73 M efectivos | Menor que pumpkin (el autor indica la mitad de contexto) | IME multilingüe | Apache 2.0 | Hugging Face (`zhiyi-ime/zhiyi-ml-flash-E73M`) |
| jhu-clsp/mmBERT-small | No disponible en la información | No disponible | Encoder multilingüe base | No disponible | Hugging Face (modelo base) |

El autor indica que pumpkin-1214 supera a Flash 1213 en todos los conjuntos de composición neutra (58,6 / 46,5 % frente a 55,5 / 44,6 %), a costa de mayor cómputo (23,7 frente a 11,2 millardos de multiplicaciones-suma por fila web).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado para IME, los sesgos lingüísticos dependerán de la composición de los datos de entrenamiento, no detallada.
- Riesgo de alucinación: la composición genera frases completas a partir de sílabas y puede producir caracteres o palabras no deseados; el autor reporta precisiones de frase completa entre el 51,2 % y el 79,8 % según el esquema, lo que implica un porcentaje significativo de composiciones incorrectas.
- Limitaciones de contexto e idioma: ventana de 256 tokens para selección y 282 para composición; el vocabulario se recorta a 100.000 tokens de mmBERT-small, lo que puede afectar a idiomas o dominios poco representados. Solo cubre seis idiomas y los esquemas de entrada listados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de cambios; el modelo base jhu-clsp/mmBERT-small tiene su propia licencia, no detallada en la información disponible.
- Caveats para producción: el motor de Zhiyi IME todavía no ejecuta las capas ligeras del decoder, por lo que la composición no está operativa en ese cliente; el coste de cómputo de composición es 3 veces mayor que en 1202; dos conjuntos empeoran respecto a 1202 (finalización de palabra en inglés, 27,9 % frente a 29,5 %, y finalización en japonés top 5, 75,2 % frente a 76,5 %); las puntuaciones de puntuación se ofrecen sin penalización, por lo que el IME debe ponderarlas; el modelo no es un asistente conversacional ni soporta tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-0.2B
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Modelo relacionado Flash 1213: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
