# Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit

## Resumen

Ministral-3-14B-Instruct-2512-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Mistral AI Ministral-3-14B-Instruct-2512, publicada por Xylolabs. El modelo original es un transformer de tipo Mistral 3 con 13.506.073.600 parametros (aproximadamente 13,5 mil millones), orientado a generacion de texto y conversacion con instrucciones. Esta version esta pensada especificamente para ejecucion en Apple Silicon mediante el framework MLX, lo que permite desplegar un modelo de 14B en equipos Mac con memoria unificada relativamente modesta.

La relevancia de esta ficha radica en que es una cuantizacion optimizada para hardware de consumo de Apple: el repositorio ocupa 14,4 GB y, segun la model card, cabe en un MacBook Pro o Mac mini con 24 GB de memoria unificada (con contexto de 8K) y en equipos de 36 GB o mas (con contexto de 32K). La cuantizacion es de 8 bits affine con grupo de 64, manteniendo normas, escalas y sesgos en BF16, y se evalua frente al modelo BF16 de referencia con metricas de divergencia KL y acuerdo top-1.

El modelo hereda la licencia Apache 2.0 del modelo base, lo que facilita su uso comercial. No obstante, la informacion disponible sobre el modelo original (idiomas, contexto nativo, datos de entrenamiento) es limitada en la model card de esta cuantizacion, por lo que varios datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral 3, segun tag `mistral3`) |
| Parametros totales | 13.506.073.600 (~13,5B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card (8K en equipos de 24 GB); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | MLX 8-bit affine (grupo 64, normas/escalas/sesgos en BF16); existe una variante MLX 4-bit OBS del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 14,4 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla del tag `mistral3`, que lo situa en la familia Mistral 3 de Mistral AI. Se trata de un transformer de 13,5 mil millones de parametros con ajuste de instrucciones (Instruct), segun la nomenclatura del modelo base `mistralai/Ministral-3-14B-Instruct-2512-BF16`. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: 8 bits affine con grupo de 64, manteniendo normas, escalas y sesgos en BF16, y una calibracion OBS (Hessian) para la variante de 4 bits. El autor reporta metricas de fidelidad frente al modelo BF16 de referencia: divergencia KL media de 0,013054 y acuerdo top-1 del 95,48% en WikiText-2, y KL de 0,007901 con acuerdo top-1 del 96,58% en prosa reservada (held-out). Estos valores indican una degradacion muy baja respecto al modelo original en 8 bits.

## Capacidades

- Generacion de texto y conversacion con instrucciones (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones heredadas del modelo Instruct base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.
- Ejecucion nativa en Apple Silicon mediante MLX (`mlx_lm.generate`).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno en un MacBook Pro o Mac mini con 24 GB de memoria unificada, con contexto de hasta 8K, sin depender de servicios en la nube.
- Generacion de texto y redaccion asistida en equipos de desarrollo: con 32K de contexto en equipos de 36 GB o mas, permite procesar documentos largos y mantener coherencia en tareas de redaccion.
- Prototipado de aplicaciones de IA en Apple Silicon: al ejecutarse con MLX y `mlx_lm`, sirve para validar pipelines de generacion de texto en local antes de escalar a infraestructura mayor.
- Procesamiento de documentos y resumen en local: la ventana de 32K en equipos con memoria suficiente permite resumir y extraer informacion de documentos extensos sin salir del dispositivo.
- Desarrollo y pruebas de agentes conversacionales: el formato Instruct y la licencia Apache 2.0 facilitan integrar el modelo en prototipos de asistentes y evaluar su comportamiento sin coste de licencia.
- Investigacion en cuantizacion: el repositorio incluye metricas de KL y acuerdo top-1 frente al BF16, lo que lo convierte en un caso de estudio util para comparar tecnicas de cuantizacion (8-bit affine frente a 4-bit OBS).
- Uso educativo y demos offline: al caber en hardware de consumo Apple, permite demostraciones de generacion de texto sin conexion en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo reporta metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16 normas/escalas/sesgos) | 14,35 GB | 0,013054 | 95,48% | 0,007901 | 96,58% |
| MLX 4-bit OBS (mixta 4/6/8-bit affine g=64) | 7,82 GB | 0,028965 | 91,38% | 0,023139 | 92,43% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14,35 GB de pesos en 8 bits; el repositorio ocupa 14,4 GB.
- Cabe en Apple Silicon con memoria unificada de 24 GB (contexto 8K), 36 GB, 48 GB, 64 GB, 128 GB y 256 GB (contexto 32K en todos los casos superiores a 24 GB).
- GPU recomendadas: no aplica GPU dedicada; esta optimizado para Apple Silicon (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra).
- Cabe en GPU de consumo: no disponible para CUDA; el formato es MLX, especifico de Apple Silicon.
- Opciones de despliegue: MLX (`mlx_lm.generate`), segun la model card. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan indicadas para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit | ~13,5B | 32K (8K en 24 GB) | Apache 2.0 | MLX safetensors | Cuantizacion 8-bit para Apple Silicon |
| Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit | ~13,5B | no disponible | Apache 2.0 | MLX safetensors | Variante 4-bit OBS, 7,82 GB, mayor degradacion (KL 0,029) |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | ~13,5B | no disponible | Apache 2.0 | safetensors BF16 | Modelo base de referencia, sin cuantizar |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: KL de 0,013 y acuerdo top-1 del 95,48% en WikiText-2 frente al BF16, lo que puede afectar a tareas sensibles a la precision.
- El contexto maximo practico depende de la memoria unificada: 8K en equipos de 24 GB y 32K en equipos de 36 GB o mas; superar estos limites puede provocar fallos de memoria.
- Solo es ejecutable en Apple Silicon con MLX; no es compatible con CUDA, vLLM, llama.cpp ni otras pilas de inferencia sin conversion adicional.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo base en la documentacion proporcionada.
- El modelo base es Instruct, por lo que puede generar contenido plausible pero incorrecto; se recomienda validacion en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia y condiciones del modelo base original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Variante 4-bit: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit
- Repositorio del autor (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
