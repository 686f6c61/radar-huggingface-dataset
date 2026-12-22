# precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw es una cuantizacion de precision mixta en formato MLX del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario precisit. El modelo base es un Mixture-of-Experts (MoE) de 95,2B parametros totales con 6,7B parametros activos, ventana de contexto de 1M tokens y un codificador de vision Pixtral de 30 capas. Esta variante comprime el checkpoint nativo de 58,94 GiB hasta 49,00 GiB (4,42 bits por parametro efectivos) manteniendo intactos los 56 tensores de expertos enrutados en MXFP4 nativo.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantizacion selectiva orientada a Apple Silicon: en lugar de cuantizar uniformemente, asigna bits segun la sensibilidad de cada modulo (esquema SegKGB con asignacion minimax en tres ejes: ingles, codigo y matematicas) y aplica escalado AWQ absorbido sin coste adicional. El resultado es un checkpoint que cabe en un Mac de 64 GB con margen para KV cache de hasta 512K en BF16 o 1M en Q8, y que acelera la decodificacion un 78,5% respecto al modelo nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con codificador de vision Pixtral de 30 capas, atencion DSA y Gated Delta Product |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Precision mixta MLX: MXFP4 nativo en expertos enrutados, 3-8 bits en la columna vertebral siempre activa, 8 bits en vision; 4,42 bpw efectivos |
| Idiomas soportados | en, fr, de, es, sv, zh, ja (segun tags del repositorio) |
| Licencia | mistral-5-ecosystem (licencia "other") |
| Formato de pesos | MLX safetensors, 12 shards, 2.242 tensores, 52.613.341.630 bytes (49,000 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Mistral con 95,2B parametros totales y 6,7B activos por token, disenado para contexto de hasta 1M tokens. Combina atencion DSA (sparse indexers), Gated Delta Product y un codificador de vision Pixtral de 30 capas. El checkpoint nativo de Mistral almacena los 85,5B parametros de expertos enrutados en MXFP4 QAT y mantiene la columna vertebral siempre activa (lm_head, expertos compartidos, capas FFN densas, atencion) en BF16/FP8, con la torre de vision en BF16.

Esta variante aplica una cuantizacion de precision mixta denominada SegKGB (v2.5 tras la actualizacion de diciembre de 2026), que asigna bits por modulo mediante un minimax de tres ejes (en, code, math) con sondas KL-Fisher y ponderacion de margen de decision beta=1.0. Los 56 tensores de expertos enrutados se mantienen byte-exact en MXFP4 QAT nativo; la columna vertebral siempre activa recibe entre 4 y 8 bits; la torre de vision se cuantiza a 8 bits; y las normas, Conv1d, routers MoE, indexers DSA y parametros de decaimiento de Gated Delta Product permanecen en BF16/FP32. La actualizacion v2.5 anade escalado de canales AWQ absorbido con alfa=0.25 sobre la columna vertebral y lm_head, reduciendo el KL respecto al profesor nativo un 9,62% sin coste adicional de disco, RAM ni ejecucion.

## Capacidades

- Generacion de texto conversacional multilingue (en, fr, de, es, sv, zh, ja).
- Razonamiento con modo de esfuerzo configurable (reasoning_effort).
- Generacion de codigo y resolucion de problemas matematicos.
- Capacidades multimodales de imagen a texto mediante el codificador Pixtral.
- Soporte de tool calling y function calling.
- Razonamiento multi-paso y uso en agentes.
- Ventana de contexto larga de hasta 1M tokens (hasta 512K en KV BF16 o 1M en KV Q8 dentro de un Mac de 64 GB).
- Recuperacion de aguja en contexto largo (needle retrieval verificado en 64K con KV Q8).

## Casos de uso

- Asistente local en Apple Silicon: el modelo cabe en un Mac de 64 GB (49,00 GiB residentes) con unos 7 GiB de margen para KV cache, lo que permite desplegar un asistente multimodal de 1M de contexto sin GPU dedicada.
- Analisis de documentos extensos con imagenes: la combinacion de contexto de 1M tokens y codificador Pixtral permite procesar informes, contratos o articulos con figuras y tablas en una sola pasada.
- Generacion y revision de codigo en local: con 92,2% en HumanEval y soporte de tool calling, puede integrarse en flujos de edicion asistida o pipelines de CI/CD en entornos con requisitos de privacidad.
- Atencion al cliente multilingue: la cobertura de siete idiomas y el contexto largo permiten mantener conversaciones multi-turno con historial extenso y documentos adjuntos.
- Razonamiento matematico asistido: el 98,0% en GSM8K lo hace adecuado para tutoria o resolucion de problemas paso a paso con modo de razonamiento.
- Procesamiento de imagenes tecnicas: capturas de pantalla, diagramas o graficos pueden describirse o extraerse a texto mediante la torre de vision cuantizada a 8 bits.
- Recuperacion aumentada en contexto largo: la verificacion de needle retrieval en 64K con KV Q8 respalda casos de RAG sobre corpus extensos sin fragmentar en exceso.

## Benchmarks y rendimiento

Fidelidad exacta frente al profesor nativo de 58,94 GiB (32.768 tokens retenidos, 64 x 512):

| Dominio | PPL nativo | PPL 4.42bpw (delta) | KL (nats) | Top-1 match |
|---|---:|---:|---:|---:|
| en | 8,471 | 8,577 (+0,107) | 0,01793 | 92,17% |
| sv | 4,869 | 4,911 (+0,042) | 0,01538 | 93,58% |
| code | 3,146 | 3,156 (+0,010) | 0,01475 | 95,21% |
| recent2026 | 4,877 | 4,942 (+0,064) | 0,01656 | 93,73% |
| Global (v2.0 a v2.5 AWQ) | — | — | 0,01610 a 0,01455 (-9,62%, 53/64 victorias) | 93,67% a 94,09% |

Capacidad en vivo y velocidad (Apple M5 Max 128 GB, mlx 0.33.0, decodificacion greedy):

| Metrica | Nativo (58,94 GiB) | Mixed 4.42bpw (49,00 GiB) | Mixed 3.52bpw (39,00 GiB) |
|---|---:|---:|---:|
| RAM activa | 57,05 GiB | 49,00 GiB | 39,00 GiB |
| Prefill / decode 1K BF16-KV | 1.848,0 / 46,98 tok/s (64,3G pico) | 1.937,7 / 83,87 tok/s (55,7G pico) | 1.941,1 / 84,85 tok/s (45,0G pico) |
| Prefill / decode 16K Q8-KV | 1.474,8 / 43,11 tok/s | no disponible en el extracto | no disponible en el extracto |

Resultados de capacidad declarados por el autor: GSM8K 98,0% frente a 97,0% del nativo; HumanEval 92,2% frente a 90,6%; Vision 4/4; needle retrieval 64K Q8-KV PASS.

## Requisitos de hardware

- VRAM/RAM estimada: 49,00 GiB residentes para el checkpoint completo en MLX; pico de 55,7 GiB con activaciones a 1K en BF16-KV.
- Hardware objetivo: Mac Apple Silicon de 64 GB (limite de memoria cableada de 56 GiB), con unos 7 GiB de margen para KV cache (hasta 512K en BF16 o 1M en Q8).
- Tambien validado en Apple M5 Max de 128 GB para las mediciones de rendimiento.
- No es un modelo para GPU CUDA: el formato es MLX safetensors y depende de mlx-vlm con soporte de Mistral 5 (PR #3013).
- Despliegue: mlx-vlm en stock; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput medido: 83,87 tok/s en decode a 1K BF16-KV en M5 Max (frente a 46,98 tok/s del nativo, +78,5%).
- Trafico activo de decodificacion: aproximadamente 3,53 GB/token, frente a 8-10 GB/token del nativo BF16/FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (nativo) | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem | Hugging Face (mistralai) | 58,94 GiB, 46,98 tok/s en M5 Max, GSM8K 97,0%, HumanEval 90,6% |
| Mixed 4.42bpw (esta variante) | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem | Hugging Face (precisit) | 49,00 GiB, 83,87 tok/s, GSM8K 98,0%, HumanEval 92,2% |
| Mixed 3.52bpw (misma familia) | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem | Hugging Face (precisit) | 39,00 GiB, 84,85 tok/s, pico 45,0G |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "mistral-5-ecosystem" con terminos "other": es necesario revisar LICENSE.md antes de cualquier uso comercial.
- La cuantizacion introduce una degradacion medible aunque pequena: KL global de 0,01455 nats y Top-1 match del 94,09% frente al profesor nativo; no es identico al modelo original.
- El formato MLX y la dependencia de mlx-vlm con soporte de Mistral 5 limitan el despliegue a Apple Silicon; no hay pesos GGUF ni compatibilidad CUDA documentada.
- El modelo base es una version "Preview", por lo que su comportamiento puede cambiar en revisiones posteriores.
- Los benchmarks de capacidad (GSM8K, HumanEval, Vision) son resultados declarados por el autor de la cuantizacion, no verificados de forma independiente en la informacion disponible.
- El recuento de parametros del repositorio no esta verificado; los datos de tamano se basan en la model card.
- Riesgo de alucinacion inherente a modelos de lenguaje de este tipo; no se documentan evaluaciones de sesgo en la informacion disponible.
- La ventana de contexto efectiva depende de la memoria disponible: 1M tokens solo es viable con KV en Q8 y dentro del margen de RAM del equipo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Etiqueta v2.0: https://huggingface.co/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw/tree/v2.0
- Visualizacion de asignacion de bits: https://tensorlens.dev/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw
- Licencia: LICENSE.md en el repositorio
