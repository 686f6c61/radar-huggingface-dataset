# WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3

## Resumen

Inkling 2 Mini APEX-I MiniPlus V2.1 NInfer v3 es un artefacto de inferencia en formato NInfer v3 construido por WaveCut sobre el modelo base Inkling 2 Mini de Thinking Machines, un modelo de mezcla de expertos (MoE) con arquitectura de transformer en bucle (looped transformer) de 26.400 millones de parametros totales y 3.400 millones activos por token. El artefacto empaqueta los pesos GGUF de la cuantizacion APEX-I MiniPlus V2.1 de IsValorum junto con la torre de vision en Q8_0, el drafter DSpark de Unsloth y el drafter DFlash2 de incoai, todo ello para el motor NInfer-all.

El modelo resuelve la necesidad de ejecutar un MoE multimodal con capacidades de razonamiento, tool calling y decodificacion especulativa en hardware de consumo: con 12,9 GiB, el plan de memoria del motor permite que todos los expertos encajen en una tarjeta de 16 GB junto a una ventana de contexto de 12.000 tokens, aunque el autor senala que ninguna GPU de 16 GB lo ha ejecutado todavia. Es relevante ahora porque demuestra la viabilidad de servir un modelo de 26B con vision y agentes en GPUs de gama media mediante tecnicas de cuantizacion mixta y especulacion.

La ficha se centra en el artefacto de inferencia, no en el modelo original: cada matriz conserva los bloques ggml del GGUF byte a byte sin recuantizar, y solo el drafter DFlash2 se cuantiza aqui (proyecciones a 8 bits en grupos de 32, Q8_G32). Requiere compilaciones especificas de NInfer, no compatibles con llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer) con MoE; 24 capas almacenadas ejecutadas como 48 visitas (preludio 0-5, nucleo 6-17 tres veces, coda 18-23) |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B) por token |
| Longitud de contexto | 12.000 tokens en el plan de memoria para 16 GB; atencion con tabla aprendida de 1.024 distancias y capas 5, 11, 17 y 23 sobre todas las posiciones |
| Tipos de cuantizacion | Mixta: Q4_K, Q6_K, Q8_0, IQ3_XXS, IQ4_NL, IQ3_S, Q5_0, Q8_G32, FP32, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3); repo de 42,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer en bucle: 24 capas almacenadas se ejecutan como 48 visitas, con el preludio (capas 0-5), el nucleo (capas 6-17) repetido tres veces con los mismos pesos y la coda (capas 18-23). Cada visita mantiene sus propias claves, valores e historiales de convolucion. La atencion usa 24 cabezas de consulta sobre 8 cabezas KV de 128 dimensiones, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y mecanismo de sinks; las capas 5, 11, 17 y 23 atienden sobre todas las posiciones y el resto sobre 1.024.

El componente MoE tiene 128 expertos enrutados, 8 por token, con puntuaciones sigmoideas mas un sesgo de seleccion y activacion SiTU sobre [gate; up] de anchura 1152, sin experto compartido. La tabla de tokens tiene 201.024 filas con cabeza no atada de 200.058 puntuadas y tope suave de 30. El router, convoluciones, tablas de distancia, controladores de bucle y normas se mantienen en FP32. La torre de vision es un ViT con fila de clase, filas de posicion redimensionadas, cabezas rotadas 2D, fusion 2x2 y proyector de dos capas, hasta 4.096 posiciones por imagen. El entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en bloques propios del modelo (etiquetas think).
- Procesamiento de imagenes mediante la torre de vision del release (pipeline image-text-to-text).
- Tool calling: los bloques JSON de llamada a herramienta se devuelven como tool calls compatibles con OpenAI.
- Salida estructurada y argumentos de herramienta estrictos.
- Decisiones tipadas y reranking.
- Decodificacion especulativa con el drafter DSpark (por defecto con una peticion en curso), el drafter DFlash2 (`--spec dflash2`) o por busqueda en contexto.
- Concurrencia de una a ocho peticiones con reutilizacion de prefijo de prompt.
- Expertos enrutados en GPU, en memoria de host fijada o leidos desde el propio archivo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con reutilizacion de prefijo de prompt y hasta ocho peticiones concurrentes, lo que reduce coste en dialogos largos con contexto compartido.
- Generacion de codigo en produccion: soporta tool calling con argumentos estrictos y salida estructurada, integrable en pipelines que necesitan llamadas a funciones verificables.
- Agentes multi-paso: el razonamiento en bloques propios mas las decisiones tipadas permiten encadenar pasos de planificacion y ejecucion con herramientas externas.
- Analisis de documentos con imagenes: la torre de vision procesa hasta 4.096 posiciones por imagen, util para extraer datos de capturas, formularios o graficos.
- Despliegue en GPU de consumo: con 12,9 GiB y el plan de memoria del motor, cabe en tarjetas de 16 GB con 12K de contexto, adecuado para prototipos y entornos de desarrollo.
- Reranking y clasificacion: las capacidades de decisiones tipadas y reranking permiten usarlo como componente de ordenacion en pipelines de busqueda.
- Servicio con decodificacion especulativa: los drafters DSpark y DFlash2 aceleran la generacion en escenarios de baja concurrencia, util para asistentes interactivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,9 GiB para el artefacto completo; el plan de memoria del motor permite todos los expertos en una tarjeta de 16 GB con contexto de 12K tokens.
- GPU recomendadas: no disponible de forma explicita; el autor menciona tarjetas de 16 GB como objetivo de diseno, aunque ninguna las ha ejecutado todavia.
- Cabe en GPU de consumo: si, segun el plan de memoria, en tarjetas de 16 GB (sin verificacion practica reportada).
- Opciones de despliegue: motor NInfer-all (rama `master` de iamwavecut/ninfer-all); requiere release `2026-11-24.1` o posterior para el drafter DSpark y `2026-11-24.7` o posterior para DFlash2. Las compilaciones estandar de NInfer rechazan este archivo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling 2 Mini (este artefacto) | 26,4B | 3,4B | 12K en 16 GB | Apache 2.0 | GGUF / NInfer v3 |
| Inkling 2 Mini UD-IQ4_XS (WaveCut) | 26,4B | 3,4B | no disponible | Apache 2.0 | GGUF / NInfer v3 |
| Inkling 2 Mini APEX-I MiniPlus V2.1 (IsValorum) | 26,4B | 3,4B | no disponible | Apache 2.0 | GGUF |

El artefacto UD-IQ4_XS ocupa 2,6 GiB mas (expertos enrutados mayoritariamente NVFP4) y el de IsValorum es la fuente GGUF sin el empaquetado NInfer. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Requiere compilaciones especificas de NInfer; las builds estandar rechazan el archivo, lo que limita la portabilidad frente a llama.cpp.
- El autor no ha verificado la ejecucion en ninguna GPU de 16 GB; el ajuste en esa VRAM es solo un plan de memoria teorico.
- El drafter DFlash2 esta cuantizado a Q8_G32 en este artefacto, a diferencia de los demas componentes que conservan los bloques originales.
- Idiomas soportados no documentados; riesgo de rendimiento desigual fuera del ingles.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Uso comercial permitido por licencia Apache 2.0, pero sujeto a las condiciones del modelo base y de los artefactos intermedios.
- El proyecto depende de financiacion personal del autor para alquiler de GPU, lo que puede afectar al mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF fuente: https://huggingface.co/IsValorum/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-GGUF
- Artefacto UD-IQ4_XS: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor NInfer: https://github.com/Neroued/ninfer
- NInfer-all: https://github.com/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
