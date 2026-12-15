# WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-v3

## Resumen

Inkling 2 Mini GSQ-RCO IQ3_S NInfer v3 es un artefacto cuantizado para el motor de inferencia NInfer (en concreto, el fork NInfer-all de WaveCut) del modelo Inkling 2 Mini de Thinking Machines. Se trata de un modelo de mezcla de expertos (MoE) con arquitectura de transformer en bucle (*looped transformer*), 26.400 millones de parametros totales y 3.400 millones activos por token, disenado para tareas de razonamiento, codigo, matematicas y vision.

El artefacto parte del GGUF GSQ-RCO IQ3_S de ISTA-DASLab (3,50 bits por peso) y conserva los bloques ggml byte a byte, manteniendo en BF16 la tabla de tokens y las proyecciones relativas. Incluye la torre de vision en Q8_0, el drafter DSpark de la release y el drafter DFlash2 de incoai (este ultimo cuantizado a Q8_G32), lo que habilita decodificacion especulativa. Su relevancia radica en que permite ejecutar un MoE de 26,4B con vision, tool calling y razonamiento en hardware de consumo, a costa de depender de un motor especifico (NInfer-all) y no del NInfer upstream.

El modelo base es Inkling 2 Mini, y este repositorio es una cuantizacion de terceros (WaveCut) con licencia Apache 2.0. El pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con MoE (24 capas almacenadas ejecutadas como 48 visitas) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B |
| Longitud de contexto | No disponible (ventana de atencion local de 1.024 posiciones; capas 5, 11, 17 y 23 atienden a todas las posiciones) |
| Tipos de cuantizacion | IQ3_S (3,50 bits/peso) en el cuerpo; vision tower en Q8_0; DFlash2 en Q8_G32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato nativo de NInfer); tamano del repo 12,9 GB |

## Arquitectura y entrenamiento

Inkling 2 Mini emplea un transformer en bucle: 24 capas almacenadas que se ejecutan como 48 visitas, con un preludio (capas 0-5), un nucleo (capas 6-17) repetido tres veces con los mismos pesos y una coda (capas 18-23). Cada visita mantiene sus propias claves, valores e historiales de convolucion. La atencion usa 24 cabezas de consulta sobre 8 cabezas KV de dimension 128, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y *attention sinks*; las capas 5, 11, 17 y 23 atienden a todas las posiciones y el resto a una ventana local de 1.024.

La parte MoE cuenta con 128 expertos enrutados, 8 por token, puntuaciones sigmoideas con sesgo de seleccion y activacion SiTU sobre [gate; up] de anchura 1.152, sin experto compartido. Los bancos [gate; up] se cuantizan en IQ1_S (3 capas), IQ2_XXS (6), IQ2_XS (2), IQ2_S (3), IQ3_XXS (6) e IQ3_S (4). Las proyecciones de consulta, gate, clave, valor y salida usan Q4_K, Q5_K, Q6_K, Q8_0 e IQ4_XS segun el tensor, mientras que las proyecciones relativas permanecen en BF16. La cuantizacion GSQ asigna rejillas y escalas aprendidas por tensor, y RCO elige el tipo ggml de cada tensor bajo un presupuesto de tamano. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en bloques propios del modelo (etiquetas think).
- Generacion de codigo y resolucion de problemas matematicos.
- Vision: procesamiento de imagenes mediante la torre de vision de la release (pipeline image-text-to-text).
- Tool calling: los bloques JSON de llamada a herramientas se devuelven como llamadas OpenAI, con argumentos estrictos y salida estructurada.
- Soporte de agentes y razonamiento multi-paso con decisiones tipadas y reranking.
- Decodificacion especulativa con el drafter DSpark (activo por defecto con una sola peticion) o DFlash2 (opcion `--spec dflash2`), y por busqueda en contexto.
- Concurrencia de una a ocho peticiones con reutilizacion de prefijos de prompt.
- Ejecucion de expertos enrutados en GPU, en memoria host fijada o leidos directamente del archivo.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con reutilizacion de prefijos de prompt y hasta ocho peticiones concurrentes, lo que reduce el coste de recalcular el contexto en cada turno.
- Generacion de codigo en produccion: el soporte de tool calling con argumentos estrictos y salida estructurada permite integrarlo en pipelines de CI/CD para generar parches, invocar herramientas y validar respuestas JSON.
- Agentes autonomos multi-paso: el razonamiento en bloques propios y las decisiones tipadas facilitan cadenas de acciones con verificacion intermedia.
- Analisis de documentos con imagenes: la torre de vision en Q8_0 permite extraer informacion de capturas, diagramas o formularios escaneados junto con texto.
- Asistente de matematicas y razonamiento tecnico: los benchmarks reportados (AIME25, GPQA-Diamond) indican un rendimiento cercano al 99,2% del modelo original en estas tareas, adecuado para tutoria o resolucion asistida.
- Despliegue en estacion de trabajo con GPU de consumo: al ser un MoE de 3,4B activos cuantizado a 3,50 bits/peso, cabe en GPUs consumer y permite inferencia local con decodificacion especulativa.
- Reranking y clasificacion: las decisiones tipadas y el reranking integrados sirven para ordenar candidatos en busquedas o sistemas de recomendacion.

