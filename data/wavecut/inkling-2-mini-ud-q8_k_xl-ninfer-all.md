# WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all

## Resumen

Inkling 2 Mini UD-Q8_K_XL NInfer-all es un artefacto cuantizado en formato NInfer v3 del modelo Inkling 2 Mini, desarrollado por Thinking Machines y empaquetado por el usuario WaveCut. Se trata de un modelo de mezcla de expertos (MoE) con arquitectura de transformer en bucle ("looped transformer") y 26,4 mil millones de parametros totales, de los cuales 3,4 mil millones se activan por token. El modelo esta disenado para tareas de imagen-texto-a-texto y soporta capacidades de vision, razonamiento, tool calling y decodificacion especulativa.

Este artefacto concreto parte del GGUF UD-Q8_K_XL de Unsloth, la cuantizacion mas grande de referencia del modelo original, y lo adapta al motor NInfer-all (un fork de NInfer mantenido por iamwavecut). Incluye la torre de vision en Q8_0, el borrador DSpark del release original y el borrador DFlash2 de incoai. La relevancia practica radica en que ofrece inferencia eficiente sobre GPU de consumo gracias a las tecnicas de cuantizacion selectiva (expertos enrutados en NVFP4/MXFP8) y decodificacion especulativa, aunque con la restriccion importante de requerir especificamente NInfer-all (no funciona en el NInfer upstream ni en otras herramientas convencionales como llama.cpp o vLLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer) con mezcla de expertos (MoE); 24 capas almacenadas ejecutadas como 48 visitas (prelude 0-5, core 6-17 tres veces, coda 18-23) |
| Parametros totales | 26,4 B |
| Parametros activos | 3,4 B por token |
| Longitud de contexto | No disponible (las capas 5, 11, 17 y 23 tienen atencion sobre todas las posiciones; el resto sobre 1.024 posiciones; tabla aprendida de 1.024 distancias) |
| Tipos de cuantizacion | Q8_K_XL (Unsloth): BF16 en todas las capas excepto expertos enrutados de capas 0-19 en NVFP4; expertos enrutados de capas 20-23 en MXFP8 (E4M3 con escala E8M0 por cada 32 valores); torre de vision en Q8_0; borrador DFlash2 en Q8_G32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con bloques ggml / BF16 / MXFP8 (formato NInfer v3) |
| Tamano del repositorio | 20,5 GB |
| Cabezas de atencion | 24 query heads sobre 8 KV heads de 128; sin rotacion (no rope), tabla aprendida de 1.024 distancias, sinks |
| Expertos enrutados | 128 |
| Libreria de inferencia | ninfer (requiere NInfer-all, fork de iamwavecut) |

## Arquitectura y entrenamiento

La arquitectura es un transformer en bucle: 24 capas almacenadas se ejecutan como 48 visitas, donde el bloque "core" (capas 6-17) se ejecuta tres veces con los mismos pesos. Cada visita mantiene sus propias claves, valores e historiales de convolucion. La atencion usa 24 query heads sobre 8 KV heads de 128 dimensiones, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y sinks. Las capas 5, 11, 17 y 23 atienden a todas las posiciones, mientras que el resto se limita a 1.024 posiciones. El componente MoE cuenta con 128 expertos enrutados.

