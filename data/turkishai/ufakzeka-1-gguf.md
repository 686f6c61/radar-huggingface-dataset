# turkishai/ufakzeka-1-GGUF

## Resumen

ufakzeka-1 GGUF es la version cuantizada en formato GGUF del modelo turco ufakai/ufakzeka-1, un modelo de chat de 151 millones de parametros entrenado desde cero por ufak AI. Lo distribuye el usuario turkishai como copia con pesos identicos al repositorio original ufakai/ufakzeka-1-GGUF, pensada para ejecucion local con llama.cpp, Ollama y LM Studio. Su arquitectura es Qwen3 estandar y su tokenizador es un BPE a nivel de byte entrenado en turco.

El modelo esta disenado como experimento de investigacion para conversacion corta en turco y aritmetica de columna en un solo turno. El repositorio publica dos ficheros GGUF: uno en f16 de 367 MB y otro en q8_0 de 196 MB. El autor no publica version en 4 bits porque en un checkpoint anterior la cuantizacion a 4 bits degradaba la perplejidad un 5 % y alteraba las respuestas greedy.

Su relevancia ahora radica en que el pre-tokenizador propio de este modelo se integro en llama.cpp el 18 de septiembre de 2026, por lo que las builds recientes del motor lo ejecutan sin cambios. Ademas, el repositorio documenta de forma explicita la paridad numerica con Transformers, algo poco habitual en este tipo de publicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 estandar (transformer denso) |
| Parametros totales | 182.492.928 segun metadatos del Hub; 151M citados en la model card |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16 y q8_0; no se publica version en 4 bits |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en su variante densa, con 151 millones de parametros segun la model card (los metadatos del Hub reflejan 182.492.928 pesos completos). El tokenizador es un BPE a nivel de byte entrenado especificamente en turco. Su pre-tokenizador corresponde al patron de Qwen2 pero sin la regla de contracciones inglesas (`'s`, `'d`, `'m`, `'ll`), lo que evita que sufijos turcos con apostrofo como `Ankara'da` o `Ali'den` se partan de forma distinta a la vista en el entrenamiento. El fichero GGUF declara `tokenizer.ggml.pre = "ufakzeka"`, nombre que las builds de llama.cpp anteriores al 18 de septiembre de 2026 no reconocen y rechazan con el error `unknown pre-tokenizer type: 'ufakzeka'`.

El repositorio no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos remiten al informe tecnico arXiv:2609.25081 y a la model card original. Si se conocen los procesos de cuantizacion y su validacion: la tokenizacion es identica a la de Transformers en ambos ficheros; en f16 la diferencia media de logits es de 0,002 nats sin cambios en el top-1 sobre 34 posiciones muestreadas, y en q8_0 es de 0,03 nats con un unico cambio de top-1. Ambos ficheros coinciden en las respuestas greedy en 8 de 8 prompts. Se incluyen sumas de verificacion en `SHA256SUMS`.

## Capacidades

- Generacion de texto conversacional en turco, con capacidad de mantener una conversacion corta.
- Aritmetica de columna en un solo turno, siempre que se concedan al menos 420 tokens nuevos de generacion.
- Muestreo recomendado: temperatura 0,3, top_k 40, top_p 0,9, min_p 0, sin penalizacion de repeticion y sin DRY (ambas suprimen tokens de digitos repetidos y rompen la aritmetica de columna).
- No dispone de tool calling ni de function calling documentados.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento.
- Soporte multilingue limitado al turco (etiqueta de idioma `tr`).

## Casos de uso

- Experimentacion con modelos pequenos en turco: permite ejecutar un chat turco de 151M parametros en un portatil sin GPU, util para investigacion sobre modelos diminutos en lenguas con menos recursos.
- Evaluacion comparativa de cuantizaciones: el repositorio plantea expresamente comparar las respuestas de f16 y q8_0 sobre el mismo conjunto de preguntas matematicas, lo que sirve para estudiar el impacto de la cuantizacion en un modelo pequeno.
- Pruebas de aritmetica sencilla en turco: con los ajustes de muestreo indicados y 420 tokens de generacion, el modelo resuelve sumas de columna de un turno, como el ejemplo de 118 mas 227 kasas de limon documentado en la model card.
- Validacion de integraciones de llama.cpp: por su pre-tokenizador no estandar, es un caso de prueba util para verificar que una build de llama.cpp, Ollama o LM Studio soporta el nombre `ufakzeka` en lugar de forzar la regla `qwen2`.
- Prototipado de interfaces de chat en turco con latencia minima: al ocupar 196 MB en q8_0 y ejecutarse en CPU, permite construir demos de conversacion turca en entornos con recursos muy limitados.
- Docencia sobre tokenizacion: ilustra de forma concreta como una regla de contraccion inglesa aplicada a un tokenizador turco degrada la perplejidad (de 15,4 a 19,0 en el ejemplo del repositorio) y altera dos de seis respuestas greedy.
- Generacion de texto turco en entornos sin conectividad: al ser un fichero GGUF autocontenido de 196 a 367 MB, puede distribuirse en dispositivos aislados para experimentos de generacion offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo documenta metricas de paridad entre cuantizaciones y Transformers:

