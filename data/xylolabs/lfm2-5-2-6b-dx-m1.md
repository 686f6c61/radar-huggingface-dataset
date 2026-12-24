# Xylolabs/LFM2.5-2.6B-DX-M1

## Resumen

LFM2.5-2.6B-DX-M1 es un empaquetado en 8 bits (formato DXNN v9) del modelo base LiquidAI/LFM2.5-2.6B, orientado específicamente a la inferencia sobre el acelerador NPU DEEPX DX-M1 (formato M.2) con runtime dx-open-runtime. La conversión corre a cargo del proyecto comunitario Xylolabs, no afiliado a DEEPX, y su objetivo es llevar un modelo de 2.600 millones de parámetros a hardware de borde que no puede ejecutar el peso completo en FP32.

El repo agrupa grafos compilados (`pack`, `graphs`, `prefill_s16`) y un tokenizador, con un tamaño total de 12,2 GB, y se distribuye bajo la licencia upstream `lfm1.0` (etiquetada como `other` en el modelo base). Su relevancia actual reside en que demuestra una inferencia de LLM funcional, con 13,3 tokens por segundo y aproximadamente 2,55 GiB de memoria NPU, sobre un acelerador de borde de consumo energético bajo, un segmento donde la mayoría de cuantizaciones compatibles con NPU son todavía experimentales.

No se dispone de datos sobre la arquitectura interna del modelo original (si es transformer puro o híbrido) ni sobre su longitud de contexto máxima, parámetros activos o cuantizaciones adicionales en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-2.6B; el paquete es una conversión DXNN v9 para NPU DEEPX) |
| Parámetros totales | 2,6 B (por nombre del modelo base) |
| Parámetros activos | no aplica / no disponible |
| Longitud de contexto | no disponible (el comando de ejemplo de la model card usa `--ctx 512`) |
| Tipos de cuantización | W8 (INT8) empaquetado en grafos DXNN v9; no se indican otras |
| Idiomas soportados | no disponibles (la evaluación menciona casos en inglés y coreano) |
| Licencia | lfm1.0 (declarada como `other` en el modelo base; consultar `LICENSE` y `NOTICE` del repo) |
| Formato de pesos | DXNN v9 (pack, graphs y prefill_s16); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La ficha no aporta información sobre la arquitectura del modelo base LiquidAI/LFM2.5-2.6B (tipo de bloque, composición de datos de entrenamiento, uso de RLHF/DPO o innovaciones de atención). Toda la información técnica disponible corresponde al proceso de empaquetado: la conversión se ha realizado a W8 sobre una revisión concreta del modelo base (`7141b56cd465`) para DX-M1 con `dx-open-runtime`, generando grafos precompilados de código y de prefill (`prefill_s16`).

El pack está pensado para ejecutarse con `dx_open_llm` v0.5.0 y una combinación de firmware 2.8.1 y `dxm1-open` 3.2.2. La model card indica que el runtime propietario de DEEPX decodifica más rápido (66,7 ms por token según cifras del fabricante) que la ruta abierta evaluada. Los únicos datos de calidad son métricas de divergencia frente a FP32 en WikiText-2 (KL 0,0090, top-1 95,7 %) y en un conjunto de chat (KL 0,0068, top-1 96,1 %), además de una evaluación de respuestas de 33 casos.

## Capacidades

- Generación de texto autoregresiva en modo greedy con ventana configurable por parámetro (`--ctx`).
- Razonamiento y generación de respuestas conversacionales aplicando plantilla de chat; la evaluación menciona un modo de razonamiento interno que puede consumir hasta el límite de tokens.
- Multilingüe parcial: la evaluación incluye casos en inglés y coreano, aunque no se publica lista oficial de idiomas.
- Múltiples cuantizaciones: no se ofrecen alternativas (FP16, int4, GGUF); solo W8 DXNN.
- Soporte de tool calling, function calling, agentes, visión o audio: no disponible en la información proporcionada.
- No se documenta soporte de decodificación especulativa, sampling con temperatura/top-p ni sistema de plantillas.

## Casos de uso

- Asistentes de borde offline: el pack permite ejecutar un LLM de 2,6 B en un DX-M1 M.2 sin conexión, gestionando turnos cortos con rapidez de 13,3 tokens por segundo adecuada para interfaces de voz o texto en dispositivos embebidos.
- Clasificación y extracción de información en borde: con 2,55 GiB de memoria NPU ocupada, se puede incrustar en dispositivos con presupuesto de memoria ajustado para etiquetado de textos, resumen de documentos cortos y extracción de campos.
- Chats de atención al cliente en dispositivos de bajo consumo: el modelo puede gestionar conversaciones simples multi-turno usando la plantilla de chat y el tokenizador incluido en el pack, siempre que se respete el límite de `--ctx` configurado.
- Despliegue de demos internas con presupuesto energético: al correr en NPU, se reduce el consumo frente a GPU y se puede integrar en prototipos de productos portátiles con firmware DX-M1.
- Evaluación de cuantización en pipelines MLOps: como empaquetado reproducible con MANIFEST y BENCHMARKS, sirve para medir el impacto de W8 sobre modelos base en una plataforma NPU concreta.
- Sustitución en flujos existentes sobre dx-open-runtime: si un equipo ya usa el runtime con otros modelos, este pack actúa como drop-in para capacidades ligeras de generación y respuestas cortas, con la latencia de primer token marcada (1,20 s para 128 tokens de prompt) como referencia para planificar la UX.

