# zhiyi-ime/zhiyi-ml-pumpkin-E88M

## Resumen

Zhiyi pumpkin-E88M (también identificado como ml-pumpkin-1202) es un modelo especializado en métodos de entrada (IME, *input method editor*) desarrollado por zhiyi-ime, el autor del proyecto Zhiyi IME. No es un modelo de lenguaje generativo de propósito general: es un clasificador y predictor que resuelve tres tareas concretas dentro de un teclado predictivo multilingüe: selección de palabra candidata (*word choice*), composición de texto a partir de sílabas tecleadas y predicción de la siguiente palabra o carácter.

Técnicamente es un codificador tipo ModernBERT de 16 capas y anchura 384, derivado de jhu-clsp/mmBERT-small, que lee hasta 256 tokens de contexto, combinado con una tabla de memoria de n-gramas compartida (2.000.003 filas × 64, almacenada como product quantization de 32 MB) y un decodificador de siguiente palabra de 4 capas, todo empaquetado en un único grafo ONNX. El autor distingue entre parámetros efectivos (unos 88 M, la red que se ejecuta) y el total con la tabla consultada (unos 216 M); el recuento real de pesos en safetensors es de 120.315.196 parámetros.

Su relevancia es práctica: sustituye a ml-pumpkin-1103 en el mismo repositorio con el doble de profundidad de codificador, el doble de contexto (256 frente a 128 tokens) y un vocabulario nuevo de 100.000 filas que corrige la cobertura de palabras vietnamitas capitalizadas. Cubre chino simplificado y tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japonés, coreano, vietnamita e inglés, y está pensado para integrarse en teclados de móvil y escritorio donde el coste por pulsación importa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ModernBERT (16 capas, anchura 384) + tabla de memoria de n-gramas con hash + decodificador de siguiente palabra de 4 capas, en un grafo ONNX |
| Parametros totales | 120.315.196 (pesos en safetensors); ~88 M efectivos en ejecución, ~216 M contando la tabla de n-gramas |
| Parametros activos | No aplica (no es MoE); la tabla de n-gramas se consulta por filas, no se computa |
| Longitud de contexto | 256 tokens para word choice; 282 tokens para composición (incluye prefijo) |
| Tipos de cuantizacion | Q8_0 (cuantización al cargar desde F16); tabla de n-gramas en PQ16; exportación int8 en ONNX |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), JSON auxiliares (config, vocabulario, filas del decodificador) |

## Arquitectura y entrenamiento

El modelo se construye sobre mmBERT-small, conservando su tokenizador (vocabulario Gemma de 256.000 tokens) aunque remapeado a 100.000 filas mediante `vocab_remap`. El codificador tiene 16 capas de anchura 384, tomadas de un modelo de 22 capas de la misma familia (capas 0-4, 6, 8, 9, 11, 13, 14, 16 y 18-21) y reentrenadas para word choice y composición con contextos de hasta 256 tokens. A la entrada del codificador se suman las filas de bigrama y trigrama de cada token y las filas de cada sílaba tecleada, todas extraídas de una única tabla de n-gramas compartida (2.000.003 filas × 64 valores, en product quantization, 32 MB). El decodificador de siguiente palabra de 4 capas lee además cuatro filas alrededor del cursor como memoria adicional.

El entrenamiento se realizó conjuntamente para las tres tareas (word choice, composición y siguiente palabra), incluyendo las filas de next-word, mid-text y carácter único sobre las que se entrenó su hermano menor Flash 1130. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO; esa información no está disponible. La innovación destacable es la separación entre cómputo denso (codificador pequeño) y memoria consultada (tabla de n-gramas), que reduce el coste por pulsación manteniendo cobertura léxica amplia.

## Capacidades

- Selección de palabra candidata (*word choice*): asigna una puntuación a cada candidato en chino simplificado y tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japonés, coreano y vietnamita.
- Composición de texto: convierte una secuencia larga de sílabas tecleadas en una frase, un carácter por sílaba (`char_logits`), en chino simplificado, tradicional y japonés.
- Predicción de siguiente palabra en las seis lenguas, incluyendo completado de palabras a partir de los primeros caracteres o piezas ya tecleadas.
- Predicción en mitad del texto (*mid-text*): con el cursor dentro del texto, lee también lo que hay después del cursor (ejemplo de la model card: `你的作业｜了吗`).
- Predicción de caracteres sueltos cuando se solicita (`就`, `要`, `的` en chino y japonés), al estilo de los teclados de móvil.
- Soporte multilingüe en zh, en, ja, ko, vi y yue, con etiquetas de lengua y máscaras por idioma en las filas del decodificador.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de visión o audio: es un clasificador/predictor de IME.
- Incluye vectores de prueba (`test_vectors.safetensors`) y una implementación de referencia en Rust (candle 0.11) para validar implementaciones propias.

## Casos de uso

- Teclado predictivo en móvil: el modelo puntúa candidatos y predice la siguiente palabra con 256 tokens de contexto, lo que permite sugerencias coherentes en conversaciones multi-turno sin salir del dispositivo gracias a su tamaño reducido (106-131 MB).
- Composición de frases largas en chino y japonés: a partir de una cadena de sílabas pinyin o kana tecleadas, genera la frase completa carácter a carácter, útil en teclados de escritorio donde el usuario escribe frases enteras antes de confirmar.
- Entrada en chino tradicional con métodos fonéticos y de forma: soporta pinyin, Zhuyin, Jyutping, Cangjie y Quick, lo que permite un único modelo para usuarios de Taiwán, Hong Kong y Cantón.
- Corrección y desambiguación en vietnamita: el vocabulario de 100.000 filas corrige la falta de palabras capitalizadas (`Việt`, `Hà`, `Nguyễn`) del modelo anterior, adecuado para teclados dirigidos al mercado vietnamita.
- Predicción mid-text en editores de texto: al colocar el cursor en medio de una frase, el modelo lee el texto posterior y sugiere la palabra o carácter que encaja, útil en aplicaciones de mensajería y edición.
- Integración en aplicaciones de accesibilidad: al ser un modelo ONNX pequeño y con latencia baja por pulsación, puede ejecutarse en dispositivos con recursos limitados para asistir a usuarios con dificultades motoras mediante predicción agresiva.
- Evaluación y sustitución de motores IME existentes: los vectores de prueba y la referencia en Rust permiten validar una implementación propia antes de desplegarla en producción.

