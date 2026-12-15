# zhiyi-ime/zhiyi-ml-pumpkin-E92M

## Resumen

Zhiyi pumpkin-E92M (ml-pumpkin-1214) es un modelo multilingue de metodo de entrada (IME) desarrollado por zhiyi-ime, disenado para resolver tres tareas propias de un teclado predictivo: seleccion de candidatos (word choice), composicion de frases a partir de silabas tecleadas y prediccion de la siguiente palabra o signo de puntuacion. Se apoya en jhu-clsp/mmBERT-small como modelo base, con 16 capas de encoder ModernBERT de anchura 384 y un tokenizador de 100.000 tokens, y lee 256 tokens de contexto.

El modelo combina un encoder con una tabla de memoria de n-gramas compartida (2.000.003 filas por 64 valores, almacenada con product quantization en 32 MB) y un decoder de 8 capas: 4 con self-attention y 4 ligeras con cosine cross-attention. El nombre E92M indica unos 92 millones de parametros efectivos en la red que se ejecuta, mas 128 millones de valores de tabla de n-gramas que solo se consultan, sumando unos 220 millones en total. Los pesos completos declarados en el Hub son 124.022.665 parametros y el repositorio ocupa 1,6 GB.

Es relevante porque sustituye a ml-pumpkin-1202 con mejoras medibles en composicion (por ejemplo, pinyin tradicional del 49,4% al 56,1% de frases completas correctas) y anade prediccion de puntuacion como unidad independiente. Se publica en un unico archivo ONNX y con licencia Apache 2.0, lo que facilita su integracion en motores de IME en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (16 capas, anchura 384) + tabla de n-gramas con product quantization + decoder de 8 capas (4 con self-attention, 4 ligeras con cosine cross-attention) |
| Parametros totales | 124.022.665 (pesos completos en metadatos del Hub); ~220 M incluyendo la tabla de n-gramas |
| Parametros activos | ~92 M efectivos (E92M) |
| Longitud de contexto | 256 tokens para word choice; 282 tokens para composicion |
| Tipos de cuantizacion | Q8_0 (int8, 136 MB), version slim (111 MB), tabla de n-gramas en PQ16 |
| Idiomas soportados | zh, en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (F16, cuantizable a Q8_0 al cargar) y ONNX |

## Arquitectura y entrenamiento

El modelo es un hibrido encoder-decoder sobre ModernBERT. El encoder procesa hasta 256 tokens de contexto con 16 capas de anchura 384, usando el tokenizador de mmBERT-small con 100.000 tokens retenidos. Una tabla de memoria de n-gramas compartida (2.000.003 filas x 64, en product quantization de 32 MB) se consulta mediante hashing en cada posicion, con pocas filas por posicion y casi sin coste computacional. El decoder tiene 8 capas: las 4 primeras con self-attention y las 4 ultimas sin self-attention, que leen contexto y tabla mediante cosine cross-attention (q y k normalizados, temperatura aprendida por cabeza, limitada a 100) mas un bloque feed-forward.

En composicion, el decoder parte de su propio vector de composicion, lee las silabas tecleadas a traves del encoder y escribe la frase token a token (un caracter por silaba tecleada; en japones, por kana). Genera 8 frases con beam 8 y el mismo decoder, leido como modelo de lenguaje, las reordena; las dos puntuaciones se suman. El modelo se reentreno desde los pesos de 1202 sobre los datos de 1202. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Seleccion de palabras (word choice): puntua candidatos en chino simplificado, ingles, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japones, coreano y vietnamita.
- Composicion de frases: convierte entradas largas en frases escritas por el decoder, un caracter por silaba (kana en japones), en chino simplificado, chino tradicional y japones.
- Prediccion de siguientes palabras en los seis idiomas, incluyendo completado de palabra, prediccion a mitad de texto (leyendo el texto posterior al cursor) y caracteres sueltos.
- Prediccion de signos de puntuacion como unidad propia (por ejemplo, coma, punto, signo de exclamacion).
- Listas de palabras en chino y japones de dos o mas caracteres mediante el vector de inicio `dec_word`.
- Capacidad multilingue con etiquetas de idioma y mascaras por idioma (`allow_*`, `first_*`, `cont_*`) definidas en `next_rows.json`.

## Casos de uso

- Metodos de entrada en escritorio y movil: integrar el archivo ONNX en un motor de IME para ofrecer seleccion de candidatos y composicion en chino, japones, coreano y vietnamita con un unico modelo.
- Teclados de pinyin y Zhuyin para chino tradicional: el decoder compone frases completas (56,1% correctas en pinyin tradicional y 79,8% en Zhuyin en los conjuntos de prueba), lo que reduce la interaccion manual del usuario.
- Teclados de Jyutping para cantonés: composicion de frases con un 51,2% de acierto completo, util en comunidades de habla yue.
- Prediccion de siguiente palabra en chat y correo: completado de palabra y prediccion a mitad de texto en los seis idiomas (por ejemplo, 38,2% en vietnamita a mitad de texto).
- Autocompletado de puntuacion: sugerir comas, puntos y signos de exclamacion como siguiente unidad (62,2% en ingles y 68,7% en coreano como primera opcion), integrable en editores de texto.
- Investigacion en modelos de IME: el modelo y su configuracion detallada (`config.json`, `next_rows.json`) permiten reproducir experimentos de word choice, composicion y next-word prediction en entornos multilingues.
- Evaluacion de tecnicas de memoria de n-gramas: la tabla compartida con product quantization y la cosine cross-attention son componentes reutilizables para estudiar eficiencia en modelos pequenos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (comparados con ml-pumpkin-1202 y, en composicion, con Flash 1213):

