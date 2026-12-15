# zhiyi-ime/zhiyi-ml-flash-E73M

## Resumen

Zhiyi Flash-E73M (ml-flash-1213) es un modelo neuronal para motores de entrada (IME) multilingüe desarrollado por el proyecto Zhiyi IME. No es un modelo generativo de propósito general, sino una red especializada que resuelve tres tareas propias de un método de entrada: selección de palabra candidata, composición de frases a partir de sílabas tecleadas y predicción de la siguiente palabra o signo de puntuación. Está pensado para ejecutarse localmente en el motor de un IME, con un coste computacional bajo.

La arquitectura parte de mmBERT-small (8 capas, anchura 384, tokenizador con 100.000 tokens retenidos) y añade una tabla de memoria de n-gramas con hash compartida (2.000.003 filas × 64, almacenada en cuantización de producto, 32 MB) y un decodificador de 6 capas (4 con autoatención y 2 ligeras con atención cruzada y bloque feed-forward). Todo el grafo se exporta en un único archivo ONNX. El nombre "E73M" indica unos 73 millones de parámetros efectivos (la red que realmente se ejecuta), más la tabla de n-gramas consultada, hasta unos 201 millones en total. Los pesos completos en el Hub suman 105.132.145 parámetros.

Su relevancia radica en que cubre chino simplificado y tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japonés, coreano y vietnamita con un único modelo y licencia Apache 2.0, e introduce composición de frases escrita por el decodificador con reordenación por haz (beam 8) y predicción de puntuación como unidad propia. Requiere unos 11,2 G de multiplicaciones-sumas por fila en composición (frente a 3,5 G de la versión anterior), con archivos de 116 MB (w8) o 92 MB (slim).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-small, 8 capas, ancho 384) + tabla de memoria de n-gramas con hash compartida + decodificador de 6 capas (4 con autoatención, 2 ligeras con atención cruzada y FFN) |
| Parametros totales | 105.132.145 (metadatos del Hub); ~201 M contando la tabla de n-gramas; ~73 M efectivos en ejecución |
| Parametros activos | No aplica (no es MoE; los ~73 M "efectivos" se refieren a la red ejecutada, no a enrutamiento disperso) |
| Longitud de contexto | No disponible (la model card menciona ajustes de secuencia en `config.json`, sin cifra explícita) |
| Tipos de cuantizacion | Matrices en F16 cuantizadas a Q8_0 al cargar; tabla de n-gramas en códigos PQ16 + codebooks; exportación ONNX (w8 y slim) |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 182 MB) y ONNX; tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo combina un encoder tipo ModernBERT de 8 capas y anchura 384, derivado de mmBERT-small con el tokenizador de Gemma reducido a 100.000 tokens, con una tabla de memoria de n-gramas indexada por hash (2.000.003 filas de 64 valores, almacenada como cuantización de producto de 16 bits, 32 MB). Sobre esa base se monta un decodificador de 6 capas: las cuatro primeras con autoatención y las dos últimas sin autoatención, solo con atención cruzada y bloque feed-forward, porque según el autor la autoatención en esas capas no aportaba beneficio tras el entrenamiento. El decodificador dispone de vectores de inicio diferenciados para composición, listas de palabras (`dec_word`) y puntuación.

El entrenamiento se realizó de nuevo desde los pesos de la versión anterior (ml-flash-next-1130) sobre los mismos datos, en dos ejecuciones sucesivas. La model card no detalla el volumen de tokens ni la composición del dataset, ni menciona RLHF o DPO. La innovación principal es la composición escrita por el decodificador: este parte de su vector de composición, lee las sílabas tecleadas a través del encoder y genera la frase token a token (un carácter por sílaba, o un kana en japonés); después el mismo decodificador, leído como modelo de lenguaje con un tercer vector de inicio y su propio sesgo de salida, puntúa las 8 hipótesis del haz y suma ambas puntuaciones. Esto sustituye la lectura por posición (`char_logits`) de la versión 1130.

## Capacidades

