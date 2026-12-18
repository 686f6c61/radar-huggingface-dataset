# WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3

## Resumen

Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3 es un artefacto cuantizado en formato GGUF del modelo Inkling 2 Mini de Thinking Machines, publicado por el usuario WaveCut para el motor de inferencia NInfer-all (un fork de NInfer). El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) y capas repetidas (looped transformer) de 26,4 mil millones de parametros totales, con 3,4 mil millones de parametros activos por token. Esta version concreta emplea la cuantizacion UD-Q2_K_XL de Unsloth, la mayor cuantizacion de 2 bits disponible en la familia, junto con la torre de vision en Q8_0 y dos drafters para decodificacion especulativa (DSpark y DFlash2).

El modelo resuelve tareas multimodales de imagen-texto a texto, con soporte para razonamiento, llamada a herramientas (tool calling), salida estructurada y decodificacion especulativa. Es relevante porque permite ejecutar un MoE de 26,4B en hardware con VRAM limitada gracias a la cuantizacion de 2 bits, manteniendo capacidades de vision y agentes. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas repetidas (looped transformer): 24 capas almacenadas ejecutadas como 48 visitas (prelude 0-5, core 6-17 repetido 3 veces, coda 18-23) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | No disponible (la atencion usa ventana de 1.024 posiciones en la mayoria de capas; capas 5, 11, 17 y 23 atienden todas las posiciones) |
| Tipos de cuantizacion | UD-Q2_K_XL (2 bits); torre de vision en Q8_0; drafter DFlash2 en Q8_G32; matrices de atencion en Q8_0, Q6_K, Q5_K y Q4_K por capa; proyecciones de query IQ3_XXS en capas 20-22 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (NInfer v3) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini de Thinking Machines emplea una arquitectura de transformer con mezcla de expertos y capas repetidas: 24 capas almacenadas que se ejecutan como 48 visitas, con un prelude (capas 0-5), un core (capas 6-17) repetido tres veces con los mismos pesos y una coda (capas 18-23). Cada visita mantiene sus propias claves, valores e historiales de convolucion. La atencion usa 24 cabezas de query sobre 8 cabezas KV de dimension 128, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y sinks de atencion. Las capas 5, 11, 17 y 23 atienden sobre todas las posiciones, mientras que el resto usa una ventana de 1.024. El componente MoE tiene 128 expertos enrutados, con 8 activos por token y puntuacion sigmoide.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de este artefacto es la integracion de decodificacion especulativa mediante dos drafters (DSpark de la release original y DFlash2 de incoai), ademas del soporte para reutilizacion de prefijos de prompt, salida estructurada y argumentos estrictos de herramientas.

## Capacidades

- Generacion de texto y razonamiento en bloques propios del modelo.
- Procesamiento de imagenes a traves de la torre de vision de la release (pipeline image-text-to-text).
- Llamada a herramientas (tool calling): los bloques JSON de llamada a herramientas se devuelven como llamadas OpenAI.
- Salida estructurada y argumentos estrictos de herramientas.
- Decisiones tipadas y reranking.
- Decodificacion especulativa con DSpark (por defecto con una solicitud activa), DFlash2 (`--spec dflash2`) o por busqueda en contexto.
- Concurrencia de una a ocho solicitudes con reutilizacion de prefijos de prompt.
- Enrutamiento de expertos en GPU, en memoria de host fijada o leidos desde el archivo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de productos) gracias a la torre de vision y a la reutilizacion de prefijos de prompt, que reduce el coste de procesar historiales largos.
- Generacion de codigo con herramientas: al devolver bloques JSON como llamadas OpenAI, puede integrarse en pipelines de CI/CD o asistentes de IDE que ejecutan funciones externas de forma estructurada.
- Agentes multi-paso: el soporte de razonamiento en bloques propios y de decisiones tipadas permite construir agentes que planifican, llaman a herramientas y verifican resultados en varios pasos.
- Clasificacion y reranking de documentos: las capacidades de decisiones tipadas y reranking permiten usarlo como componente de recuperacion en sistemas RAG, puntuando y ordenando candidatos.
- Despliegue en hardware con VRAM limitada: la cuantizacion de 2 bits (UD-Q2_K_XL) permite ejecutar un MoE de 26,4B con 3,4B activos en equipos donde un modelo de 26B en BF16 no cabria, manteniendo vision y tool calling.
- Extraccion de informacion de imagenes: el pipeline image-text-to-text permite extraer datos estructurados de facturas, formularios o capturas mediante salida estructurada.
- Inferencia de baja latencia con decodificacion especulativa: los drafters DSpark y DFlash2 aceleran la generacion en escenarios de una sola solicitud, util para asistentes interactivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad proporcionada es la divergencia KL media de Unsloth entre UD-Q2_K_XL y UD-Q8_K_XL: 0,0595, con el mismo token top en el 91,6 % de las posiciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 31,1 GB; el archivo principal ronda los 10,1 GB (10.080.361.216 bytes con DSpark, 10.180.728.064 bytes sin DFlash2). La VRAM real depende de cuantos expertos se mantengan en GPU, en memoria de host fijada o se lean desde disco.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el modelo esta disenado para repartir expertos entre GPU y memoria de host, lo que sugiere viabilidad en GPUs de consumo con RAM de sistema suficiente, pero no se confirma.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer, rama master), mediante releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan este archivo; llama.cpp mainline solo soporta el drafter DSpark a partir de la release 2026-11-24.1.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3 | 26,4B totales / 3,4B activos | No disponible (ventana 1.024 en la mayoria de capas) | KL 0,0595 frente a Q8_K_XL | Apache 2.0 | Solo NInfer-all |
| Inkling-2-Mini-UD-Q3_K_XL-NInfer-all | 26,4B / 3,4B | No disponible | No disponible | Apache 2.0 | NInfer-all |
| Inkling-2-Mini-UD-IQ4_XS-NInfer-all | 26,4B / 3,4B | No disponible | No disponible | Apache 2.0 | NInfer-all |
| Inkling-2-Mini (base, thinkingmachines) | 26,4B / 3,4B | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de otras familias.

## Limitaciones y advertencias

- El artefacto solo funciona en NInfer-all; las builds estandar de NInfer lo rechazan y llama.cpp mainline no lo soporta completo.
- Requiere versiones concretas del motor: DSpark necesita la release 2026-11-24.1 o posterior; DFlash2 necesita la 2026-11-24.7 o posterior.
- La cuantizacion de 2 bits introduce degradacion medible: divergencia KL de 0,0595 y coincidencia del token top del 91,6 % frente a Q8_K_XL.
- La ventana de atencion efectiva es de 1.024 posiciones en la mayoria de capas, lo que limita el contexto practico.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un fork mantenido por un particular (con peticion de patrocinio) supone un riesgo de continuidad para produccion.
- El autor declara que el proyecto depende de financiacion propia para alquiler de GPU, lo que puede afectar al mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- NInfer upstream: https://github.com/Neroued/ninfer
- Otros artefactos de la familia: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
