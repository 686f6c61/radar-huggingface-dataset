# tawankri/Pathumma-asr-rnnt-0.6b-coreml

## Resumen

Pathumma ASR RNNT 0.6B (Core ML) es una conversión no oficial del modelo de reconocimiento automático del habla en tailandés `nectec/Pathumma-asr-rnnt-0.6b`, desarrollado por Siwakorn Kaewwichai y Pattara Tipaksorn en NECTEC. La conversión la publica el usuario `tawankri` y su objetivo es permitir la inferencia local y offline de reconocimiento de voz en tailandés sobre hardware Apple, empaquetando los pesos en formato Core ML (ML Program) para su ejecución en Neural Engine o GPU mediante coremltools 9.0.

El modelo original es un FastConformer-RNNT de aproximadamente 0,6 mil millones de parámetros, derivado de Parakeet RNNT 0.6B (inglés) de NVIDIA NeMo y Suno.ai, adaptado al tailandés. Esta conversión mantiene la arquitectura y los pesos originales sin reentrenamiento, y ofrece dos variantes: una con pesos INT8 (644 MB) y otra en FP16 (1262 MB). Está pensada para decodificar utterances completas de hasta 30 segundos con atención de contexto completo.

La relevancia de esta ficha radica en que demuestra un flujo de conversión reproducible de un modelo ASR de NeMo a Core ML con cuantización INT8 que preserva la precisión (CER prácticamente idéntico al original) y reduce la latencia en Neural Engine a decenas de milisegundos por llamada al encoder, lo que habilita ASR tailandés en dispositivos Apple sin conexión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT (encoder Conformer + prediction network + joint), atención de contexto completo |
| Parámetros totales | 0,6 mil millones (0.6B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | utterances completas de hasta 30 s (ventanas fijas de 10, 20 y 30 s: `w1000`, `w2000`, `w3000`) |
| Tipos de cuantización | INT8 (linear symmetric, per output channel) y FP16 |
| Idiomas soportados | tailandés (th) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML `.mlpackage` (ML Program); front-end log-mel en `Assets/frontend.bin`; tokenizer/vocabulario incluidos |
| Modelo base | nectec/Pathumma-asr-rnnt-0.6b (revisión 09950c86) |
| Derivado de | nvidia/parakeet-rnnt-0.6b (inglés) |
| Tamaño del repo | 1,9 GB |
| Requisito mínimo de despliegue | macOS 15 (target mínimo de Core ML) |
| Herramienta de conversión | coremltools 9.0, ML Program, cómputo FP16 |

## Arquitectura y entrenamiento

El modelo base es un FastConformer-RNNT con aproximadamente 0,6B de parámetros y atención de contexto completo, orientado a decodificar utterances completas de hasta 30 segundos. La arquitectura RNNT combina un encoder (Conformer) con una prediction network y una red joint que produce la distribución sobre el vocabulario en cada paso de decodificación. El modelo original deriva de Parakeet RNNT 0.6B de NVIDIA NeMo y Suno.ai, adaptado al tailandés por NECTEC.

La conversión a Core ML no reentrena ni ajusta los pesos: el autor indica explícitamente que los pesos originales se mantienen sin cambios (sin fine-tuning). Los cambios son de empaquetado y ejecución: el encoder se exporta como un paquete multifunción con una función por ventana fija (`w1000`, `w2000`, `w3000`), la prediction network y la joint se fusionan en un grafo de paso greedy (`step.mlpackage`, hasta 10 símbolos por frame según la configuración del modelo), y el front-end log-mel queda fuera de los grafos en `Assets/frontend.bin`. La variante INT8 aplica cuantización `linear_symmetric` por canal de salida con `coremltools.optimize.coreml`, y solo se conserva si su CER se mantiene dentro de 0,3 respecto a FP16.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en tailandés, decodificación greedy RNNT.
- Procesamiento de utterances completas de hasta 30 s con atención de contexto completo.
- Ejecución nativa en hardware Apple mediante Core ML, con selección de unidad de cómputo (Neural Engine o GPU).
- Dos variantes de precisión intercambiables (INT8 y FP16) con precisión equivalente.
- Front-end log-mel incluido como asset separado del grafo.
- No dispone de tool calling, capacidades de agente, visión, audio más allá del ASR ni modo de razonamiento explícito.
- Soporte multilingüe limitado al tailandés; no se documentan otras lenguas.

## Casos de uso

- Transcripción de voz a texto en apps iOS/macOS sin conexión: el paquete Core ML permite ejecutar ASR tailandés en el dispositivo, sin enviar audio a servidores, con un encoder de 64 ms p50 por llamada en Neural Engine (variante INT8).
- Subtitulado y notas de voz en tailandés: utterances de hasta 30 s cubren frases y párrafos cortos típicos de dictado, con CER de 7,17 sobre FLEURS Thai.
- Asistentes de voz locales en tailandés: la latencia baja en Neural Engine (INT8, 64 ms p50, 120 ms p95) hace viable la respuesta casi en tiempo real en un Mac con 8 GB.
- Procesamiento por lotes de archivos de audio en macOS: la variante FP16 en GPU (228 ms por llamada) permite transcribir colecciones de clips en pipelines locales.
- Investigación y evaluación de ASR tailandés: el repositorio incluye tokenizer, vocabulario y assets de front-end, lo que facilita reproducir la evaluación con el normalizador VISAI.
- Integración en herramientas de accesibilidad: dictado y lectura de texto para usuarios tailandeses en dispositivos Apple, con memoria pico de 124 MB en la variante INT8.
- Prototipado de conversión NeMo a Core ML: sirve como referencia reproducible para portar otros modelos RNNT/FastConformer a Core ML con cuantización INT8.

## Benchmarks y rendimiento

Evaluación sobre 100 clips del split de test de FLEURS Thai (google/fleurs, th_th), CER tras el normalizador de texto VISAI. "Original" = modelo original en PyTorch/NeMo sobre CPU Linux, mismos clips y mismo scorer.

| Variante | Unidad de cómputo | CER original | CER Core ML | Encoder ms p50 | Memoria pico (MB) |
|---|---|---|---|---|---|
| w8 (INT8) | Neural Engine | 7,18 | 7,17 | 63,89 | 124 |
| w8 (INT8) | GPU | 7,18 | 7,20 | 316,96 | 278 |
| fp16 | Neural Engine | 7,18 | 7,18 | 7927,56 | 78 |
| fp16 | GPU | 7,18 | 7,18 | 227,62 | 276 |

Notas del autor: la unidad recomendada es `.cpuAndNeuralEngine` para la variante INT8 (encoder 64 ms p50, 120 ms p95; primera carga 111 s, cargas posteriores en torno a 100 s, 124 MB de pico). `.cpuAndGPU` también funciona para ambas variantes (INT8 317 ms, FP16 228 ms por llamada). La fila FP16 en Neural Engine se midió con la máquina de 8 GB paginando (real-time factor 1,37), por lo que su tiempo refleja presión de memoria y no el grafo.

## Requisitos de hardware

- Hardware de referencia: Apple M1 con 8 GB de RAM (mediciones del autor).
- Memoria pico: 124 MB (INT8 en Neural Engine), 278 MB (INT8 en GPU), 78 MB (FP16 en Neural Engine), 276 MB (FP16 en GPU).
- Tamaño en disco: 644 MB (INT8) y 1262 MB (FP16).
- Despliegue: Core ML (ML Program) con coremltools 9.0; target mínimo macOS 15. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia del encoder: 64 ms p50 y 120 ms p95 en Neural Engine con INT8; 228 ms en GPU con FP16.
- Tiempo de carga: primera carga 111 s, posteriores en torno a 100 s (variante INT8 en la máquina de prueba).
- No se proporcionan datos de throughput agregado ni de rendimiento en GPUs NVIDIA o hardware no Apple.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | CER (FLEURS Thai) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pathumma ASR RNNT 0.6B (Core ML, esta ficha) | 0,6B | utterances hasta 30 s | 7,17 (INT8) / 7,18 (FP16) | CC BY 4.0 | Core ML, macOS 15+ |
| nectec/Pathumma-asr-rnnt-0.6b (original) | 0,6B | utterances hasta 30 s | 7,18 (referencia) | CC BY 4.0 | PyTorch / NeMo |
| nvidia/parakeet-rnnt-0.6b | 0,6B | no disponible | no disponible (inglés) | CC BY 4.0 | NeMo |

No se dispone de datos de benchmarks de otras alternativas ASR en tailandés en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por NECTEC, NVIDIA ni Suno.ai.
- Solo tailandés; no se documenta soporte para otras lenguas ni code-switching.
- Decodificación greedy RNNT con atención de contexto completo: no es streaming; requiere utterances completas (hasta 30 s) y relleno con máscara para audio más corto.
- El front-end log-mel está fuera de los grafos (`Assets/frontend.bin`), por lo que la integración debe gestionarlo por separado.
- Restringido a Core ML y macOS 15 o superior; no hay artefactos para otras plataformas.
- La variante FP16 en Neural Engine mostró un rendimiento degradado en la máquina de prueba por presión de memoria (8 GB), no representativo del grafo.
- La cuantización INT8 solo se conserva si el CER se mantiene dentro de 0,3 del FP16; aun así, puede haber degradación en dominios distintos a FLEURS.
- Riesgo de alucinación y errores en audio con ruido, acentos o vocabulario especializado; el CER de referencia es de 7,17 sobre FLEURS, no sobre audio real de producción.
- Licencia CC BY 4.0: permite uso comercial con atribución; el repositorio original no incluía archivo LICENSE y el autor añade uno con la licencia y el crédito.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/tawankri/Pathumma-asr-rnnt-0.6b-coreml
- Modelo base: https://huggingface.co/nectec/Pathumma-asr-rnnt-0.6b
- Modelo del que deriva el base: https://huggingface.co/nvidia/parakeet-rnnt-0.6b
- Dataset de evaluación FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- coremltools: https://github.com/apple/coremltools
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