- Selección de palabra: una puntuación por candidato en chino simplificado, inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japonés, coreano y vietnamita.
- Composición de frases: convierte entradas largas en una oración escrita por el decodificador, un carácter por sílaba tecleada (un kana en japonés), en chino simplificado, chino tradicional y japonés; genera 8 hipótesis (beam 8) y las reordena con el propio decodificador como modelo de lenguaje.
- Predicción de siguiente palabra en los seis idiomas: tras confirmar una palabra, para completar una palabra, en mitad de un texto (leyendo también el texto posterior al cursor) y caracteres sueltos cuando se solicitan.
- Predicción de puntuación: `，` `。` `！` `.` `,` y el resto de marcas de cada idioma pueden ser la siguiente unidad, como unidad completa propia.
- Listas de palabras en chino y japonés de dos o más caracteres mediante el vector de inicio `dec_word`.
- Clasificación de texto como tarea declarada del pipeline (`text-classification`).
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Motor de entrada en escritorio y móvil: el modelo puntúa candidatos y compone frases localmente en un único archivo ONNX de 92-116 MB, adecuado para integrarse en un IME que debe funcionar sin conexión y con latencia baja.
- Escritura en chino tradicional con métodos fonéticos: la composición con decodificador alcanza el 53,1 % de frases completas correctas en pinyin tradicional, 78,2 % en Zhuyin y 49,5 % en Jyutping, lo que lo hace apto para usuarios de Taiwán y Hong Kong que teclean por sonido.
- Entrada en japonés por kana: con un 76,7 % de frases completas correctas en los conjuntos de prueba, sirve para IME japonés que convierte secuencias de kana en oraciones antes de la selección final de kanji.
- Autocompletado de texto multilingüe: la predicción de siguiente palabra en los seis idiomas permite ofrecer sugerencias tras confirmar una palabra, en mitad del texto o para completar una palabra a medio escribir.
- Inserción automática de puntuación: cuando el usuario lo solicita, el modelo propone la marca adecuada como siguiente unidad; acierta la primera en el 50-71 % de los lugares con puntuación (50,3 % en chino simplificado, 69,4 % en japonés) y la incluye en el top 5 en el 83-88 %.
- Teclados para comunidades diaspóricas: al cubrir chino, inglés, japonés, coreano, vietnamita y cantonés en un solo modelo, simplifica el despliegue de un IME multilingüe con una única licencia Apache 2.0.
- Evaluación e integración en motores propios: los archivos `next_rows.json`, `unified_vocab.json` y `test_vectors.safetensors` (11 entradas de selección de palabra y 25 de siguiente palabra) permiten validar la integración sin reentrenar.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (comparados con la versión anterior ml-flash-next-1130):

| Tarea / conjunto | Flash-E73M | ml-flash-next-1130 |
|---|---|---|
| Composición pinyin tradicional (frases completas) | 53,1 % | 45,1 % |
| Composición Zhuyin | 78,2 % | 73,5 % |
| Composición Jyutping | 49,5 % | 41,1 % |
| Composición kana japonés | 76,7 % | 68,1 % |
| Composición neutra simplificado (web / chat) | 55,5 / 44,6 % | 44,0 / 38,6 % |
| Selección de palabra, conjuntos neutros v2-v5 | 94,09 / 94,02 / 91,79 / 74,67 % | 93,78 / 93,67 / 91,70 / 73,43 % |
| Siguiente palabra, japonés (primera) | 14,8 % | 14,0 % |
| Siguiente palabra, completado en coreano | 29,8 % | 25,2 % |
| Completado de palabra en inglés (primera / top 5) | 24,8 / 35,7 % | 31,8 / 38,8 % |
| Puntuación, primera correcta | 50-71 % (zh simplificado 50,3 %, ja 69,4 %) | no disponible |
| Puntuación, en top 5 | 83-88 % | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son internas del proyecto.

## Requisitos de hardware

- VRAM estimada: el archivo w8 ocupa 116 MB y el slim 92 MB; con los pesos en F16 (182 MB) y la tabla PQ16 (32 MB) la huella en memoria es de unos pocos cientos de MB, apta para CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090) o incluso iGPU es suficiente, y el caso de uso principal es CPU.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste computacional declarado es de unos 11,2 G de multiplicaciones-sumas por fila en composición en web (4,2 G escribiendo las 8 frases y 7,0 G reordenándolas), frente a 3,5 G de la versión 1130.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Flash-E73M | ~73 M efectivos (~201 M con tabla) | no disponible | IME multilingüe (selección, composición, siguiente palabra) | Apache 2.0 | Hugging Face, ONNX |
| ml-flash-next-1130 | no disponible (115 MB en w8) | no disponible | IME multilingüe, versión anterior | Apache 2.0 (mismo repositorio) | Historial del repositorio |
| jhu-clsp/mmBERT-small | no disponible | no disponible | Modelo base multilingüe (encoder) | no disponible | Hugging Face |
| IMEs neuronales de propósito general (p. ej. modelos de teclado comerciales) | no disponible | no disponible | IME | propietaria | no disponible |

No se dispone de comparativas publicadas frente a otros modelos de IME de código abierto en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una vista previa: según el autor, Zhiyi IME todavía no lo utiliza porque su motor no puede ejecutar las capas ligeras del decodificador.
- Regresión conocida: el completado de palabra en inglés cae del 31,8 % al 24,8 % en primera posición (y de 38,8 % a 35,7 % en top 5); el autor no ha identificado la causa.
- Mayor coste de composición: 11,2 G de multiplicaciones-sumas por fila frente a 3,5 G en la versión 1130, lo que puede afectar a dispositivos muy limitados.
- La precisión medida se obtiene cuantizando las matrices a Q8_0 al cargar; no se detalla el impacto de otras cuantizaciones.
- La model card no documenta sesgos, tasas de alucinación ni evaluación fuera de los conjuntos internos del proyecto.
- No es un modelo de propósito general: no genera texto libre, no razona, no ejecuta código ni herramientas y no procesa imágenes o audio.
- Cobertura de composición limitada a chino simplificado, chino tradicional y japonés; la predicción de siguiente palabra cubre los seis idiomas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