Sobre el entrenamiento no se dispone de informacion detallada en la model card proporcionada: no se especifican el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable del artefacto es su representacion de pesos sin recuantizacion: las matrices conservan los bloques ggml o las palabras BF16 byte a byte, salvo los expertos enrutados de las capas 20-23, cuyos valores BF16 son exactamente representables en MXFP8 y se almacenan como filas MXFP8 (codigos E4M3 con una escala E8M0 por cada 32 valores). El motor NInfer-all multiplica las filas almacenadas in situ. Solo el borrador DFlash2 se cuantiza aqui (de BF16 a Q8_G32). El artefacto integra ademas el borrador DSpark del release original y el borrador DFlash2 de incoai para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento, con bloques de razonamiento propios del modelo.
- Soporte de vision (pipeline image-text-to-text) mediante la torre de vision del release en Q8_0.
- Tool calling: los bloques JSON de llamada a herramientas se devuelven como tool calls en formato OpenAI.
- Salida estructurada y argumentos de herramienta estrictos.
- Decisiones tipadas y reranking.
- Decodificacion especulativa con el borrador DSpark (por defecto con una peticion concurrente), el borrador DFlash2 (`--spec dflash2`) o por busqueda en contexto.
- Concurrencia de una a 64 peticiones con reutilizacion de prefijo de prompt.
- Ejecucion de expertos enrutados en GPU, en memoria host fijada (pinned) o leidos desde el archivo.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y texto, por lo que puede gestionar conversaciones multi-turno con capturas o fotografias del usuario; la reutilizacion de prefijo de prompt y la concurrencia de hasta 64 peticiones lo hacen adecuado para atender varios hilos simultaneos en un unico servidor.
- Agentes con llamadas a herramientas: los bloques JSON de tool call se devuelven como llamadas OpenAI, lo que permite integrarlo en frameworks de agentes existentes sin adaptadores personalizados; los argumentos estrictos reducen errores de parseo.
- Razonamiento con modo thinking: los bloques de razonamiento propios del modelo permiten separar el proceso interno de la respuesta final, util para tareas de analisis o toma de decisiones donde interesa auditar el razonamiento.
- Clasificacion y reranking en pipelines de busqueda: las decisiones tipadas y el reranking integrados permiten usarlo como etapa de ordenacion en un motor de recuperacion, sin un segundo modelo.
- Generacion asistida de codigo con vision: al combinar vision y tool calling, puede procesar diagramas, capturas de errores o interfaces y devolver llamadas a herramientas para ejecutar acciones en el entorno de desarrollo.
- Despliegue de bajo coste en GPU de consumo: las variantes cuantizadas del mismo artefacto (desde 8,9 GiB en UD-IQ1_M hasta 20,5 GB en UD-Q8_K_XL) permiten elegir el equilibrio entre calidad y VRAM para entornos con una sola tarjeta.
- Inferencia de alto rendimiento con decodificacion especulativa: los borradores DSpark y DFlash2 incluidos aceleran la generacion sin necesidad de configurar un modelo borrador externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 20,5 GB (UD-Q8_K_XL). Las variantes del mismo autor permiten bajar el requisito: UD-IQ1_M (8,9 GiB), GSQ-RCO IQ2_S (9,8 GiB), UD-Q2_K_XL (10,1 GiB), GSQ-RCO IQ3_S (12,0 GiB), APEX-I MiniPlus V2.1 (13,5 GiB), UD-Q3_K_XL (14,1 GiB) y UD-IQ4_XS (16,0 GiB).
- GPU recomendadas: no se especifican en la informacion disponible. El autor menciona imagenes Docker con CUDA 13.4 y CUDA 12.9 "para Pascal y Volta", lo que indica soporte de GPUs antiguas con la imagen CUDA 12.9.
- GPU de consumo: las variantes de menor tamano (8,9 a 14,1 GiB) caben previsiblemente en tarjetas de 16-24 GB de VRAM; la variante Q8_K_XL de 20,5 GB requiere al menos 24 GB o descargar expertos a memoria host.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut) en el `master` de su repositorio, o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta). El NInfer upstream y las builds anteriores a `2026-11-25.3` rechazan el archivo (error `unknown tensor format: mxfp8`). No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El artefacto soporta de una a 64 peticiones concurrentes con reutilizacion de prefijo y decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini (original, thinkingmachines) | 26,4 B totales / 3,4 B activos | No disponible | No disponible | Hugging Face | Modelo base BF16 del que deriva este artefacto |
| Inkling 2 Mini GGUF (unsloth) | 26,4 B / 3,4 B activos | No disponible | No disponible | Hugging Face | Cuantizaciones GGUF convencionales; la UD-Q8_K_XL es la referencia de sus mediciones KL |
| Inkling 2 Mini UD-IQ1_M NInfer-all (WaveCut) | 26,4 B / 3,4 B activos | No disponible | Apache 2.0 | Hugging Face (8,9 GiB) | Misma arquitectura y motor; menor huella de VRAM y probablemente mayor perdida de calidad |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. Las alternativas de otros fabricantes de tamano y categoria similares no se mencionan en la model card.

## Limitaciones y advertencias

- Dependencia estricta del motor: el archivo solo funciona en NInfer-all (fork de iamwavecut). El NInfer upstream no lo soporta y las builds anteriores a `2026-11-25.3` fallan con `unknown tensor format: mxfp8`. No hay soporte known en llama.cpp, vLLM, Ollama u otras herramientas.
- Es un artefacto de cuantizacion, no un modelo entrenado: la calidad final depende de la cuantizacion UD-Q8_K_XL de Unsloth (expertos en NVFP4 en capas 0-19) y de la precision de la torre de vision (Q8_0).
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento multilingue.
- Longitud de contexto: no disponible; la mayoria de capas atienden solo 1.024 posiciones, lo que limita el contexto efectivo en tareas de contexto largo.
- Sesgos y riesgo de alucinacion: no se documentan en la informacion disponible, pero al tratarse de un modelo de lenguaje generativo mantiene los riesgos habituales de alucinacion, especialmente en razonamiento multi-paso.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero al ser un artefacto derivado conviene verificar las condiciones del modelo base y del GGUF de Unsloth.
- El autor del fork solicita patrocinio para sufragar el coste de alquiler de GPU, lo que introduce un riesgo de continuidad del mantenimiento del motor NInfer-all.
- El repositorio no tiene likes y solo 974 descargas en la fecha de consulta, lo que sugiere una comunidad pequena y poca validacion externa.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
- Modelo base (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor NInfer (upstream): https://github.com/Neroued/ninfer
- Motor NInfer-all (fork requerido): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Variante UD-IQ1_M: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all
- Variante GSQ-RCO IQ2_S: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all
- Variante UD-Q2_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all
- Variante GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all
- Variante APEX-I MiniPlus V2.1: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
- Variante UD-Q3_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all
- Variante UD-IQ4_XS: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta)
- Contacto del autor para patrocinio: https://selit.ski/#contact
