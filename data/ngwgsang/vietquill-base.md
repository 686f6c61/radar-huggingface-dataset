# ngwgsang/vietquill-base

## Resumen

VietQuill Base es un modelo de generacion de parafrasis en vietnamita desarrollado por ngwgsang (Sang Quang Nguyen y Kiet Van Nguyen), presentado en el congreso MAPR 2026. Se trata de un ajuste fino de VietAI/vit5-base, un modelo encoder-decoder de tipo T5 especializado en vietnamita, con 225.998.592 parametros en pesos completos. Su proposito es reescribir frases o preguntas en vietnamita conservando el significado, y destaca por permitir un control explicito y numerico del grado de similitud semantica, sintactica y lexica entre la entrada y la salida.

El modelo forma parte del ecosistema VietQuill, un toolkit de generacion y evaluacion de parafrasis en vietnamita con control de calidad, distribuido bajo licencia MIT. Este control granular (valores de 0 a 100 para cada dimension) es su principal diferenciador frente a modelos de parafrasis genericos, que no exponen ese tipo de restricciones en inferencia. La arquitectura sigue el esquema T5, con un tamano de 226 millones de parametros compatible con GPU de consumo, y la longitud de contexto no esta especificada en la informacion disponible.

Su relevancia actual radica en el soporte especializado para vietnamita, un idioma con menos recursos que el ingles en tareas de parafrasis controlada, y en su integracion directa con la libreria vietquill, que simplifica la generacion de candidatos multiples y la evaluacion de calidad de las reescrituras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (T5), ajuste fino de VietAI/vit5-base |
| Parametros totales | 225.998.592 |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no especificada en la model card) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en T5, una arquitectura transformer encoder-decoder que trata todas las tareas como texto a texto. VietQuill Base es un ajuste fino de VietAI/vit5-base, que aporta el vocabulario y el preentrenamiento en vietnamita; sobre esa base se ha especializado en la tarea de generacion de parafrasis con control de similitud semantica, sintactica y lexica. Los pesos ocupan unos 0,9 GB en el repositorio, coherente con los 226 millones de parametros en precision estandar.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas internas mas alla del mecanismo de control de atributos expuesto en la API de vietquill, que permite fijar umbrales de 0 a 100 para semantic, syntactic y lexical y generar multiples candidatos (num_candidates). El articulo asociado, VietQuill: Quality-Controlled Paraphrase Generation for Vietnamese Language (MAPR 2026, paginas 61-66), es la referencia academica del metodo.

## Capacidades

