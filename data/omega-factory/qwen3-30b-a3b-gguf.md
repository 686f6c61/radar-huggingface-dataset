# Omega-Factory/Qwen3-30B-A3B-GGUF

## Resumen

Omega-Factory/Qwen3-30B-A3B-GGUF es una publicacion de pesos cuantizados en formato GGUF del modelo base Qwen/Qwen3-30B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba. Omega-Factory actua aqui como redistribuidor y certificador de la escalera de cuantizacion, no como autor del modelo original. El repositorio ofrece tres niveles de precision (Q8_0, Q4_K_M y Q2_K) con verificacion criptografica sha256 por cada variante.

El modelo subyacente es un transformer con arquitectura de mezcla de expertos (MoE) de 30.500 millones de parametros totales y aproximadamente 3.300 millones activos por token, con 96 expertos locales y 8 activos por token. Esta configuracion permite obtener la calidad de un modelo denso grande con el coste de inferencia de uno mucho mas pequeno, lo que resulta especialmente atractivo para despliegues en hardware de consumo.

La relevancia de esta publicacion radica en que proporciona una escalera de cuantizacion certificada con benchmarks comparativos frente al modelo FP16 de referencia (GSM8K, MATH-500, ARC-MC), lo que permite a desarrolladores elegir el nivel de compresion con datos empiricos sobre la perdida de capacidad. El repo ocupa 47,5 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 96 expertos locales, 8 activos por token |
| Parametros totales | 30.500 millones (23.281.219.584 segun safetensors del modelo base) |
| Parametros activos | Aproximadamente 3.300 millones por token |
| Longitud de contexto | 32.768 tokens (segun los ejemplos de llama.cpp del autor) |
| Tipos de cuantizacion | Q8_0 (24,77 GB), Q4_K_M (14,16 GB), Q2_K (8,62 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B emplea una arquitectura de mezcla de expertos con 96 expertos locales y 8 activos por token, lo que da lugar a unos 3.300 millones de parametros activos sobre un total de 30.500 millones. Esta relacion de activacion (aproximadamente el 11 por ciento) reduce el coste computacional por token de forma significativa frente a un modelo denso del mismo tamano. Omega-Factory describe el modelo como una arquitectura MoE "pruned and quantized", es decir, podada y cuantizada respecto al original.

La publicacion no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si documenta es el proceso de cuantizacion: cada nivel de la escalera fue certificado sobre sus propios bytes exactos, con hash sha256 y un recibo de certificacion independiente, sin transferir veredictos entre formatos. Los benchmarks se ejecutaron en condiciones deterministas controladas contra el modelo FP16 sin cuantizar. El autor menciona soporte de modo thinking e instruct con parametros de muestreo diferenciados.

## Capacidades

- Generacion de texto conversacional y de instrucciones, con modos thinking e instruct separados y parametros de muestreo recomendados distintos para cada uno.
- Razonamiento matematico: el modelo base alcanza un 92,5 por ciento en GSM8K y un 49,5 por ciento en MATH-500 en la evaluacion FP16 del autor.
- Razonamiento de sentido comun y conocimiento general: 93,5 por ciento en ARC-MC sobre 200 items en FP16.
- Capacidad de ejecucion en hardware de consumo gracias a la activacion parcial de expertos (3,3B activos).
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con infraestructura de inferencia gestionada.
- Soporte de plantilla de chat estilo ChatML (`<|im_start|>` / `<|im_end|>`), segun el Modelfile de Ollama incluido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.

## Casos de uso

- Razonamiento matematico en produccion con restricciones de memoria: la variante Q4_K_M mantiene un 94,0 por ciento en GSM8K (incluso por encima del baseline FP16 en esa muestra) con solo 14,16 GB de disco, lo que permite desplegar resolucion de problemas aritmeticos en una unica RTX 4090.
- Asistente conversacional local en estaciones de trabajo: con Q4_K_M y 20-24 GB de VRAM el modelo cabe en una RTX 3090 o 4090 y sirve para desarrollo diario con contexto de 32.768 tokens, adecuado para sesiones multi-turno largas.
- Despliegue en equipos con GPU de gama media: la variante Q2_K ocupa 8,62 GB y cabe en una RTX 4070 o 4080, util para prototipos y entornos con memoria limitada, aceptando la perdida de precision documentada en matematicas.
- Servicio de API local compatible con OpenAI: mediante `llama-server` se puede exponer un endpoint en el puerto 8080 e integrarlo en aplicaciones existentes que ya consuman la API de OpenAI, sin coste de tokens en la nube.
- Evaluacion de impacto de cuantizacion: el repositorio incluye analisis de discordancias McNemar por item, lo que lo convierte en material util para investigadores que estudien la degradacion de capacidades bajo compresion.
- Procesamiento por lotes en CPU con offload parcial: con `-ngl` ajustable en llama.cpp se puede repartir la carga entre GPU y CPU, permitiendo ejecutar tareas de generacion por lotes en servidores sin GPU dedicada de gran capacidad.
- Integracion en flujos de Ollama: el Modelfile incluido permite crear un modelo local con `ollama create` en pocos pasos, util para equipos que ya usan Ollama como capa de abstraccion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 200 items por tarea, comparando cada cuantizacion con el baseline FP16:

| Variante | Tamano | GSM8K | MATH-500 | ARC-MC | Tasa de balbuceo |
|---|---|---|---|---|---|
| FP16 baseline | ~46,6 GB | 92,5 % (185/200) | 49,5 % (99/200) | 93,5 % (187/200) | 0,0000 |
| Q8_0 | 24,77 GB | 92,5 % (delta +0,0 pp) | 50,5 % (delta +1,0 pp) | 94,0 % (delta +0,5 pp) | 0,0000 |
| Q4_K_M | 14,16 GB | 94,0 % (delta +1,5 pp) | 48,0 % (delta -1,5 pp) | 93,0 % (delta -0,5 pp) | 0,0000 |
| Q2_K | 8,62 GB | 80,5 % (delta -12,0 pp) | 28,0 % (delta -21,5 pp) | 89,5 % (delta -4,0 pp) | 0,0000 |

Analisis de discordancias McNemar por item (respuestas que cambian de correcta a incorrecta o viceversa respecto a FP16):

| Variante | Tarea | Correctas quant | Correctas FP16 | Rotas (FP16 ok, quant falla) | Arregladas (FP16 falla, quant ok) | Delta neto |
|---|---|---|---|---|---|---|
| Q8_0 | ARC-MC | 188/200 | 187/200 | 0 | 1 | +0,5 pp |
| Q8_0 | GSM8K | 185/200 | 185/200 | 2 | 2 | +0,0 pp |
| Q8_0 | MATH-500 | 101/200 | 99/200 | 4 | 6 | +1,0 pp |
| Q4_K_M | ARC-MC | 186/200 | 187/200 | 1 | 0 | -0,5 pp |
| Q4_K_M | GSM8K | 188/200 | 185/200 | 4 | 7 | +1,5 pp |
| Q4_K_M | MATH-500 | 96/200 | 99/200 | 16 | 13 | -1,5 pp |
| Q2_K | ARC-MC | 179/200 | 187/200 | 10 | 2 | -4,0 pp |
| Q2_K | GSM8K | 161/200 | 185/200 | 28 | 4 | -12,0 pp |
| Q2_K | MATH-500 | 56/200 | 99/200 | 52 | 9 | -21,5 pp |

## Requisitos de hardware

- VRAM recomendada para Q8_0: 32-48 GB. Perfil objetivo: una RTX 4090 con offload a CPU, o A5000, A6000 o L40. Uso: produccion, razonamiento critico y codigo.
- VRAM recomendada para Q4_K_M: 20-24 GB. Perfil objetivo: una RTX 3090, RTX 4090 o Apple M-series con 32 GB de memoria unificada. Uso: conversacion general y desarrollo diario.
- VRAM recomendada para Q2_K: 12-16 GB. Perfil objetivo: RTX 4070, RTX 4080 o Apple M con 16 GB. Uso: estaciones de trabajo con memoria limitada.
- Cabe en GPU de consumo: si, en todas las variantes; Q2_K en GPUs de 12-16 GB, Q4_K_M en GPUs de 20-24 GB, Q8_0 requiere offload parcial en una unica 4090.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama mediante Modelfile, llama-cpp-python. vLLM y TGI no estan documentados para este repo GGUF en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Omega-Factory/Qwen3-30B-A3B-GGUF | 30,5B | ~3,3B | 32.768 | Apache 2.0 | GGUF | Escalera de cuantizacion certificada con benchmarks |
| Qwen/Qwen3-30B-A3B (base) | 30,5B | ~3,3B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar, ~46,6 GB en FP16 |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La variante Q2_K sufre una degradacion severa en matematicas: -12,0 pp en GSM8K y -21,5 pp en MATH-500 respecto a FP16. No es recomendable para tareas de razonamiento numerico.
- La variante Q4_K_M pierde 1,5 pp en MATH-500 y 0,5 pp en ARC-MC, aunque mejora en GSM8K. La perdida es moderada pero no despreciable en tareas de razonamiento avanzado.
- Los benchmarks se ejecutaron sobre 200 items por tarea y con una sola semilla por nivel, segun la tabla de certificacion. La significacion estadistica es limitada y los deltas de pocas decimas de punto porcentual pueden estar dentro del ruido.
- El autor no documenta sesgos conocidos del modelo base ni evaluaciones de seguridad o toxicidad.
- Riesgo de alucinacion: inherente al modelo base; no se han publicado evaluaciones especificas de fidelidad factual en esta publicacion.
- Idiomas soportados no documentados en la ficha; el modelo base Qwen3 es multilingue pero esta publicacion no lo confirma.
- El repositorio es una redistribucion de terceros (Omega-Factory) y no el repositorio oficial de Qwen. La verificacion de integridad se limita a los hashes sha256 publicados por el propio autor.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3-30B-A3B de forma independiente.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Omega-Factory/Qwen3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Pagina oficial de Omega Factory con benchmarks completos: https://omega-factory.ai/models/qwen3-30b-a3b-gguf-v1