| Metrica | ufakzeka-1-f16.gguf | ufakzeka-1-q8_0.gguf |
|---|---|---|
| Tamano | 367 MB | 196 MB |
| Tokenizacion frente a Transformers | Identica | Identica |
| Diferencia media de logits | 0,002 nats | 0,03 nats |
| Cambios en top-1 (34 posiciones muestreadas) | 0 | 1 |
| Respuestas greedy coincidentes | 8 de 8 prompts | 8 de 8 prompts |
| Perplejidad con regla `qwen2` en lugar de regla propia | 19,0 frente a 15,4 | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en ambos casos. El fichero q8_0 ocupa 196 MB y el f16 ocupa 367 MB en disco; con la sobrecarga de contexto, la memoria necesaria sera de unos cientos de megabytes a menos de 1,5 GB.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo es viable en cualquier GPU consumer actual y tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de memoria, y tambien en modo solo CPU.
- Opciones de despliegue: llama.cpp (build posterior al 18 de septiembre de 2026, o anterior con el parche `llama.cpp-ufakzeka-pretok.patch`), Ollama y LM Studio (cuando incorporen una version de llama.cpp con el cambio). Comando de referencia en la model card: `llama-cli -m ufakzeka-1-q8_0.gguf --temp 0.3 --top-k 40 --top-p 0.9 --min-p 0 --repeat-penalty 1.0 --dry-multiplier 0 -n 520`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ufakzeka-1 GGUF (este) | 151M segun model card; 182,5M en metadatos | No disponible | Qwen3 denso | Apache 2.0 | GGUF en Hugging Face; base en safetensors |
| Modelprefix: ufakai/ufakzeka-1 (original) | Mismos pesos | No disponible | Qwen3 denso | Apache 2.0 | Hugging Face (repositorio base) |
| Alternativas de mismo tamano en turco | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada, fuera del propio modelo base sin cuantizar, que comparte pesos y licencia.

## Limitaciones y advertencias

- Es un modelo de investigacion de 151M parametros, no un asistente: inventa hechos que no conoce y no sabe escribir codigo.
- Puede perder una respuesta aritmetica correcta en un turno de seguimiento, incluso si acerto en el primero.
- Puede confundir quien es quien tras una narracion larga.
- Sin conocimiento posterior al verano de 2026.
- Solo turco: la etiqueta de idioma del Hub es `tr` y no se documenta soporte de otras lenguas.
- El pre-tokenizador propio obliga a usar builds recientes de llama.cpp; las anteriores fallan al cargar el fichero. Renombrar el fichero a la regla `qwen2` lo hace cargar, pero degrada la perplejidad de 15,4 a 19,0 y altera respuestas greedy, por lo que el autor no distribuye ningun fichero con ese cambio.
- El parche `llama.cpp-ufakzeka-pretok.patch` se corto contra el commit `b49650a` del 17 de septiembre de 2026; arboles mas nuevos pueden rechazarlo. Los cambios son 15 lineas en 4 ficheros y se pueden aplicar a mano.
- No se publica cuantizacion en 4 bits: en un checkpoint anterior empeoraba la perplejidad un 5 % y cambiaba las respuestas greedy.
- Con penalizacion de repeticion o con DRY activados, la aritmetica de columna se rompe porque se suprimen tokens de digitos repetidos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de la licencia; la model card del repositorio pide citar el trabajo original en lugar de la copia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/turkishai/ufakzeka-1-GGUF
- Modelo base original: https://huggingface.co/ufakai/ufakzeka-1
- GGUF original del autor: https://huggingface.co/ufakai/ufakzeka-1-GGUF
- Revision concreta del original citada: https://huggingface.co/ufakai/ufakzeka-1-GGUF/tree/1f9d8b57da7dc8ed34e5a8d38b1ae32c7814d12a
- Informe tecnico: https://arxiv.org/abs/2609.25081
- Tarjeta de experimento: https://turkishai-blog.static.hf.space/kartlar/ufakzeka-1-gguf.html
- Articulo relacionado sobre seleccion de pruebas en turco: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Indice de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Dataset de matematicas citado: https://huggingface.co/datasets/BILGEM-AI/Bilge-Tiny-MathQs
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
