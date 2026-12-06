# zhiyi-ime/zhiyi-ml-pumpkin

## Resumen

Zhiyi pumpkin (E88M) es un modelo de clasificación de texto especializado en motores de entrada (IME, *input method editor*) multilingüe, desarrollado por el proyecto Zhiyi IME. No es un modelo generativo de propósito general: su función es puntuar candidatos de palabras, componer texto a partir de sílabas tecleadas y predecir la siguiente palabra en seis idiomas (chino simplificado y tradicional, inglés, japonés, coreano, vietnamita y cantonés). Está construido sobre mmBERT-small de JHU-CLSP y se distribuye como un único grafo ONNX optimizado para inferencia en el dispositivo.

La arquitectura combina un codificador de 16 capas ModernBERT de anchura 384 que procesa 256 tokens de contexto, una tabla de memoria de n-gramas compartida y con *hashing* (2.000.003 filas × 64, almacenada como cuantización de producto, 32 MB) y un decodificador de 4 capas para predicción de siguiente palabra. El autor distingue entre parámetros efectivos (~88 M, la red que se ejecuta) y parámetros totales (~216 M, incluyendo la tabla de n-gramas que solo se consulta). El modelo base es `jhu-clsp/mmBERT-small` y la licencia es Apache 2.0.

Es relevante porque aborda un problema práctico poco cubierto por los LLM generales: la latencia y precisión de la selección de candidatos y la predicción de siguiente palabra en teclados multilingües, con un tamaño (131 MB en w8, 106 MB en versión *slim*) que permite ejecución local. Sustituye a ML-pumpkin-1103 en el repositorio y toma la estructura de su hermano menor Flash (E73M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ModernBERT (16 capas, anchura 384) + tabla de memoria de n-gramas con hashing + decodificador de 4 capas para siguiente palabra |
| Parametros totales | 120.315.196 (safetensors); ~216 M contando la tabla de n-gramas (2.000.003 × 64) |
| Parametros activos | ~88 M efectivos (red que se ejecuta en inferencia) |
| Longitud de contexto | 256 tokens (word choice); 282 tokens (composición, incluyendo prefijo) |
| Tipos de cuantizacion | Q8_0 (al cargar desde F16), PQ16 para la tabla de n-gramas, ONNX int8 |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), referencia en Rust (candle 0.11) |

## Arquitectura y entrenamiento

El modelo es un codificador transformer tipo ModernBERT de 16 capas y anchura 384, con el tokenizador de mmBERT-small (vocabulario Gemma de 256.000 tokens, del que se conservan 100.000 filas mediante `vocab_remap`). Las 16 capas se extrajeron de un modelo de 22 capas de la misma familia (capas 0-4, 6, 8, 9, 11, 13, 14, 16 y 18-21) y se reentrenaron para selección de palabras y composición con contextos de hasta 256 tokens. El codificador añade a su entrada las filas de bigramas/trigramas de cada token y las filas de cada sílaba tecleada, todo desde una tabla de memoria compartida con hashing; el decodificador de siguiente palabra lee cuatro filas alrededor del cursor como memoria adicional.

El entrenamiento cubre tres tareas: puntuación de candidatos (una puntuación por candidato), composición (un carácter por sílaba tecleada, mediante `char_logits`) y predicción de siguiente palabra (incluyendo predicción en mitad del texto y de caracteres sueltos). La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo RLHF/DPO. La innovación destacable es la tabla de n-gramas con hashing almacenada como cuantización de producto (32 MB) que se consulta con muy poco coste computacional, junto con la integración de las tres tareas en un único grafo ONNX.

## Capacidades

- Selección de palabras (*word choice*): una puntuación por candidato en chino simplificado, inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japonés, coreano y vietnamita.
- Composición: escritura de entrada larga como frase, un carácter por sílaba tecleada (`char_logits`), en chino simplificado, tradicional y japonés.
- Predicción de siguiente palabra en los seis idiomas, incluyendo finalización de palabra con los primeros caracteres tecleados.
- Predicción en mitad del texto (*mid-text*): con el cursor dentro del texto, lee también el texto posterior al cursor.
- Predicción de caracteres sueltos cuando se solicita (por ejemplo, `就`, `要`, `的` en chino y japonés).
- Multilingüe: zh, en, ja, ko, vi, yue.
- No soporta *tool calling*, agentes ni razonamiento multi-paso; es un modelo de clasificación, no generativo.

## Casos de uso

