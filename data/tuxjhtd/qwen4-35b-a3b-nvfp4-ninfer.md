# tuxjhtd/Qwen4-35B-A3B-NVFP4-NInfer

## Resumen

Qwen4-35B-A3B-NVFP4-NInfer es un contenedor `.ninfer` de un solo archivo derivado de Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos), convertido por el usuario tuxjhtd para el motor de inferencia experimental NInfer V100xN. El artefacto empaqueta pesos cuantizados en NVFP4, recursos de tokenizer, MTP nativo (multi-token prediction) y factores draft FC32, con el objetivo de ejecutar un modelo de 35B en cuatro Tesla V100-SXM2 de 16 GB mediante tensor parallelism TP4.

La relevancia practica del artefacto es que demuestra inferencia de un modelo MoE de gran tamano en hardware Volta (SM70) sin soporte nativo de FP8, usando codigos NVFP4 para expertos enrutados, W8G128 en proyecciones seleccionadas y decodificacion especulativa con MTP4. El autor reporta 600,6 tok/s de decodificacion y 8.403 tok/s de prefill en un workload de 2K de entrada con capacidad de contexto de 1.048.576 tokens en INT8 group-64. No es una conversion sin perdidas declarada: los operadores W16 hyper-connections y los factores MTP de rango 32 son experimentos numericos que pueden alterar las salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B), con MTP nativo |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | 1.048.576 tokens (capacidad KV configurada en la medicion; calidad a 1M no verificada) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), W8G128 (proyecciones seleccionadas), W16 hyper-connections, FC32 draft factors, KV INT8 group-64 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (contenedor propio de NInfer; no safetensors ni GGUF) |

Datos adicionales del artefacto: tamano de 46.101.723.148 bytes (aproximadamente 43 GiB), SHA-256 `dd6da7b10a03d3ec0224c1a81b4e0562309fa82332a464d1db03f58d2dd8db36`, identidad `qwen4-35b-a3b / nvfp4-w8g128-n8k16-w13k32-mtp-w2k4-hcx-w16-draft-fc32`. Tamano del repositorio en Hugging Face: 96,6 GB.

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token. El contenedor NInfer conserva los codigos NVFP4 de los expertos enrutados y sus escalas originales en layouts empaquetados offline, aplica W8G128 a proyecciones seleccionadas y anade W16 hyper-connections junto con factores ocultos MTP de rango 32 entrenados. La decodificacion especulativa se realiza con MTP nativo de 4 tokens (`--spec mtp --draft-tokens 4`) y un head de propuesta W8.

El autor no publica detalles del dataset de entrenamiento, numero de tokens ni proceso de alineacion (RLHF/DPO) del modelo base. Si documenta un delta opcional etiquetado "1208" (actualizacion upstream del 7 de diciembre, revision `c93e56b`) que actualiza 31 tensores MTP nativos y 14 operandos W16 empaquetados; un segundo delta opcional anade un head de vocabulario objetivo en BF16, mantiene un head de propuesta W8 e incluye un indice de busqueda de cuatro rangos y 41 bancos de control MoE empaquetados. Ninguno de los dos deltas incluye DFlash2. La configuracion medida usa cuatro Tesla V100-SXM2 de 16 GB, CUDA 12.8, TP4, CUDA Graphs, temperatura 0, chunk de prefill de 8192 tokens y reutilizacion de seleccion experimental de contexto largo desactivada.

## Capacidades

- Generacion de texto autoregresiva con razonamiento extendido: la comparativa del autor usa razonamiento greedy XHigh con presupuesto de salida de 128.000 tokens.
- Razonamiento de tipo GPQA-Diamond: 18/20 en un subconjunto congelado de 20 preguntas, igual que el control con pesos originales y MTP4 nativo.
- Ejecucion de workflows de agentes y uso de herramientas: el autor reporta un flujo DSH real con 74.836 tokens de entrada ocupados, 43 streams completados y 59 llamadas a herramientas exitosas.
- Decodificacion especulativa con MTP nativo de 4 tokens y head de propuesta W8.
- Contexto largo: capacidad KV de 1.048.576 tokens en INT8 group-64; en perfiles TP2 de 1M se limita a 131.072 tokens por ventana de GPU con recuperacion RAM-KV aproximada.
- Servidor compatible con OpenAI en `/v1` mediante `ninfer-serve`, con concurrencia maxima configurable (1 en la medicion).
- Capacidades multilingues: no disponible (el autor no documenta idiomas).
- Vision, audio y otras modalidades: no disponible.

