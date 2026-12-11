# tawankri/thai-rnnt-streaming-0.64b-coreml

## Resumen

Thai RNNT Streaming 0.64B Core ML es una conversion no oficial del modelo de reconocimiento automatico del habla iapp/OpenThai2.1-ASR-Streaming-20261202, desarrollado originalmente por iApp Technology sobre NVIDIA Nemotron 3.5 ASR Streaming 0.6B. El autor de la conversion es el usuario de Hugging Face tawankri, que ha empaquetado los pesos en formato Core ML para su ejecucion nativa en macOS 15 o superior, con soporte para GPU y Neural Engine de Apple. El modelo realiza reconocimiento de voz en streaming para tailandes e ingles con una arquitectura FastConformer-RNNT de 0,64 mil millones de parametros y una ventana de anticipacion (look-ahead) de 560 ms.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar ASR tailandes de baja latencia en hardware Apple sin depender de PyTorch o NeMo, con dos variantes de cuantizacion (INT8 y FP16) y metricas de velocidad y precision publicadas por el autor. El modelo procesa el audio fragmento a fragmento (chunk by chunk) con un prompt de idioma fijo th-TH, lo que simplifica el grafo del encoder.

La conversion mantiene los pesos originales sin reentrenamiento y se distribuye bajo la OpenThai Community License 1.0, que permite uso no comercial a todos y uso comercial gratuito a organizaciones cuyo grupo facture 10 millones de dolares anuales o menos. Es, por tanto, una opcion orientada a prototipado y despliegue en entornos Apple, no a servidores Linux con GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT (encoder Conformer con atencion cache-aware, prediction network y joint network) |
| Parametros totales | 0,64 mil millones (640 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming por fragmentos de 560 ms con att_context [56, 6]) |
| Tipos de cuantizacion | INT8 (linear symmetric, per output channel) y FP16 |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | OpenThai Community License 1.0 (otros componentes: OpenMDW 1.1 y Apache 2.0) |
| Formato de pesos | Core ML (.mlpackage, ML Program); no se distribuyen safetensors ni GGUF |
| Tamano de pesos | INT8: 649 MB; FP16: 1240 MB |
| Ventana de anticipacion | 560 ms |
| Entrada de audio | log-mel de 128 bins (front-end fuera del grafo, en Assets/frontend.bin) |
| Vocabulario | 9.168 piezas Han/kana/hangul enmascaradas antes del argmax (salida solo en tailandes) |
| Version minima de despliegue | macOS 15 |
| Herramienta de conversion | coremltools 9.0 |

## Arquitectura y entrenamiento

El modelo original es un FastConformer-RNNT de 0,64B parametros entrenado por iApp Technology sobre NVIDIA Nemotron 3.5 ASR Streaming 0.6B. La arquitectura combina un encoder Conformer con atencion cache-aware (configuracion att_context [56, 6] en modo streaming) y un decodificador RNNT formado por prediction network y joint network. El modelo esta disenado para decodificacion en streaming con una ventana de anticipacion de 560 ms, lo que permite transcripcion casi en tiempo real.

La conversion a Core ML no modifica los pesos originales ni realiza fine-tuning. El encoder se empaqueta como un paquete multifuncion con formas de chunk estaticas, y el prompt de idioma (th-TH) en one-hot junto con la capa de prompt se pliegan dentro del grafo del encoder. La prediction network y la joint se fusionan en un unico grafo de paso greedy (`step.mlpackage`), con hasta dos simbolos por frame, y se enmascaran las 9.168 piezas Han/kana/hangul del vocabulario antes del argmax para forzar salida solo en tailandes. El front-end log-mel de 128 bins queda fuera de los grafos. La variante INT8 se cuantiza con `linear_symmetric` por canal de salida y solo se conserva si su CER se mantiene dentro de 0,3 puntos del FP16. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset original.

## Capacidades

- Reconocimiento automatico del habla en streaming para tailandes e ingles con latencia de chunk de 560 ms.
- Decodificacion chunk by chunk con prompt de idioma fijo th-TH, orientada a salida en tailandes.
- Eliminacion de etiquetas de idioma en el texto decodificado y normalizacion de U+0E4D U+0E32 a U+0E33 (Assets/rnnt.json).
- Enmascaramiento de vocabulario Han/kana/hangul para restringir la salida al alfabeto tailandes.
- Ejecucion nativa en Apple Silicon con soporte para GPU (Metal) y Neural Engine.
- Dos variantes de precision intercambiables (INT8 y FP16) con la misma interfaz de modelo.
- No soporta tool calling, function calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion en tiempo real en macOS: el modelo procesa fragmentos de 560 ms con un factor de tiempo real de 0,08 en FP16 sobre GPU, adecuado para dictado y subtitulado en vivo dentro de aplicaciones nativas de Apple.
- Subtitulado de reuniones y videollamadas: la ventana de anticipacion de 560 ms y la decodificacion por chunks permiten generar subtitulos con retardo inferior a un segundo en herramientas de conferencia para equipos en Tailandia.
- Asistentes de voz embebidos: al ejecutarse en Neural Engine o GPU de un Mac sin dependencias de PyTorch, se puede integrar en apps de escritorio que requieran ASR local y privado.
- Indexacion y busqueda de archivos de audio: transcripcion por lotes de grabaciones en tailandes para alimentar motores de busqueda o sistemas de gestion documental, usando la variante INT8 por su menor huella de memoria (132-182 MB).
- Accesibilidad: generacion de subtitulos automaticos para personas con discapacidad auditiva en contenido en tailandes, con despliegue local que evita enviar audio a la nube.
- Prototipado de pipelines ASR en Apple: validacion de flujos de reconocimiento de voz antes de migrar a infraestructura Linux con NeMo, gracias a que la salida Core ML mantiene un CER cercano al original (9,58 frente a 9,72 en GPU INT8).
- Investigacion en ASR de bajos recursos: punto de partida para experimentos con el modelo OpenThai2.1 en entornos Apple, aunque sin posibilidad de fine-tuning directo en Core ML.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 clips del split de test de FLEURS Thai (google/fleurs th_th), con CER calculado tras el normalizador VISAI. "Original" se refiere al modelo en PyTorch/NeMo sobre CPU Linux con los mismos clips y scorer.

