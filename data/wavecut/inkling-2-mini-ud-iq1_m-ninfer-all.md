# WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all

## Resumen

Inkling-2-Mini-UD-IQ1_M-NInfer-all es un artefacto cuantizado en formato GGUF del modelo Inkling-2-Mini de Thinking Machines, preparado por WaveCut para su motor de inferencia NInfer-all (un fork de NInfer). El modelo original es un transformer en bucle (*looped transformer*) de arquitectura mixta de expertos (MoE) con 26.400 millones de parámetros totales y 3.400 millones activos por token, con capacidades de visión, razonamiento, uso de herramientas (*tool calling*) y decodificación especulativa.

La contribución de este artefacto no es el modelo en sí, sino el empaquetado: conserva los bloques GGML del cuantizado UD-IQ1_M de Unsloth byte a byte, añade la torre de visión del lanzamiento en Q8_0 y dos borradores de decodificación especulativa (el DSpark del lanzamiento y el DFlash2 de incoai, este último cuantizado a Q8_G32). El resultado es una variante de 9,5 GB de repositorio que permite ejecutar el modelo completo en GPUs con poca memoria, a costa de una pérdida de fidelidad medible (divergencia KL media de 0,0867 frente a UD-Q8_K_XL).

Su relevancia radica en que demuestra que un MoE de 26,4B con 3,4B activos puede ejecutarse con cuantización de 1 bit y decodificación especulativa en hardware de consumo, siempre que se use el runtime correcto: las versiones estándar de NInfer rechazan este fichero, y se requiere NInfer-all en su rama `master` con la release `2026-11-24.7` o posterior para el borrador DFlash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer) con mezcla de expertos (MoE); 24 capas almacenadas ejecutadas como 48 visitas |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-IQ1_M (matrices principales, bloques ggml sin recuantizar); torre de vision en Q8_0; borrador DFlash2 en Q8_G32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (formato nativo del motor NInfer v3) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea un diseño de transformer en bucle: 24 capas almacenadas se ejecutan como 48 visitas, con un preludio (capas 0-5), un núcleo (capas 6-17) repetido tres veces con los mismos pesos y una coda (capas 18-23). Cada visita mantiene sus propias claves, valores e historiales de convolución, lo que permite razonamiento iterativo con un coste de memoria de parámetros reducido. La atención usa 24 cabezas de consulta sobre 8 cabezas KV de dimensión 128, sin rotación posicional, con una tabla aprendida de 1.024 distancias y *attention sinks*.

El artefacto no modifica los bloques GGML del cuantizado UD-IQ1_M de Unsloth: el motor multiplica los bloques en su sitio sin recuantizar nada. Solo se recuantiza el borrador DFlash2 (de BF16 a filas de 8 bits en grupos de 32). La decodificación especulativa se apoya en dos borradores opcionales: el DSpark del lanzamiento, con el esquema de llama.cpp de línea principal, y el DFlash2 de incoai (`--spec dflash2`). No se dispone de datos sobre el corpus de entrenamiento, el número de tokens vistos ni sobre etapas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en bloques propios del modelo (modo de razonamiento).
- Procesamiento de imágenes: entrada *image-text-to-text* mediante la torre de visión del lanzamiento, incluida en el artefacto en Q8_0.
- *Tool calling* y *function calling*: los bloques JSON de llamada a herramientas se devuelven como llamadas de herramienta con el esquema de OpenAI, con argumentos estrictos.
- Salida estructurada y decisiones tipadas (*typed decisions*).
- Reranking.
- Decodificación especulativa con tres vías: el borrador DSpark (por defecto mientras corre una sola solicitud), el borrador DFlash2 (`--spec dflash2`) o por búsqueda en contexto.
- Servicio concurrente: de 1 a 64 solicitudes concurrentes con reutilización de prefijos de *prompt*.
- Enrutado de expertos configurable: en GPU, en memoria de host fijada (*pinned*) o leído desde el propio fichero.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente multimodal automatizada: el modelo acepta imágenes y texto en un único flujo, de modo que un operador puede enviar una captura de pantalla de un error y obtener un diagnóstico en la misma conversación, con reutilización de prefijos para abaratar los turnos repetidos de un mismo cliente.
- Agentes con llamadas a herramientas en producción: los bloques de llamada a herramienta se devuelven como objetos compatibles con OpenAI, lo que permite conectar el modelo a una capa de orquestación existente sin adaptadores de formato propios.
- Extracción de información y salidas estructuradas: la salida estructurada y los argumentos estrictos de herramientas permiten forzar esquemas JSON válidos, útil para *pipelines* de extracción de datos donde un campo mal formado rompe el proceso posterior.
- Búsqueda y recuperación con reranking: la capacidad de reranking integrada permite puntuar y reordenar candidatos recuperados por un motor de búsqueda en el mismo runtime que genera la respuesta final.
- Ejecución en hardware con poca memoria: con 9,5 GB de repositorio y solo 3,4B parámetros activos, el artefacto está pensado para GPUs de consumo; con los expertos leídos desde fichero o en memoria del host, el consumo de VRAM cae por debajo del tamaño de los pesos.
- Servicio de alto rendimiento con decodificación especulativa: para cargas de baja concurrencia (una solicitud a la vez, donde DSpark se activa por defecto), la decodificación especulativa reduce el número de pasos de generación; con más concurrencia se puede conmutar a `--spec dflash2` o a búsqueda en contexto.
- Asistente de análisis de documentos técnicos: el modo de razonamiento en bloques separados y la entrada de imágenes permiten procesar diagramas, capturas de código o tablas escaneadas junto con texto de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de calidad incluido en la model card es la fidelidad del cuantizado: Unsloth midió una divergencia KL media de 0,0867 frente a UD-Q8_K_XL, con el mismo token de nivel superior en el 90,2 % de las posiciones. Como referencia, UD-IQ1_S tiene una KLD de 0,0911 y ocupa 0,26 GB menos.