## Casos de uso

- Razonamiento cientifico y tecnico de alta profundidad: el modelo puede abordar preguntas de nivel GPQA-Diamond con presupuestos de salida de hasta 128.000 tokens, adecuado para analisis donde se prioriza precision sobre latencia y se dispone de GPU Volta en cluster.
- Agentes con uso de herramientas en flujos multi-paso: el servidor OpenAI-compatible en `/v1` y el soporte de tool calling permiten integrar el modelo en orquestadores de agentes; el autor valida un flujo DSH con 59 llamadas a herramientas exitosas en 74.836 tokens de contexto.
- Procesamiento de documentos largos: con capacidad KV de 1.048.576 tokens en INT8, es viable ingerir contratos, informes o bases de codigo extensas en una sola ventana, aunque la calidad a 1M no esta verificada y en TP2 se limita a 131.072 tokens por ventana.
- Inferencia economica en hardware Volta heredado: al estar empaquetado para cuatro V100-SXM2 de 16 GB con TP4, permite reutilizar clusters V100 existentes para servir un MoE de 35B que en BF16 no cabria en ese hardware.
- Evaluacion de tecnicas de cuantizacion y decodificacion especulativa: el artefacto sirve como banco de pruebas para comparar NVFP4, W8G128, W16 hyper-connections y MTP4 frente a pesos originales, con deltas opcionales y hashes verificables.
- Generacion de codigo asistida con contexto de repositorio: aunque el autor no publica benchmarks de HumanEval, el modelo base Qwen4-35B-A3B y la ventana de contexto permiten tareas de autocompletado y refactorizacion en pipelines de CI/CD mediante el endpoint OpenAI-compatible.
- Investigacion sobre atencion lineal y seleccion de contexto: las flags `--qwen4-short-dense-attention` y `--qwen4-mtp4-draft-dense-attention` exponen variantes de atencion que pueden evaluarse en entornos de investigacion.

## Benchmarks y rendimiento

Mediciones publicadas por el autor para la configuracion 1204 (cuatro Tesla V100-SXM2 16 GB, CUDA 12.8, TP4, una peticion, MTP4 nativo, CUDA Graphs, temperatura 0, KV INT8 group-64 de 1.048.576 tokens, chunk de prefill 8192):

| Workload | Medicion |
|---|---:|
| Entrada real de 2048 tokens, 512 tokens de decodificacion comprometidos tras el primer token | 600,648 tok/s mediana |
| Entrada real de 7685 tokens | 8403,397 tok/s de prefill mediana |

Cada medicion usa un warmup y tres peticiones cronometradas; la decodificacion se calcula como `512 / (total_seconds - first_token_seconds)`. El autor advierte que la capacidad de contexto no equivale a ocupacion de prompt: 600 tok/s corresponde al workload de 2K, no a una tasa sostenida en cualquier longitud de contexto.

