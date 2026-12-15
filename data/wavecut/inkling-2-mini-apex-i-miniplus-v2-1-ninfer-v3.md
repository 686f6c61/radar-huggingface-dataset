# WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3

## Resumen

Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3 es un artefacto de inferencia en formato GGUF publicado por WaveCut para su motor NInfer-all, derivado del modelo Inkling 2 Mini de Thinking Machines. Se trata de un transformer con arquitectura "looped" (capas compartidas que se ejecutan varias veces) y mezcla de expertos (MoE) de 26.400 millones de parámetros totales con 3.400 millones activos por token, e incluye torre de visión y capacidades de razonamiento, tool calling y decodificación especulativa.

El artefacto empaqueta los pesos cuantizados del GGUF de IsValorum (APEX-I MiniPlus V2.1), la torre de visión en Q8_0, el drafter DSpark de Unsloth y el drafter DFlash2 de incoai. Todos los bloques ggml se conservan byte a byte sin recuantizar: el motor multiplica los bloques en su sitio. El repositorio ocupa 42,1 GB e incluye un fichero principal de 12,9 GiB, 2,6 GiB menor que la variante UD-IQ4_XS.

Es relevante porque demuestra una ruta de despliegue local de un MoE multimodal de 26,4B en tarjetas de 16 GB, con decodificación especulativa y soporte de tool calling en formato OpenAI. La contrapartida es que solo funciona en NInfer-all (fork de NInfer), no en NInfer upstream ni en llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE con torre de visión; 24 capas almacenadas ejecutadas como 48 visitas (prelude 0-5, core 6-17 tres veces, coda 18-23) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | No disponible como cifra oficial; el plan de memoria del motor cita contexto de 12K tokens en tarjeta de 16 GB. Atención completa en capas 5, 11, 17 y 23; ventana de 1.024 posiciones en el resto |
| Tipos de cuantizacion | GGUF con bloques ggml: Q4_K (query, key, value, distancia), Q4_K/Q6_K (salida), Q8_0 (gates y torre de visión), IQ3_XXS e IQ4_NL (expertos en core), IQ3_S y Q5_0 (prelude y coda), Q8_G32 solo en el drafter DFlash2 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con pesos compartidos entre visitas: 24 capas almacenadas se ejecutan como 48 visitas, con el bloque central (capas 6-17) repetido tres veces. Cada visita mantiene sus propias claves, valores e historiales de convolución. La atención usa 24 cabezas de query sobre 8 cabezas KV de dimensión 128, sin rotación posicional, con una tabla aprendida de 1.024 distancias y sinks; las capas 5, 11, 17 y 23 atienden sobre todas las posiciones y el resto sobre 1.024.

La capa MoE tiene 128 expertos enrutados con 8 activos por token, puntuaciones sigmoid más sesgo de selección, activación SiTU sobre [gate; up] de anchura 1152 y sin experto compartido. La cabeza de salida no está atada a la tabla de tokens y tiene 201.024 filas, de las cuales 200.058 se puntúan. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Como innovaciones técnicas destacables, el artefacto integra decodificación especulativa con dos drafters (DSpark por defecto con una petición y DFlash2 opcional) y reutilización de prefijos de prompt.

## Capacidades

- Generación de texto y razonamiento en bloques propios de pensamiento (etiquetas think).
- Comprensión de imágenes mediante la torre de visión del release, en Q8_0.
- Tool calling: los bloques JSON del modelo se devuelven como llamadas de herramienta en formato OpenAI, con argumentos estrictos.
- Salida estructurada y decisiones tipadas, más reranking.
- Razonamiento multi-paso y uso en agentes.
- Decodificación especulativa con DSpark y DFlash2, y por búsqueda en contexto.
- Concurrencia de una a ocho peticiones con reutilización de prefijo de prompt.
- Ejecución de expertos en GPU, en memoria de host fijada o leídos desde el fichero.

## Casos de uso

