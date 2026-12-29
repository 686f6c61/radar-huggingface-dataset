# RainKeyApp/rainkey-parakeet-tdt-ctc-110m-coreml

## Resumen

RainKeyApp/rainkey-parakeet-tdt-ctc-110m-coreml es una exportación a Core ML del modelo de reconocimiento automático del habla (ASR) nvidia/parakeet-tdt_ctc-110m, publicada por RainKeyApp el 28 de diciembre de 2026. Se trata de un modelo de 110 millones de parámetros basado en la arquitectura FastConformer, convertido al formato MLProgram de Core ML para su ejecución en dispositivos Apple con iOS 18 o superior.

La particularidad de esta exportación es la separación del frontend de preprocesado: el cálculo de log-mel (`Preprocessor.mlmodelc`, en Float32 sobre CPU) se desacopla del codificador FastConformer de 17 capas (`Encoder.mlmodelc`, en Float16 sobre Apple Neural Engine). Esto permite aplicar normalización CMVN por ruta sobre los coeficientes log-mel antes de la inferencia del encoder, algo que no es posible en una exportación monolítica.

El modelo emplea un esquema híbrido TDT-CTC (Token-and-Duration Transducer combinado con Connectionist Temporal Classification). No obstante, en esta exportación solo se incluyen explícitamente los módulos de preprocesado y encoder; el decodificador, el módulo de decisión conjunta y el vocabulario provienen de la exportación de terceros FluidInference/parakeet-tdt-ctc-110m-coreml. La relevancia actual radica en que habilita ASR en local sobre Apple Silicon con control fino del preprocesado acústico, sin dependencia de servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder de 17 capas) con salida hibrida TDT-CTC; exportacion Core ML MLProgram |
| Parametros totales | 110 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; la exportacion usa Float32 (preprocesador, CPU) y Float16 (encoder, ANE) |
| Idiomas soportados | no disponibles (la model card no los detalla) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML `.mlmodelc` (MLProgram); incluye `Preprocessor.mlmodelc` y `Encoder.mlmodelc`; el vocabulario en `parakeet_vocab.json` |

## Arquitectura y entrenamiento

El modelo base es nvidia/parakeet-tdt_ctc-110m, un sistema ASR con encoder FastConformer de 17 capas y cabeza de decodificacion dual TDT-CTC. FastConformer es una variante de Conformer que reduce el coste computacional aplicando downsampling de las secuencias de entrada por bloques, manteniendo atencion global con un coste subcuadratico en la longitud de la señal acustica.

En esta exportacion concreta no se modifican los pesos del encoder ni del preprocesador originales: se reorganiza el grafo computacional para dividir el frontend en dos modulos Core ML independientes (`Preprocessor` y `Encoder`). El primero ejecuta en CPU con precision Float32, lo que permite manipular los coeficientes log-mel y aplicar CMVN por ruta; el segundo se delega al Apple Neural Engine en Float16. El decodificador, el joint-decision y el vocabulario se toman prestados de FluidInference/parakeet-tdt-ctc-110m-coreml bajo la misma licencia CC BY 4.0.

No se dispone de informacion sobre los datos de entrenamiento (token de audio, composicion del dataset, uso de RLHF o DPO) en la model card proporcionada.

## Capacidades

- Reconocimiento automatico del habla en local mediante inferencia Core ML en dispositivos Apple.
- Ejecucion acelerada del encoder en Apple Neural Engine (ANE) en Float16.
- Preprocesado acustico ajustable: al separar el calculo de log-mel, se puede aplicar normalizacion CMVN por ruta antes de la inferencia.
- Decodificacion hibrida TDT-CTC (mediante los modulos derivados de FluidInference).
- Compatibilidad con iOS 18 y superiores (requisito del formato MLProgram utilizado).
- Soporte multilingue, tool calling, agentes, vision y audio: no disponible segun la informacion proporcionada.

## Casos de uso

