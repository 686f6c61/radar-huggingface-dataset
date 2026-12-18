# ryugyosoft/gpt-oss-20b-onw

## Resumen

`ryugyosoft/gpt-oss-20b-onw` es una conversión del modelo `openai/gpt-oss-20b` (MoE de 21 000 millones de parámetros totales, 3 600 millones activos por token, 32 expertos con 4 activos) empaquetada para **onw**, un motor de inferencia que ejecuta LLM únicamente sobre la NPU integrada de los procesadores Intel Core Ultra. El repositorio contiene solo los pesos y metadatos en un formato propietario de grafos OpenVINO; el motor se descarga por separado.

El modelo mantiene la arquitectura y el conocimiento del original, pero reorganiza los pesos para que quepan y funcionen en una NPU: los expertos se cuantizan a INT4 por canal (9,6 GB), las matrices de atención y la capa de salida a INT8, y se añaden correcciones numéricas específicas para evitar desbordamientos en FP16 (escalado de filas en RMSNorm, normalización por máximo de activación en las multiplicaciones INT4/INT8).

Su relevancia es práctica: es, según el autor, la primera implementación pública que ejecuta gpt-oss-20b íntegramente en una NPU Intel, con un consumo de unos 12 GB de memoria de trabajo y una velocidad medida de 8,5 tok/s en una NPU 3720 (Core Ultra 9 285HX), sin depender de GPU ni de lectura de pesos desde SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 25 bloques más capa de salida; 32 expertos por bloque con 4 activos por token; atención con capas sliding de 128 y capas full con KV paginado; RoPE con tablas YaRN generadas en host |
| Parametros totales | 21 000 millones (21B) |
| Parametros activos | 3 600 millones (3,6B) por token |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base utiliza ventana deslizante de 128 en algunas capas y RoPE YaRN; el valor exacto de contexto no se indica) |
| Tipos de cuantizacion | Expertos: INT4 por canal simétrico (re-cuantizado desde MXFP4); atención y capa de salida: INT8; embeddings: INT8; existe una variante INT8 de expertos en otro repositorio |
| Idiomas soportados | Japonés (ja) e inglés (en) declarados en la model card; el modelo base soporta más idiomas, pero no se detallan |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de onw: grafos OpenVINO (`seg*_S1.xml`, `seg*_S16.xml`), `experts.bin`, `shared.bin`, `engine.json` y ficheros de configuración/tokenizador |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `openai/gpt-oss-20b`: un transformer de mezcla de expertos con 25 bloques y una capa de salida, donde cada bloque intercala atención con un router que selecciona 4 de 32 expertos. Los expertos usan SwiGLU con bias y clamping. La atención combina capas con ventana deslizante de 128 (implementadas en grafo con esquema de anillo) y capas full con KV paginado; el attention sink se incorpora como columna adicional en el softmax de las capas sliding y como término extra en el denominador del softmax en host para las capas full. Las tablas RoPE de YaRN se construyen en el host.

La conversión a onw no implica entrenamiento: los pesos proceden del modelo original en MXFP4 y se re-cuantizan y reorganizan. Los expertos pasan a INT4 por canal simétrico y la atención, los embeddings y la salida a INT8 (los embeddings se mantienen en INT8 porque en INT4 la precisión cae). Para evitar desbordamientos en FP16 de la NPU se aplican dos técnicas: escalar las filas de RMSNorm hasta un máximo de 64 antes del cálculo (escalar a 1 convertiría los cuadrados de elementos normales en subnormales que la NPU trunca a cero) y normalizar las activaciones por su máximo antes de las multiplicaciones INT4/INT8, deshaciendo el escalado después. El formato harmony del modelo base (canales analysis, final y commentary) lo interpreta el motor onw.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Modo de razonamiento explícito: el canal analysis se muestra como "modo de pensamiento" en la interfaz de chat y se activa por API con `chat_template_kwargs: {"enable_thinking": true}`; la longitud del razonamiento se controla con `reasoning_effort` (low con el modo desactivado, medium con el modo activado).
- Soporte de tool calling en formato OpenAI: el canal commentary con `to=functions.NAME` se traduce a `tool_calls`.
- Exposición mediante API compatible con OpenAI en `http://localhost:8000/v1`, lo que permite integrarlo en clientes y frameworks existentes.
- Capacidad de seguir instrucciones y responder en japonés pensando en inglés cuando el modo de pensamiento está activo.
- No se declaran capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistente local en portátiles con Core Ultra: el modelo cabe en unos 12 GB de memoria de trabajo y se ejecuta solo en NPU, lo que permite tener un asistente conversacional sin GPU dedicada ni conexión a la nube.
- Procesamiento de documentos y resúmenes en japonés: la combinación de soporte ja/en y modo de razonamiento permite resumir y analizar textos en local, útil en entornos con requisitos de privacidad.
- Automatización de herramientas mediante tool calling: la traducción de `to=functions.NAME` a `tool_calls` en formato OpenAI facilita conectar el modelo a funciones locales (calendario, ficheros, APIs internas) desde clientes compatibles con OpenAI.
- Prototipado de agentes multi-paso: el modo de pensamiento con `reasoning_effort` configurable permite ajustar la profundidad de razonamiento según el coste de latencia aceptable.
- Integración en aplicaciones de escritorio: al exponerse como servidor OpenAI-compatible en localhost, cualquier aplicación que hable con la API de OpenAI puede apuntar a `http://localhost:8000/v1` sin cambios de código.
- Evaluación de cuantización y despliegue en NPU: el repositorio sirve como referencia para medir el impacto de INT4 por canal frente a la variante INT8 (diferencias de logits documentadas) en un caso real de despliegue.
- Inferencia en entornos sin GPU en Windows 11 o Ubuntu 22.04+: adecuado para equipos corporativos con NPU Intel donde no se permite instalar controladores de GPU o dependencias pesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones del autor en una NPU 3720 (Core Ultra 9 285HX):

