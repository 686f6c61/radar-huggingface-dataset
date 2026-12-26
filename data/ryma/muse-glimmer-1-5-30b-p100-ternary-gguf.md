# Ryma/Muse-Glimmer-1.5-30B-p100-ternary-GGUF

## Resumen

Muse-Glimmer-1.5-30B p100-ternary-GGUF es una cuantización comunitaria (perfil de usuario Ryma) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada en formato GGUF con una cuantización ternaria personalizada denominada FWHT-512 PQ2_0. No es un modelo entrenado desde cero, sino una conversión de pesos optimizada para máxima densidad de memoria y el mínimo ancho de banda de lectura de pesos.

El paquete combina dos ficheros: el modelo objetivo de 30B (con 30 capas MLP ternarias, 22 capas MLP protegidas en Q4_0 en tiempo de ejecución y 52 proyecciones de atención) y un borrador paralelo DFlash-2 de 5 capas empleado para decodificación especulativa. El objetivo declarado es la inferencia totalmente residente en VRAM (sin descarga a memoria RAM) en una única NVIDIA Tesla P100 de 16 GB HBM2 (sm_60).

Su relevancia radica en dos puntos: la técnica de cuantización ternaria 1.58-bit con recuperación mediante STE-QAT (quantization-aware training with straight-through estimator) y la especialización en hardware antiguo de centros de datos. La advertencia principal es que estos GGUF no son compatibles con llama.cpp estándar: requieren el motor propietario p100-ternary-swar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del base (Muse-Glimmer-1.5-30B); 30 capas MLP ternarias + 22 capas MLP protegidas, 52 proyecciones de atención, embed_tokens y lm_head |
| Parametros totales | 30B (modelo base); ~27.85B desglosados en el README (11.96B ternarios + 8.77B protegidos + 4.43B atención + 2.69B embeddings/lm_head) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K en el perfil medido de 15.853–15.859 MiB; 64K con KV cache Full-Attention Q4_0 (16.025 MiB idle / 16.217 MiB peak) |
| Tipos de cuantizacion | PQ2_0 ternario FWHT-512 (1.75 bpw efectivos en MLP ternario), Q4_0 Group-32 en capas protegidas, Q8_0 o Q4_0 en atención, Q4_0 + Q8_0 en embeddings/lm_head |
| Idiomas soportados | en, ja, multilingual (según etiquetas del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF propietario incompatible con llama.cpp estándar |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B se cuantiza con una ruta híbrida: 30 de las 52 capas MLP se comprimen a ternario (PQ2_0 con transformada rápida de Walsh-Hadamard de tamaño 512, FWHT-512), mientras que 22 capas MLP seleccionadas (L17–L42 en la versión v2) mantienen protección de precisión en Q4_0 Group-32 en tiempo de ejecución. Las 52 proyecciones de atención y los embeddings se almacenan en F16 en disco y se empaquetan al arranque en Q8_0 (con `--attn-q8`) o Q4_0.

La recuperación de degradación por cuantización se hizo con un procedimiento STE-QAT en dos versiones. La v2 ejecuta 180 pasos (frente a 60 en v1) con batch size 384, calentamiento lineal y CosineAnnealingLR, sobre un corpus de calibración de 46 muestras (incluyendo llamadas a herramientas, JSON estructurado, revisión técnica en japonés y código multilingüe). Los informes del autor reportan una ganancia media de SQNR en holdout de +8,814 dB para las 26 capas ternarias, con un `val_cos` mínimo de 0,9669 en la capa más desfavorable (L43).

DFlash-2 es un borrador paralelo de 5 capas (1,94 GiB en disco, ~1 GiB en VRAM) con 3 capas ternarias y capas densas F16, empleado para decodificación especulativa con bloques de 4 tokens y 3 verificaciones. La validación la realizan directamente los pesos cuantizados.

## Capacidades

- Generación de texto general en inglés, japonés y multilingüe.
- Decodificación especulativa nativa mediante el borrador DFlash-2 incluido.
- Decodificación restringida JSON y JSON-Schema mediante FSM (según el README de v2).
- Llamadas a herramientas nativas (`tools` / `tool_calls`), con etiquetas think de razonamiento soportadas por el formato del base.
- Ejecución con KV cache de contexto largo (32K por defecto, 64K con KV Q4_0).
- Optimización declarada para GPU NVIDIA Tesla P100 sm_60 (HBM2 16 GB).
- Soporte multilingüe: no se detalla el conjunto exacto de idiomas más allá de en, ja y la etiqueta `multilingual`.

## Casos de uso

- Despliegue en servidores con Tesla P100 de 16 GB: el paquete cabe íntegramente en VRAM (~15,8 GiB con 32K de contexto), lo que lo hace apto para centros de datos con hardware antiguo o GPUs de segunda mano para inferencia local de un modelo de 30B.
- Generación estructurada y extracción de datos: el FSM JSON/JSON-Schema permite obtener salidas válidas en pipelines de extracción de datos sin postprocesado.
- Agentes y llamadas a herramientas: el soporte nativo de `tools`/`tool_calls` y las etiquetas think permite construir agentes multi-paso con modelos de 30B en una sola GPU de consumidor (aunque antigua).
- Traducción y atención al cliente en inglés y japonés: la etiqueta multilingual y la ventana de contexto de hasta 64K permiten conversaciones multi-turno largas con historial completo.
- Evaluación de técnicas de cuantización ternaria: útil para investigadores que quieran comparar PQ2_0/FWHT frente a formatos como Q4_0, Q5_K_M o cuantizaciones 1.58-bit existentes.
- Investigación en decodificación especulativa: el paquete incluye el borrador DFlash-2 y métricas de holdout para reproducir experimentos de verificación especulativa.
- Prototipado de código y revisión técnica: la calibración incluye muestras de código multilingüe, aunque el modelo base está orientado a texto y no es un modelo especializado en programación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K ni similares). El README del autor solo aporta métricas internas de cuantización:

| Metrica | v1 (22 capas protegidas, 60 pasos) | v2 (26 capas protegidas, 180 pasos) |
|---|---|---|
| Ganancia media SQNR en holdout (MLP ternarias) | +7,774 dB (30L) | +8,814 dB (26/26) |
| Capas iniciales L00 / L02 | 21,01 dB / 22,30 dB | 22,71 dB (cos 0,9900) / 23,48 dB (cos 0,9927) |
| Capa final L51 (pre-logits) | 13,90 dB (cos 0,9781) | 14,50 dB (cos 0,9810) |
| Peor `val_cos` entre las 52 capas | 0,9615 (L40) | 0,9669 (L43) |
| VRAM pico a 64K con `--attn-q8` y DFlash-2 | no medido (32K: 15.859 MiB) | 16.025 MiB idle / 16.217 MiB peak (6K prefill) |

## Requisitos de hardware

- VRAM: entre 13,6 GiB (v1 `mlp30q4_22`) y ~14,0 GiB (v2 `mlp26q4_26`) solo del modelo objetivo con `--attn-q8`; sumando KV cache Q4_0 de 32K se llega a 15.853–15.859 MiB totales.
- Borrador DFlash-2: ~1,0 GiB adicional en VRAM (no incluida en la cifra anterior; el cálculo de 64K lo integra).
- GPU objetivo: NVIDIA Tesla P100 (16 GB HBM2, sm_60). Con 64K de contexto el paquete roza el límite (16.217 MiB de 16.384 MiB en prefill).
- ¿Cabe en GPU de consumo? No: la cuantización y el motor están pensados para P100. En RTX 4090 (24 GB) cabría físicamente pero el motor p100-ternary-swar no declara soporte para Ada Lovelace.
- Motor de despliegue: `p100-ternary-swar` v0.2.1/0.2.2+ (Rust), servidor compatible con API OpenAI (`ternary-swar-server`). **No** es compatible con llama.cpp, Ollama, vLLM ni TGI.
- RAM anfitriona: ~323–330 MiB con 32K de contexto; ~356 MiB con 64K. Sin swap.
- Latencia y throughput: no disponibles en la información proporcionada.
- Caché opcional: `MG_PACK_CACHE` permite guardar la representación empaquetada para acelerar futuros arranques.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ryma/Muse-Glimmer-1.5-30B-p100-ternary-GGUF | 30B (base) | 32K–64K | PQ2_0 ternario + Q4_0/Q8_0 híbrido, motor propietario | Apache 2.0 | Hugging Face, solo motor p100-ternary-swar |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | no disponible en la info | no cuantizado (formato base) | Apache 2.0 | Hugging Face |
| GGUF estándar (Q4_K_M típico de un 30B) | 30B | depende del motor | Q4_K_M ~4,5 bpw, compatible llama.cpp | Apache 2.0 (base) | Hugging Face y Ollama |
| Cuantizaciones 1.58-bit tipo BitNet | ~30B | depende del modelo | ternario, compatible con kernels BitNet | variable | Hugging Face |

No se han proporcionado datos de rendimiento comparativos entre estas alternativas más allá de los ratios de SQNR del propio modelo.

## Limitaciones y advertencias

- Incompatibilidad total con llama.cpp, Ollama, vLLM y TGI: solo funciona con `p100-ternary-swar`. El GGUF usa un formato PQ2_0 + FWHT-512 no estándar.
- Licencia Apache 2.0 declarada sobre el paquete, pero la licencia real efectiva depende de los pesos base de meta-models/Muse-Glimmer-1.5-30B, que no se han revisado aquí.
- La cuantización ternaria introduce degradación cuantificable (SQNR +8,814 dB en holdout, peor `val_cos` 0,9669) frente a un F16 o Q8_0 equivalente.
- La ficha indica que el recuento de parámetros del repo está sin verificar; los desglosados por módulo proceden del README del autor.
- Los benchmarks estándar (MMLU, HumanEval, GSM8K) no están publicados; no se puede comparar con rigor frente a otros modelos de 30B.
- Riesgo de alucinación y sesgos: no se documenta ninguna evaluación de sesgos en la información disponible.
- El contexto máximo efectivo depende de la memoria libre: a 64K, el paquete está muy cerca del límite de 16 GiB en la P100, lo que limita el tamaño de prefill simultáneo.
- La decodificación especulativa DFlash-2 requiere cargar un segundo modelo (1 GiB extra) y verificar los tokens especulados; no hay datos de latencia publicados para cuantificar la ganancia.

## Enlaces

- Hugging Face: https://huggingface.co/Ryma/Muse-Glimmer-1.5-30B-p100-ternary-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Borrador DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio del motor: https://github.com/RYMATKR/p100-ternary-swar
