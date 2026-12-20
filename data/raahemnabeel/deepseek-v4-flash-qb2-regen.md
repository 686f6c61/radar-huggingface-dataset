# raahemnabeel/deepseek-v4-flash-qb2-regen

## Resumen

`raahemnabeel/deepseek-v4-flash-qb2-regen` es un paquete de despliegue derivado de `deepseek-ai/DeepSeek-V4-Flash-0731` (revision `7872f01b`) preparado por el usuario raahemnabeel para ejecutar el modelo en hardware Tenstorrent QuietBox 2 (topologia P300x2, cuatro ASIC Blackhole). No se trata de un modelo entrenado desde cero, sino de una conversion y empaquetado del checkpoint original de DeepSeek-AI con pesos sin modificar descargados del repositorio upstream y convertidos localmente a formato `.ttq` en el primer arranque.

El modelo subyacente es un transformer causal de mezcla de expertos (MoE) con 43 capas, 256 expertos enrutados con routing top-6 mas un experto compartido por capa MoE, 3 capas de entrada con enrutado por hash, 64 cabezas de atencion, vocabulario de 129.280 tokens y 1.048.576 posiciones nativas. Es un modelo solo de texto que el paquete sirve con tres perfiles elasticos de contexto (256K por defecto, 1M y 128K con mayor concurrencia) y una API HTTP compatible con OpenAI.

Su relevancia radica en que demuestra inferencia bare-metal de un MoE de gran tamano sobre aceleradores no convencionales (Blackhole RISC-V) sin Python, PyTorch, Docker ni tt-metal en tiempo de servicio, mediante un binario nativo C++20 y firmware embebido. Para desarrolladores e investigadores es un caso de estudio de portabilidad de modelos abiertos a hardware alternativo, con metricas publicadas de velocidad y precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE (`DeepseekV4ForCausalLM`), 43 capas, 64 cabezas de atencion |
| Parametros totales | no disponible |
| Parametros activos | no disponible (256 expertos enrutados, top-6, mas 1 experto compartido por capa MoE; 3 capas de entrada con enrutado por hash) |
| Longitud de contexto | 262.144 tokens por defecto; 1.048.576 en perfil `1m`; 131.072 en perfil `wide`; 1.048.576 posiciones nativas |
| Tipos de cuantizacion | no disponible (convertido a `.ttq` propio del runtime Tenstorrent) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (paquete y runtime); licencia de pesos segun repositorio upstream |
| Formato de pesos | `.ttq` (conversion local desde safetensors del checkpoint upstream) |
| Vocabulario | 129.280 tokens |
| Hardware objetivo | Tenstorrent QuietBox 2 (4x Blackhole, P300x2) |
| Runtime | Binario nativo `x86_64` C++20 (`bin/tt-lab`) con glibc embebida |
| API | HTTP compatible con OpenAI en `http://127.0.0.1:20000` |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de tipo Mixture-of-Experts con 43 capas. Cada capa MoE dispone de 256 expertos enrutados con seleccion top-6 y un experto compartido adicional; las tres primeras capas emplean enrutado por hash. El modelo usa 64 cabezas de atencion, un vocabulario de 129.280 tokens y embeddings posicionales nativos para 1.048.576 posiciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO: la model card remite al repositorio upstream para los detalles de entrenamiento y evaluacion base.

La innovacion principal del paquete no reside en el modelo sino en la capa de servicio. El runtime implementa prefill por trozos con intercalado (`--prefill-chunk 640`, `--decode-burst 4`), una cache KV en RAM de host de 16 GiB y asignacion elastica de KV: las peticiones cortas y medias se ejecutan en el nivel inicial con maxima residencia de expertos en dispositivo, y la DRAM de KV solo se expande cuando un prompt largo lo exige, contrayendose al terminar las sesiones. Los perfiles `default`, `1m` y `wide` ajustan concurrencia, contexto maximo por usuario y numero de expertos residentes por capa aprendida (de ~196 a 157 en `default`, 197 a 158 en `1m`, 192 a 155 en `wide`).

## Capacidades

- Generacion de texto general y conversacion multi-turno.
- Razonamiento con modo thinking activable mediante `"chat_template_kwargs": {"thinking": true}` o `false` (etiquetas think).
- Generacion de codigo y resolucion de problemas matematicos, con GSM8K al 98,0% en la evaluacion publicada.
- Function calling y tool calling con formato OpenAI (`tools`, `tool_choice`).
- Recuperacion de informacion en contexto largo (needle retrieval al 100% en 2K, 8K, 16K y 30K tokens).
- API compatible con OpenAI: `GET /v1/models`, `POST /v1/chat/completions` y `POST /v1/completions`, con y sin streaming.
- Solo texto: no hay soporte de vision, audio ni otras modalidades.
- Idiomas soportados: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el perfil `default` permite 4 usuarios concurrentes con hasta 256K tokens de contexto cada uno, suficiente para mantener historiales largos de conversacion y documentos de soporte en la misma sesion.
- Analisis de documentos extensos: el perfil `1m` ofrece 1.048.576 tokens de contexto para un unico usuario, adecuado para revisar contratos, informes o bases de codigo completas en una sola pasada.
- Generacion de codigo asistida: el modelo expone function calling compatible con OpenAI, lo que permite integrarlo en pipelines de CI/CD o en asistentes de IDE que invocan herramientas externas.
- Razonamiento matematico y verificacion: el modo thinking y el 98,0% en GSM8K lo hacen util para tutoria o resolucion de problemas paso a paso con trazas de razonamiento.
- Servicio de alto rendimiento en lote: el perfil `wide` admite 8 usuarios concurrentes con 128K tokens cada uno y alcanza 87,9-94,5 tok/s agregados, apropiado para cargas de evaluacion o generacion masiva.
- Despliegue en entornos sin stack de IA: al ser un binario nativo sin Python ni PyTorch, encaja en infraestructura bare-metal con requisitos de seguridad o aislamiento estrictos.
- Investigacion sobre hardware alternativo: sirve como referencia reproducible para medir portabilidad de MoE abiertos a aceleradores Tenstorrent.