- Generacion de parafrasis en vietnamita: reescribe frases y preguntas manteniendo el significado.
- Control de similitud semantica: permite ajustar cuanto se conserva el significado original (0-100).
- Control de similitud sintactica: permite ajustar cuanto se conserva la estructura de la frase (0-100).
- Control de similitud lexica: permite ajustar cuantas palabras originales se mantienen (0-100).
- Generacion de multiples candidatos: el parametro num_candidates devuelve varias reescrituras para seleccion o evaluacion.
- Reescritura de preguntas y frases declarativas: el ejemplo de la model card incluye tanto oraciones como interrogaciones.
- Generacion de texto a texto mediante el pipeline de transformers y compatibilidad con text-generation-inference y endpoints.
- No se documentan capacidades de razonamiento multi-paso, tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Aumento de datos para entrenamiento de modelos en vietnamita: generar variantes reescritas de un corpus con umbrales lexicos y semanticos controlados permite ampliar datasets sin perder la etiqueta original, algo especialmente util en tareas con pocos datos como clasificacion de intenciones o deteccion de spam en vietnamita.
- Generacion de variantes de consultas para motores de busqueda: el modelo puede reformular una pregunta del usuario en varias formas equivalentes (num_candidates > 1) para cubrir distintos modos de expresar la misma intencion y mejorar el recall en recuperacion de informacion.
- Creacion de datasets de parafrasis con calidad controlada: fijando semantic alto y syntactic/lexical bajos se obtienen reescrituras que preservan el significado pero cambian la forma, adecuadas para evaluar modelos de comprension o similitud semantica en vietnamita.
- Normalizacion de preguntas en sistemas de QA: reescribir una pregunta para acortarla o cambiar su estructura manteniendo la intencion ayuda a alinear la entrada con el formato esperado por un sistema de respuesta.
- Evaluacion de robustez de modelos de PLN: usar el modelo como generador de perturbaciones controladas (por ejemplo, lexical bajo) para medir si un clasificador o un retriever mantiene su prediccion ante variaciones de superficie.
- Redaccion asistida y reescritura de textos: ajustar el nivel de similitud permite generar una version mas formal, mas concisa o con vocabulario distinto de una frase original antes de revisarla manualmente.
- Investigacion en parafrasis y metricas de calidad: el modelo forma parte del toolkit vietquill, que incluye evaluacion, y puede integrarse en experimentos comparativos sobre generacion controlable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,9 GB de pesos mas activaciones; en FP16 o BF16 el modelo ocupa alrededor de 0,45 GB de pesos, con margen para contexto y batch pequeno, por lo que encaja en GPUs con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA moderna con al menos 4 GB de VRAM es suficiente; A100, H100, L40S o RTX 4090 ejecutan el modelo con holgura y permiten lotes grandes.
- GPU de consumo: cabe sin problemas en RTX 3060 12 GB, RTX 4070, RTX 4090 o incluso GPUs de 4-6 GB; el limite practico vendra del tamano de batch y de la longitud de secuencia.
- Opciones de despliegue: transformers (libreria indicada), text-generation-inference (la model card incluye la etiqueta text-generation-inference y endpoints_compatible), y la API de alto nivel de vietquill (AutoModelForParaphraseGeneration). No se confirma soporte para llama.cpp, Ollama ni TGI con GGUF en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; para un encoder-decoder de 226 millones de parametros en GPU moderna se espera una latencia baja por secuencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VietQuill Base (ngwgsang/vietquill-base) | 225.998.592 | No disponible | Parafrasis controlada en vietnamita (semantica, sintactica y lexica) | MIT | Hugging Face, toolkit vietquill |
| VietAI/vit5-base (modelo base) | No disponible en la informacion | No disponible | T5 preentrenado en vietnamita; generacion texto a texto generica | No disponible en la informacion | Hugging Face |
| Otros modelos de parafrasis multilingue | No disponible | No disponible | Parafrasis generica, sin control numerico explicito | No disponible | No disponible |

El modelo base VietAI/vit5-base es el punto de partida del ajuste fino y no incorpora el control de atributos ni la tarea especifica de parafrasis. No se dispone de datos de comparacion con otros modelos de parafrasis vietnamitas ni de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card advierte explicitamente de que las salidas pueden cambiar el significado de la entrada o copiarla, por lo que conviene revisarlas antes de usarlas.
- El modelo solo cubre vietnamita; no se recomienda su uso en otros idiomas.
- No se han publicado benchmarks ni evaluaciones cuantitativas que permitan validar la calidad de las reescrituras o detectar sesgos sistematicos.
- No se documenta el conjunto de entrenamiento, lo que impide conocer los dominios cubiertos y los posibles sesgos heredados de los datos de preentrenamiento de vit5-base.
- No se especifica la longitud maxima de contexto soportada, un parametro critico para decidir si puede procesar frases o parrafos largos.
- La licencia MIT permite uso comercial, pero al ser un ajuste fino de VietAI/vit5-base conviene verificar la licencia del modelo base antes de utilizarlo en produccion.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse que pueda ejecutar tareas estructuradas fuera de la generacion de texto.
- El modelo tiene 0 descargas y 0 likes en el repositorio en el momento de la consulta, lo que indica que no existe validacion externa de su comportamiento en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngwgsang/vietquill-base
- Repositorio del toolkit VietQuill: https://github.com/ngwgsang/vietquill
- Documentacion de VietQuill: https://ngwgsang.github.io/vietquill/
- Articulo de referencia: VietQuill: Quality-Controlled Paraphrase Generation for Vietnamese Language, MAPR 2026, paginas 61-66, DOI: 10.1109/MAPR72750.2026.11685721
- Modelo base: https://huggingface.co/VietAI/vit5-base
