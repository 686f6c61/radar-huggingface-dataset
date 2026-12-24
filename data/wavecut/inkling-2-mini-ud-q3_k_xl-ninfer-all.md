# WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all

## Resumen

Inkling-2-Mini-UD-Q3_K_XL-NInfer-all es un artefacto cuantizado en formato GGUF del modelo Inkling 2 Mini de Thinking Machines, preparado por WaveCut para su fork NInfer-all del motor de inferencia NInfer. El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) "looped": 26.400 millones de parametros totales con 3.400 millones activos por token, y 24 capas almacenadas que se ejecutan como 48 visitas (un preludio de capas 0-5, un nucleo de capas 6-17 repetido tres veces con los mismos pesos y una coda de capas 18-23).

La relevancia de este artefacto es doble. Por un lado, ofrece una cuantizacion de 3 bits (UD-Q3_K_XL) que, segun Unsloth, mantiene una divergencia KL media de 0,0174 respecto a UD-Q8_K_XL y coincide en el token top en el 96,3 % de las posiciones, con un tamano de repositorio de 15,1 GB. Por otro, integra en un unico paquete la torre de vision en Q8_0, el drafter DSpark del lanzamiento y el drafter DFlash2 de incoai, habilitando decodificacion especulativa, tool calling, razonamiento y salida estructurada.

