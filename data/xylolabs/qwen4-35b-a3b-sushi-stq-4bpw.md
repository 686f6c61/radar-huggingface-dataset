# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-4bpw es una cuantizacion de 4 bits por peso (4bpw) del modelo Qwen4-35B-A3B, desarrollada por Xylolabs mediante su tecnica propietaria Sushi STQ. El modelo base es un transformer MoE hibrido de Qwen que combina atencion lineal y atencion dispersa, disenado para inferencia eficiente en entornos autoalojados. Esta version cuantizada reduce el peso de los pesos de aproximadamente 70 GB en BF16 a unos 56,82 GiB en disco, con 18,671 GiB de pesos residentes en GPU y 16,263 GB de shards de expertos enrutados.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~31.000 millones de parametros totales en hardware Apple Silicon con 32 GB o mas de memoria unificada, algo inviable con los pesos originales en BF16. La cuantizacion emplea tecnicas avanzadas como Full-Hessian LDLQ por experto, refit ponderado por Hessiano (svh) y alineacion de escala KL de extremo a extremo, con una divergencia KL media de 0,044292 respecto al modelo BF16 de referencia.

El modelo conserva la torre de vision, el drafter MTP (multi-token prediction) y una tabla n-gram por capa en BF16 sin perdida, lo que lo habilita para tareas image-text-to-text y decodificacion especulativa. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa) |
| Parametros totales | 30.937.951.635 (~31B) |
| Parametros activos | no disponible (modelo MoE con expertos enrutados; el sufijo A3B sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ 4bpw (PAIR1 K=4.0 en expertos enrutados, SPEC1 K=6.0 en trunk denso, 8-bit group_size=64 en embeddings/LM head/router, BF16 en tabla n-gram) |
| Idiomas soportados | no disponible (la model card menciona evaluacion en coreano e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere runtime `sushi` en Apple Silicon macOS) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal con atencion dispersa, disenada para inferencia eficiente en despliegues locales. Es un modelo MoE (mixture of experts) con expertos enrutados y expertos compartidos, e incluye un modulo MTP (multi-token prediction) que actua como drafter para decodificacion especulativa, ademas de una tabla n-gram por capa que acelera la generacion. La torre de vision permite el procesamiento image-text-to-text. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset en la informacion proporcionada.

La cuantizacion de Xylolabs aplica Full-Hessian LDLQ por experto con ventana de 16 (pair1-w16-v1) sobre los expertos enrutados a K=4.0, SPEC1 K=6.0 (spec1-w15) sobre atencion densa, DeltaNet, expertos compartidos y proyecciones PLE, y cuantizacion affine de 8 bits con group_size=64 (Full-Hessian Block-OBS) sobre embeddings, LM head, router y proyecciones pequenas. Las normas, conv1d y la torre de vision se mantienen en BF16/FP32. La tabla n-gram se conserva en BF16 sin perdida. El proceso incluye alineacion de escala KL de extremo a extremo, con un KL de prompt Standard-4 de 0,026611 y un 93,76% de acuerdo top-1.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text, tag conversational).
- Procesamiento de imagenes y texto combinados gracias a la torre de vision incluida en `model-trunk.safetensors`.
- Razonamiento y codigo: la model card menciona evaluacion en fragmentos de codigo retenidos (held-out code chunks).
- Soporte multilingue parcial: se documenta evaluacion en coreano (held-out Korean chunks) ademas de ingles.
- Decodificacion especulativa mediante el drafter MTP incluido (`mtp-0.safetensors`), que acelera la generacion.
- Tabla n-gram por capa en BF16 que actua como mecanismo de aceleracion o recuperacion de secuencias.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Apple Silicon: con 18,7 GiB de pesos residentes en GPU y 32 GB de memoria unificada, el modelo puede servir conversaciones multi-turno en un Mac Studio o MacBook Pro de gama alta sin conexion a la nube, usando `sushi serve`.
- Procesamiento de documentos con imagenes: al conservar la torre de vision, permite extraer y razonar sobre contenido de capturas, diagramas o formularios en un flujo image-text-to-text ejecutado localmente.
- Generacion de codigo en estaciones de trabajo de desarrollo: el modelo base esta entrenado para codigo y la cuantizacion mantiene un KL bajo en fragmentos de codigo retenidos (held-out code), lo que lo hace adecuado para autocompletado y refactorizacion en entornos con requisitos de privacidad.
- Prototipado de agentes con decodificacion especulativa: el drafter MTP incluido permite acelerar la generacion en cargas de trabajo de razonamiento multi-paso, util para iterar rapidamente en diseno de agentes sin infraestructura GPU dedicada.
- Investigacion en cuantizacion: el repositorio incluye comparativas de 2,25bpw, 3bpw y 4bpw con metricas KL y top-1, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantizacion en modelos MoE hibridos.
- Despliegue en entornos con memoria limitada: la version 4bpw es la de mayor fidelidad de la familia Sushi STQ y sirve como alternativa cuando no se dispone de GPU con 80 GB de VRAM para los pesos BF16.
- Evaluacion multilingue (coreano/ingles): util para tareas de traduccion o generacion en coreano en entornos locales, dado que la model card documenta evaluacion especifica en ese idioma.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a los log-probabilidades exactos en PyTorch BF16, no benchmarks de tareas estandar.