## Benchmarks y rendimiento

ISTA-DASLab midio el 99,2% del promedio de la release original sobre AIME25, GPQA-Diamond y LiveCodeBench v6 para el build IQ3_S. No se han publicado resultados numericos desglosados por benchmark en la informacion disponible.

| Benchmark | Resultado | Nota |
|---|---|---|
| AIME25 | No disponible | Incluido en el promedio del 99,2% |
| GPQA-Diamond | No disponible | Incluido en el promedio del 99,2% |
| LiveCodeBench v6 | No disponible | Incluido en el promedio del 99,2% |

## Requisitos de hardware

- VRAM estimada: el repo pesa 12,9 GB; con vision tower en Q8_0 y drafters, la inferencia completa requiere del orden de 13-14 GB de VRAM si todos los expertos residen en GPU.
- Los expertos enrutados pueden colocarse en memoria host fijada o leerse del archivo, lo que reduce la VRAM necesaria a costa de latencia.
- GPU recomendadas: no disponible de forma explicita; por tamano, cabe en RTX 4090 (24 GB) y GPUs de 16 GB con offload parcial; en A100/H100 sobra capacidad.
- Cabe en GPU consumer: si, con cuantizacion IQ3_S y posible offload de expertos.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream no lo soporta; no es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible; la decodificacion especulativa con DSpark o DFlash2 y la concurrencia de hasta ocho peticiones mejoran el throughput segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini GSQ-RCO IQ3_S (este) | 26,4B totales / 3,4B activos | No disponible (local 1.024) | Apache 2.0 | NInfer-all | Vision, tool calling, decodificacion especulativa |
| Inkling 2 Mini GSQ-RCO IQ2_S | 26,4B / 3,4B | No disponible | Apache 2.0 | NInfer-all | Build mas pequeno del mismo esquema GSQ-RCO |
| Inkling 2 Mini UD-Q3_K_XL (Unsloth) | 26,4B / 3,4B | No disponible | Apache 2.0 | NInfer-all | Cuantizacion Unsloth alternativa |
| Inkling 2 Mini APEX-I MiniPlus V2.1 | 26,4B / 3,4B | No disponible | Apache 2.0 | NInfer-all | Otra cuantizacion del mismo base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de motor: solo funciona en NInfer-all; el NInfer upstream no lo soporta y no hay soporte para llama.cpp, Ollama, vLLM ni TGI.
- Cuantizacion agresiva: IQ3_S a 3,50 bits/peso y bancos de expertos en IQ1_S/IQ2_XXS pueden degradar tareas sensibles a precision; el autor reporta un 99,2% del promedio original, no equivalencia total.
- Contexto local de 1.024 posiciones en la mayoria de capas; solo cuatro capas atienden globalmente, lo que limita el razonamiento sobre contextos largos.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Riesgo de alucinacion inherente a modelos de razonamiento; el modo de razonamiento en bloques propios debe parsearse correctamente.
- Licencia Apache 2.0 permite uso comercial, pero el artefacto es una cuantizacion de terceros sin garantias del autor original.
- El autor solicita patrocinio para costear las GPU de NInfer-all; el mantenimiento del fork no esta garantizado a largo plazo.
- No se han publicado datos de sesgos, evaluaciones de seguridad ni resultados desglosados de benchmarks.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de origen: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Variante IQ2_S: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all
- Variante UD-IQ1_M: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all
- Variante UD-Q2_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all
- Variante UD-Q3_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all
- Variante UD-IQ4_XS: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
- Variante UD-Q8_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
- Variante APEX-I MiniPlus V2.1: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
- Paper referenciado: arxiv:2604.18556
