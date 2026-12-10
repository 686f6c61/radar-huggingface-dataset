# qualcomm-ai-hub-community/Qwen3.5-4B-Hi-Fi-fraQtl

## Resumen

Qwen3.5-4B-Hi-Fi-fraQtl es una cuantizacion GGUF en Q4_K del modelo Qwen3.5-4B de Alibaba Qwen, publicada por el usuario fraQtl y redistribuida en el hub comunitario qualcomm-ai-hub-community. No es un modelo nuevo, sino una version comprimida a 4 bits con un objetivo concreto: minimizar la divergencia respecto al modelo original en bf16 sin aumentar el tamano del fichero respecto a las cuantizaciones Q4_K_M de referencia. El modelo base tiene 4.205.751.296 parametros y una licencia Apache 2.0.

La propuesta diferencial es tecnica: en lugar de aplicar la cuantizacion estandar de llama.cpp, el autor reescribe el redondeo de los bloques Q4_K, Q5_K y Q6_K usando redondeo GPTQ ponderado por la matriz de Hessian, y reasigna a Q5_K los ocho tensores con mayor coste de compresion, todo ello manteniendose dentro del presupuesto de bytes de un Q4_K_M. El resultado, segun la model card, es un fichero de 2,73 GB con una KL de 0,01817 en tareas de instrucciones y tool calling y 0,01217 en conocimiento y razonamiento, frente a 0,02351 y 0,01472 del Q4_K_M mas descargado.

Es relevante ahora porque el despliegue en dispositivo (edge, moviles, NPU Snapdragon) exige modelos de menos de 3 GB sin renunciar demasiado a la fidelidad del original. Esta build se ejecuta en llama.cpp estandar, sin runtime propietario, lo que facilita su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B; arquitectura exacta no disponible en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (build principal), con 8 tensores elevados a Q5_K; el repo de referencia incluye Q4_K_M, Q4_K_S e IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del fichero | 2.732.070.048 bytes (2,73 GB) |
| SHA-256 | b93c37b104a8e548187f36d39cde88116df28cc7588036c7975418ad8dca16b5 |
| Runtime probado | llama.cpp b12079 (stock) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer de 4,2 mil millones de parametros desarrollado por el equipo Qwen de Alibaba. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. Tampoco se especifica si emplea attention lineal, decodificacion especulativa u otras innovaciones de inferencia.

La innovacion de esta ficha reside en el proceso de cuantizacion, no en el entrenamiento. El autor aplica dos tecnicas sobre el formato nativo de llama.cpp: primero, redondeo GPTQ ponderado por Hessian (Frantar et al., 2022) dentro de los propios bloques Q4_K, Q5_K y Q6_K, reutilizando las escalas y minimos de bloque de llama-quantize y las estadisticas de una matriz de importancia propia; segundo, asignacion de bits basada en el coste medido de compresion por tensor, elevando los ocho tensores mas costosos a Q5_K sin superar el presupuesto de bytes de un Q4_K_M. Segun la model card, el redondeo aporta -20,7 % de KL en tarea y -13,5 % en general, y la reasignacion de bits anade hasta -22,7 % y -17,3 % respectivamente frente al Q4_K_M de referencia.

## Capacidades

- Generacion de texto conversacional y continuacion de texto.
- Seguimiento de instrucciones (evaluado con IFEval en la model card).
- Tool calling y function calling (incluido en el conjunto de evaluacion "task").
- Razonamiento y conocimiento general (conjunto "general").
- Razonamiento matematico basico (evaluado con GSM8K).
- Modo thinking del modelo base (la model card indica que las pruebas se hicieron con thinking desactivado, lo que implica que el modelo base lo soporta).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles; la model card indica explicitamente "Text model".

## Casos de uso

- Asistente conversacional en dispositivo: con 2,73 GB y ejecucion en llama.cpp estandar, cabe en moviles de gama alta y mini-PC, permitiendo conversaciones multi-turno sin conexion a la nube.
- Tool calling en agentes locales: la build preserva mejor que Q4_K_M el comportamiento de instrucciones y llamadas a herramientas (KL 0,01817 frente a 0,02351), lo que la hace adecuada para agentes que orquestan APIs desde un dispositivo edge.
- Generacion de codigo asistida en IDE: el modelo puede integrarse en extensiones de editor que ejecutan inferencia local, evitando enviar el codigo del usuario a servidores externos.
- Clasificacion y extraccion de informacion: para tareas de etiquetado, resumen o extraccion de entidades en lotes pequenos sobre hardware de consumo, el modelo ofrece un equilibrio razonable entre calidad y huella de memoria.
- Prototipado rapido de aplicaciones LLM: al ser un GGUF compatible con llama.cpp, Ollama y servidores OpenAI-compatibles, sirve para validar productos antes de migrar a modelos mayores.
- Despliegue en NPU Snapdragon: el autor publica una build especifica para NPU (Qwen3.5-4B-NPU-GGUF), orientada a dispositivos moviles con aceleracion dedicada.
- Educacion e investigacion: util para estudiar el efecto de tecnicas de cuantizacion (GPTQ, imatrix) sobre la fidelidad del modelo sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificacion greedy, thinking off, llama.cpp b12079):