- Transcripcion de audio en local en aplicaciones iOS: integrar `Preprocessor.mlmodelc` y `Encoder.mlmodelc` en una app Swift con Core ML para transcribir dictado o grabaciones sin enviar audio a servidores, aprovechando el ANE del dispositivo.
- Normalizacion acustica por ruta en pipelines de grabacion: la separacion del frontend permite aplicar CMVN distinto segun la fuente o el canal de captura (microfono interno, externo, Bluetooth) antes de pasar el audio al encoder, mejorando la robustez frente a variaciones de nivel.
- Asistentes de voz on-device con privacidad reforzada: modelos ASR de 110M ejecutandose localmente en iPhone o iPad con iOS 18+, utiles en escenarios donde el audio no puede salir del dispositivo.
- Subtitulado o transcripcion en apps de productividad: procesar notas de voz, reuniones cortas o dictado de texto en apps de notas con latencia local significativamente menor que una llamada a la nube.
- Evaluacion comparativa de ASR en Apple Silicon: investigadores que quieran medir el rendimiento TDT-CTC de Parakeet 110M sobre ANE frente a CPU o GPU pueden usar esta exportacion como variante optimizada.
- Prototipado de ASR con preprocesado personalizado: al quedar expuesto el preprocesador como modelo Core ML independiente, es facil insertar etapas de filtrado, resampling o feature enhancement entre el frontend y el encoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/tamano en dispositivo: el repositorio ocupa 0,2 GB y el modelo tiene 110M de parametros, por lo que cabe en dispositivos Apple modernos con iOS 18+.
- Aceleracion: el encoder (`Encoder.mlmodelc`) esta disenado para ejecutarse en Apple Neural Engine en Float16; el preprocesador (`Preprocessor.mlmodelc`) en CPU en Float32.
- GPU recomendadas: no aplica para este modelo (formato Core ML, no CUDA). Requiere Apple Silicon o cualquier dispositivo Apple compatible con iOS 18 y MLProgram.
- Opciones de despliegue: Core ML en apps iOS/macOS; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI al no ser un LLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| RainKeyApp/rainkey-parakeet-tdt-ctc-110m-coreml | 110M | no disponible | Core ML (iOS 18+, ANE) | CC BY 4.0 | Exportacion split-frontend con preprocesador separado |
| nvidia/parakeet-tdt_ctc-110m | 110M | no disponible | PyTorch / NeMo | CC BY 4.0 | Modelo base original |
| FluidInference/parakeet-tdt-ctc-110m-coreml | 110M | no disponible | Core ML | CC BY 4.0 | Exportacion Core ML monolotica; fuente de decoder/joint/vocab en esta ficha |

Rendimiento y disponibilidad de benchmarks: no disponibles para ninguno de los tres en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no informa sobre sesgos, alucinaciones ni dominios fuera del entrenamiento del modelo base; apliquen los riesgos habituales de un sistema ASR.
- La model card no detalla los idiomas soportados; verifiquen el comportamiento en el idioma objetivo antes de desplegarlo en produccion.
- Requiere iOS 18 o superior si se integra en una app iOS; en macOS puede variar la disponibilidad del ANE.
- La exportacion solo contiene `Preprocessor.mlmodelc` y `Encoder.mlmodelc`; el decodificador, el joint-decision y el vocabulario provienen de un repositorio de terceros (FluidInference) y es necesario integrarlos en el pipeline de inferencia.
- Licencia CC BY 4.0: uso comercial permitido con atribucion, pero recuerden mantener el credito a NVIDIA y a FluidInference segun la model card.
- No esta afiliado ni respaldado por NVIDIA.
- Fecha de creacion del repo: 28 de diciembre de 2026; con 0 descargas y 0 likes en el momento de la consulta, el soporte de la comunidad es minimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RainKeyApp/rainkey-parakeet-tdt-ctc-110m-coreml
- Modelo base original: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Exportacion Core ML de referencia (FluidInference): https://huggingface.co/FluidInference/parakeet-tdt-ctc-110m-coreml
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
