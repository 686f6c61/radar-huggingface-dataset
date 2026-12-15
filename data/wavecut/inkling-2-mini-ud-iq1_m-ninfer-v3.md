# WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-v3

## Resumen
Inkling-2-Mini-UD-IQ1_M-NInfer-v3 es un artefacto de inferencia publicado por WaveCut para NInfer-all, un fork del motor NInfer. Empaqueta una cuantizacion UD-IQ1_M (GGUF) del modelo base thinkingmachines/Inkling-2-Mini, un transformer con arquitectura de tipo looped (24 capas almacenadas que se ejecutan como 48 visitas) y mezcla de expertos (MoE) de 26,4B parametros totales con 3,4B activos por token. El pipeline declarado es image-text-to-text, por lo que conserva la torre de vision del release original en Q8_0.

El artefacto esta pensado para ejecutarse exclusivamente en NInfer-all (rama master de iamwavecut/ninfer-all), ya que el NInfer upstream no soporta la familia Inkling 2. Incluye dos borradores de decodificacion especulativa: el DSpark del release original y el DFlash2 de incoai (este ultimo cuantizado a Q8_G32 en grupos de 32). Las matrices mantienen los bloques ggml del GGUF byte a byte, sin recuantizar, y el motor multiplica los bloques in situ.

Su relevancia practica radica en que permite ejecutar un MoE multimodal de 26,4B parametros con decodificacion especulativa y soporte de tool calling en un unico fichero de 27,2 GB, lo que reduce los requisitos de VRAM frente al modelo en BF16 y habilita despliegues en GPU de consumo con cuantizacion agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con MoE (24 capas almacenadas, 48 visitas: prelude 0-5, core 6-17 repetido 3 veces, coda 18-23) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B |
| Longitud de contexto | No disponible de forma explicita; la atencion usa una tabla aprendida de 1.024 distancias y ventana de 1.024 en la mayoria de capas, con atencion global en las capas 5, 11, 17 y 23 |
| Tipos de cuantizacion | UD-IQ1_M (GGUF); torre de vision en Q8_0; atencion en Q8_0, Q6_K, Q5_K y Q4_K por capa; proyecciones de query IQ3_XXS en capas 19-22; drafter DFlash2 en Q8_G32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado como artefacto NInfer v3 (libreria ninfer) |

## Arquitectura y entrenamiento
El modelo base es un transformer de tipo looped con mezcla de expertos. Las 24 capas almacenadas se ejecutan como 48 visitas: un prelude (capas 0-5), un core (capas 6-17) que se recorre tres veces con los mismos pesos y una coda (capas 18-23). Cada visita mantiene sus propias claves, valores e historiales de convolucion. La atencion usa 24 cabezas de query sobre 8 cabezas KV de dimension 128, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y sinks de atencion; las capas 5, 11, 17 y 23 atienden sobre todas las posiciones y el resto sobre una ventana de 1.024. El bloque MoE dispone de 128 expertos enrutados (el texto de la model card se corta en ese punto).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la informacion proporcionada solo describe el artefacto de cuantizacion y no el entrenamiento del modelo base. La innovacion tecnica destacable del artefacto es el soporte de decodificacion especulativa con dos borradores (DSpark del release y DFlash2 de incoai) y la ejecucion de expertos enrutados en GPU, en memoria de host fijada o leidos directamente desde el fichero.

## Capacidades
- Generacion de texto y razonamiento, con bloques de razonamiento propios del modelo.
- Procesamiento de imagenes mediante la torre de vision del release (pipeline image-text-to-text).
- Tool calling y function calling: los bloques JSON de llamada a herramienta se devuelven como tool calls en formato OpenAI.
- Salida estructurada y argumentos de herramienta estrictos.
- Decisiones tipadas y reranking.
- Decodificacion especulativa: DSpark por defecto con una peticion en curso, DFlash2 mediante `--spec dflash2`, o por busqueda en contexto.
- Concurrencia de una a ocho peticiones con reutilizacion de prefijo de prompt.
- Capacidades multilingues: no disponible.