| Variante | Unidad de computo | CER original | CER Core ML | Encoder ms p50 | Memoria pico MB |
|---|---|---|---|---|---|
| w8 (INT8) | GPU | 9,58 | 9,72 | 97,88 | 182 |
| w8 (INT8) | CPU | 9,58 | 9,64 | 88,55 | 132 |
| fp16 | Neural Engine | 9,58 | 9,72 | 66,89 | 128 |
| fp16 | GPU | 9,58 | 9,76 | 34,81 | 252 |

La unidad de computo recomendada es `.cpuAndGPU` para ambas variantes: INT8 a 98 ms por chunk de 560 ms (p95 125 ms, 182 MB pico) y FP16 a 35 ms (p95 38 ms, factor de tiempo real 0,08). `.cpuOnly` tambien funciona para INT8 (66-89 ms, aunque el p95 oscilo entre 105 ms y 3,9 s entre ejecuciones). La variante FP16 tambien carga en `.cpuAndNeuralEngine` (67 ms). Con `.cpuAndNeuralEngine` Core ML no puede cargar el encoder multifuncion INT8 (error "functionName must be nil"). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM/memoria unificada estimada: INT8 132-182 MB de pico; FP16 128-252 MB de pico segun unidad de computo.
- GPU recomendadas: Apple Silicon (M1 o superior) con Metal; el autor valida en un Apple M1 de 8 GB.
- Neural Engine: soportado en la variante FP16 (67 ms por chunk); la variante INT8 no carga en `.cpuAndNeuralEngine`.
- Cabe en cualquier Mac con Apple Silicon y 8 GB de RAM; no esta pensado para GPU NVIDIA ni AMD.
- Opciones de despliegue: Core ML nativo en macOS 15 o superior; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: INT8 en GPU 98 ms por chunk de 560 ms (p95 125 ms); FP16 en GPU 35 ms (p95 38 ms, 0,08 RTF); FP16 en Neural Engine 67 ms.
- Requiere macOS 15 como objetivo minimo de despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/streaming | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Thai RNNT Streaming 0.64B Core ML (esta ficha) | 0,64B | Streaming, look-ahead 560 ms | th, en | OpenThai Community 1.0 | Core ML |
| iapp/OpenThai2.1-ASR-Streaming-20261202 (original) | 0,64B | Streaming, look-ahead 560 ms | th, en | OpenThai Community 1.0 | PyTorch/NeMo |
| NVIDIA Nemotron 3.5 ASR Streaming 0.6B | 0,6B | Streaming | en (base) | OpenMDW 1.1 | no disponible |

La comparativa se limita a los modelos citados en la informacion disponible; no se dispone de datos de otros modelos ASR tailandeses comparables en este contexto.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada ni respaldada por iApp Technology ni por NVIDIA; los resultados pueden diferir de los del modelo original.
- Solo salida en tailandes: el vocabulario Han/kana/hangul se enmascara antes del argmax, por lo que la capacidad multilingue declarada (th, en) queda restringida en la practica a la transcripcion en tailandes.
- Prompt de idioma fijo th-TH plegado en el grafo del encoder; no es configurable en tiempo de ejecucion.
- Dependencia de plataforma: requiere macOS 15 o superior y Apple Silicon; no es portable a Linux ni a GPU NVIDIA.
- La variante INT8 no carga en `.cpuAndNeuralEngine`; el modo `.cpuOnly` presenta p95 muy variable (hasta 3,9 s).
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, acentos no estandar o mezcla de idiomas; el CER base es de aproximadamente 9,6-9,8 sobre FLEURS Thai.
- Licencia: uso no comercial abierto; uso comercial gratuito solo para organizaciones con facturacion de grupo igual o inferior a 10 millones de USD anuales; por encima se requiere licencia empresarial de iApp Technology (sale@iapp.co.th).
- No se dispone de informacion sobre sesgos especificos del modelo original ni sobre el dataset de entrenamiento.
- Sin soporte para fine-tuning en el formato Core ML distribuido; los pesos originales deben usarse en su framework nativo para reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tawankri/thai-rnnt-streaming-0.64b-coreml
- Modelo base original: https://huggingface.co/iapp/OpenThai2.1-ASR-Streaming-20261202
- Dataset de evaluacion FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia OpenThai Community 1.0: incluida en el repositorio como LICENSE
- Licencia OpenMDW 1.1: incluida en el repositorio como LICENSE-OpenMDW-1.1
- Licencia Apache 2.0: incluida en el repositorio como LICENSE-Apache-2.0
- Model card original de NVIDIA: incluida en el repositorio en el directorio nvidia/