## Benchmarks y rendimiento

Los datos de la model card comparan con ml-pumpkin-1103 (exportado con tabla PQ16 y vocabulario de 100.000 filas) y con Flash 1130. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras son métricas internas de precisión de las tareas de IME.

| Conjunto | pumpkin-E88M | pumpkin-1103 | Flash 1130 |
|---|---|---|---|
| Word choice neutro v2 | 94,90 % | 93,53 % | no disponible |
| Word choice neutro v3 | 94,22 % | 93,84 % | no disponible |
| Word choice neutro v4 | 92,03 % | 90,89 % | no disponible |
| Word choice neutro v5 | 76,48 % | 72,47 % | no disponible (v5 +3,0 pts) |
| Chino simplificado (palabras) | 89,1 % | 88,5 % | no disponible |
| Entrada larga | 85,6 % | 85,1 % | no disponible |
| Pinyin tradicional | 87,8 % | 86,4 % | no disponible |
| Quick 3 | 81,9 % | 79,5 % | no disponible |
| Predicción japonés | 86,4 % | 85,5 % | no disponible |
| Vietnamita primeras letras | 75,6 % | 73,4 % | no disponible |
| Completado inglés | 85,6 % | 87,1 % | no disponible (29,5 % frente a 31,8 %) |
| Texto web chino simplificado largo | 90,7 % | 91,0 % | no disponible |
| Jyutping | 90,7 % | 91,0 % | no disponible |
| Frase completa japonesa | 93,0 % | 93,3 % | no disponible |
| Siguiente palabra chino simplificado | no disponible | no disponible | 14,9 % frente a 14,3 % |
| Siguiente palabra japonés | no disponible | no disponible | 15,2 % frente a 14,0 % |

La composición mejora entre 0,7 y 2,9 puntos en los cuatro conjuntos frente a 1103, y entre 1,9 y 4,3 puntos frente a Flash 1130.

## Requisitos de hardware

- VRAM estimada: el archivo w8 ocupa 131 MB y el slim 106 MB, de los cuales 32 MB son la tabla; la inferencia cabe holgadamente en cualquier GPU consumer, en CPU y en dispositivos móviles.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo moderno (RTX 4090, A100, H100) es sobredimensionado para este modelo.
- Cabe en GPU consumer: sí, en todas, incluidas integradas y móviles.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio), candle 0.11 mediante la referencia en Rust incluida, y conversión a otros runtimes a partir de los safetensors.
- Latencia y throughput: el autor indica que tarda aproximadamente 1,8 veces el tiempo por pulsación de Flash 1130; no se publican cifras absolutas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi pumpkin-E88M | 120,3 M (88 M efectivos) | 256 / 282 tokens | IME multilingüe (word choice, composición, next-word) | Apache 2.0 | Hugging Face, ONNX + safetensors |
| Zhiyi ml-pumpkin-1103 | no disponible | 128 tokens | IME multilingüe (word choice, composición) | Apache 2.0 | Historial del repo y release en GitHub |
| Zhiyi ml-flash-E73M | 73 M efectivos (según nombre) | no disponible | IME multilingüe con next-word | Apache 2.0 | Hugging Face |
| jhu-clsp/mmBERT-small | no disponible | no disponible | Codificador multilingüe de propósito general | no disponible | Hugging Face |

Frente a 1103, pumpkin gana en profundidad, contexto y cobertura léxica a costa de tamaño (131 MB frente a 83 MB) y tiempo por pulsación. Frente a Flash 1130, es más preciso en todas las tareas de IME pero más lento y algo peor en completado de inglés.

## Limitaciones y advertencias

- No es un modelo de lenguaje general: no genera texto libre, no razona multi-paso y no soporta tool calling; su uso fuera de tareas de IME no está previsto.
- El autor reconoce retrocesos frente a 1103 en completado de inglés (85,6 % frente a 87,1 %), texto web chino simplificado largo (90,7 % frente a 91,0 %), Jyutping (90,7 % frente a 91,0 %) y frase completa japonesa (93,0 % frente a 93,3 %).
- El rendimiento en vietnamita y en completado de inglés es comparativamente bajo (75,6 % y 29,5 % en los conjuntos citados), lo que puede generar sugerencias erróneas en esos idiomas.
- La model card no documenta sesgos conocidos, composición del dataset ni evaluación de alucinación; al ser un clasificador, el riesgo se traduce en sugerencias incorrectas más que en texto inventado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de jhu-clsp/mmBERT-small y conviene verificar las condiciones de ese modelo base antes de redistribuir.
- El modelo es una previsualización: el autor indica que Zhiyi IME no lo utiliza todavía, por lo que su robustez en producción no está validada por un despliegue a gran escala.
- El contexto está limitado a 256 tokens (282 en composición); textos más largos quedan truncados y pueden degradar la predicción mid-text.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-E88M
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de ml-pumpkin-1103: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-pumpkin-1103
- Proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo hermano Flash: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
