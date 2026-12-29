# ngocchau-ai/Hy4.1-flash-NC-z3

## Resumen

Hy4.1-flash-NC-z3 es una cuantización experimental del modelo tencent/Hy4.1-flash, publicada por ngocchau-ai el 26 de diciembre de 2026. Se trata de una compresión asimétrica del modelo base que separa el núcleo de pesos (55,45 GB en GGUF con cuantización Q2_K para los expertos) de su tabla de embeddings o lookup table, reducida de 126,7 GB en BF16 a 15,84 GB (una compresión de 8x respecto a la tabla original, no respecto al modelo completo). El conjunto ocupa 71,3 GB en disco, frente a un modelo base con 155.577.737.805 parámetros totales según los metadatos del Hub.

El modelo se distribuye como parte del proyecto Tam (Kén Tằm, "seda de gusano"), un lector de código abierto para tablas de embeddings comprimidas, y requiere el binario `z3run` de este mismo repositorio para que llama.cpp pueda leer la tabla durante la inferencia. Según el autor, es un lanzamiento de prueba para evaluar el proceso de compresión asimétrica, no apto para producción.

La relevancia actual reside en que demuestra una técnica de compresión que permite cargar un modelo MoE de más de 150.000 millones de parámetros en equipos con 64 GB de RAM (o más) sin descomprimir la tabla a disco, a costa de una degradación medida en perplejidad del 1,16 % (95 % IC +0,08 % a +2,28 %) respecto a la tabla original del autor, aunque la pérdida del núcleo Q2_K no está incluida en esa medición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags del repositorio; detalles de capas, número de expertos y atención no disponibles) |
| Parametros totales | 155.577.737.805 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso con llama.cpp emplea `-c 4096`) |
| Tipos de cuantizacion | Núcleo GGUF: expertos Q2_K con importancia por experto, salida Q8_0, matrices grandes Q6_K, resto como en el original. Tabla de embeddings: formato propietario Z3 (24 bytes por fila frente a 192 en BF16) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (otra; ver LICENSE en el repositorio del modelo) |
| Formato de pesos | GGUF (núcleo) + .z3 (tabla de lookup table comprimida) |

## Arquitectura y entrenamiento

El modelo base, tencent/Hy4.1-flash, es un modelo de mezcla de expertos (MoE) según los tags del repositorio, cuyos metadatos de pesos suman 155.577.737.805 parámetros. No se dispone en la información proporcionada de detalles sobre número de capas, número de expertos, mecanismo de atención, ventana de contexto nativa ni sobre el corpus y proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO, etc.), por lo que estos datos deben consultarse en la ficha del modelo original en Hugging Face.

La innovación técnica de esta variante es el proceso de compresión asimétrica desarrollado por NgocChau-AI: los expertos se cuantizan a 2 bits (Q2_K) seleccionando la cuantización por experto según un criterio de importancia (calculado con pasajes de las mismas fuentes de texto usadas para la evaluación), mientras que la tabla de embeddings se almacena en formato Z3 con 24 bytes por fila en lugar de 192. El binario `z3run` presenta la tabla comprimida como un fichero ordinario a llama.cpp y decodifica solo las filas leídas, sin descomprimir a disco. La verificación sobre 19.904 filas en 311 posiciones frente a los pesos originales de Tencent reporta todas las filas en su posición correcta (error medio del 7,2 %, peor caso del 9,3 %, medido como 1 − cos²). El vision encoder y el modelo draft para decodificación especulativa no están incluidos.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento: la model card informa de que el modelo entra en modo de pensamiento y, en una prueba de tres preguntas truncadas a 56 tokens, alcanzó la respuesta correcta en las dos preguntas con respuesta única (Hanói; 17 × 6 + 25 = 127).
- El tag `endpoints_compatible` sugiere compatibilidad con la API de endpoints de Hugging Face.
- Capacidades de visión: no disponibles en esta variante (no incluidas en el paquete).
- Capacidades de código, matemáticas y tool calling: no verificadas de forma específica en la información proporcionada; la evaluación de perplejidad incluyó textos de Matemáticas, Vietnamita, código y artículos enciclopédicos en inglés.
- Multilingüe: no disponible (no se listan idiomas en los metadatos).

## Casos de uso

- Evaluación de técnicas de cuantización extrema: el repositorio está diseñado para experimentar con el proceso de compresión asimétrica de NgocChau-AI y medir su impacto en perplejidad frente a la tabla original, tal como hicieron con 8 textos en una T4.
- Investigación sobre inferencia de modelos MoE con streaming de expertos: permite estudiar el comportamiento de llama.cpp con `-ngl 99 -cmoe -lzm on` cuando los expertos residen en memoria principal o en disco.
- Pruebas de despliegue de un modelo de más de 150.000 millones de parámetros en máquinas con 64 GB o más de RAM y NVMe rápido, donde el tamaño completo no cabría de otro modo.
- Experimentación con el proyecto Tam y el lector de tablas comprimidas: sirve como banco de ensayos para el formato Z3 y para futuras integraciones del motor Cautreo, que todavía no admite esta arquitectura.
- Prototipos internos de asistente conversacional con modo de pensamiento: útil para validar respuestas de razonamiento en entornos de laboratorio, sin garantías de producción.
- Docencia y divulgación técnica: ilustra en práctica cómo se puede comprimir una tabla de embeddings un 8x con respecto a BF16 con un impacto medido en perplejidad de entre +0,08 % y +2,28 %.

