# rkcth/Qwen4-35B-A3B-Radiance-IQ4.3R-RCO

## Resumen

Qwen4-35B-A3B-Radiance-IQ4.3R-RCO es una cuantizacion de precision mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario rkcth bajo licencia Apache 2.0. Se trata de un contenedor en formato `.rad` (41,63 GiB) pensado para el motor de inferencia Radiance v2.5.0 o superior, que combina una cuantizacion IQR-V4 trellis calibrada con Hessian a 4,30 bits por peso (bpw) con un drafter especulativo DFlash2 y una torre de vision en BF16.

El modelo base es un MoE de 40 capas que combina Gated DeltaNet y Qwen Sparse Attention, con 256 expertos enrutados y top-8 activos, tabla PLE de n-gramas de 20,48B parametros y contexto nativo de 1M tokens. La cuantizacion reduce la divergencia KL media frente a BF16 en un 20,07% respecto a una cuantizacion uniforme sin calibrar de 4,00 bpw, manteniendo un rendimiento en tokens por segundo practicamente identico.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion avanzado (calibracion por Hessian, optimizacion rate-distortion, precision mixta) aplicado a un modelo MoE grande con atencion hibrida, permitiendo desplegarlo en una sola GPU de 32 GB con hasta 765.464 tokens de cache KV en i8, o en dos GPU de 32 GB con mas de un millon de tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas con Gated DeltaNet 3:1 + Qwen Sparse Attention, 256 expertos enrutados top-8, HyperConn `hc_count=4`, tabla PLE de n-gramas, torre de vision BF16, drafter especulativo DFlash2 |
| Parametros totales | no disponible (el modelo base Qwen4-35B-A3B; la tabla PLE sola tiene 20,48B) |
| Parametros activos | top-8 de 256 expertos enrutados (no se especifica el total activo) |
| Longitud de contexto | 1M tokens nativo; medido 765.464 tokens de KV i8 en 1x32 GB y 1.048.600 tokens en 2x32 GB |
| Tipos de cuantizacion | IQR-V4 trellis de precision mixta a 4,300 bpw (calibrada con Hessian, RCO); tronco en i8; PLE en fp8_e4m3; embeddings y vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance), 41,629 GiB / 44.698.697.728 bytes, SHA-256 `0d6e0f3b735e98e23200aedb5be966304155f4dd75729ef13ca177a9962fc216` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE de 40 capas que intercala capas Gated DeltaNet (atencion lineal de estado recurrente, 30 de las 40 capas, con memoria constante de 60 MiB por slot) con capas de Qwen Sparse Attention (10 capas, que crecen a 10,70 KiB por token de KV). Incluye 256 expertos enrutados con activacion top-8, un mecanismo HyperConn con `hc_count=4`, una tabla PLE (Per-Layer N-Gram Embedding) de 20,48B parametros almacenada en RAM de sistema, y una torre de vision en BF16. El contexto nativo es de 1M tokens.

Esta publicacion no entrena el modelo, sino que lo cuantiza. La cuantizacion usa calibracion por Hessian y optimizacion rate-distortion (RCO) sobre una trellis IQR-V4 de precision mixta a 4,300 bpw, con el tronco en i8, la tabla PLE en fp8_e4m3 (escala fija 5,126953125e-3) y los embeddings y la torre de vision en BF16. Ademas, integra el drafter especulativo RadixArk/Qwen4-35B-A3B-Dflash2 para decodificacion especulativa. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general sobre contexto largo (hasta 1M tokens nativos).
- Procesamiento de vision gracias a la torre BF16 incluida en el contenedor.
- Razonamiento matematico (evaluado en el conjunto de calibracion con datos de AIME).
- Generacion de codigo en Python y SQL (dominios incluidos en la evaluacion KL).
- Tool calling y function calling (JSON de llamadas a herramientas incluido en la evaluacion).
- Razonamiento multi-paso y uso como agente, con decodificacion especulativa DFlash2 para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana nativa de 1M tokens y a los 765.464 tokens de KV i8 medidos en una sola GPU de 32 GB, lo que permite mantener historiales extensos sin truncar.
- Generacion de codigo en produccion: soporta tool calling y JSON estructurado, por lo que puede integrarse en pipelines de CI/CD para autocompletar, revisar parches o generar tests, con la ventaja de que el contenedor cabe en una GPU de 32 GB.
- Agentes autonomos multi-paso: la combinacion de contexto de 1M tokens, tool calling y decodificacion especulativa DFlash2 permite ejecutar bucles de razonamiento largos con latencia reducida (318,5 tok/s a c=1 en 2x R9700).
- Analisis de documentos extensos con vision: al incluir torre de vision BF16 y contexto de 1M tokens, puede procesar informes, facturas o capturas junto con texto largo en una sola pasada.
- Asistente de analisis de datos: la evaluacion KL incluye dominios de SQL y tablas estructuradas, lo que respalda su uso para generar consultas y transformar datos tabulares en pipelines analiticos.
- Despliegue en hardware de consumo o estaciones de trabajo: con pesos residentes de 20,31 GiB en `tp: 1`, cabe en una GPU de 24 GB (dejando 2,5-3,0 GiB para KV, unos 128K-200K tokens) o en una de 32 GB con margen amplio, lo que facilita prototipado local sin clúster.
- Servicio de inferencia de alto rendimiento: en configuracion `tp: 2` alcanza 1.021,9 tok/s a c=8 en 2x R9700, adecuado para servir a varios usuarios concurrentes con un solo par de GPU.

## Benchmarks y rendimiento