## Benchmarks y rendimiento

Precision publicada en la model card:

| Evaluacion | Este paquete | Referencia | Prompts |
|---|---|---|---|
| GSM8K (exact match) | 98,0% (49/50) | no disponible | 50 |
| MMLU | 83,0%-85,0% | no disponible | 100 |
| Needle retrieval (2K / 8K / 16K / 30K) | 100% (4/4) | no disponible | 4 |
| KL divergence con prompt de 32K frente a referencia exacta | 0,00293 (97,66% top-1) | 0,0 | 128 pasos |

Velocidad de servicio:

| Perfil | Concurrencia | Contexto maximo | Decode por usuario | Decode agregado | TTFT |
|---|---|---|---|---|---|
| `default` (4 x 256K) | 4 | 262.144 | 60,7 tok/s | no disponible | 406 ms (ISL 126) |
| `1m` (1 x 1M) | 1 | 1.048.576 | 60,9 tok/s | no disponible | no disponible |
| `wide` (8 x 128K) | 8 | 131.072 | no disponible | 87,9-94,5 tok/s | no disponible |

Pico de decode en prompts cortos: 62,7 tok/s. TTFT de 51-52 ms con aciertos de cache de prefijo de 4K. Prefill de 310,3 tok/s con ISL de 126. La tabla detallada de latencias de la model card aparece truncada en la informacion disponible, por lo que no se recogen el resto de filas.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent QuietBox 2 con 4 ASIC Blackhole en topologia P300x2; no hay soporte para GPU convencional.
- CPU de host: Linux `x86_64` con AVX2 (`x86-64-v3`).
- Driver: `tt-kmd >= 2.11.0`.
- RAM de host: 64 GiB o mas recomendados (staging de expertos y cache KV de sesion de 16 GiB en RAM).
- Disco: ~325 GiB libres (~156 GiB de checkpoint upstream y ~165 GiB de ficheros `.ttq` en cache).
- Tiempo de arranque: conversion a `.ttq` de 3-6 minutos en CPU (solo la primera vez) y carga de los 4 chips de ~105 s.
- Despliegue: CLI `tt` (via `tt-cli`, que incluye `tt-model`); no se requiere Python, PyTorch, Docker ni tt-metal en tiempo de servicio. El servidor escucha en `http://127.0.0.1:20000` por defecto.
- Throughput estimado: 60,7-62,7 tok/s por usuario en decodificacion y hasta 94,5 tok/s agregados con 8 usuarios concurrentes.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada; no hay benchmarks ni especificaciones de alternativas en la model card. La unica referencia interna es el modelo base `deepseek-ai/DeepSeek-V4-Flash-0731`, del que este paquete hereda los pesos sin modificar y respecto al cual la unica diferencia documentada es el formato de despliegue (`.ttq` sobre Tenstorrent frente al checkpoint upstream).

| Criterio | Este paquete | DeepSeek-V4-Flash-0731 (upstream) |
|---|---|---|
| Pesos | `.ttq` convertidos localmente | safetensors |
| Hardware | Tenstorrent QuietBox 2 (4x Blackhole) | no disponible |
| Contexto | 256K / 1M / 128K segun perfil | 1.048.576 posiciones nativas |
| Licencia | Apache-2.0 (paquete); pesos segun upstream | no disponible |
| Runtime | Binario nativo C++20 sin Python | no disponible |

## Limitaciones y advertencias

- El paquete esta atado a hardware Tenstorrent QuietBox 2 con topologia P300x2; no es ejecutable en GPU NVIDIA, AMD ni en CPU.
- Requiere ~325 GiB de disco y 64+ GiB de RAM de host, lo que limita su despliegue a maquinas de gama alta.
- Los resultados de precision publicados se basan en muestras pequenas (50 prompts en GSM8K, 100 en MMLU, 4 en needle retrieval), por lo que la incertidumbre estadistica es alta.
- Solo texto: no admite entrada de imagen, audio ni video.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue mas alla de la que ofrezca el modelo base.
- La licencia Apache-2.0 cubre el paquete y el runtime, pero la licencia de los pesos depende del repositorio upstream y debe verificarse antes de uso comercial.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como cualquier modelo generativo, requiere validacion en produccion.
- El repositorio tiene 0 descargas y 0 likes, y el tamano declarado es 0.0 GB, lo que sugiere que los pesos no estan alojados en el repositorio y se descargan del upstream en el primer arranque.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio del paquete: https://huggingface.co/raahemnabeel/deepseek-v4-flash-qb2-regen
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Documentacion de servicio (`SERVING.md`): referenciada en la model card del repositorio, sin URL directa en la informacion disponible.