| Pack | Pesos GPU | Shards enrutados | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|---|
| Xylolabs 4bpw | 18,671 GiB | 16,263 GB | 0,044292 | 0,053673 / 90,27% | 0,025427 / 92,50% | 0,053775 / 88,80% |
| Xylolabs 3bpw | 14,919 GiB | 12,235 GB | 0,072025 | 0,089854 / 87,72% | 0,042563 / 90,48% | 0,083656 / 86,00% |
| Xylolabs 2,25bpw | 12,106 GiB | 9,215 GB | 0,130726 | 0,161252 / 83,91% | 0,084552 / 87,54% | 0,146374 / 80,66% |

KL de prompt Standard-4: 0,026611 (93,76% top-1). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,671 GiB de pesos residentes en GPU mas 16,263 GB de shards de expertos enrutados y 40,6 GiB de tabla n-gram transmitida por streaming; se recomienda 32 GB o mas de memoria unificada en Apple Silicon.
- Hardware objetivo: Apple Silicon con 32 GB+ de memoria unificada (Mac Studio, MacBook Pro con chip M-series Pro/Max/Ultra).
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por el runtime `sushi`, que es exclusivo de Apple Silicon macOS segun la model card.
- Cabe en GPU de consumo: si, en Apple Silicon de 32 GB o mas; no se documenta soporte para GPUs NVIDIA consumer.
- Opciones de despliegue: `sushi` (beamivalice/sushi) con soporte Qwen4 STQ PAIR1/SPEC1; el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion concreta requiere `sushi`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-4bpw | ~31B totales (MoE) | no disponible | STQ 4bpw | Apache 2.0 | Hugging Face, runtime `sushi` |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-3bpw | ~31B totales (MoE) | no disponible | STQ 3bpw | Apache 2.0 | Hugging Face, runtime `sushi` |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-2.25bpw | ~31B totales (MoE) | no disponible | STQ 2,25bpw | Apache 2.0 | Hugging Face, runtime `sushi` |
| Qwen/Qwen4-35B-A3B (base BF16) | ~31B totales (MoE) | no disponible | BF16 | Apache 2.0 | Hugging Face, Transformers/vLLM/SGLang/TokenSpeed |

Las tres cuantizaciones comparten arquitectura y licencia; la diferencia esta en el compromiso entre tamano (18,671 GiB vs 14,919 GiB vs 12,106 GiB de pesos GPU) y fidelidad (KL media 0,044292 vs 0,072025 vs 0,130726). No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL media de 0,044292 y 88,80% de acuerdo top-1 en datos held-out, inferior al modelo BF16.
- Requiere el runtime `sushi` en Apple Silicon macOS; no es desplegable directamente en vLLM, SGLang o TGI a pesar de que el modelo base si lo sea.
- El consumo de memoria incluye una tabla n-gram de 40,6 GiB transmitida por streaming, lo que puede afectar la latencia y el uso de disco.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la model card.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no se detalla la lista completa; solo se documenta evaluacion en ingles y coreano.
- Longitud de contexto: no disponible, lo que impide garantizar cargas con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B y del runtime `sushi`.
- La model card advierte que el pack esta pensado para uso con memoria limitada (below 4.5 bits per weight), no como sustituto de maxima fidelidad.
- No se han publicado benchmarks de tareas estandar, por lo que el rendimiento real en MMLU, HumanEval o GSM8K es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion 3bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Cuantizacion 2.25bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Runtime Sushi: https://github.com/beamivalice/sushi
- Repositorio Tensix BFP GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