La model card proporciona evaluaciones de divergencia KL frente a BF16 y metricas de velocidad, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se presentan los datos disponibles:

| Metrica | IQ8R-df2 (8,00 bpw) | IQ4.3R-RCO (4,30 bpw, este repo) |
|---|---:|---:|
| Pesos GPU (`tp: 1` / `tp: 2`) | OOM / 18,18 GiB por tarjeta | 20,31 GiB / 11,12 GiB por tarjeta |
| Tamano en disco | 54,53 GiB | 41,63 GiB |
| KL media | 0,015440 | 0,020928 |
| KL mediana | 0,001522 | 0,002165 |
| KL p99 | 0,1979 | 0,2618 |
| KL p99.9 | 0,7592 | 0,9855 |
| KL maxima | 3,639 | 4,152 |
| Acuerdo top-1 | 95,221% | 94,591% |
| Perplejidad (BF16 = 2,9936) | 2,9974 (+0,13%) | 3,0018 (+0,27%) |

Rendimiento medido en BetterBench sobre 2x R9700:

| Configuracion | tok/s c=1 | tok/s c=8 |
|---|---:|---:|
| IQ4.3R-RCO (`tp: 2`) | 318,5 | 1.021,9 |
| IQ8R (`tp: 2`) | no disponible | no disponible (un 14,6% / 25,6% mas lento que IQ4.3R-RCO) |
| IQ4.3R-RCO (`tp: 1`, 32 GB) | 240,3 | no disponible |

Frente a la cuantizacion uniforme sin calibrar IQ4R-v4 (4,00 bpw), esta version reduce la KL media un 20,07% (de 0,026182 a 0,020928), mejora 70 de 77 documentos, elimina el 48,91% del exceso de KL de expertos enrutados y recorta los picos maximos de KL un 62,37% (de 11,03 a 4,15) y el p99.9 un 28,13%, con un coste de +0,300 bpw (+1,125 GiB de disco y +0,56 GiB de VRAM por tarjeta en `tp: 2`).

## Requisitos de hardware

- VRAM para inferencia en `tp: 1`: 20,31 GiB de pesos residentes en GPU (tronco i8, lm_head, BF16 HC/PLE-dense/vision, DFlash2) mas 0,63 GiB de arena de activaciones; quedan 9,82 GiB para KV i8 en una GPU de 32 GB.
- VRAM en `tp: 2`: 11,12 GiB por tarjeta (22,24 GiB en total), con 6,67 GiB por tarjeta asignados a KV.
- RAM de sistema: aproximadamente 20,02 GiB (19,07 GiB de tabla PLE en fp8_e4m3 y 0,95 GiB de embeddings en BF16); se recomienda 32 GB o mas, y 64 GB para margen comodo.
- GPU recomendadas: 1x 32 GB (por ejemplo R9700 o equivalente) para `tp: 1`; 2x 32 GB para `tp: 2`. Tambien cabe en una GPU de 24 GB en `tp: 1` con 2,5-3,0 GiB para KV (unos 128K-200K tokens).
- Despliegue: exclusivamente mediante el motor Radiance v2.5.0 o superior (codeberg.org/StillDeadcode/radiance, tag v2.5.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.rad`.
- Latencia y throughput medidos: 318,5 tok/s a c=1 y 1.021,9 tok/s a c=8 en 2x R9700 (`tp: 2`); 240,3 tok/s a c=1 en 1x 32 GB (`tp: 1`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-IQ4.3R-RCO (este) | MoE 256 expertos top-8, PLE 20,48B | 1M nativo; 765K KV i8 en 1x32 GB | 4,30 bpw IQR-V4 calibrada | Apache 2.0 | Hugging Face, formato `.rad` |
| Qwen4-35B-A3B-Radiance-IQ8R-df2 | mismo base | mismo base | 8,00 bpw | Apache 2.0 | Hugging Face, formato `.rad` |
| Qwen4-35B-A3B-Radiance-IQ4R-v4-df2 | mismo base | mismo base | 4,00 bpw sin calibrar | Apache 2.0 | Hugging Face, formato `.rad` |
| Qwen/Qwen4-35B-A3B (BF16) | mismo base | 1M nativo | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas estandar ni de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere obligatoriamente el motor Radiance v2.5.0 o superior; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad del despliegue.
- El contenedor `.rad` esta ligado a un SHA-256 concreto; cualquier modificacion del archivo invalida la verificacion.
- La cuantizacion introduce degradacion respecto a BF16: KL media de 0,020928, acuerdo top-1 del 94,591% y perplejidad un 0,27% superior. Los picos de KL (maximo 4,152) pueden afectar a generaciones en dominios poco representados en la calibracion.
- La calibracion se realizo sobre 77 documentos y 64.761 posiciones de 8 dominios (Python, SQL, JSON de tool calling, tablas, matematicas AIME, prosa, contexto largo); el rendimiento fuera de esos dominios no esta medido.
- La tabla PLE de 20,48B parametros reside en RAM de sistema, lo que exige al menos 32 GB de RAM y anade latencia de acceso a memoria del host.
- En `tp: 1` sobre una GPU de 24 GB solo quedan 2,5-3,0 GiB para KV, lo que reduce el contexto efectivo a 128K-200K tokens.
- No hay informacion sobre sesgos, idiomas soportados ni resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K); no se pueden evaluar riesgos de alucinacion ni de sesgo mas alla de lo indicado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el drafter DFlash2 deben verificarse por separado en sus repositorios originales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4.3R-RCO
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter especulativo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Radiance (codigo): https://codeberg.org/StillDeadcode/radiance (tag v2.5.0)