## Benchmarks y rendimiento

Evaluación sobre DEEPX DX-M1 M.2 (firmware 2.8.1, `dxm1-open` 3.2.2, `dx_open_llm` v0.5.0), 128 tokens de entrada y 128 tokens greedy de salida, mediana de 6 ejecuciones a 56-70 °C:

| Métrica | W8 |
|---|---:|
| Decodificación | 13,3 tok/s (75,20 ms/token) |
| Primer token con prompt de 128 tokens | 1,20 s |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0090 / 95,7 % |
| Chat KL / top-1 (308 filas) | 0,0068 / 96,1 % |
| Respuestas correctas (FP32: 24/33) | 22/33 (dos perdidas) |
| Memoria NPU con grafos de prompt | 2,55 GiB |

Los dos aciertos perdidos (`en-instr-letters` y `ko-fact-hangul`) alcanzan el límite de 160 tokens mientras siguen razonando. La model card también indica que el runtime propio de DEEPX decodifica a 66,7 ms por token.

## Requisitos de hardware

- Acelerador objetivo: DEEPX DX-M1 (formato M.2), firmware 2.8.1 y `dxm1-open` 3.2.2 con `dx-open-runtime` v0.5.0.
- Memoria NPU necesaria: 2,55 GiB con grafos de prompt; el repo pesa 12,2 GB en disco.
- GPU: no aplica a este empaquetado; no hay grafos para CUDA, ROCm ni Metal.
- Inferencia en GPU de consumo: no soportada por este repositorio; para ello habría que usar el modelo base (LiquidAI/LFM2.5-2.6B) y cuantizaciones estándar, no disponibles en esta información.
- Opciones de despliegue: `dx_open_llm` (binario Rust compilado desde dx-open-runtime v0.5.0) con `--pack`, `--graphs` y `--prefill-dir`; requiere tokenizador `tokenizers<1` para generar `prompt.ids`.
- Latencia y throughput: 13,3 tok/s y 75,20 ms por token en decodificación greedía; primer token 1,20 s; el runtime propietario de DEEPX reporta 66,7 ms/token.
- Flujos como vLLM, llama.cpp, Ollama o TGI: no compatibles con este formato DXNN.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-DX-M1 (este) | 2,6 B | no disponible (ejemplo `--ctx 512`) | 13,3 tok/s en DX-M1; KL 0,0090 en WikiText-2 | lfm1.0 | Hugging Face, dx-open-runtime |
| LiquidAI/LFM2.5-2.6B (base) | 2,6 B | no disponible | sirve como referencia FP32 (24/33 respuestas correctas) | lfm1.0 | Hugging Face |
| Modelos comparables de ~2-3 B en formato NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas cuantizadas equivalentes (por ejemplo packs int8 para otros aceleradores de borde); los datos de esta ficha se limitan al modelo base y a su empaquetado DX-M1.

## Limitaciones y advertencias

- Solo ejecuta en DX-M1 con DXNN v9: no es portable a GPU, CPU ni otros NPU sin conversión y soporte de runtime.
- Divergencia frente a FP32: dos respuestas de 33 fallan por agotar tokens durante el razonamiento (`en-instr-letters`, `ko-fact-hangul`), lo que puede traducirse en respuestas truncadas en cadenas de razonamiento largas.
- Dependencia de versiones fijas: firmware 2.8.1, `dxm1-open` 3.2.2 y `dx_open_llm` v0.5.0; no se garantiza compatibilidad con versiones nuevas o antiguas.
- Ventana de contexto pequeña en el ejemplo (`--ctx 512`): no sirve para documentos largos sin verificar el límite real del modelo base.
- Licencia `lfm1.0`: revisar condiciones de uso comercial y, especialmente, la nota `NOTICE` de cambios de empaquetado, además del `LICENSE` upstream.
- Sesgos y alucinaciones: no hay evaluación de sesgos ni tasa de alucinación publicada; el modelo es un LLM de 2,6 B, por lo que se espera alucinación en contextos largos o ambiguos.
- Proyecto comunitario independiente: no afiliado a DEEPX Co., Ltd.; DX-M1, DXNN y DEEPX son marcas de dicho fabricante.
- Repo con 0 descargas y 0 likes en el momento de la ficha: madurez y soporte comunitario limitados.

## Enlaces

- [Modelo en Hugging Face: Xylolabs/LFM2.5-2.6B-DX-M1](https://huggingface.co/Xylolabs/LFM2.5-2.6B-DX-M1)
- [Modelo base: LiquidAI/LFM2.5-2.6B](https://huggingface.co/LiquidAI/LFM2.5-2.6B)
- [Revisión del base referenciada: 7141b56cd465](https://huggingface.co/LiquidAI/LFM2.5-2.6B/tree/7141b56cd4650af95c7c7b86983443aed050c96a)
- [Guía de ejecución en Model Zoo: lfm2.5-2.6b-deepx](https://modelzoo.xylolabs.com/m/lfm2.5-2.6b-deepx/)
- [Repositorio dx-open-suite](https://github.com/XylolabsInc/dx-open-suite)
- [Repositorio dx-open-runtime](https://github.com/XylolabsInc/dx-open-runtime)
- [Repositorio tensix-bfp-gptq (recursos de marca del autor)](https://github.com/XylolabsInc/tensix-bfp-gptq)
