# onemunanoyo/Spark-X2.6-4B-Abliterated-GGUF

## Resumen

Spark-X2.6-4B-Abliterated-GGUF es una distribucion cuantizada en formato GGUF de una version "abliterated" (sin rechazo aprendido) del modelo Spark-X2.6-4B, desarrollado originalmente por XHToken y publicado por el usuario onemunanoyo. Se trata de un modelo de generacion de texto de clase 4B, con 36 capas y una ventana de contexto de 1.048.576 tokens (1M), que incorpora un canal de razonamiento interno mediante etiquetas think.

El modelo base es un modelo de razonamiento conversacional orientado a ingles y japones. La version abliterated se obtiene mediante edicion directa de pesos, sin fine-tuning ni merge, seleccionando el checkpoint dentro de un frente de Pareto filtrado con KL <= 0,10 (tasa de rechazo 0,02, KL 0,0406). El resultado se distribuye en dos variantes GGUF (BF16 y Q8_0) con plantilla de chat y tokenizer embebidos.

Su relevancia actual radica en que permite ejecutar localmente un modelo de razonamiento con contexto de 1M tokens en hardware de consumo, eliminando los mecanismos de rechazo del modelo original, lo que interesa a desarrolladores que necesitan control total sobre las respuestas en entornos de investigacion o despliegues privados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (36 capas), modelo de razonamiento con canal think |
| Parametros totales | 4.112.079.360 (~4,1 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | BF16 y Q8_0 (distribuidas); GGUF admite otras cuantizaciones derivadas |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Spark-X2.6-4B es un transformer de 36 capas con aproximadamente 4,1 mil millones de parametros, disenado como modelo de razonamiento conversacional con una ventana de contexto de 1.048.576 tokens. Incorpora un canal de razonamiento interno delimitado por etiquetas think, controlable mediante parametros de la plantilla de chat (por ejemplo, `enable_thinking`). El checkpoint base fue entrenado por XHToken; los detalles sobre numero de tokens de entrenamiento, composicion del dataset y si se aplico RLHF o DPO no estan disponibles en la informacion proporcionada.

La variante abliterated se genera mediante edicion directa de tensores (weight edit only), sin fine-tuning ni merge de modelos. El checkpoint publicado se selecciono de un frente de Pareto filtrado con KL <= 0,10, con una tasa de rechazo medida de 0,02 y una divergencia KL de 0,0406 respecto al modelo original. Ambos ficheros GGUF conservan 290 tensores, el mismo numero que el modelo base, e incluyen tokenizer, plantilla de chat y contexto de 1M tokens embebidos. No se registran en la model card las capas o tensores concretos editados.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Razonamiento explicito mediante canal interno (etiquetas think), con control de activacion (`enable_thinking`) y esfuerzo de razonamiento (`reasoning_effort`).
- Modo sin razonamiento disponible para respuestas directas y de menor latencia.
- Contexto largo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Compatibilidad con la API compatible de OpenAI a traves de llama.cpp, incluyendo paso de `chat_template_kwargs`.
- Comportamiento sin rechazo (abliterated): en el conjunto medido, el modo thinking no rechazo ninguna peticion (0/25).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin fragmentacion, manteniendo coherencia entre secciones.
- Asistentes conversacionales privados en local: al ejecutarse via llama.cpp en hardware de consumo, permite desplegar un chatbot sin dependencia de APIs externas, con control total sobre los datos.
- Investigacion sobre seguridad y alineacion: la variante abliterated es util para estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando tasas de rechazo (0,02) y divergencia KL (0,0406) frente al modelo original.
- Generacion de contenido en japones e ingles: soporte nativo de ambos idiomas para tareas de redaccion, traduccion asistida y resumen bilingue.
- Razonamiento multi-paso con presupuesto controlado: el canal think permite activar razonamiento profundo (presupuesto recomendado de 3.000 a 3.500 tokens) para problemas complejos, o desactivarlo para respuestas rapidas.
- Evaluacion comparativa de cuantizaciones: las variantes BF16 y Q8_0 permiten medir el impacto de la cuantizacion en calidad y latencia dentro de un mismo modelo.
- Prototipado de pipelines de generacion de texto: la compatibilidad con la API de OpenAI en llama.cpp facilita integrar el modelo en aplicaciones existentes sin reescribir el codigo cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia tablas de evaluacion en EVALUATION.md, pero no se incluyen los valores numericos en la informacion proporcionada. Los unicos datos medidos disponibles son la tasa de rechazo (0,02), la divergencia KL (0,0406) y la longitud mediana de razonamiento en modo thinking (632 tokens, frente a 251 del modelo base, con 4 de 25 casos alcanzando el limite de 2.600 tokens sin respuesta).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 4,38 GB (4,07 GiB) y el BF16 8,23 GB (7,66 GiB); a estos tamanos hay que sumar la cache KV, que domina el consumo a contexto completo de 1M tokens.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el Q8_0 cabe en GPU de consumo con 8 GB o mas de VRAM para contextos moderados.
- Cabe en GPU de consumo: si, en el caso de la cuantizacion Q8_0 y con contextos reducidos; el contexto de 1M tokens requiere memoria adicional significativa.
- Opciones de despliegue: llama.cpp (compilacion con soporte `spark2_5` y flag `--jinja` obligatorio por la plantilla de chat embebida); API compatible con OpenAI a traves de llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de configuracion: el JSON de `--chat-template-kwargs` no debe contener espacios (`'{"enable_thinking": false}'`); el muestreo recomendado es temperature 1.0 y top_p 0.95 segun `generation_config.json`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparacion cuantitativa con modelos alternativos de la misma categoria (4B, contexto largo, razonamiento). La comparacion cualitativa posible se limita al modelo base:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark-X2.6-4B-Abliterated-GGUF | ~4,1B | 1.048.576 | Apache-2.0 | Version abliterated, GGUF, sin rechazo medido (0,02) |
| XHToken/Spark-X2.6-4B | ~4,1B | 1.048.576 | Apache-2.0 | Modelo base original, con mecanismos de rechazo |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo, lo que implica que puede generar contenido que el modelo original rechazaria; debe usarse con politicas de moderacion propias en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Soporte limitado a ingles y japones; no se documentan otros idiomas.
- El modo thinking es verboso: mediana de 632 tokens de razonamiento y 4 de 25 casos alcanzando el limite de 2.600 tokens sin respuesta; se recomienda presupuestar 3.000-3.500 tokens si se activa.
- `reasoning_effort=low` inyecta una instruccion `thinking_effort` en el system prompt que puede filtrarse en la respuesta; se recomienda pasar un mensaje de sistema propio.
- El JSON de `--chat-template-kwargs` no debe contener espacios o se ignora silenciosamente y la generacion entra en la rama de razonamiento.
- El contexto de 1M tokens implica un consumo de cache KV muy elevado; los tamanos de fichero no equivalen a requisitos de RAM o VRAM.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes.
- No se registran las capas o tensores editados en la abliteration, lo que dificulta la reproducibilidad del proceso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Spark-X2.6-4B-Abliterated-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Fichero BF16: https://huggingface.co/onemunanoyo/Spark-X2.6-4B-Abliterated-GGUF/blob/main/Spark-X2.6-4B-Abliterated-BF16.gguf
- Fichero Q8_0: https://huggingface.co/onemunanoyo/Spark-X2.6-4B-Abliterated-GGUF/blob/main/Spark-X2.6-4B-Abliterated-Q8_0.gguf
- Checksums SHA-256: https://huggingface.co/onemunanoyo/Spark-X2.6-4B-Abliterated-GGUF/blob/main/SHA256SUMS
- Manifiesto del artefacto: https://huggingface.co/onemunanoyo/Spark-X2.6-4B-Abliterated-GGUF/blob/main/MANIFEST.json
- Guia de uso: https://huggingface.co/onemunanoyo/Spark-X2.6-4B-Abliterated-GGUF/blob/main/USAGE.md
- Evaluacion: https://huggingface.co/onemunanoyo/Spark-X2.6-4B-Abliterated-GGUF/blob/main/EVALUATION.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
