# zhiyi-ime/zhiyi-ml-pumpkin

## Resumen

Zhiyi pumpkin-E92M (ml-pumpkin-1214) es un modelo multilingüe de método de entrada (IME) desarrollado por zhiyi-ime, diseñado para asistir en la escritura en chino simplificado, chino tradicional, inglés, japonés, coreano, vietnamita y cantonés. Se construye sobre el encoder jhu-clsp/mmBERT-small y resuelve tres tareas concretas: elección de palabra (word choice) entre candidatos de entrada, composición de frases largas mediante un decoder generativo con re-ranking por haz, y predicción de siguiente palabra y puntuación.

El modelo combina 16 capas de encoder de tipo ModernBERT con anchura 384, una tabla de memoria de n-gramas con hash compartida (2.000.003 filas × 64, almacenada como cuantización de producto) y un decoder de 8 capas (4 con self-attention y 4 ligeras con cross-attention coseno). El conjunto suma unos 220 M de parámetros totales, de los cuales unos 92 M son efectivos en cómputo (E92M), con 256 tokens de contexto para elección y 282 para composición.

Su relevancia actual radica en que demuestra que un modelo compacto (136 MB en int8) puede superar a versiones anteriores en composición de frases (por ejemplo, 56,1% en pinyin tradicional frente a 49,4%) manteniendo el coste de inferencia bajo para su despliegue en métodos de entrada de escritorio y móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (16 capas, anchura 384) + decoder de 8 capas (4 con self-attention, 4 ligeras con cross-attention coseno) |
| Parametros totales | 124.022.665 (metadatos Hub); ~220 M incluyendo tabla de n-gramas (92 M efectivos) |
| Parametros activos | No es MoE; ~92 M efectivos en cómputo (E92M) |
| Longitud de contexto | 256 tokens (elección), 282 tokens (composición) |
| Tipos de cuantizacion | Q8_0 (int8), PQ16 para la tabla de n-gramas; pesos F16 en safetensors |
| Idiomas soportados | zh, en, ja, ko, vi, yue (chino simplificado y tradicional) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (220 MB), ONNX (un único archivo), int8 (136 MB), slim (111 MB) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small como base del encoder, del que conserva 100.000 tokens del tokenizador. Sobre ese encoder de 16 capas se añade una tabla de memoria de n-gramas con hash compartida (2.000.003 filas × 64 valores, cuantizada con product quantization en 32 MB) que se consulta por posición con apenas cómputo. El decoder de 8 capas tiene una primera mitad con self-attention y una segunda mitad (capas 5-8) sin self-attention, que opera mediante cross-attention coseno (q y k normalizados, temperatura aprendida por cabeza con tope de 100) más un bloque feed-forward.

El entrenamiento se realizó partiendo de los pesos de la versión anterior (ml-pumpkin-1202) sobre los mismos datos. La innovación principal es la composición generativa: el decoder parte de un vector de composición propio, lee las sílabas tecleadas a través del encoder y escribe la frase token a token; después el mismo decoder, leído como modelo de lenguaje, re-puntúa las 8 frases generadas (beam 8) y suma ambas puntuaciones. La puntuación se predice como unidad propia sin penalización, para que el IME pueda ponderarla frente a palabras.

## Capacidades

- Elección de palabra (word choice): una puntuación por candidato en chino simplificado, inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japonés, coreano y vietnamita.
- Composición de frases largas: el decoder escribe una frase token a token, un carácter por sílaba tecleada (en japonés, por kana), en chino simplificado, tradicional y japonés.
- Re-ranking por haz: genera 8 frases candidatas y las re-puntúa como modelo de lenguaje.
- Predicción de siguiente palabra en los seis idiomas: tras confirmar una palabra, para completar palabra, a mitad de texto (lee el texto tras el cursor), caracteres sueltos y listas de palabras (dec_word).
- Predicción de puntuación: `，` `。` `！` `.` `,` y el resto de marcas de cada idioma como unidad propia.
- Clasificación de texto (pipeline text-classification).
- Capacidades multilingües en zh, en, ja, ko, vi y yue.
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Integración en métodos de entrada (IME) de escritorio y móviles: el modelo puntúa candidatos de pinyin, Zhuyin, Jyutping, Cangjie y Quick en chino simplificado y tradicional, y en japonés, coreano y vietnamita, con inferencia en ONNX y huella de 111-136 MB.
- Composición asistida de frases en chino y japonés: cuando el usuario teclea una secuencia larga de sílabas, el decoder genera 8 frases candidatas y las re-puntúa para ofrecer la más probable, con ganancias frente a la versión anterior (56,1% en pinyin tradicional, 79,8% en Zhuyin).
- Autocompletado de siguiente palabra en aplicaciones de escritura: tras confirmar una palabra, el modelo predice la siguiente unidad léxica en los seis idiomas, incluyendo la lectura del texto posterior al cursor a mitad de frase.
- Predicción de puntuación en tiempo real: el IME puede ofrecer la marca de puntuación correcta como primera opción en un 39-69% de los casos (chino simplificado 39,2%, inglés 62,2%, coreano 68,7%).
- Aplicaciones de accesibilidad y ayuda a la escritura: usuarios con dificultades motoras o de tecleo se benefician de la composición automática de frases a partir de sílabas aisladas.
- Corrección y desambiguación de candidatos en teclados de terceros: la puntuación por candidato permite ordenar listas de selección en teclados personalizados que integren el modelo vía ONNX Runtime.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparados con versiones anteriores del mismo autor):

