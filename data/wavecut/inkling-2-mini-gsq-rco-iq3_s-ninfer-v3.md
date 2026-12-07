# WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-v3

## Resumen

Inkling-2-Mini es un modelo de mezcla de expertos (MoE) con arquitectura de transformer con bucles (looped transformer) desarrollado por Thinking Machines, con 26.400 millones de parametros totales y 3.400 millones activos por token. La ficha que nos ocupa no es el modelo original, sino un artefacto de inferencia empaquetado por WaveCut para el motor NInfer v3, que parte de la cuantizacion GSQ-RCO IQ3_S publicada por ISTA-DASLab (3,50 bits por peso). El paquete incluye ademas la torre de vision en Q8_0, el drafter DSpark del lanzamiento original y el drafter DFlash2 de incoai para decodificacion especulativa.

El modelo resuelve el problema de ejecutar un MoE grande con capacidades multimodales (image-text-to-text), razonamiento y tool calling sobre hardware modesto, manteniendo los bloques ggml del GGUF original byte a byte y sin recuantizar matrices: el motor NInfer multiplica los bloques en su sitio. Solo el drafter DFlash2 se recuantiza a 8 bits en grupos de 32 (Q8_G32). El repositorio ocupa 12,9 GB y acumula unas 7.795 descargas en Hugging Face.

Es relevante ahora porque demuestra un patron de distribucion de modelos en el que la cuantizacion agresiva (IQ3_S, IQ2_S, IQ1_M) se combina con decodificacion especulativa y motores de inferencia especializados para hacer viable un MoE de 26B con vision en GPUs de consumo, con licencia Apache 2.0 y soporte de tool calling en formato OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y mezcla de expertos (MoE); 24 capas almacenadas ejecutadas como 48 visitas |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B) por token |
| Longitud de contexto | No disponible de forma explicita; la atencion usa una tabla aprendida de 1.024 distancias y las capas 5, 11, 17 y 23 atienden todas las posiciones, el resto sobre 1.024 |
| Tipos de cuantizacion | IQ3_S (3,50 bits/peso) en este artefacto; tambien disponibles IQ2_S, UD-IQ1_M, UD-Q2_K_XL, UD-Q3_K_XL, UD-IQ4_XS, UD-Q8_K_XL y APEX-I MiniPlus V2.1 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (motor NInfer v3); el modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucles: 24 capas almacenadas se ejecutan como 48 visitas, con un preludio (capas 0-5), un nucleo (capas 6-17) repetido tres veces con los mismos pesos y una coda (capas 18-23), cada visita con sus propias claves, valores e historiales de convolucion. La atencion usa 24 cabezas de consulta sobre 8 cabezas KV de 128 dimensiones, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y sinks; las capas 5, 11, 17 y 23 atienden todas las posiciones y el resto se limita a 1.024. La capa MoE tiene 128 expertos enrutados, 8 por token, con puntuaciones sigmoideas mas un sesgo de seleccion, activacion SiTU sobre [gate; up] de anchura 1152 y sin experto compartido. La cabeza de salida no esta atada a la tabla de tokens (201.024 filas, 200.058 puntuadas, soft cap 30).

El paquete incluye una torre de vision ViT con fila de clase, filas de posicion redimensionadas, cabezas con rotacion 2D, fusion 2x2, proyector de dos capas y hasta 4.096 posiciones por imagen, tomada de `mmproj-Inkling-2-Mini-Q8_0.gguf` de ggml-org. Para decodificacion especulativa incorpora dos drafters: DSpark (tres bloques no causales sobre los estados del objetivo y una cabeza de Markov recurrente de rango 256, en Q8_0) y DFlash2 de incoai (cinco capas de ventana deslizante, ventana de 2.048 posiciones, proyecciones Q8_G32 y selector condicional sobre los 16 mejores tokens de cada fila). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en bloques propios del modelo (modo de razonamiento).
- Tool calling en formato OpenAI: los bloques JSON de llamada a herramienta se devuelven como tool calls, con argumentos estrictos y salida estructurada.
- Decisiones tipadas y reranking.
- Procesamiento de imagenes a texto (image-text-to-text) mediante la torre de vision incluida.
- Decodificacion especulativa con DSpark (por defecto con una peticion en curso), con DFlash2 (`--spec dflash2`) o por busqueda en contexto.
- Servicio concurrente de una a ocho peticiones con reutilizacion de prefijo de prompt.
- Gestion de expertos enrutados en GPU, en memoria de host fijada o leidos directamente del archivo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling en formato OpenAI, lo que permite conectarlo a sistemas de ticketing o CRM sin adaptadores propios.
- Agentes multi-paso: la combinacion de razonamiento, decisiones tipadas y salida estructurada permite construir bucles de agente con validacion estricta de argumentos.
- Extraccion de datos de documentos con imagenes: la torre de vision admite hasta 4.096 posiciones por imagen, util para digitalizar facturas o formularios y devolver JSON estructurado.
- Generacion de codigo en produccion: el soporte de tool calling y salida estructurada facilita integrarlo en pipelines de CI/CD para revision o generacion de parches.
- Reranking y clasificacion: las decisiones tipadas y el reranking permiten usarlo como componente de recuperacion en sistemas RAG.
- Despliegue en una sola GPU de consumo: con 12,9 GB de repositorio y expertos leibles desde archivo o memoria de host, es viable en estaciones de trabajo con VRAM limitada.
- Servicio de inferencia multiusuario ligero: el motor admite de una a ocho peticiones concurrentes con reutilizacion de prefijo, adecuado para prototipos y equipos pequenos.