## Casos de uso
- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, facturas, fotos de producto) gracias a la torre de vision y a la reutilizacion de prefijo de prompt en hasta ocho peticiones concurrentes.
- Asistentes con tool calling en produccion: los bloques JSON de llamada a herramienta se devuelven como tool calls compatibles con OpenAI, lo que facilita integrarlo en orquestadores de agentes existentes sin adaptadores propios.
- Agentes de varios pasos con razonamiento: los bloques de razonamiento separados permiten auditar el proceso de decision y encadenar pasos con salida estructurada y argumentos estrictos.
- Analisis de documentos con imagenes: extraccion de informacion de capturas o escaneos combinando vision y salida estructurada para generar JSON validado.
- Reranking y clasificacion en pipelines de recuperacion: las capacidades de decisiones tipadas y reranking permiten usarlo como etapa de reordenacion en sistemas RAG.
- Despliegue en GPU de consumo: con cuantizacion UD-IQ1_M (27,2 GB de repo) y expertos enrutados en memoria de host fijada, es viable ejecutarlo en equipos con VRAM limitada donde el modelo en BF16 no cabe.
- Servicio de inferencia de baja latencia: la decodificacion especulativa con DSpark o DFlash2 reduce el coste por token en cargas de una sola peticion, adecuado para demos interactivas y prototipos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de cuantizacion de Unsloth: divergencia KL media de 0,0867 respecto a UD-Q8_K_XL y el mismo token top en el 90,2% de las posiciones para UD-IQ1_M (frente a KLD 0,0911 de UD-IQ1_S).

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 27,2 GB; con cuantizacion UD-IQ1_M y expertos enrutados en memoria de host fijada o leidos desde disco, el pico de VRAM puede ser inferior al tamano del fichero, pero no se proporciona una cifra concreta.
- GPU recomendadas: no disponible en la informacion proporcionada.
- GPU de consumo: no se confirma compatibilidad con modelos concretos; la cuantizacion IQ1_M y el offload de expertos a host estan disenados para reducir requisitos, pero no hay datos de pruebas en RTX 4090 u otras.
- Opciones de despliegue: exclusivamente NInfer-all (rama master de iamwavecut/ninfer-all), desde sus releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream rechaza el fichero. Requiere release 2026-11-24.1 o posterior para el drafter DSpark y 2026-11-24.7 o posterior para `--spec dflash2`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-UD-IQ1_M-NInfer-v3 | 26,4B totales / 3,4B activos | No disponible (ventana de 1.024 en la mayoria de capas) | Apache 2.0 | Solo NInfer-all |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / 3,4B activos | No disponible | Apache 2.0 | Hugging Face, formato original |
| unsloth/Inkling-2-Mini-GGUF (UD-IQ1_M) | 26,4B totales / 3,4B activos | No disponible | Apache 2.0 | GGUF generico, motores compatibles con GGUF |
| WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all | 26,4B totales / 3,4B activos | No disponible | Apache 2.0 | Solo NInfer-all, mayor precision (IQ4_XS) |

La comparativa con modelos de otras familias no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Dependencia exclusiva de NInfer-all: el NInfer upstream no soporta la familia Inkling 2 y rechaza el fichero; sin el fork no se puede ejecutar.
- Requisitos de version del motor: el drafter DSpark necesita release 2026-11-24.1 o posterior y DFlash2 necesita 2026-11-24.7 o posterior; releases anteriores no se probaron.
- Cuantizacion agresiva: UD-IQ1_M presenta una divergencia KL media de 0,0867 respecto a UD-Q8_K_XL y solo coincide en el token top en el 90,2% de las posiciones, lo que implica perdida de calidad medible frente a cuantizaciones mayores.
- Contexto efectivo limitado: la mayoria de capas atienden solo sobre una ventana de 1.024 posiciones, con atencion global unicamente en las capas 5, 11, 17 y 23; no se especifica la longitud de contexto maxima soportada.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingue.
- Sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los artefactos derivados deben conservar los avisos correspondientes.
- La model card del artefacto incluye avisos de patrocinio y enlaces externos que no forman parte de las especificaciones tecnicas del modelo.

## Enlaces
- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Otros artefactos del autor: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
