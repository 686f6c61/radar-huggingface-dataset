# NoxNotreve/LFM2.5-8B-A1B-LiteRT-LM-NPU-GPU

## Resumen

LFM2.5-8B-A1B-LiteRT-LM-NPU-GPU es un paquete de despliegue del modelo mixto de expertos LiquidAI/LFM2.5-8B-A1B, preparado por el usuario NoxNotreve para ejecutarse en moviles Android mediante LiteRT-LM. El modelo base es un MoE de 8.000 millones de parametros totales con 4 de 32 expertos activos por token, y este repositorio lo distribuye en dos bundles cuantizados a int4 (GPTQ por canal) pensados para hardware movil concreto: uno optimizado para la NPU Hexagon del Snapdragon 8 Gen 1 (SM8450) y otro para GPU o CPU en cualquier dispositivo arm64.

La relevancia de esta ficha no esta en el modelo en si, sino en el trabajo de empaquetado: se han eliminado 88 de los 704 expertos para que el conjunto de pesos quepa en la memoria mapeable del DSP del chip, y se han resuelto problemas concretos de delegacion en GPU (activaciones fp32 en lugar de fp16) y de reinicio de estado en conversaciones multi-turno. El resultado es un modelo de razonamiento de 8B que corre en un telefono a velocidades de 6 tok/s en decodificacion, con contexto de 4096 tokens en NPU y 8192 en GPU.

Se trata de un artefacto muy especializado: solo texto, solo ingles declarado, y con un conjunto de pruebas empiricas limitado. No hay suite de benchmarks publicada y el autor documenta explicitamente un fallo en una prueba de needle-in-a-haystack con 3000 tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) sobre transformer, con short-convolution (LFM2.5), empaquetado para LiteRT-LM |
| Parametros totales | 8B (modelo base); 4,27 GB de pesos int4 completos, 3,99-4,07 GB tras poda de expertos |
| Parametros activos | 4 de 32 expertos por token (modelo base) |
| Longitud de contexto | 4096 tokens (bundle NPU); 8192 tokens (bundle GPU/CPU) |
| Tipos de cuantizacion | GPTQ int4 por canal; activaciones int16 en NPU y fp32 en GPU |
| Idiomas soportados | Ingles (declarado); traduccion basica observada de forma cualitativa |
| Licencia | lfm1.0 (licencia "other" del modelo base) |
| Formato de pesos | `.litertlm` (LiteRT-LM), derivado de checkpoint bf16 |

## Arquitectura y entrenamiento

El modelo base es LFM2.5-8B-A1B de LiquidAI, un transformer con mezcla de expertos que activa 4 de 32 expertos por token. Este repositorio no entrena nada: parte del checkpoint en bf16 y aplica cuantizacion GPTQ int4 por canal. Embedding y lm_head se comparten. La innovacion principal del empaquetado es la poda de 88 de los 704 expertos totales (quedan 24-32 por capa), seleccionados por su baja frecuencia de activacion sobre Dolly-15k en ingles; esos expertos representaban el 1,44% de las selecciones del router en conjunto y el 3,41% en la peor capa. Los expertos eliminados tambien se retiran del router, de modo que el siguiente candidato ocupa su lugar.

En el bundle NPU, los expertos conservados se ejecutan todos en cada token y el router enmascara los no elegidos; el autor midio grafos separados por experto y resultaron como maximo un 30% mas rapidos, a costa de mas de 600 grafos. Un unico grafo cubre prompt y decodificacion, un token por llamada, por lo que la velocidad de prompt iguala a la de decodificacion en NPU. El bundle NPU usa tres contextos QNN de aproximadamente 1,3 GB cada uno (1.276 / 1.245 / 1.225 MB), uno por proceso, compilados con QAIRT 2.50.0.260828 para Hexagon v69. El bundle GPU/CPU usa las mismas capas fully-connected en int4 con activaciones fp32 (a fp16 el modelo solo emite saltos de linea) y reinicia el estado de la short-convolution al inicio de cada conversacion mediante `state × min(position, 1)`. La plantilla de chat fue reescrita para el motor de plantillas de LiteRT-LM, anadiendo `<|endoftext|>` como token de parada adicional. No se documentan datos de entrenamiento, numero de tokens, RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento: el modelo razona con etiquetas think antes de responder.
- Razonamiento aritmetico basico verificado de forma cualitativa (17 × 23 = 391, correcto).
- Traduccion basica: una traduccion al frances se verifico como correcta tras un razonamiento largo.
- Generacion de texto largo: una historia de aproximadamente 600 tokens se completo limpiamente.
- Ejecucion en dispositivo sin conexion, con backend NPU (Hexagon), GPU o CPU sobre LiteRT-LM.
- Servido mediante endpoint compatible con OpenAI a traves de la app AutoDroid Studio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.
- Solo texto: el autor lo indica explicitamente.

## Casos de uso