| Tarea | Conjunto | pumpkin 1214 | Referencia |
|---|---|---|---|
| Composicion (frases completas correctas) | Pinyin tradicional | 56,1% | 49,4% (1202) |
| Composicion (frases completas correctas) | Zhuyin | 79,8% | 76,2% (1202) |
| Composicion (frases completas correctas) | Jyutping | 51,2% | 43,0% (1202) |
| Composicion (frases completas correctas) | Japones kana | 77,8% | 71,4% (1202) |
| Composicion (conjuntos neutrales) | Simplificado web / chat | 58,6% / 46,5% | 47,9% / 41,6% (1202); 55,5% / 44,6% (Flash 1213) |
| Word choice (conjuntos neutrales v2-v5) | — | 94,97 / 94,53 / 91,92 / 76,88% | 94,90 / 94,22 / 92,03 / 76,48% (1202) |
| Word choice (primeras letras) | Vietnamita | 76,7% | 75,6% (1202) |
| Next word (primera opcion) | Chino simplificado | 15,6% | 14,9% (1202) |
| Next word (completado) | Coreano | 31,4% | 27,5% (1202) |
| Next word (mitad de texto) | Vietnamita | 38,2% | 36,4% (1202) |
| Next word (completado, primera opcion) | Ingles | 27,9% | 29,5% (1202) |
| Next word (top 5) | Japones | 75,2% | 76,5% (1202) |
| Puntuacion (primera opcion) | Chino simplificado / Ingles / Coreano | 39,2% / 62,2% / 68,7% | — |
| Puntuacion (top 5) | Rango general | 71-89% | — |

Coste computacional en composicion: 23,7 mil millones de multiplicaciones-sumas por fila web (8,1 escribiendo las 8 frases y 15,6 reordenandolas), frente a 7,6 mil millones de 1202 y 11,2 mil millones de Flash 1213.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ONNX int8 ocupa 136 MB (version slim 111 MB); los pesos completos en safetensors son 220 MB y la tabla de n-gramas 32 MB, por lo que la huella en memoria es inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: no se especifican; por tamano, cabe en cualquier GPU consumer con al menos 1-2 GB de VRAM libre (por ejemplo, GTX 1650, RTX 3060 o superiores) y tambien en CPU.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo.
- Opciones de despliegue: ONNX Runtime (formato principal), conversiones a llama.cpp/Ollama no documentadas en la informacion disponible; vLLM y TGI no estan indicados.
- Latencia y throughput estimados: no disponibles; el autor solo reporta el coste en multiplicaciones-sumas por fila web (23,7 mil millones en composicion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Composicion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi pumpkin-E92M (1214) | ~92 M efectivos; ~220 M con tabla | 256 / 282 tokens | 58,6% / 46,5% (neutral web/chat) | Apache 2.0 | ONNX, safetensors |
| Zhiyi ml-pumpkin-1202 | ~92 M efectivos (misma familia) | 256 tokens | 47,9% / 41,6% (neutral web/chat) | Apache 2.0 | Historial del repositorio |
| Zhiyi Flash 1213 (E73M) | ~73 M efectivos | mitad de contexto que 1214 | 55,5% / 44,6% (neutral web/chat) | Apache 2.0 | ONNX |
| jhu-clsp/mmBERT-small | Modelo base | no disponible | no aplica (no es IME) | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- La prediccion de puntuacion no aplica penalizacion: el motor de IME debe ponderar los signos frente a palabras segun su criterio.
- Dos conjuntos empeoran respecto a 1202: completado de palabras en ingles (27,9% frente a 29,5% como primera opcion) y completado en japones en top 5 (75,2% frente a 76,5%).
- El coste computacional de composicion se triplica respecto a 1202 (23,7 mil millones de multiplicaciones-sumas frente a 7,6 mil millones), lo que puede afectar a dispositivos de baja potencia.
- Zhiyi IME no usa todavia este modelo porque su motor no puede ejecutar las capas ligeras del decoder; es una vista previa.
- Riesgo de alucinacion en la generacion de frases por el decoder: la composicion puede producir frases gramaticalmente validas pero incorrectas respecto a la intencion del usuario.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y aviso de cambios; no se indican restricciones adicionales.
- Caveats de produccion: el modelo depende de configuracion externa (`config.json`, `next_rows.json`) para mascaras de idioma, filas de puntuacion y filas de composicion; su integracion requiere respetar esos ficheros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-E92M
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Modelo relacionado (Flash 1213): https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
