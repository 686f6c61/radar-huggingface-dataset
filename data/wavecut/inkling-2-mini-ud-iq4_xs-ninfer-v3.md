# WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3

## Resumen
Inkling-2-Mini-UD-IQ4_XS-NInfer-v3 es un artefacto cuantizado en formato GGUF del modelo Inkling 2 Mini de Thinking Machines, preparado por WaveCut específicamente para NInfer-all, un fork del motor de inferencia NInfer. Se trata de un modelo de mezcla de expertos (MoE) de tipo transformer con bucles (looped transformer) de 26,4B parámetros totales y 3,4B parámetros activos por token, con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). El artefacto integra la torre de visión en Q8_0, el drafter DSpark de la release original y el drafter DFlash2 de incoai para decodificación especulativa.

La relevancia de este artefacto radica en que permite ejecutar un modelo multimodal MoE de 26,4B parámetros en un rango de memoria de aproximadamente 17,2 GB, manteniendo los bloques ggml del GGUF original byte a byte sin recuantizar las matrices. El autor ha publicado además una familia completa de cuantizaciones alternativas (desde UD-IQ1_M de 8,9 GiB hasta UD-Q8_K_XL de 19,1 GiB) para distintos presupuestos de VRAM. Es importante señalar que este artefacto solo funciona con NInfer-all y no con NInfer upstream ni con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (24 capas almacenadas ejecutadas como 48 visitas) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_XS (pesos principales); torre de vision en Q8_0; DFlash2 en Q8_G32; capas de atencion en Q8_0 con algunas proyecciones en Q6_K o Q5_K; expertos MoE en NVFP4 en 20 de 24 capas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3) |

## Arquitectura y entrenamiento
El modelo base Inkling 2 Mini emplea un transformer con bucles: 24 capas almacenadas que se ejecutan efectivamente como 48 visitas, con un preludio (capas 0-5), un núcleo (capas 6-17) ejecutado tres veces con los mismos pesos y una coda (capas 18-23), cada visita con sus propias claves, valores e historiales de convolución. La atención usa 24 cabezas de query sobre 8 cabezas de KV de dimensión 128, sin rotación posicional, con una tabla aprendida de 1.024 distancias y sinks; las capas 5, 11, 17 y 23 atienden a todas las posiciones y el resto a una ventana de 1.024. La capa MoE tiene 128 expertos enrutados con selección de 8 por token, puntuaciones sigmoides con sesgo de selección, activación SiTU sobre [gate; up] de anchura 1152 y sin experto compartido.

Este artefacto concreto es una cuantización preparada por WaveCut sobre el GGUF UD-IQ4_XS de Unsloth. Las matrices mantienen los bloques ggml del GGUF byte a byte y el motor NInfer-all los multiplica in situ, por lo que el artefacto original no recuantiza el modelo. Solo el drafter DFlash2 se cuantiza aquí, pasando sus proyecciones de BF16 a filas de 8 bits en grupos de 32 (Q8_G32). Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento, con bloques de razonamiento propios del modelo.
- Procesamiento multimodal de imagen y texto (visión integrada mediante torre de visión en Q8_0).
- Tool calling / function calling con salida en bloques JSON convertidos a tool calls de formato OpenAI, argumentos estrictos y salida estructurada.
- Razonamiento multietapa y agentes, con decisiones tipadas y reranking.
- Decodificación especulativa con drafter DSpark (activado por defecto con una única request) y con drafter DFlash2 (`--spec dflash2`) o por búsqueda en contexto.
- Concurrencia de entre una y 64 requests con reutilización de prefijo de prompt.
- Ejecución de expertos enrutados en GPU, en memoria host fijada o leídos directamente desde el archivo.