- Atención al cliente multimodal: el modelo procesa imágenes adjuntas y conversaciones de varias vueltas, con reutilización de prefijo para abaratar turnos repetidos y tool calling para consultar sistemas internos.
- Agente de automatización con herramientas: los bloques JSON se convierten en llamadas OpenAI con argumentos estrictos, lo que permite integrarlo en orquestadores existentes sin capa de traducción.
- Asistente de documentación técnica con capturas: combina visión y razonamiento sobre diagramas o pantallas, con contexto de hasta 12K tokens en tarjeta de 16 GB.
- Clasificación y reranking en pipelines de búsqueda: las decisiones tipadas y el reranking permiten ordenar resultados o enrutar peticiones sin un modelo adicional.
- Despliegue local en estación de trabajo con GPU de 16 GB: el plan de memoria del motor coloca todos los expertos en la tarjeta junto a un contexto de 12K, con expertos en memoria de host fijada como alternativa.
- Servicio de inferencia concurrente de baja concurrencia: de una a ocho peticiones simultáneas con decodificación especulativa por defecto, adecuado para equipos pequeños o entornos de desarrollo.
- Evaluación de razonamiento con salida estructurada: el modo de pensamiento en bloques propios y la salida JSON estricta facilitan extraer trazas y resultados de forma programática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero principal ocupa 12,9 GiB; el plan de memoria del motor indica que todos los expertos caben en una tarjeta de 16 GB junto a un contexto de 12K tokens.
- GPU recomendadas: no se especifican modelos concretos; el requisito declarado es una tarjeta de 16 GB. No consta que ninguna tarjeta de 16 GB lo haya ejecutado todavía.
- Cabe en GPU de consumo: sí, según el plan de memoria, en tarjetas de 16 GB (no verificado por el autor).
- Opciones de despliegue: exclusivamente NInfer-all (rama master de iamwavecut/ninfer-all), desde releases de GitHub o imagen Docker ghcr.io/iamwavecut/ninfer-all. NInfer upstream rechaza el fichero y llama.cpp estándar no lo soporta.
- Versiones mínimas: DSpark requiere el commit 603a99ca o posterior (release 2026-11-24.1); DFlash2 requiere la release 2026-11-24.7 o posterior.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3 | 26,4B totales / 3,4B activos | 12K en 16 GB (plan de memoria) | Apache 2.0 | Solo NInfer-all |
| Inkling-2-Mini-UD-IQ4_XS-NInfer-all | 26,4B totales / 3,4B activos | No disponible | Apache 2.0 | Solo NInfer-all; 15,5 GiB, expertos en NVFP4 |
| Inkling-2-Mini (thinkingmachines) | 26,4B totales / 3,4B activos | No disponible | No disponible | Modelo base original |
| Inkling-2-Mini-APEX-I-MiniPlus-V2.1-GGUF (IsValorum) | 26,4B totales / 3,4B activos | No disponible | Apache 2.0 | GGUF genérico |

## Limitaciones y advertencias

- Dependencia total de NInfer-all: NInfer upstream no soporta el artefacto y llama.cpp estándar tampoco; sin ese motor el fichero no es utilizable.
- Requisitos de versión estrictos para los drafters: DSpark necesita la release 2026-11-24.1 o posterior y DFlash2 la 2026-11-24.7 o posterior.
- El autor no ha verificado la ejecución en ninguna tarjeta de 16 GB; el requisito de 16 GB procede solo del plan de memoria del motor.
- El drafter DFlash2 está cuantizado a Q8_G32 (de BF16 a filas de 8 bits en grupos de 32), a diferencia del resto de matrices, que se conservan sin recuantizar.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Sesgos y riesgo de alucinación: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el ecosistema de ejecución depende de un fork mantenido por un particular que solicita patrocinio para costear las GPU; riesgo de continuidad.
- El proyecto pide financiación explícitamente; conviene evaluar el soporte a largo plazo antes de llevarlo a producción.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de origen: https://huggingface.co/IsValorum/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-GGUF
- Variante UD-IQ4_XS: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