Un dato critico para quien evalue desplegarlo: el archivo solo funciona en NInfer-all, la rama `master` del fork de WaveCut, y no en NInfer upstream ni en llama.cpp estandar. La model card indica explicitamente que las versiones de NInfer empleadas fueron `2026-11-24.1` o posteriores para el drafter DSpark y `2026-11-24.7` o posteriores para `--spec dflash2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con repeticion de capas (looped): 24 capas almacenadas, 48 visitas (preludio 0-5, nucleo 6-17 x3, coda 18-23) |
| Parametros totales | 26,4 B (26.400 millones) |
| Parametros activos | 3,4 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q3_K_XL (3 bits): expertos enrutados mayoritariamente NVFP4 y i-quants; torre de vision en Q8_0; drafter DFlash2 en Q8_G32 (grupos de 32); bloques ggml del GGUF conservados byte a byte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `ninfer`, artefacto v3 de NInfer) |

Detalles adicionales de arquitectura atendidos: la atencion usa 24 cabezas de consulta sobre 8 cabezas KV de dimension 128 y sin rotacion posicional (la informacion disponible se corta en ese punto). El modelo incluye torre de vision y pipeline `image-text-to-text`.

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con repeticion de pesos entre capas. Las 24 capas almacenadas se ejecutan como 48 visitas: las capas 0-5 forman el preludio, las capas 6-17 se recorren tres veces reutilizando exactamente los mismos pesos (nucleo) y las capas 18-23 forman la coda. Cada visita mantiene su propio historial de claves, valores y convoluciones, de modo que la repeticion no colapsa el estado de atencion entre pasadas. Esta estructura permite aumentar la profundidad efectiva de computo sin aumentar el numero de parametros almacenados.

No se dispone de informacion en la documentacion proporcionada sobre el volumen de tokens de entrenamiento, la composicion del corpus ni el uso de tecnicas de alineacion como RLHF o DPO. Si se documentan elementos de inferencia relevantes: el modelo genera su razonamiento en bloques propios, devuelve bloques JSON de llamadas a herramientas convertidas a tool calls compatibles con OpenAI, y soporta decodificacion especulativa mediante el drafter DSpark del lanzamiento (activo por defecto con una unica peticion concurrente), el drafter DFlash2 de incoai (`--spec dflash2`) o por busqueda en contexto. Los expertos enrutados pueden residir en GPU, en memoria de host paginada o leerse directamente del archivo.

## Capacidades

- Generacion de texto y razonamiento: el modelo produce trazas de razonamiento en bloques dedicados, separadas de la respuesta final.
- Tool calling / function calling: emite bloques JSON de llamadas a herramientas que NInfer-all convierte a tool calls en formato OpenAI, con argumentos estrictos.
- Agentes y razonamiento multi-paso: soporta salida estructurada, decisiones tipadas y reranking.
- Vision: procesamiento de imagenes mediante la torre de vision integrada (Q8_0), con pipeline `image-text-to-text`.
- Multilingue: no disponible en la informacion proporcionada.
- Decodificacion especulativa: tres modos documentados (DSpark por defecto, DFlash2 y busqueda en contexto).
- Concurrencia: de 1 a 64 peticiones concurrentes con reutilizacion de prefijos de prompt.
- Modo de pensamiento: gestionado mediante etiquetas think en bloques propios del motor.

## Casos de uso

- Atencion al cliente multirrante: NInfer-all gestiona de 1 a 64 peticiones concurrentes con reutilizacion de prefijo de prompt, lo que reduce el coste de system prompts largos y conversaciones repetidas en produccion.
- Asistentes con acceso a herramientas: el modelo emite bloques JSON de tool calls compatibles con el formato OpenAI y argumentos estrictos, por lo que puede integrarse en orquestadores de agentes existentes sin capa de traduccion adicional.
- Analisis de documentos con imagenes: la torre de vision en Q8_0 permite procesar capturas, formularios o diagramas junto con texto en el mismo prompt, con pipeline `image-text-to-text`.
- Generacion de codigo con validacion estructurada: la salida estructurada y las decisiones tipadas permiten forzar esquemas JSON en la respuesta, util en pipelines de CI/CD que consumen el resultado de forma programatica.
- Sistemas de extraccion y clasificacion: el soporte de decisiones tipadas y reranking hace viable usarlo como clasificador de intenciones o reranker de candidatos dentro de una cadena RAG.
- Despliegue en equipos con VRAM limitada: con 15,1 GB de artefacto y expertos enrutados que pueden residir en memoria de host paginada, es posible ejecutar el modelo con offload parcial de expertos en hardware de gama alta de consumo.
- Razonamiento offline por lotes: el modo de decodificacion especulativa con DSpark o DFlash2 esta pensado para escenarios de una unica peticion (por defecto DSpark solo con un request en curso), adecuado para generacion batch de informes o evaluaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica cuantitativa de calidad publicada es de fidelidad de cuantizacion, medida por Unsloth frente a UD-Q8_K_XL:

| Metrica | UD-Q3_K_XL | UD-IQ3_XXS |
|---|---|---|
| Divergencia KL media respecto a UD-Q8_K_XL | 0,0174 | 0,0269 |
| Coincidencia del token top | 96,3 % de las posiciones | no disponible |
| Diferencia de tamano frente a IQ3_XXS | +1,97 GB | referencia |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 15,1 GB. Con los expertos enrutados en memoria de host paginada o leidos del archivo, la huella en GPU puede ser sustancialmente inferior; no se especifica minimo de VRAM en la documentacion disponible.
- GPU recomendadas: no se enumeran modelos concretos en la model card. La imagen Docker de NInfer-all se publica para CUDA 13.4 (`ghcr.io/iamwavecut/ninfer-all:cuda13.4`) y CUDA 12.9 para arquitecturas Pascal y Volta, lo que indica soporte para GPUs antiguas ademas de las actuales.
- Gama de consumo: no disponible explicitamente; el modo de offload de expertos a host hace plausible su ejecucion en GPUs de consumo con menos de 16 GB, pero no hay cifras publicadas.
- Opciones de despliegue: exclusivamente NInfer-all (el fork de WaveCut, rama `master`). Upstream NInfer y llama.cpp rechazan el archivo. Se puede instalar desde los releases de GitHub o mediante la imagen Docker indicada.
- Latencia y throughput: no disponible. No se documentan tokens por segundo ni latencia por peticion. La decodificacion especulativa (DSpark, DFlash2 o busqueda en contexto) es la palanca documentada para acelerar la generacion.
- Versiones minimas del motor: `2026-11-24.1` o superior para el drafter DSpark y `2026-11-24.7` o superior para `--spec dflash2`. La version `2026-11-24.6` ejecuto con exito el archivo UD-IQ4_XS convertido de la misma forma, tanto con DSpark como con `--spec none`.

## Comparativa con modelos similares

| Artefacto | Formato | Tamano | Motor | Licencia | Observaciones |
|---|---|---|---|---|---|
| Inkling-2-Mini-UD-Q3_K_XL-NInfer-all (este) | GGUF / NInfer v3 | 15,1 GB (repo) | NInfer-all | Apache 2.0 | KLD 0,0174 frente a Q8; vision en Q8_0; drafters DSpark y DFlash2 |
| Inkling-2-Mini-UD-IQ3_XXS | GGUF / NInfer | 1,97 GB menos | NInfer-all | Apache 2.0 | KLD 0,0269; peor fidelidad, menor tamano |
| Inkling-2-Mini-UD-Q2_K_XL-NInfer-all | GGUF / NInfer | 10,1 GiB | NInfer-all | Apache 2.0 | Cuantizacion de 2 bits |
| Inkling-2-Mini-UD-IQ4_XS-NInfer-all | GGUF / NInfer | 16,0 GiB | NInfer-all | Apache 2.0 | Probado en release 2026-11-24.6 con DSpark y `--spec none` |
| Inkling-2-Mini-UD-Q8_K_XL-NInfer-all | GGUF / NInfer | 19,1 GiB | NInfer-all | Apache 2.0 | Referencia de cuantizacion de maxima fidelidad |

Otros artefactos del mismo autor y familia: UD-IQ1_M (8,9 GiB), GSQ-RCO IQ2_S (9,8 GiB), GSQ-RCO IQ3_S (12,0 GiB) y APEX-I MiniPlus V2.1 (13,5 GiB). No se dispone de datos para comparar con modelos de otras familias o autores, ya que la informacion proporcionada solo cubre el ecosistema Inkling 2 Mini de WaveCut.

## Limitaciones y advertencias

- Compatibilidad exclusiva con NInfer-all: tanto NInfer upstream como llama.cpp rechazan el archivo. El modelo existe unicamente en la linea de NInfer-all, segun la propia model card.
- Dependencia de versiones concretas: el drafter DSpark requiere la release `2026-11-24.1` o posterior y DFlash2 la `2026-11-24.7` o posterior. Versiones anteriores no fueron probadas.
- Cuantizacion de 3 bits: aunque la KLD es baja (0,0174) y coincide en el token top el 96,3 % de las posiciones, existe perdida respecto al BF16 de referencia; en tareas sensibles conviene validar frente a UD-Q8_K_XL (19,1 GiB).
- Drafter DFlash2 requantizado: sus proyecciones pasan de BF16 a filas de 8 bits en grupos de 32 (Q8_G32), un cambio específico de este artefacto que no esta en el GGUF original de Unsloth.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual; como cualquier modelo de 26,4 B con 3,4 B activos, debe tratarse como candidato a verificar.
- Idiomas soportados: no disponibles en la informacion, por lo que no se puede garantizar cobertura multilingue documentada.
- Licencia: Apache 2.0, sin restricciones conocidas de uso comercial, aunque conviene revisar los terminos del modelo base `thinkingmachines/Inkling-2-Mini`.
- Mantenimiento del motor: el autor pide patrocinaje para costear las GPUs del proyecto NInfer-all, lo que introduce un riesgo de continuidad del fork.
- Sin datos de hardware minimo, latencia ni throughput: no es posible dimensionar un despliegue en produccion solo con la informacion publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor (patrocinaje): https://selit.ski/#contact
- Otros artefactos del autor:
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