## Casos de uso
- Sistemas conversacionales multimodales con contexto largo: el modelo admite entradas de imagen y texto en el mismo pipeline, lo que permite construir asistentes que responden a capturas, documentos escaneados o fotografías junto a instrucciones en lenguaje natural.
- Pipelines de agentes con tool calling: las salidas JSON del modelo se mapean directamente a tool calls de formato OpenAI, lo que facilita integrarlo en frameworks de agentes existentes sin adaptadores personalizados.
- Automatización de atención al cliente con imagen adjunta: el pipeline image-text-to-text permite procesar tickets que incluyen capturas de error o facturas y devolver respuestas estructuradas.
- Inferencia en producción con concurrencia media: las 64 requests concurrentes con reutilización de prefijo cubren cargas de trabajo moderadas de una sola instancia en GPU.
- Decodificación acelerada para aplicaciones interactivas: la decodificación especulativa con DSpark o DFlash2 reduce la latencia en generaciones largas, adecuada para chat interactivo o autocompletado de documentos.
- Despliegue con presupuesto de VRAM limitado: al ser un MoE con 3,4B activos, el modelo puede ejecutarse con los expertos en memoria host fijada o leídos del archivo, lo que permite montar servicios en GPUs de gama media.
- Razón y decisiones tipadas en clasificación automática: las decisiones tipadas y el reranking integrados permiten usarlo como clasificador de contenido o seleccionador de respuestas candidatas dentro de un sistema mayor.
- Investigación sobre arquitecturas looped MoE: el artefacto y sus cuantizaciones hermanas permiten reproducir y comparar el comportamiento de un modelo con pesos compartidos entre visitas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para este artefacto UD-IQ4_XS: aproximadamente 17,2 GB en disco; con overhead de motor se requiere presumiblemente una GPU con 20-24 GB o más, aunque los expertos pueden habilitarse en memoria host fijada o leerse del archivo para reducir la VRAM.
- Variantes de cuantización del autor: desde 8,9 GiB (UD-IQ1_M) hasta 19,1 GiB (UD-Q8_K_XL), lo que permite ajustar el modelo a GPUs de 12 a 24 GB según la calidad deseada.
- GPU de gama profesional: A100, H100, L40S y similares son las opciones naturales para cargas concurrentes con varias requests.
- GPU de consumo: el MoE con 3,4B activos y la opción de expertos en host sugieren que puede funcionar en RTX 4090 (24 GB) con este artefacto y sin problemas con las cuantizaciones de menor tamaño; en GPUs de 12-16 GB dependerá del presupuesto de las cuantizaciones bajas y del offload de expertos.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master`), con imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta). Los builds de NInfer upstream rechazan este archivo, y llama.cpp estándar requiere el commit `603a99ca` o posterior (release `2026-11-24.1`) solo para el drafter DSpark; el DFlash2 requiere la release `2026-11-24.7`.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación especulativa con DSpark o DFlash2 está pensada para reducir latencia en generaciones largas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Vision | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Inkling-2-Mini (este artefacto, UD-IQ4_XS) | 26,4B | 3,4B | no disponible | Sí | Sí | Apache 2.0 | GGUF NInfer-all (17,2 GB) |
| Inkling-2-Mini UD-IQ1_M | 26,4B | 3,4B | no disponible | Sí | Sí | Apache 2.0 | GGUF NInfer-all (8,9 GiB) |
| Inkling-2-Mini UD-Q8_K_XL | 26,4B | 3,4B | no disponible | Sí | Sí | Apache 2.0 | GGUF NInfer-all (19,1 GiB) |
| Inkling-2-Mini (Thinking Machines, base) | 26,4B | 3,4B | no disponible | Sí | Sí | no disponible | Hugging Face |

No se han identificado en la información disponible modelos de otros desarrolladores directamente comparables en tamaño y capacidad. Las alternativas más próximas son otras cuantizaciones del mismo modelo base publicadas por el propio autor.

## Limitaciones y advertencias
- Dependencia exclusiva de NInfer-all: los builds de NInfer upstream no soportan esta familia, y llama.cpp estándar no la soporta sin cambios de versión específicos.
- Restricciones de versión: el drafter DSpark requiere llama.cpp en el commit `603a99ca` o posterior; el drafter DFlash2 requiere la release `2026-11-24.7`.
- Los datos de idiomas soportados y longitud de contexto no están disponibles en la ficha, por lo que no se puede garantizar el comportamiento multilingüe ni el máximo de tokens de entrada.
- La cuantización Q8_G32 del drafter DFlash2 puede introducir una ligera pérdida de precisión en sus predicciones, aunque el modelo principal no se recuantiza en este artefacto.
- No hay benchmarks publicados que permitan comparar su rendimiento con modelos de tamaño similar, por lo que cualquier decisión de producción debe basarse en evaluaciones propias.
- Riesgo de alucinación inherente a los modelos generativos; se recomienda la salida estructurada y la validación de argumentos de tool calls ya soportada por el motor.
- La licencia Apache 2.0 del artefacto permite uso comercial, pero la licencia del modelo base `thinkingmachines/Inkling-2-Mini` no se detalla en la información proporcionada y conviene verificar sus condiciones antes de producción.
- El proyecto NInfer-all depende de financiación mediante patrocinios del autor, lo que puede afectar a la continuidad de su mantenimiento.

## Enlaces
- Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Cuantizaciones alternativas: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