| Conjunto / Tarea | ml-pumpkin-1214 | ml-pumpkin-1202 | Flash 1213 |
|---|---|---|---|
| Composición pinyin tradicional (frases correctas) | 56,1% | 49,4% | no disponible |
| Composición Zhuyin | 79,8% | 76,2% | no disponible |
| Composición Jyutping | 51,2% | 43,0% | no disponible |
| Composición kana japonés | 77,8% | 71,4% | no disponible |
| Composición neutral simplificado (web / chat) | 58,6 / 46,5% | 47,9 / 41,6% | 55,5 / 44,6% |
| Word choice neutral v2-v5 | 94,97 / 94,53 / 91,92 / 76,88% | 94,90 / 94,22 / 92,03 / 76,48% | no disponible |
| Primeras letras vietnamitas | 76,7% | 75,6% | no disponible |
| Siguiente palabra chino simplificado (primera) | 15,6% | 14,9% | no disponible |
| Completado coreano | 31,4% | 27,5% | no disponible |
| Mitad de texto vietnamita | 38,2% | 36,4% | no disponible |
| Completado inglés (primera) | 27,9% | 29,5% | no disponible |
| Completado japonés top-5 | 75,2% | 76,5% | no disponible |
| Puntuación primera opción (zh simplificado / en / ko) | 39,2% / 62,2% / 68,7% | no disponible | no disponible |
| Puntuación top-5 | 71-89% | no disponible | no disponible |

Coste de cómputo por fila web: 23,7 miles de millones de multiply-adds (8,1 escribiendo las 8 frases y 15,6 re-puntuándolas), frente a 7,6 de 1202 y 11,2 de Flash 1213.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 220 MB en F16, 136 MB en int8 y 111 MB en versión slim, más el estado de ejecución.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU sin problema dado el tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (RTX 4090, RTX 3060, iGPU) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (formato principal), llama.cpp si se convierte, y despliegue nativo en aplicaciones de IME. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el coste de cómputo por fila web es de 23,7 miles de millones de multiply-adds.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi pumpkin-E92M (1214) | ~220 M (~92 M efectivos) | 256 / 282 tokens | IME: word choice, composición, next word | Apache 2.0 | Hugging Face (ONNX, safetensors) |
| Zhiyi ml-pumpkin-1202 | no disponible | no disponible | IME (versión anterior) | Apache 2.0 | Hugging Face (historial) |
| Zhiyi Flash 1213 (E73M) | ~73 M efectivos | no disponible | IME (modelo hermano) | Apache 2.0 | Hugging Face |
| jhu-clsp/mmBERT-small | ~124 M | no disponible | Encoder multilingüe base | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: al ser un modelo de clasificación y generación restringida a vocabulario de IME, el riesgo se limita a candidatos incorrectos; la composición generativa puede producir frases gramaticalmente válidas pero no deseadas.
- Limitaciones de contexto: 256 tokens para elección y 282 para composición; no apto para contextos largos.
- Limitaciones de idioma: cubre zh, en, ja, ko, vi y yue; no hay soporte documentado para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no se documentan restricciones adicionales.
- Caveats para producción: la versión 1214 no está integrada en el motor de Zhiyi IME (su motor aún no ejecuta las capas ligeras del decoder). El coste de cómputo en composición es 23,7 miles de millones de multiply-adds por fila web, tres veces el de 1202. Dos conjuntos empeoran respecto a 1202: completado de palabras en inglés (27,9% frente a 29,5%) y completado japonés top-5 (75,2% frente a 76,5%).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Modelo hermano Flash 1213: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
