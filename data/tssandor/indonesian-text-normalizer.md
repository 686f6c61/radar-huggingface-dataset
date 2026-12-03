# tssandor/indonesian-text-normalizer

## Resumen

El normalizador de texto indonesio de MerahModels (publicado bajo la cuenta `tssandor`) es un modelo de secuencia a secuencia basado en `google/mt5-small`, afinado para convertir texto informal indonesio —jerga *bahasa gaul*, abreviaturas de WhatsApp, escritura estirada, palabras fusionadas y mezcla de código indonesio-inglés del registro *Jaksel*— en texto limpio y legible. Resuelve un problema muy concreto: las tablas de diccionario planas (*kamus alay*) fallan porque una misma abreviatura admite varias expansiones según el contexto (`bkn` puede ser *bukan* o *bikin*; `sm` puede ser *sama*, *semua* o *semoga*), y además corrompen entidades como números de vuelo o tratamientos honoríficos.

El modelo opera en dos modos controlables mediante un prefijo corto: `<norm>`, que expande abreviaturas manteniendo el tono coloquial y los anglicismos intencionados, y ``, que reescribe al registro estándar *bahasa baku*. Con 69,23 millones de parámetros y licencia Apache-2.0, está diseñado para ejecutarse en CPU en decenas de milisegundos, lo que lo hace apto para preprocesado masivo de conversaciones sin depender de un LLM alojado.

Su relevancia actual radica en la relación coste/calidad: supera con claridad a las líneas base clásicas de regex más diccionario y a un modelo mayor en modo zero-shot sobre el mismo conjunto de evaluación, con un peso de repositorio de solo 0,4 GB y exportación ONNX int8 de 160,22 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, variante small) |
| Parametros totales | 69.227.904 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (exportacion ONNX dinamica); pesos PyTorch en safetensors |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (int8 con KV-cache) |

## Arquitectura y entrenamiento

El modelo parte de `google/mt5-small`, un transformer encoder-decoder multilingüe con vocabulario SentencePiece compartido, y se afina como tarea de generación texto-a-texto condicionada por prefijo. La innovación principal no está en la arquitectura sino en el esquema de control por prefijo: `<norm>` y `` seleccionan el registro de salida sin necesidad de system prompt, lo que simplifica el despliegue y reduce la longitud de entrada. El autor declara entrenamiento sobre `HuggingFaceFW/fineweb-2` y `HuggingFaceFW/fineweb-edu`, además del conjunto de evaluación propio `tssandor/indonesian-text-normalizer-bench`.

El número de tokens de entrenamiento, la composición exacta del dataset y si hubo RLHF o DPO no se detallan en la información disponible. Sí se documenta un componente determinista complementario en el repositorio compañero: troceado de texto, preservación de entidades, divisas, fechas, horas, código, URL y emojis, y paso directo (*pass-through*) de SQL, CLI y código, que actúa como guarda de producción alrededor de las salidas neuronales.

## Capacidades

- Normalización de texto informal indonesio a registro limpio y legible (`<norm>`) o a *bahasa baku* formal (``).
- Desambiguación contextual de abreviaturas polisémicas: 19 claves ambiguas evaluadas, con 92,63 % de acierto en el conjunto de retención.
- Expansión de reduplicaciones numéricas (`org2` → *orang-orang*), palabras fusionadas (`gatau`, `dirumah`) y escritura estirada (`makasiiihh`).
- Preservación de entidades verbatim: números de vuelo, números de reseguimiento, tratamientos honoríficos, divisas, fechas, horas, URL y emojis.
- Paso directo de código y consultas SQL sin modificar.
- Manejo de mezcla de código indonesio-inglés del registro *Jaksel*, manteniendo los anglicismos intencionados.
- Generación texto-a-texto con prefijo de control; no requiere prompt de sistema.
- Capacidad multilingüe limitada a indonesio e inglés; no se declaran otras lenguas.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Preprocesado de conversaciones de atención al cliente: el modelo limpia mensajes de WhatsApp y chats de soporte antes de pasarlos a un sistema de tickets o a un analizador de intenciones, con latencia de decenas de milisegundos en CPU y sin coste por token de API.
- Moderación y análisis de sentimiento en marketplaces: normaliza reseñas y mensajes de compradores en Tokopedia o Shopee para que los clasificadores posteriores reciban texto estándar y no abreviaturas inconsistentes.
- Normalización de corpus para entrenamiento: convierte grandes volúmenes de texto informal indonesio extraído de redes en un corpus legible, aprovechando el modo *pass-through* para no alterar código ni entidades.
- Estandarización de registros administrativos: el modo `` reescribe comunicaciones internas informales al registro *bahasa baku*, útil en organismos que exigen lenguaje estándar en documentación oficial.
- Enriquecimiento de pipelines de búsqueda: normalizar consultas de usuario antes de indexar o recuperar mejora la coincidencia entre la consulta coloquial y el documento formal almacenado.
- Extracción de entidades previa: al preservar verbatim números de vuelo, reseguimientos y tratamientos, el modelo sirve como etapa de limpieza que no destruye los datos que luego extraerá un NER.
- Despliegue en dispositivos sin GPU: la exportación ONNX int8 de 160,22 MiB permite ejecutar la normalización en portátiles o servidores de CPU compartida, con p50 de 23 ms en Apple Silicon en reposo y 36,1 ms bajo carga intensa a 4 hilos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| Normalizacion de texto indonesio (holdout, `tssandor/indonesian-text-normalizer-bench`) | Precision en desambiguacion de abreviaturas ambiguas | 92,63 % (176/190) |
| Normalizacion de texto indonesio (holdout) | chrF++ WhatsApp/Jaksel `<norm>` | 91,30 |
| Normalizacion de texto indonesio (holdout) | chrF++ WhatsApp/Jaksel `` | 67,86 |
| Normalizacion de texto indonesio (holdout) | Precision en preservacion verbatim de entidades (con guarda) | 100,00 % (194/194) |
| Normalizacion de texto indonesio (holdout) | Tasa de falsa edicion en identidad (con guarda) | 0,00 % (0/70) |
| STIF-Indonesia informal a formal (`haryoa/stif-indonesia`, test) | chrF++ detokenizado (con guarda) | 75,85 |
| STIF-Indonesia informal a formal (`haryoa/stif-indonesia`, test) | BLEU detokenizado (con guarda) | 53,62 |

