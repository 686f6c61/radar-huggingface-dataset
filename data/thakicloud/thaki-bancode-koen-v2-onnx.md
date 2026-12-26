# ThakiCloud/Thaki-BanCode-KoEn-v2-onnx

## Resumen
Thaki-BanCode-KoEn-v2-onnx es la exportacion a ONNX en FP32 del detector de bloques de codigo ThakiCloud/Thaki-BanCode-KoEn-v2, un clasificador binario (code / no_code) para coreano e ingles pensado como componente de un guardrail tipo BanCode. Lo desarrolla ThakiCloud a partir de un fine-tune de jhu-clsp/mmBERT-small (familia ModernBERT multitilingue, encoder de 256 posiciones de contexto efectivo por el perfil fijado de truncado). No genera texto: dada una entrada, devuelve dos logits y la decision se toma con P(code) > 0,5.

Su relevancia practica es que empaqueta el grafo completo en un unico `model.onnx` (opset 17, sin cuantizar, todos los inicializadores embebidos) para consumidores de ONNX Runtime como el motor TASC de ThakiCloud, evitando reexportar desde PyTorch. El propio repositorio advierte de un fallo grave medido el 2026-12-26: en una prueba aislada marco como codigo el 96,5 % de extractos de log normales (693/718), el 100 % de textos normales en coreano y el 87,9 % de textos normales en ingles de varios parrafos. El autor declara explicitamente un NO-GO como sustituto de su escaner en produccion, por lo que debe tratarse como modelo en evaluacion y no como filtro autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo ModernBERT (mmBERT), clasificacion de secuencia binaria |
| Parametros totales | no disponible (deriva de jhu-clsp/mmBERT-small; el repo pesa 0,6 GB en pesos FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens en inferencia (truncado fijo que descarta los tokens posteriores); contexto nativo del backbone no disponible en la informacion proporcionada |
| Tipos de cuantizacion | ninguna en el repo: exportacion FP32 sin cuantizar; solo aplicaria cuantizacion externa por parte del usuario |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | CC BY-SA 4.0 para pesos y config (modelo base mmBERT-small: MIT) |
| Formato de pesos | ONNX (opset 17, `model.onnx` unico, sin fichero `model.onnx.data`); tokenizer no incluido, se carga desde jhu-clsp/mmBERT-small en la revision `abc32620dd4f6ab06f5fbe905dc25f310618e09f` |

## Arquitectura y entrenamiento
El modelo es un clasificador de secuencia con backbone mmBERT-small de Johns Hopkins University CLSP, un encoder de la familia ModernBERT multilingue. La exportacion convoluciona el grafo a ONNX mediante `torch.onnx.export` con la ruta legacy (`dynamo=False`), opset 17 y pesos sin modificar: 138 inicializadores almacenados en linea y cero referencias a datos externos, verificado con onnx 1.18.0. La paridad frente al modelo PyTorch original es de 1,9e-5 de diferencia maxima absoluta de logits, 250/250 coincidencias de etiqueta y decisiones de umbral identicas.

La firma del grafo tiene dos entradas, `input_ids` y `attention_mask` (int64 `[batch, seq]`, sin `token_type_ids`), y una salida `logits` float32 `[batch, 2]` con `id2label = {0: "code", 1: "no_code"}`. El perfil operativo congelado es de pasada unica, `max_length = 256`, softmax sobre los dos logits y umbral `P(code) > 0,5` sin redondeo.

Sobre el entrenamiento, la model card no redistribuye datos de entrenamiento ni de evaluacion y remite a `NOTICE.md` del repositorio origen; los creditos de los datos y la posible composicion del dataset no estan disponibles en la informacion proporcionada. El tokenizer proviene de mmBERT y usa el tokenizer de Gemma 2 segun los autores de mmBERT, con sus propios terminos, que no cubre la licencia de este repositorio.

## Capacidades
- Clasificacion binaria texto: distingue entre bloque de codigo y texto no codigo sobre entradas en coreano e ingles.
- Uso como guardrail: deteccion de codigo en prompts o salidas de LLM en un escaner tipo BanCode (el caso concreto de ThakiCloud es el motor TASC).
- Inferencia por lotes con ONNX Runtime en CPU, con batching y padding del tokenizer.
- Decision determinista con umbral configurable sobre P(code) (el autor fija 0,5).
- Ejecucion con grafo autocontenido: un solo fichero ONNX, sin dependencias de peso externo.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision ni audio; es un clasificador puro.

## Casos de uso
- Filtro previo de codigo en prompts de LLM: clasificar entradas de usuario antes de enviarlas al modelo para decidir si se aplica politica de bloqueo; funciona sobre fragmentos cortos en coreano o ingles, que es el regimen donde el autor reporta tasas bajas de falsa alarma.
- Auditar respuestas generadas en busca de bloques de codigo: pasa cada respuesta por el clasificador y marca las que exceden el umbral `P(code) > 0,5` antes de un reenvio o publicacion.
- Deteccion de lenguaje en pipelines de documentacion bilingues ko/en: separar parrafos o celdas que contienen codigo de los que no, siempre limitado a segmentos de menos de 256 tokens.
- Modulo de alerta en un escaner de seguridad propio: usar el modelo ONNX como capa adicional que genera evidencia, sin poder de bloqueo, combinado con reglas y revision humana.
- Evaluacion comparativa de guardrails: punto de referencia abierto frente a escaneres propios en un banco de pruebas controlado, gracias a la paridad numerica verificada con el original PyTorch.
- Despliegue en dispositivos o entornos sin GPU: inferencia con ONNX Runtime en CPU por lotes, en entornos donde no se puede ejecutar el stack de PyTorch completo.
- Preetiquetado de datasets ko/en en un proceso supervisado: marcar candidatos a contener codigo y revisar manualmente, dado el nivel de falsos positivos reportado en textos largos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo publicado en este repositorio es el de la prueba aislada del 2026-12-26, que reporta un comportamiento deficiente:

| Prueba (prueba aislada, 2026-12-26) | Resultado |
|---|---|
| Extractos de log normales marcados como codigo | 96,5 % (693 / 718) |
| Textos normales en coreano marcados como codigo | 100 % |
| Textos normales en ingles de varios parrafos marcados como codigo | 87,9 % |
| Paridad frente al PyTorch original | max |Δlogit| 1,9e-5; 250/250 etiquetas; umbral identico |

El autor indica que las tasas casi nulas de falsa alarma de la model card original corresponden a prosa y documentacion cortas, no a logs, tablas ni texto de varios parrafos, y fija su decision como NO-GO para sustituir su escaner de produccion. Los numeros completos de la tabla estan en la seccion 4 de la model card de origen.

## Requisitos de hardware
- VRAM/tamano: el repositorio ocupa 0,6 GB en FP32; con un backbone de tamano "small", la inferencia cabe holgadamente en memoria de sistema (CPU) y en cualquier GPU consumer con unos pocos GB de VRAM.
- GPU recomendadas: no requiere GPU; se ejecuta con `CPUExecutionProvider`. Cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT) habria que cuantificarla o perfilarla, aunque el autor no ofrece cifras.
- GPU consumer: si, cabe en cualquier RTX o GTX moderna incluso sin cuantizar; el cuello de botella real sera el propio ONNX Runtime y el batching, no la memoria.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), integracion en el motor TASC de ThakiCloud, y conversion adicional a llama.cpp/Ollama o TGI no aplica porque no es un modelo generativo.
- Latencia y throughput: no disponibles. El autor solo fija el perfil operativo (pasada unica, `max_length = 256`, clasificacion binaria), sin cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thaki-BanCode-KoEn-v2-onnx | Clasificador binario codigo/no codigo (ko, en), ONNX | no disponible (mmBERT-small) | 256 tokens en inferencia | CC BY-SA 4.0 | Hugging Face (35 descargas) |
| ThakiCloud/Thaki-BanCode-KoEn-v2 | Mismo modelo en formato original (referencia) | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face, revision `a818f1ff186dc3e091e65165a9b795da08b44d89` |
| jhu-clsp/mmBERT-small | Encoder multilingue base (ModernBERT) | no disponible | no disponible | MIT | Hugging Face, revision `abc32620dd4f6ab06f5fbe905dc25f310618e09f` |
| Clasificadores de codigo de la libreria de guardrails de NVIDIA (BanCode) | Detector de bloques de codigo | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de terceros dedicados a la misma tarea no esta disponible en la informacion proporcionada; los unicos elementos comparables son el propio modelo origen y su backbone.