Comparativa de calidad: en un subconjunto congelado de 20 preguntas de GPQA-Diamond, el artefacto obtiene 18/20 frente a 18/20 del control con pesos originales y MTP4 nativo, con razonamiento greedy XHigh y presupuesto de salida de 128.000 tokens. Los conjuntos de fallos difieren. El autor indica que esto satisface una puerta de subconjunto agregado seleccionada, pero no establece igualdad universal de calidad ni una puntuacion completa de GPQA. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa aproximadamente 43 GiB en disco; la configuracion medida usa cuatro Tesla V100-SXM2 de 16 GB (64 GB totales) con TP4.
- GPU recomendadas: cuatro Tesla V100-SXM2 de 16 GB conectadas por NVLink, segun la medicion del autor. No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el motor NInfer V100xN esta orientado a Volta SM70 y el artefacto no esta pensado para GPUs consumer.
- Opciones de despliegue: `ninfer-serve` del proyecto NInfer V100xN (build con soporte Qwen4; el binario 0.3.1 no soporta este artefacto), con instrucciones Docker en el repositorio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de software: Python 3.11 o superior, ejecutable `zstd` y sistema de archivos con soporte de hard links para aplicar los deltas opcionales.
- Almacenamiento para deltas: 43 GiB adicionales para el resultado W8 y otros 45 GiB para el resultado indexado opcional, ademas del archivo original y las descargas.
- Latencia y throughput: 600,648 tok/s de decodificacion en workload de 2K y 8403,397 tok/s de prefill con 7685 tokens de entrada, con concurrencia maxima 1.
- Soporte de tensor parallelism: TP2 con FC32 y TP4 con indexed-head, segun el build actual del codigo fuente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-NInfer (este) | 35B totales / 3B activos | 1.048.576 tokens (calidad a 1M no verificada) | NVFP4 + W8G128 + W16, `.ninfer` | Apache-2.0 | Hugging Face, 1864 descargas |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible en la informacion | Pesos originales (formato no especificado) | Apache-2.0 | Hugging Face (modelo base oficial) |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible en la informacion | NVFP4 | Apache-2.0 | Hugging Face (base de la conversion) |

Los tres comparten arquitectura y licencia; la diferencia principal es el formato y el motor de ejecucion. El artefacto de tuxjhtd anade MTP nativo, factores draft FC32 y empaquetado para NInfer en Volta, mientras que los otros dos son checkpoints de pesos sin ese empaquetado. No hay datos publicados de rendimiento de los modelos base en la informacion disponible para comparar throughput o calidad.

## Limitaciones y advertencias

- No es una conversion sin perdidas: el autor declara explicitamente que los operadores W16 hyper-connections y los factores MTP de rango 32 son experimentos numericos que pueden cambiar las salidas, y que no se trata de una afirmacion de conversion sin perdidas ni de un benchmark general de calidad.
- La calidad a 1M de contexto no esta verificada; en perfiles TP2 de 1M se limita a 131.072 tokens por ventana con recuperacion RAM-KV aproximada.
- Los 600 tok/s corresponden a un workload de 2K con concurrencia 1; no debe extrapolarse a contextos largos ni a cargas concurrentes.
- El artefacto requiere un build de NInfer con soporte Qwen4; el binario 0.3.1 no lo soporta. Tambien requiere Python 3.11+, `zstd` y un sistema de archivos con hard links para los deltas.
- Dependencia de hardware Volta: el motor esta orientado a SM70 y no hay soporte documentado para Ampere, Hopper ni GPUs consumer.
- Sesgos conocidos: no disponible; el autor no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo LLM, puede generar contenido incorrecto, y el autor solo reporta un subconjunto de 20 preguntas de GPQA-Diamond.
- Idiomas soportados: no disponible; no se documenta cobertura multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y el motor NInfer tambien son Apache-2.0; el autor no documenta restricciones adicionales.
- Los deltas opcionales 1208 anaden un head de vocabulario objetivo en BF16 y un indice de busqueda de cuatro rangos; ninguno incluye DFlash2. Los resultados de la seccion de mediciones describen solo la configuracion original 1204.
- El repositorio tiene 0 likes y 1864 descargas; es un artefacto experimental de un autor individual, no un release oficial de Qwen.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/tuxjhtd/Qwen4-35B-A3B-NVFP4-NInfer
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Revision upstream del delta 1208: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Motor NInfer V100xN: https://github.com/tuxKOH/ninfer-v100xN
- Instrucciones Docker de NInfer: https://github.com/tuxKOH/ninfer-v100xN/blob/main/docs/docker.md
