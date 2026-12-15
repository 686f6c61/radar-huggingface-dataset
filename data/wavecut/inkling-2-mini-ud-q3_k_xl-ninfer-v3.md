# WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-v3

## Resumen

Inkling-2-Mini-UD-Q3_K_XL-NInfer-v3 es un artefacto cuantizado en formato GGUF del modelo Inkling 2 Mini de Thinking Machines, publicado por el usuario WaveCut (iamwavecut) y diseñado específicamente para su fork NInfer-all del motor de inferencia NInfer. El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) "looped" de 26,4 mil millones de parámetros totales, de los cuales 3,4 mil millones están activos por token, con torre de visión y capacidad de tool calling y razonamiento.

La ficha es relevante porque representa una cuantización de 3 bits (UD-Q3_K_XL, la mayor de su categoría) que mantiene los bloques ggml del GGUF original byte a byte, sin recuantizar las matrices, e incluye dos drafters de decodificación especulativa: el DSpark del release original y el DFlash2 de incoai. Las matrices de atención se almacenan en Q8_0, Q6_K, Q5_K y Q4_K según la capa, y el drafter DFlash2 se cuantiza a Q8 con grupos de 32 (Q8_G32). Su licencia Apache 2.0 permite uso comercial, aunque el artefacto está restringido al runtime NInfer-all.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE "looped" (24 capas almacenadas ejecutadas como 48 visitas: prelude 0-5, core 6-17 tres veces, coda 18-23) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | No disponible (la model card menciona tablas de distancias de 1.024 y atención sobre 1.024 posiciones en capas no globales; capas 5, 11, 17 y 23 sobre todas las posiciones) |
| Tipos de cuantizacion | UD-Q3_K_XL (expertos en NVFP4 e i-quants), atención Q8_0/Q6_K/Q5_K/Q4_K por capa, torre de visión Q8_0, drafter DFlash2 en Q8_G32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con arquitectura "looped": 24 capas almacenadas se ejecutan como 48 visitas, donde el prelude (capas 0-5) se ejecuta una vez, el core (capas 6-17) se ejecuta tres veces con los mismos pesos, y la coda (capas 18-23) se ejecuta una vez. Cada visita mantiene sus propias claves, valores e historiales de convolución. La atención usa 24 cabezas de consulta sobre 8 cabezas KV de dimensión 128, sin rotación, con una tabla aprendida de 1.024 distancias y sinks; las capas 5, 11, 17 y 23 atienden sobre todas las posiciones y el resto sobre 1.024.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO, ya que la información proporcionada es la model card del artefacto cuantizado y no la del modelo base. La innovación técnica destacable del artefacto es el soporte de decodificación especulativa con dos drafters (DSpark y DFlash2), además de la preservación byte a byte de los bloques ggml del GGUF original sin recuantización de matrices.

## Capacidades