## Limitaciones y advertencias
- Falsos positivos severos documentados: 96,5 % de extractos de log normales, 100 % de textos normales en coreano y 87,9 % de textos normales en ingles de varios parrafos clasificados como codigo en la prueba aislada del 2026-12-26.
- El autor recomienda no usarlo solo para bloquear trafico y declara un NO-GO como reemplazo de su escaner de produccion.
- Ventana efectiva de 256 tokens con truncado que descarta lo posterior: cualquier documento mas largo se clasifica solo por su prefijo.
- Alcance limitado a coreano e ingles; otros idiomas no estan soportados.
- Riesgo de alucinacion no aplica en sentido generativo, pero si el riesgo de clasificacion erronea en dominios no vistos en el entrenamiento (logs, tablas, texto largo).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia CC BY-SA 4.0: obliga a atribucion (ThakiCloud, derivado de jhu-clsp/mmBERT-small) y a compartir bajo la misma licencia las obras derivadas; para uso comercial interno conviene revisar `LICENSE.md` y `NOTICE.md`.
- El tokenizer no esta incluido: se carga desde jhu-clsp/mmBERT-small, sujeto a los terminos de mmBERT y, segun los autores, a los terminos de uso de Gemma 2 para el tokenizer.
- Revision fijada del tokenizer (`abc32620dd4f6ab06f5fbe905dc25f310618e09f`): usar otra revision puede romper la paridad de predicciones.

## Enlaces
- Modelo ONNX: https://huggingface.co/ThakiCloud/Thaki-BanCode-KoEn-v2-onnx
- Modelo origen: https://huggingface.co/ThakiCloud/Thaki-BanCode-KoEn-v2
- Backbone: https://huggingface.co/jhu-clsp/mmBERT-small
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Revision del tokenizer: https://huggingface.co/jhu-clsp/mmBERT-small/tree/abc32620dd4f6ab06f5fbe905dc25f310618e09f