- Teclados móviles multilingües: el modelo puntúa candidatos de palabras en seis idiomas con 256 tokens de contexto, adecuado para motores de entrada que necesitan seleccionar entre múltiples candidatos por sílaba tecleada.
- Composición de frases largas en chino y japonés: convierte una secuencia de sílabas tecleadas en una frase completa, con 282 tokens de contexto para entradas largas.
- Predicción de siguiente palabra en mitad del texto: permite sugerir la palabra siguiente cuando el cursor está dentro de un texto ya escrito, leyendo tanto el texto anterior como el posterior.
- Finalización de palabras en vietnamita: corrige la carencia de palabras capitalizadas (`Việt`, `Hà`, `Nguyễn`) del vocabulario anterior gracias al nuevo vocabulario de 100.000 filas.
- Entrada por métodos fonéticos y de trazos: soporta pinyin, Zhuyin, Jyutping, Cangjie y Quick para usuarios de chino tradicional y cantonés.
- Ejecución local en el dispositivo: con 131 MB en w8 (106 MB en versión *slim*) y un único grafo ONNX, es viable en dispositivos con recursos limitados sin depender de la nube.
- Investigación en IME: los vectores de prueba incluidos (16 de selección/composición y 18 de siguiente palabra) permiten validar implementaciones propias.

## Benchmarks y rendimiento

Resultados de precisión frente a ML-pumpkin-1103 (PyTorch, tabla como PQ16, vocabulario de 100.000 filas):

| Conjunto | pumpkin | 1103 |
|---|---|---|
| Word choice neutro v2 | 94,90 % | 93,53 % |
| Word choice neutro v3 | 94,22 % | 93,84 % |
| Word choice neutro v4 | 92,03 % | 90,89 % |
| Word choice neutro v5 | 76,48 % | 72,47 % |
| Chino simplificado (palabras) | 89,1 % | 88,5 % |
| Entrada larga | 85,6 % | 85,1 % |
| Pinyin tradicional | 87,8 % | 86,4 % |
| Quick 3 | 81,9 % | 79,5 % |
| Predicción japonés | 86,4 % | 85,5 % |
| Vietnamita primeras letras | 75,6 % | 73,4 % |
| Finalización inglés | 85,6 % | 87,1 % |
| Texto web chino simplificado largo | 90,7 % | 91,0 % |
| Jyutping | 90,7 % | 91,0 % |
| Frase completa japonés | 93,0 % | 93,3 % |

Frente a Flash 1130 (hermano menor): todos los conjuntos neutros superiores (v5 +3,0 puntos), todos los de siguiente palabra superiores (chino simplificado 14,9 % frente a 14,3 %, japonés 15,2 % frente a 14,0 %), composición +1,9 a +4,3 puntos, selección de palabras hasta +1,7 puntos; finalización en inglés inferior (29,5 % frente a 31,8 %).

## Requisitos de hardware

- VRAM estimada: el archivo w8 ocupa 131 MB y el *slim* 106 MB (32 MB de cada uno son la tabla); la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna (RTX 4090, RTX 3060, A100, H100) es sobredimensionada; el modelo está pensado para CPU y dispositivos móviles.
- Cabe en GPU consumer y en hardware de gama baja; también en CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo `onnx/int8/`), referencia en Rust con candle 0.11, y carga de safetensors con cuantización Q8_0 al cargar.
- Latencia y throughput: la model card indica que tarda aproximadamente 1,8 veces el tiempo por tecla de Flash; no se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zhiyi pumpkin (E88M) | ~88 M efectivos / ~216 M totales | 256 (choice) / 282 (composición) | Apache 2.0 | Hugging Face, ONNX, Rust |
| Zhiyi Flash (E73M) | ~73 M efectivos | no disponible | Apache 2.0 | Hugging Face |
| ML-pumpkin-1103 | no disponible (12 capas) | 128 | Apache 2.0 | Historial del repo y GitHub release |
| mmBERT-small (base) | no disponible | no disponible | no disponible | Hugging Face (jhu-clsp) |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo puntuaciones de candidatos, composición y predicción de siguiente palabra.
- No soporta *tool calling*, agentes ni razonamiento multi-paso.
- La finalización en inglés empeora respecto a 1103 (85,6 % frente a 87,1 %) y respecto a Flash (29,5 % frente a 31,8 % en el conjunto correspondiente).
- Ligeros descensos frente a 1103 en texto web chino largo (90,7 % frente a 91,0 %), Jyutping (90,7 % frente a 91,0 %) y frase completa japonesa (93,0 % frente a 93,3 %).
- Mayor tamaño y tiempo de inferencia que Flash (aproximadamente 1,8 veces el tiempo por tecla) y que 1103 (131 MB frente a 83 MB en w8).
- La model card no detalla sesgos conocidos, composición del dataset de entrenamiento ni riesgos de alucinación; al ser un clasificador, el riesgo de alucinación se limita a candidatos mal puntuados.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones adicionales indicadas.
- Zhiyi IME no utiliza este modelo todavía (es una *preview*).

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release de ML-pumpkin-1103: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-pumpkin-1103
- Modelo hermano Flash (E73M): https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