- Generación de texto y razonamiento (el modelo produce su razonamiento en bloques propios).
- Procesamiento de imágenes a texto (pipeline image-text-to-text, con torre de visión Q8_0).
- Tool calling con bloques JSON devueltos como llamadas de herramienta en formato OpenAI.
- Salida estructurada y argumentos de herramienta estrictos.
- Decisiones tipadas y reranking.
- Decodificación especulativa con DSpark (por defecto con una solicitud activa), DFlash2 (--spec dflash2) o por búsqueda en contexto.
- Concurrencia de una a ocho solicitudes con reutilización de prefijos de prompt.
- Ejecución de expertos enrutados en GPU, en memoria de host fijada o leídos desde el archivo.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling y salida estructurada, devolviendo llamadas de herramienta en formato OpenAI que se integran directamente en backends de CRM o sistemas de tickets.
- Generación de código en producción: el soporte de tool calling y argumentos estrictos permite integrarlo en pipelines de CI/CD para generar parches, ejecutar linters o invocar herramientas de compilación de forma controlada.
- Análisis de documentos con imágenes: la torre de visión permite procesar capturas de pantalla, diagramas o documentos escaneados junto con texto para extracción de información estructurada.
- Reranking y clasificación tipada: las capacidades de reranking y decisiones tipadas lo hacen adecuado para ordenar resultados de búsqueda o clasificar solicitudes con etiquetas predefinidas.
- Razonamiento multi-paso en agentes: el modo de razonamiento en bloques propios y la decodificación especulativa reducen latencia en tareas de razonamiento encadenado con múltiples llamadas a herramientas.
- Despliegue en entornos con VRAM limitada: al ser una cuantización de 3 bits con expertos en NVFP4 e i-quants, permite ejecutar un modelo MoE de 26,4B en GPUs de consumo o en configuraciones con memoria de host fijada, manteniendo una divergencia KL de 0,0174 frente a UD-Q8_K_XL.
- Evaluación de modelos en investigación: la preservación byte a byte de los bloques ggml y la disponibilidad de múltiples cuantizaciones (UD-IQ1_M, UD-Q2_K_XL, UD-IQ4_XS) permiten comparar el impacto de la cuantización en calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de cuantización: divergencia KL media de 0,0174 frente a UD-Q8_K_XL y el mismo token top en el 96,3% de las posiciones, medido por Unsloth.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 44,0 GB y el archivo principal mide 14.392.937.728 bytes (con DSpark) o 14.493.304.576 bytes (sin drafter adicional), lo que sugiere que la inferencia completa requiere al menos esa cantidad de memoria combinada entre GPU y host.
- GPU recomendadas: no disponible; la model card menciona ejecución de expertos en GPU, en memoria de host fijada o leídos desde el archivo, lo que permite configuraciones híbridas.
- Cabe en consumer GPU: no disponible de forma explícita, pero el diseño de cuantización de 3 bits con expertos en host sugiere que es viable en GPUs de consumo con memoria de host fijada.
- Opciones de despliegue: NInfer-all (fork de iamwavecut/ninfer, rama master), imagen Docker ghcr.io/iamwavecut/ninfer-all, releases de GitHub. El NInfer estándar rechaza este archivo; se requiere la release 2026-11-24.1 o posterior para el drafter DSpark en layout mainline de llama.cpp, y 2026-11-24.7 o posterior para DFlash2.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-UD-Q3_K_XL-NInfer-v3 | 26,4B totales / 3,4B activos | No disponible | Apache 2.0 | NInfer-all únicamente |
| Inkling-2-Mini-UD-IQ4_XS-NInfer-all | 26,4B totales / 3,4B activos | No disponible | Apache 2.0 | NInfer-all |
| Inkling-2-Mini-UD-Q2_K_XL-NInfer-all | 26,4B totales / 3,4B activos | No disponible | Apache 2.0 | NInfer-all |
| Inkling-2-Mini-UD-IQ1_M-NInfer-all | 26,4B totales / 3,4B activos | No disponible | Apache 2.0 | NInfer-all |

No se dispone de datos de rendimiento comparativo entre estas cuantizaciones más allá de la divergencia KL reportada (0,0174 para UD-Q3_K_XL frente a 0,0269 para UD-IQ3_XXS). No se han identificado modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Restricción de runtime: el artefacto solo funciona en NInfer-all (fork de iamwavecut/ninfer); el NInfer estándar rechaza el archivo y se requiere una release concreta (2026-11-24.1 o posterior para DSpark, 2026-11-24.7 o posterior para DFlash2).
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Longitud de contexto no disponible: la model card menciona ventanas de 1.024 posiciones en capas no globales, pero no se especifica el contexto máximo efectivo.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasas de alucinación.
- Sesgos conocidos: no disponibles.
- Cuantización agresiva: UD-Q3_K_XL es una cuantización de 3 bits con divergencia KL de 0,0174 frente a Q8, lo que implica pérdida de calidad frente al modelo en precisión completa.
- Dependencia de drafters externos: el rendimiento de la decodificación especulativa depende de los drafters DSpark y DFlash2, con requisitos de versión específicos.
- Licencia Apache 2.0 permite uso comercial, pero la restricción de runtime NInfer-all puede limitar la portabilidad a otros motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
- Artefacto UD-IQ1_M: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all
- Artefacto UD-Q2_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all
- Artefacto UD-Q3_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all
- Artefacto UD-IQ4_XS: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
- Artefacto APEX-I MiniPlus V2.1: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