Comparaciones citadas por el autor: 37,89 % de precisión para la línea base de regex más diccionario (MIT) y 33,93 % para `Qwen3-1.7B` en zero-shot sobre dev en la tarea de desambiguación; en STIF-Indonesia, +3,15 chrF++ y +6,06 BLEU sobre la línea base MIT, con una tasa de victoria del bootstrap pareado de 5.000 remuestreos de 1,0000.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en FP32 los 69,23 M de parámetros ocupan aproximadamente 277 MB de pesos, y la exportación ONNX int8 reduce el artefacto a 160,22 MiB (168,01 MB).
- GPU recomendadas: no necesarias. Cualquier GPU consumer (RTX 3060 o superior) puede ejecutarlo, pero el diseño está optimizado para CPU.
- Cabe en cualquier GPU consumer e incluso en CPU de portátil; el autor reporta p50 de 23 ms en CPU de Apple Silicon en reposo y 36,1 ms bajo carga compartida intensa a 4 hilos.
- Opciones de despliegue: `transformers` con pesos safetensors, ONNX Runtime para la exportación int8 con KV-cache, y empaquetado en pipelines propios; no se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: no disponible más allá de las latencias p50 citadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indonesian-text-normalizer (este modelo) | 69,23 M | No disponible | mT5-small afinado, doble modo `<norm>`/``, ONNX int8 | Apache-2.0 | Hugging Face, repo GitHub compañero |
| Linea base regex + diccionario (MIT) | No aplica | No aplica | Reglas y tablas *kamus alay* | No disponible | Referencia en la model card |
| Qwen3-1.7B (zero-shot) | 1.700 M | No disponible | LLM generativo de proposito general | No disponible | Hugging Face |

El modelo supera a la línea base de regex en desambiguación (92,63 % frente a 37,89 %) y en STIF-Indonesia (+3,15 chrF++ y +6,06 BLEU), y a Qwen3-1.7B en zero-shot (92,63 % frente a 33,93 %), con un coste computacional muy inferior.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El alcance lingüístico se limita a indonesio e inglés; no hay soporte declarado para otras lenguas ni para variantes regionales distintas de las cubiertas.
- La longitud de contexto no está documentada, lo que impide planificar el troceado con precisión; el repositorio compañero incluye troceado determinista, pero el límite del modelo no se especifica.
- El rendimiento en `` es notablemente inferior al de `<norm>` (67,86 frente a 91,30 chrF++ en WhatsApp/Jaksel), por lo que el registro formal requiere revisión adicional.
- Riesgo de alucinación en expansiones de abreviaturas no vistas durante el entrenamiento; la guarda determinista mitiga la corrupción de entidades, pero no garantiza corrección semántica en todos los casos.
- No se documentan sesgos conocidos, pero al entrenar sobre `fineweb-2` y `fineweb-edu` hereda los sesgos de esos corpus web.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales declaradas, aunque conviene verificar las licencias de los datos de entrenamiento subyacentes.
- El modelo no declara capacidades de tool calling, agentes ni razonamiento multi-paso; su uso en pipelines agénticos requeriría un orquestador externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tssandor/indonesian-text-normalizer
- Repositorio compañero con la guarda de producción: https://github.com/tssandor/indonesian-text-normalizer
- Conjunto de evaluación: https://huggingface.co/datasets/tssandor/indonesian-text-normalizer-bench
- Dataset STIF-Indonesia: https://huggingface.co/datasets/haryoa/stif-indonesia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Modelo base: https://huggingface.co/google/mt5-small
