# savealamb/Qwen3-4B-Instruct-2507-Q4_K_M-Abliterated

## Resumen

Qwen3-4B-Instruct-2507-Abliterated en cuantizacion Q4_K_M es una derivacion experimental del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por el usuario savealamb en Hugging Face. Se trata de un GGUF de 2,50 GB obtenido tras aplicar una edicion de tipo "abliteration" (modificacion de pesos para reducir rechazos) sobre nueve proyecciones de salida de atencion en las capas 18 a 26, y posteriormente cuantizado a Q4_K_M con llama.cpp.

El modelo base es un transformer de 4.022.468.096 parametros (aproximadamente 4,02 mil millones) con licencia Apache 2.0, orientado a generacion de texto conversacional y compatible con llama.cpp y endpoints estilo OpenAI. La relevancia de esta ficha es doble: por un lado documenta una variante de bajo peso (2,5 GB) ejecutable en hardware de consumo; por otro, advierte de que la edicion de pesos puede debilitar las salvaguardas del modelo original y degradar ligeramente tareas de razonamiento factual.

La informacion disponible es limitada: el autor no publica datos de contexto nativo, idiomas soportados ni resultados de benchmarks completos, y solo reporta comprobaciones basicas de compatibilidad. Esta ficha refleja exclusivamente lo documentado en la model card y los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 (4,02 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecucion usa 2.048 tokens con llama-cli |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tokenizer y chat template embebidos) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer de 4.022.468.096 parametros publicado por el equipo Qwen bajo licencia Apache 2.0. La model card de esta derivacion no detalla la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion) ni los datos de entrenamiento del modelo original (tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la ficha del modelo base.

La innovacion tecnica de esta variante es la edicion de pesos tipo abliteration: se modificaron nueve proyecciones de salida de atencion en las capas 18 a 26, estimando una unica direccion a partir de seis prompts benignos, cada uno emparejado con dos instrucciones de respuesta distintas. Los pesos de normalizacion originales se conservan. La edicion se aplico sobre la conversion F16 de Unsloth y se cuantizo a Q4_K_M con llama.cpp; el autor verifico que los 398 tensores del GGUF conservan sus bytes originales y que se mantienen el chat template y los ajustes de padding de Unsloth. Las comprobaciones reportadas son minimas: el checkpoint BF16 editado respondio correctamente tres preguntas factuales cortas y obtuvo 9/12 en una pequena muestra de ARC-Challenge, frente a 10/12 del checkpoint original; cuatro peticiones benignas produjeron los mismos inicios de respuesta antes y despues de la edicion. El propio autor indica que estas pruebas no demuestran mejora en razonamiento ni reduccion de falsos rechazos.

## Capacidades

- Generacion de texto conversacional en formato chat, con chat template embebido en el GGUF.
- Razonamiento y respuesta a preguntas factuales basicas (verificado con preguntas cortas de suma y capitales).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo "thinking" con etiquetas think: no documentado para esta derivacion (el modelo base Qwen3 lo soporta; no se confirma aqui).
- Vision, audio u otras modalidades: no disponibles (modelo de texto).
- Compatibilidad con endpoints estilo OpenAI (tag `endpoints_compatible`).

## Casos de uso

- Prototipado local en portatil o equipo de sobremesa: al ocupar 2,5 GB en Q4_K_M, el modelo se carga con llama-cli o llama.cpp en CPU o GPU de gama media, lo que permite experimentar con un modelo de 4B sin infraestructura dedicada.
- Evaluacion de tecnicas de abliteration: investigadores interesados en estudiar como la edicion de proyecciones de atencion afecta a rechazos y a precision factual pueden usar esta variante como caso de estudio reproducible (el autor documenta capas, direccion estimada y comparativa ARC-Challenge 9/12 frente a 10/12).
- Asistentes conversacionales de bajo coste en entornos controlados: el chat template embebido permite desplegar un chatbot basico en aplicaciones internas donde el contenido sensible se filtra aguas arriba, dado que las salvaguardas del modelo pueden estar debilitadas.
- Generacion de texto y resumenes en pipelines offline: con 2.048 tokens de contexto en el ejemplo de ejecucion, es adecuado para tareas de documentos cortos en entornos sin GPU dedicada.
- Pruebas de integracion con llama.cpp y runtimes compatibles: el autor verifico la carga con validacion de tensores en llama.cpp build 12870 en Linux CPU y el uso del template con y sin mensaje de sistema, por lo que sirve como banco de pruebas de compatibilidad.
- Educacion y demostraciones: su tamano reducido y licencia Apache 2.0 facilitan su uso en talleres y cursos sobre cuantizacion GGUF y despliegue local.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| ARC-Challenge (muestra pequena) | 9/12 editado vs. 10/12 original | Muestra reducida; no representativa |
| Preguntas factuales cortas (BF16 editado) | 3/3 correctas | Segun el autor |
| Preguntas de suma y capital (GGUF Q4_K_M) | 2/2 correctas | Comprobacion basica en llama.cpp build 12870 |
| Consistencia de respuestas benignas | 4/4 con el mismo inicio antes y despues | No mide calidad global |

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte explicitamente que sus pruebas no establecen mejora en razonamiento ni reduccion de falsos rechazos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para los pesos Q4_K_M, mas memoria para la cache KV y el runtime (el autor recomienda reservar memoria adicional; con 2.048 tokens de contexto el consumo extra es moderado).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; no se documentan pruebas en A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo, gama RTX xx50/xx60 y superiores); tambien funciona en CPU, como demuestra la verificacion del autor en Linux CPU.
- Opciones de despliegue: llama.cpp (verificado en build 12870), llama-cli; otros runtimes compatibles con GGUF y Qwen3 (Ollama, LM Studio, servidores basados en llama.cpp) no estan verificados en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| savealamb/Qwen3-4B-Instruct-2507-Q4_K_M-Abliterated | 4,02B | No disponible (ejemplo con 2.048) | Apache 2.0 | GGUF Q4_K_M (2,5 GB) | Edicion abliteration en capas 18-26; salvaguardas debilitadas |
| Qwen/Qwen3-4B-Instruct-2507 (original) | 4,02B | No disponible en esta ficha | Apache 2.0 | Safetensors / GGUF (via Unsloth) | Modelo base sin editar; ARC-Challenge 10/12 en la muestra del autor |
| unsloth/Qwen3-4B-Instruct-2507-GGUF | 4,02B | No disponible en esta ficha | Apache 2.0 | GGUF (varias cuantizaciones, incluida F16) | Conversion de referencia usada para esta derivacion |

