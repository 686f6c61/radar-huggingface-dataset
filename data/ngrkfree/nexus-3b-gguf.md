# ngrkfree/nexus-3b-gguf

## Resumen

NEXUS 3B es un modelo de lenguaje de arquitectura transformer con mezcla de expertos (MoE) desarrollado por el usuario ngrkfree y publicado en formato GGUF cuantizado (Q4_K_M). El modelo se distribuye con código abierto y soporte nativo para una librería propia escrita en Rust, `nexus-engine`, lo que lo orienta específicamente a entornos de edge AI y despliegue en CPU.

La propuesta técnica se centra en su mecanismo de atención propietario, denominado `LensAttention`, combinado con una atención agrupada de 5:1 (20 cabezas de consulta y 4 de clave/valor) y un prior aditivo de recencia basado en distancia logarítmica. Su sistema de caché KV paginado `NF2` reduce el consumo de memoria a aproximadamente 593 bytes por token en las 32 capas, permitiendo manejar un contexto paginado de hasta 1 millón de tokens con unos 566 MiB estimados.

El modelo declara soporte para vietnamita (vi) e inglés (en), cuenta con 3.600.072.688 parámetros en los metadatos del Hub y una ventana de contexto nativa de 131.072 tokens. Es relevante para quienes trabajan en despliegues locales de largo contexto sobre hardware limitado, aunque su publicación inicial no incluye benchmarks estándar publicados ni adoptantes verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con `LensAttention` (32 capas: 2 densas + 30 MoE), GQA 5:1 (20 Q / 4 KV), `head_dim=128`, hidden size 2.560, vocab 151.936 |
| Parametros totales | 3.600.072.688 (metadatos del Hub); no disponible desglose de parámetros activos |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 nativa; 1.000.000 paginada con `kv_dtype=nf2` |
| Tipos de cuantizacion | GGUF `Q4_K_M` (tensores `Q4_K / F32 / Q4_0`); caché KV en `NF2`, `INT8` o `F32` |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (`nexus-3b-q4_k_m.gguf`, 1,92 GiB, 875 tensores) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer compuesta por 32 capas: 2 capas densas y 30 capas MoE. La configuración MoE utiliza 4 expertos con `top_k=4` y un tamaño de FFN MoE de 2.338, mientras que la FFN densa tiene 9.352 de dimensión. La atención emplea `LensAttention` con las configuraciones `scoring=lens_dot`, `key_lens=1` y `lens_gate=1`, junto con GQA de 5:1 (20 cabezas de consulta y 4 de clave/valor) y dimensión de cabeza 128. La caché KV es paginada y admite tipos `NF2`, `INT8` y `F32`, con una estimación de ~593 bytes por token en las 32 capas a 1M de contexto.

No se han publicado en la información disponible detalles como número de tokens de entrenamiento, composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card tampoco indica si el prior de recencia logarítmica se aprendió o se fijó de forma analítica. La innovación técnica destacable es el propio par `LensAttention` + caché `NF2`, junto con el motor de inferencia nativo en Rust que consume estos formatos.

## Capacidades

- Generación de texto en vietnamita e inglés.
- Atención de largo contexto: 131.072 tokens nativos y hasta 1.000.000 paginados mediante caché KV `NF2`.
- Razonamiento básico y conversación multi-turno (no se detallan evaluaciones específicas).
- Capacidad MoE: 30 capas con 4 expertos y routing top-4 (los 4 expertos se activan en cada token, según la configuración `top_k=4` sobre 4 expertos).
- Ejecución en CPU mediante el motor `nexus-engine` escrito en Rust.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- No se declaran capacidades de visión, audio, tool calling, function calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Procesamiento de documentos extensos en local: con hasta 1M de tokens en contexto paginado y ~566 MiB de pool KV estimado, el modelo puede analizar corpus largos (logs, libros, expedientes) en equipos sin GPU dedicada.
- Despliegue en edge AI y dispositivos con CPU: el binario Rust `nexus-engine` compilado con `cargo build --release` permite integrar inferencia en sistemas embebidos o servidores modestos con 4 hilos.
- Atención al cliente en vietnamita: su ventana de 131.072 tokens nativos facilita mantener conversaciones multi-turno con historial extenso en ese idioma.
- Análisis de logs y series temporales textuales: la caché KV compacta (`NF2`) permite conservar contextos históricos largos sin agotar memoria durante tareas de búsqueda y resumen.
- Traducción y reescritura vi-en: al soportar ambos idiomas de forma declarada, sirve como modelo base para tareas bilingües en entornos con restricciones de hardware.
- Experimentación académica sobre atención linealizada y prior de recencia: `LensAttention` y el prior logarítmico son componentes con código fuente abierto en el repositorio del autor, útiles para research sobre mecanismos de atención.
- Prototipado de aplicaciones de chat offline: al ejecutarse en CPU con cuantización Q4_K_M y código MIT, puede integrarse en demos y prototipos sin dependencias de proveedores en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor facilita únicamente una medición de rendimiento del motor `nexus-engine` en CPU con 4 hilos y contexto de 4.096 tokens (`nexus bench`):