## Requisitos de hardware

- VRAM para inferencia: los pesos del artefacto ocupan 9,5 GB en el repositorio; parte de los expertos enrutados puede residir en memoria de host fijada o leerse del fichero, lo que reduce la VRAM necesaria por debajo de ese tamaño a costa de latencia.
- GPU recomendadas: no se especifican modelos concretos. El repositorio indica que la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda12.9` se usa para Pascal y Volta, y que la imagen por defecto es `cuda13.4`, lo que implica soporte desde GPUs de arquitectura Volta en adelante.
- Encaje en GPU de consumo: por tamaño (9,5 GB) y por los 3,4B parámetros activos, el artefacto está concebido para tarjetas de consumo con 12-24 GB de VRAM; con el enrutado de expertos fuera de la GPU el requisito baja, sin cifra publicada.
- Opciones de despliegue: exclusivamente NInfer-all, la rama `master` de `iamwavecut/ninfer-all` (binarios desde sus releases o la imagen Docker oficial). NInfer estándar rechaza este fichero. Se requiere release `2026-11-24.1` o posterior para el borrador DSpark y `2026-11-24.7` o posterior para `--spec dflash2`.
- Latencia y throughput: no disponibles. La model card solo documenta que la release `2026-11-24.6` ejecutó el fichero UD-IQ4_XS convertido del mismo modo con DSpark y con `--spec none`, produciendo el mismo texto que la `2026-11-24.7`.

## Comparativa con modelos similares

El propio autor publica otras variantes del mismo modelo, que permiten comparar el compromiso tamaño/fidelidad:

| Artefacto | Tamano | Notas |
|---|---|---|
| UD-IQ1_M (este) | 9,5 GB | KLD 0,0867 frente a UD-Q8_K_XL; 90,2 % mismos tokens |
| UD-IQ1_S | 0,26 GB menos | KLD 0,0911; peor fidelidad |
| GSQ-RCO IQ2_S | 9,8 GiB | variante de otro esquema de cuantización |
| UD-Q2_K_XL | 10,1 GiB | un nivel por encima |
| GSQ-RCO IQ3_S | 12,0 GiB | |
| APEX-I MiniPlus V2.1 | 13,5 GiB | |
| UD-Q3_K_XL | 14,1 GiB | |
| UD-IQ4_XS | 16,0 GiB | probado con DSpark y `--spec none` en la release `2026-11-24.6` |
| UD-Q8_K_XL | 19,1 GiB | referencia de fidelidad para las mediciones de KLD |

No se dispone de datos comparativos frente a modelos de otros desarrolladores de tamaño o tarea equivalentes en la información proporcionada.

## Limitaciones y advertencias

- El artefacto solo funciona con NInfer-all (rama `master`). Las versiones estándar de NInfer lo rechazan, y la familia Inkling 2 existe únicamente en esa línea de desarrollo.
- Requiere versiones mínimas del runtime: `2026-11-24.1` para el borrador DSpark y `2026-11-24.7` para `--spec dflash2`. Las anteriores no se probaron.
- La cuantización de 1 bit implica una pérdida real de calidad: divergencia KL media de 0,0867 respecto a UD-Q8_K_XL y coincidencia del token de nivel superior en el 90,2 % de las posiciones. No es adecuado para tareas que exijan exactitud alta sin validación posterior.
- El proyecto depende de un mantenedor individual que financia las alquileres de GPU de su bolsillo y busca patrocinadores a largo plazo; esto supone un riesgo de continuidad y de soporte para despliegues en producción.
- No se documentan sesgos conocidos, comportamiento multilingüe ni riesgo de alucinación específico en la información disponible; ante la ausencia de datos, estos aspectos deben validarse en el propio despliegue.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias del modelo base (thinkingmachines/Inkling-2-Mini) y de los cuantizados intermedios (unsloth/Inkling-2-Mini-GGUF) antes de integrarlo en un producto.
- La longitud de contexto no está documentada en la información disponible, por lo que no puede planificarse el uso de prompts largos sin medirla previamente.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Motor NInfer original: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
- Variantes del mismo autor: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