| Metrica | fraQtl Hi-Fi Q4_K | Q4_K_M (unsloth) | Diferencia |
|---|---|---|---|
| KL tarea (instrucciones + tool calling) | 0,01817 | 0,02351 | -22,7 % [-28,2; -16,0] |
| KL general (conocimiento + razonamiento) | 0,01217 | 0,01472 | -17,3 % [-27,2; -8,4] |
| GSM8K (/250) | 226 | 227 | no significativa (p = 1,00) |
| IFEval (/250) | 193 | 194 | no significativa (p = 1,00) |
| Tamano | 2.732.070.048 B | 2.740.937.888 B | ligeramente menor |

Comparacion de KL con otras cuantizaciones del mismo repo de referencia:

| Fichero | Bytes | KL tarea | KL general |
|---|---|---|---|
| fraQtl Hi-Fi Q4_K | 2.732.070.048 | 0,01817 | 0,01217 |
| Q4_K_M (unsloth) | 2.740.937.888 | 0,02351 | 0,01472 |
| Q4_K_S (unsloth) | 2.590.430.368 | 0,02842 | 0,01729 |
| IQ4_NL (unsloth) | 2.579.944.608 | 0,03276 | 0,01908 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible. La KL mide cercania al modelo original, no acierto en tareas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,8-3,2 GB para el fichero mas overhead de contexto; con 4K de contexto adicional, alrededor de 3,5 GB.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores; tambien en GPUs integradas con memoria unificada suficiente.
- GPU de datacenter: A100, H100 y L40S lo ejecutan con holgura y permiten alto throughput por batching.
- CPU: viable en x86 moderno con AVX2; el modelo esta pensado para edge y on-device.
- Moviles: la build NPU del mismo autor esta orientada a Snapdragon; la build GGUF estandar puede ejecutarse en llama.cpp para Android.
- Opciones de despliegue: llama.cpp (probado con b12079), Ollama, servidores compatibles con la API de OpenAI basados en llama.cpp. vLLM y TGI no soportan GGUF de forma nativa en el momento de redactar esta ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Hi-Fi-fraQtl (esta ficha) | 4,2 B | no disponible | Apache 2.0 | GGUF Q4_K | KL 0,01817 / 0,01217 |
| Qwen3.5-4B Q4_K_M (unsloth) | 4,2 B | no disponible | Apache 2.0 | GGUF Q4_K_M | KL 0,02351 / 0,01472 |
| Qwen3.5-4B Q4_K_S (unsloth) | 4,2 B | no disponible | Apache 2.0 | GGUF Q4_K_S | KL 0,02842 / 0,01729 |
| Qwen3.5-4B Q4_NL (unsloth) | 4,2 B | no disponible | Apache 2.0 | GGUF IQ4_NL | KL 0,03276 / 0,01908 |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos frente a otras familias (Llama, Gemma, Mistral) del mismo tamano. No disponible para comparaciones cruzadas de rendimiento.

## Limitaciones y advertencias

- La model card solo compara contra las cuantizaciones del repositorio unsloth/Qwen3.5-4B-GGUF; otras builds comunitarias no fueron medidas.
- La medicion de KL se hizo sobre 144 ventanas de un unico build; la KL mide cercania al original, no acierto en tareas.
- En GSM8K, esta build alcanzo el limite de 768 tokens de respuesta en 11 preguntas frente a 6 del Q4_K_M, lo que implica respuestas mas largas con la misma puntuacion.
- El modelo base puede alucinar y presentar sesgos; la cuantizacion no corrige estos comportamientos.
- No se dispone de informacion sobre idiomas soportados ni sobre calidad en castellano.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B en su repositorio original.
- Los datos de calibracion, la matriz de importancia y la tabla de coste por tensor no estan publicados, lo que limita la reproducibilidad exacta del proceso.
- El autor indica que es un modelo de texto; no soporta vision ni audio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/Qwen3.5-4B-Hi-Fi-fraQtl
- Repositorio canonico del autor: https://huggingface.co/fraQtl/Qwen3.5-4B-Hi-Fi-GGUF
- Build para NPU Snapdragon: https://huggingface.co/fraQtl/Qwen3.5-4B-NPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GGUFs de referencia (unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Perfil del autor: https://huggingface.co/fraQtl
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper de GPTQ (Frantar et al., 2022): https://arxiv.org/abs/2210.17323