| Modo KV | Prefill (tok/s) | Decode (tok/s) | Tiempo total (s) | Pool KV (MiB) | Temperatura máx. (°C) |
|---|---:|---:|---:|---:|---:|
| NF2 (por defecto) | 8,77 | 8,09 | 2,4836 | 166,4 | 49,0 |
| INT8 (`--kv-i8`) | 6,38 | 8,44 | 2,6190 | 166,4 | 51,0 |
| F32 (`--kv-f32`) | 9,30 | 8,10 | 2,3923 | 166,4 | 52,0 |

Estimaciones de memoria adicionales del autor: a `ctx=1.000.000` con `kv_dtype=nf2`, `nexus mem` estima 565,8 MiB (~593 bytes/token en las 32 capas) y `nexus run` reserva 713,6 MiB en tiempo de ejecución.

## Requisitos de hardware

- El archivo GGUF Q4_K_M pesa 1,92 GiB; el repositorio completo ocupa 2,1 GB.
- Para inferencia en CPU: el autor demuestra ejecución con 4 hilos y decodificación de ~8 tok/s con contexto de 4K; viable en equipos de escritorio y portátiles modernos.
- Para contexto de 1M paginado: ~566 MiB estimados de pool KV (713,6 MiB reservados en tiempo de ejecución), lo que sigue siendo compatible con CPUs y GPUs de gama media.
- No se han publicado pruebas con GPU (A100, H100, RTX 4090, etc.), por lo que la compatibilidad con esas aceleradoras no está documentada. El motor `nexus-engine` se presenta como CPU-nativo.
- El despliegue previsto es mediante `nexus-engine` (Rust) compilando desde el repositorio `nttvn2k11/nexus-ngtantai`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al no ser un formato GGUF con librería estándar (`library_name: nexus-engine`).
- Latencia y throughput medidos: prefill 8,77 tok/s, decode 8,09 tok/s con NF2 en 4 hilos (contexto 4K). No hay datos de latencia a mayor contexto ni en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXUS 3B (este modelo) | 3,6B (MoE 4 expertos top-4) | 131K nativo / 1M paginado | Solo benchmark CPU propio (8,09 tok/s decode) | MIT | Hugging Face + repo Rust propio |
| Modelos GGUF Q4 de ~3B en llama.cpp (p. ej. familia Llama/Qwen 3B) | ~3B | 8K-128K según variante | No disponible en esta búsqueda | Variada (MIT, Apache 2.0, Llama) | llama.cpp, Ollama, LM Studio |
| Phi-3-mini (3,8B) | 3,8B | 4K-128K | No disponible en esta búsqueda | MIT | llama.cpp, vLLM, Ollama |
| Qwen2.5-3B | 3,1B | 32K-128K | No disponible en esta búsqueda | Apache 2.0 | llama.cpp, vLLM, Ollama |

La comparación directa de rendimiento no es posible porque NEXUS 3B no publica MMLU, HumanEval ni otros benchmarks comparables. Su diferenciación clave frente a alternativas GGUF de ~3B es la ventana de contexto paginada de 1M con caché `NF2` y un motor nativo en Rust.

## Limitaciones y advertencias

- No hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K), lo que impide validar sus capacidades frente a modelos de tamaño similar.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta; no existen evaluaciones independientes ni adopción verificable.
- La cuantización `Q4_K_M` introduce pérdida de precisión frente a pesos en punto flotante; no se documenta el impacto en calidad.
- El soporte multilingüe se limita a vietnamita e inglés; no se declara rendimiento en español u otros idiomas.
- En la configuración MoE declarada (`4 experts`, `top_k=4`), todos los expertos se activan para cada token, lo que no reduce el coste de cómputo respecto a un modelo denso de parámetros equivalentes y limita la ventaja práctica del diseño MoE.
- El prior aditivo de recencia logarítmica es una innovación no estándar: modelos entrenados con él pueden mostrar comportamientos de atención distintos a los transformers convencionales, y su corrección matemática no está verificada en la información disponible.
- El prior puede sesgar la atención hacia tokens recientes en tareas que requieran recuperación profunda dentro de contextos muy largos; no se publican métricas de "needle-in-a-haystack" para confirmarlo ni descartarlo.
- El uso comercial está permitido por la licencia MIT, pero al ser un formato y motor propios conviene revisar el repositorio para detalles de patentes o marcas.
- Es un modelo de nueva creación (publicado en diciembre de 2026) con documentación mínima: su comportamiento en producción no está contrastado.
- Riesgo de alucinación no medido; con un modelo de 3B de entrenamiento desconocido, cabe esperar tasas elevadas en tareas de conocimiento factual denso.

## Enlaces

- Hugging Face: https://huggingface.co/ngrkfree/nexus-3b-gguf
- Repositorio del autor y código fuente: https://github.com/nttvn2k11/nexus-ngtantai
- Motor de inferencia Rust: `model-nexus/nexus-engine` dentro del repositorio anterior
- No se han encontrado papers, blogs, demos ni otros enlaces relevantes en la búsqueda web.