| Metrica | Valor |
|---|---|
| Velocidad de generación | 8,5 tok/s |
| Procesamiento de prompt | 84 tokens en aproximadamente 4 s (se recalculan los 32 expertos cada 16 tokens) |
| Descarga | 11,4 GB |
| Memoria de trabajo tras carga | Aproximadamente 12 GB |
| Primer arranque (compilación para NPU) | 2-3 minutos |
| Arranques posteriores | Aproximadamente 20 s |
| Concordancia con el original (bf16 en CPU, teacher forcing) | 16 de 17 tokens en generación greedy; el token discrepante tenía logits 27,4 frente a 26,8 |
| Diferencia media de logits top-5 | 2,5 (5-12 más baja en tokens de alta confianza); 0,9 en la variante INT8 |

## Requisitos de hardware

- NPU Intel integrada en Core Ultra de series 1 y 2 (Meteor Lake, Arrow Lake, Lunar Lake) y serie 3 (Panther Lake); el autor probó en NPU 3720 (Core Ultra 9 285HX).
- Sistema operativo: Windows 11 o Ubuntu 22.04 o superior.
- Memoria: aproximadamente 12 GB de memoria de trabajo tras la carga; el autor indica que cabe en un PC de 16 GB sin lectura de pesos desde SSD.
- Almacenamiento: 11,4 GB de descarga (repositorio de 13,0 GB).
- No requiere GPU dedicada; la ejecución es exclusivamente sobre NPU mediante el motor onw.
- Despliegue: motor onw (instalación mediante script de PowerShell en Windows o `curl ... | bash` en Ubuntu), con servidor OpenAI-compatible en el puerto 8000; alternativa avanzada: `hf download ryugyosoft/gpt-oss-20b-onw` y `onw serve <carpeta>`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8,5 tok/s de generación y unos 4 s para un prompt de 84 tokens en la máquina de prueba; los valores variarán según la NPU y la memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ryugyosoft/gpt-oss-20b-onw | 21B totales, 3,6B activos (MoE) | No disponible | 8,5 tok/s en NPU 3720; 16/17 tokens coincidentes con el original | Apache 2.0 | Hugging Face, requiere motor onw |
| openai/gpt-oss-20b | 21B totales, 3,6B activos (MoE) | No disponible en la información | Modelo de referencia; el autor lo ejecuta en bf16 sobre CPU para la comparación | Apache 2.0 | Hugging Face |
| ryugyosoft/gpt-oss-20b-int8-onw | 21B totales, 3,6B activos (MoE) | No disponible | Diferencia media de logits de 0,9 frente a 2,5 del INT4 | Apache 2.0 | Hugging Face; 21 GB |
| Versión INT4 oficial de Intel (CPU/GPU) | Basada en gpt-oss-20b | No disponible | No disponible | No disponible | No disponible (solo se menciona como referencia) |

## Limitaciones y advertencias

- La cuantización INT4 por canal introduce una pérdida de precisión medible: diferencia media de logits de 2,5 y confianza 5-12 puntos más baja en tokens de alta probabilidad; la variante INT8 reduce la diferencia a 0,9 a cambio de 21 GB.
- El procesamiento de prompts es lento (aproximadamente 4 s para 84 tokens) porque se recalculan los 32 expertos cada 16 tokens.
- El primer arranque requiere compilación para NPU (2-3 minutos); no es un despliegue instantáneo.
- Solo se declaran japonés e inglés como idiomas soportados; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto efectiva no se especifica en la información disponible.
- El formato de pesos es propietario de onw y no es portable a otros motores (vLLM, llama.cpp, etc.) sin reconversión.
- Requiere hardware Intel Core Ultra con NPU y Windows 11 o Ubuntu 22.04+; no funciona en equipos sin NPU Intel.
- Los pesos se han re-cuantizado y reorganizado desde el modelo original, no se ha entrenado nada nuevo; los sesgos y riesgos de alucinación del modelo base se heredan y no se documentan en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero el motor onw se distribuye por separado y su licencia no se detalla en la información disponible.
- El repositorio tiene 19 descargas y 0 likes en el momento de la consulta; es un proyecto reciente y con poca validación comunitaria.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ryugyosoft/gpt-oss-20b-onw
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Documentación técnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- Variante INT8: https://huggingface.co/ryugyosoft/gpt-oss-20b-int8-onw
- README en inglés: https://huggingface.co/ryugyosoft/gpt-oss-20b-onw/blob/main/README_en.md