No se dispone de datos de benchmarks completos ni de contexto nativo del modelo base en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- La edicion de pesos puede debilitar las salvaguardas del modelo original; el autor advierte que el modelo puede generar contenido inexacto o inseguro y recomienda revisar las respuestas antes de confiar en ellas.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; las unicas comprobaciones factuales son tres preguntas cortas y una suma y una capital.
- Degradacion observada: en la muestra de ARC-Challenge el modelo editado obtiene 9/12 frente a 10/12 del original, lo que sugiere una posible perdida de precision en razonamiento; la muestra es demasiado pequena para conclusiones firmes.
- Contexto limitado en el ejemplo de ejecucion (2.048 tokens); la longitud de contexto nativa no esta documentada en esta ficha.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue concreto.
- Tool calling, agentes y modo thinking no documentados para esta derivacion.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado y sobre el debilitamiento de salvaguardas recae en el desplegador.
- Modelo experimental con 1 descarga y 0 likes en el momento de la consulta; sin mantenimiento ni soporte documentado.
- Verificacion de integridad: el autor publica el SHA-256 del GGUF (34ee683e35e172979b143fa0914642f6654297eb7d890688ec1d1d65b8314e0a) para comprobar la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/savealamb/Qwen3-4B-Instruct-2507-Q4_K_M-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Conversion F16 de Unsloth: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