## Benchmarks y rendimiento

| Tabla de lookup | Tamaño | Perplejidad (8 textos, menor es mejor) |
|---|---|---|
| Filas originales de Tencent, BF16 | 126,7 GB | 6,880 |
| Tabla de este repositorio, 8x | 15,84 GB | 6,960 (+1,16 %; IC 95 % +0,08 % a +2,28 %) |

- Textos de evaluación: Matemáticas, Vietnamita, código y artículos enciclopédicos en inglés, dos de cada tipo, 32 ventanas de 256 tokens por texto. Variación por texto entre −0,76 % y +3,06 %.
- La pérdida del núcleo Q2_K no está incluida en estos números: el autor no pudo ejecutar el modelo sin cuantizar de Tencent para comparar.
- El núcleo se cuantizó con datos de importancia de otros pasajes de las mismas fuentes, por lo que la perplejidad absoluta podría ser algo mejor que en texto no relacionado.
- Velocidad en una T4 de Colab con llama.cpp b13683 y expertos en streaming desde disco: 0,17 tokens/s generados (dos rondas, tres prompts, 32 tokens cada uno) tras una espera de unos 3 minutos para leer el prompt; 147 y 236 tokens tardaron 182 s, y un prompt corto de 31 tokens tardó 252 s a 0,14 tokens/s.
- El chat solo se probó con tres preguntas truncadas a 56 tokens.

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- Almacenamiento: unos 72 GB libres en disco (55,45 GB del núcleo GGUF más 15,84 GB de tabla, más ficheros auxiliares).
- VRAM: alrededor de 13 GB de VRAM como máximo en las pruebas del autor con `-ngl 99 -cmoe`, quedando los expertos en RAM o disco.
- RAM: el autor recomienda 64 GB o más para un uso con velocidad razonable, aunque indica que no lo ha probado; Colab tiene memoria insuficiente y obliga a leer los expertos de disco en cada token.
- GPU recomendadas: no disponibles; la única medida reportada es una T4 de Colab, con 0,17 tokens/s.
- Cabe en GPU de consumo: el modelo completo no cabe en ninguna GPU de consumo; el núcleo con streaming de expertos puede ejecutarse en una T4 con resultados muy lentos.
- Despliegue: llama.cpp b13681 o posterior (ejemplo con llama-server y `z3run`), y futura integración en Cautreo (no operativa aún para esta arquitectura).
- Entorno: Linux con `fusermount3` (paquete `fuse3`) o Windows con el driver Dokan 2.
- Latencia y throughput: 0,17 tokens/s en T4 con expertos en disco; no hay datos para máquinas con la tabla y el núcleo en RAM.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables publicados con esta técnica de compresión:

| Modelo | Parámetros totales | Contexto | Perplejidad / Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-NC-z3 | 155.577.737.805 (metadatos) | no disponible | Perplejidad 6,960 (tabla 8x, 8 textos) | tencent-hy-license | Hugging Face, GGUF + .z3 |
| tencent/Hy4.1-flash | no disponible | no disponible | Perplejidad 6,880 con tabla BF16 (núcleo BF16) | Tencent HY License | Hugging Face |
| Otros modelos Z3 de NgocChau-AI (p. ej. Qwen4-35b-NC-z3) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Lanzamiento experimental: la model card indica explícitamente que no está destinado a producción.
- La pérdida de cuantización del núcleo Q2_K no está cuantificada; solo se ha medido el efecto de la tabla de embeddings.
- Riesgo de alucinación: no evaluado; la prueba de chat fue meramente orientativa (tres preguntas, 56 tokens).
- Solo se ha probado la parte de texto; el encóder de visión y el modelo draft de decodificación especulativa no están disponibles.
- Las longitudes de fila no se conservan en la tabla, porque Hy4.1-flash normaliza cada fila tras leerla; la tabla no debe usarse con modelos que requieran longitudes.
- No se ha probado el entorno Windows con la tabla completa (solo con una muestra pequeña).
- La versión de `z3run` de otros repositorios (por ejemplo, el de Qwen4) no sirve para esta tabla y devuelve "not a table file".
- Licencia tencent-hy-license: es necesario revisar el fichero LICENSE del repositorio del modelo base para conocer las restricciones de uso comercial.
- Idiomas soportados no declarados en los metadatos; no se debe asumir cobertura multilingüe más allá de los idiomas presentes en la evaluación (inglés y vietnamita).
- La perplejidad medida puede ser algo optimista por haberse usado datos de importancia de pasajes relacionados con el texto de evaluación.
- El rendimiento en T4 (0,17 tokens/s) es inadecuado para uso interactivo; la viabilidad práctica depende de disponer de suficiente RAM para mantener el núcleo cargado.
- El motor Cautreo todavía no soporta esta arquitectura ni el formato de tabla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngocchau-ai/Hy4.1-flash-NC-z3
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio del proyecto Tam: https://github.com/ngocchau-ai/tam
- Repositorio de Cautreo: https://github.com/ngocchau-ai/Cautreo
- Driver Dokan 2 (Windows): https://github.com/dokan-dev/dokany/releases
- Discusión pública para reportar resultados: https://huggingface.co/ngocchau-ai/Qwen4-35b-NC-z3/discussions/1