- Asistente de razonamiento offline en Android: el modelo puede ejecutar tareas de deduccion y aritmetica basica sin red, usando el bundle GPU con 8192 tokens de contexto; adecuado para escenarios de privacidad donde los datos no deben salir del dispositivo.
- Servidor local en telefono via API OpenAI: AutoDroid Studio expone el modelo con un endpoint compatible, lo que permite conectar clientes existentes y prototipar agentes ligeros en un movil.
- Traduccion puntual en dispositivo: se ha verificado una traduccion al frances correcta tras razonamiento extendido; util para traducciones de frases sueltas en apps sin conectividad.
- Generacion creativa corta: la produccion de una historia de 600 tokens sin cortes lo hace viable para borradores y textos breves generados localmente.
- Evaluacion de despliegue NPU en hardware movil: el bundle sirve como referencia practica para medir latencia, consumo y limites del DSP Hexagon v69 con modelos MoE cuantizados.
- Prototipado de aplicaciones LiteRT-LM: los dos bundles y las instrucciones de ejecucion permiten validar pipelines de inferencia on-device antes de invertir en infraestructura mayor.
- Demostracion educativa de cuantizacion y poda de expertos: el repositorio documenta decisiones de ingenieria (poda por frecuencia de router, activaciones fp32 en GPU, reinicio de estado) reutilizables en otros empaquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta mediciones de rendimiento en dispositivo sobre un Samsung Galaxy S22 Ultra (SM-S908E) con LiteRT-LM CLI en los nucleos grandes:

| Metrica | NPU | GPU | CPU |
|---|---:|---:|---:|
| Decodificacion | 6,0-6,1 tok/s | 6,3 tok/s | 3,66 tok/s |
| Prompt | 6,0 tok/s | 12,6 tok/s | 9,7 tok/s |
| Carga | ~10-16 s | 25 s (CLI), 65-70 s en app | 32 s |
| RAM | tres procesos, casi todo el DSP | ~4,7 GB | 3,8 GB (fichero mapeado) |

En una app Android en segundo plano, con nucleos pequenos alimentando el trabajo, el bundle NPU rindio 4,4-4,9 tok/s y el de GPU completo tres chats limpios consecutivos.

## Requisitos de hardware

- NPU: exclusivamente Snapdragon 8 Gen 1 (SM8450), Hexagon v69. Requiere QAIRT 2.50 (`libQnnHtp.so`, `libQnnSystem.so`, `libQnnHtpV69Stub.so`, `libQnnHtpV69Skel.so`), una libreria de dispatch con contextos en procesos worker (la estandar falla con `Failed to create QNN context: 1002`) y `litert_lm_advanced_main` compilado para Android arm64.
- El bundle NPU ocupa casi todo el DSP: cargar otro modelo NPU o de imagen en paralelo hace fallar la carga. Presupuesto de proceso recomendado: `LITERT_QNN_PROCESS_BUDGET_MB=1500`.
- GPU/CPU: cualquier telefono arm64 con RAM suficiente; aproximadamente 4,7 GB en GPU y 3,8 GB en CPU.
- En consumer GPU de escritorio no se documenta soporte: el formato `.litertlm` esta orientado a LiteRT-LM en Android, no a vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 6 tok/s de decodificacion en NPU y GPU; 12,6 tok/s de prompt en GPU. En app, 4,4-4,9 tok/s en NPU.
- Para ejecuciones largas en NPU desde shell con pantalla apagada hay que mantener un wake lock; de lo contrario el kernel de Samsung reinicia el DSP a mitad de la ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-LiteRT-LM (este) | 8B totales, 4/32 expertos activos | 4096 (NPU) / 8192 (GPU) | LiteRT-LM en Android (NPU/GPU/CPU) | lfm1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM2.5-8B-A1B (base) | 8B totales, 4/32 expertos activos | no disponible | Multiples frameworks segun formato original | lfm1.0 | Hugging Face |
| Gemma 4 E4B LiteRT-LM SM8450 (referencia del autor) | no disponible | no disponible | LiteRT-LM en Snapdragon 8 Gen 1 | no disponible | Hugging Face (repo de assassinshadow) |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto y solo ingles declarado; el rendimiento en otros idiomas no esta garantizado y los expertos podados se seleccionaron sobre texto ingles, por lo que capacidades en codigo u otros idiomas pueden haberse degradado.
- Fallo documentado en needle-in-a-haystack con prompt de 3000 tokens: encontro uno de dos codigos ocultos y luego listo lineas irrelevantes hasta agotar el contexto de 4096.
- Una peticion de haiku consumio los 400 tokens contando silabas dentro del bloque de razonamiento y nunca respondio.
- No hay suite de benchmarks detras del modelo; las comprobaciones son cualitativas y escasas.
- Riesgo de alucinacion no cuantificado; el modo de razonamiento puede alargarse en exceso y agotar el presupuesto de tokens.
- La poda de 88 expertos (1,44% de selecciones del router, hasta 3,41% en la peor capa) introduce una perdida de capacidad no medida formalmente.
- Licencia lfm1.0: revisar condiciones de uso comercial antes de desplegar en produccion.
- El bundle NPU monopoliza el DSP del Snapdragon 8 Gen 1; no coexiste con otros modelos NPU o de imagen.
- Requiere runtime propietario de Qualcomm (QAIRT 2.50) no incluido y una libreria de dispatch parcheada, lo que complica la reproducibilidad fuera de la app AutoDroid Studio.
- El repositorio registra 0 descargas y 0 likes, sin validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NoxNotreve/LFM2.5-8B-A1B-LiteRT-LM-NPU-GPU
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- LiteRT-LM (GitHub): https://github.com/google-ai-edge/LiteRT-LM
- Runtime parcheado y worker (repo de referencia): https://huggingface.co/assassinshadow/Gemma-4-E4B-it-text-SM8450-LiteRT-LM-NPU/tree/main/runtime
- AutoDroid Studio (Google Play): https://play.google.com/store/apps/details?id=com.assassinshadow.aiserver