## Benchmarks y rendimiento

ISTA-DASLab midio que la cuantizacion IQ3_S conserva el 99,2% de la media del lanzamiento original en AIME25, GPQA-Diamond y LiveCodeBench v6. No se han publicado en la informacion disponible los valores absolutos de esos benchmarks ni resultados de MMLU, HumanEval o GSM8K.

| Benchmark | Resultado IQ3_S | Resultado modelo original |
|---|---|---|
| Media AIME25 + GPQA-Diamond + LiveCodeBench v6 | 99,2% del original | Referencia |
| MMLU | No disponible | No disponible |
| HumanEval | No disponible | No disponible |
| GSM8K | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 12,9 GB; con overhead de contexto y drafters, el uso real sera superior, aunque los expertos enrutados pueden residir en memoria de host fijada o leerse del archivo.
- GPU recomendadas: no disponibles de forma explicita; por tamano, cabe en GPUs de consumo con 16-24 GB (RTX 4080/4090, RTX 3090) y en A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, con 16 GB o mas de VRAM y uso de memoria de host para expertos.
- Opciones de despliegue: motor NInfer v3 (rama `master` de iamwavecut/ninfer-all); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto.
- Latencia y throughput: no disponibles; la decodificacion especulativa con DSpark o DFlash2 esta pensada para reducirlos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini GSQ-RCO IQ3_S (este) | 26,4B | 3,4B | No disponible | Apache 2.0 | GGUF (NInfer) |
| Inkling-2-Mini GSQ-RCO IQ2_S | 26,4B | 3,4B | No disponible | Apache 2.0 | GGUF (NInfer) |
| Inkling-2-Mini UD-Q3_K_XL (Unsloth) | 26,4B | 3,4B | No disponible | Apache 2.0 | GGUF (NInfer) |
| Inkling-2-Mini UD-Q8_K_XL (Unsloth) | 26,4B | 3,4B | No disponible | Apache 2.0 | GGUF (NInfer) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ3_S a 3,50 bits por peso puede degradar tareas sensibles a precision aunque ISTA-DASLab mida un 99,2% de retencion en su bateria de tres benchmarks.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas de mitigacion especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad fuera del ingles u otros idiomas no declarados.
- Longitud de contexto: no declarada de forma explicita; la ventana efectiva de atencion parece limitada a 1.024 posiciones en la mayoria de capas, con capas globales intercaladas.
- Dependencia de un motor no estandar (NInfer v3): no hay soporte documentado en vLLM, llama.cpp u Ollama para este artefacto, lo que limita la portabilidad.
- El autor solicita patrocinio para costear las GPUs de desarrollo; no hay garantia de mantenimiento a largo plazo del motor.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base (thinkingmachines/Inkling-2-Mini) y de los drafters de terceros (incoai, Unsloth, ggml-org).

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-v3
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Variante IQ2_S: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-v3
- Variante UD-IQ1_M: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-v3
- Variante UD-Q2_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3
- Variante UD-Q3_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-v3
- Variante UD-IQ4_XS: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3
- Variante UD-Q8_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-v3
- Variante APEX-I MiniPlus V2.1: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3
- Drafter DFlash2 de incoai: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor NInfer: https://github.com/Neroued/ninfer
- Rama NInfer-all: https://github.com/iamwavecut/ninfer-all
- Paper referenciado (arXiv): https://arxiv.org/abs/2604.18556
- Contacto del autor: https://selit.ski/#contact
