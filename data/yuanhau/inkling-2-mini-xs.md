# yuanhau/Inkling-2-Mini-XS

## Resumen

Inkling-2-Mini-XS es una versión cuantizada a 2 bits del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario yuanhau. Se trata de una compresión agresiva (1,5 bits por peso efectivos) que reduce el repositorio de 19,53 GB a 7,28 GB, un factor de 2,68 veces, manteniendo el pipeline image-text-to-text del modelo original. La cuantización emplea una técnica trellis-coded al estilo QTIP con rotaciones Kronecker-Hadamard y destilación con conciencia de cuantización (QAD) para recuperar calidad tras la compresión.

El modelo conserva la arquitectura MoE del base y el codificador visual, lo que permite inferencia multimodal en GPUs de gama consumer con requisitos de VRAM muy reducidos. La relevancia actual reside en que demuestra que la cuantización extrema a 2 bits, combinada con QAD, puede mantener una fidelidad razonable frente al profesor (acuerdo top-1 del 53,94 % tras destilación, frente al 43,73 % antes).

La ficha se basa únicamente en la model card y los metadatos de Hugging Face; no se dispone de información sobre el número exacto de parámetros, la longitud de contexto ni los idiomas soportados del modelo base, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con codificador visual, cuantizacion trellis QTIP-style |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit trellis, 1,5 bpw efectivos (QTIP-style 16-bit shift-register trellis + rotaciones Kronecker-Hadamard) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | trellis (pesos cuantizados), plugin vLLM `inkling2_s-0.1.0-py3-none-any.whl` |
| Tamano del repositorio | 7,28 GB (pesos trellis 5,28 GB + backbone y vision encoder 2,00 GB) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Libreria | trellis |
| Hardware minimo | NVIDIA Ampere o superior (`sm_80+`) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un modelo multimodal MoE con codificador visual. Sobre él se aplica una cuantizacion trellis-coded al estilo QTIP, que usa un registro de desplazamiento de 16 bits y rotaciones Kronecker-Hadamard (`H_256 ⊗ Q_9` y `H_128 ⊗ Q_9`) para reducir la dimensionalidad antes de la codificacion trellis. Los pesos de expertos, embeddings y unembed se almacenan en formato trellis (5,28 GB), mientras que el backbone y el codificador visual (`model.visual.*`) se preservan en un formato de mayor precision (2,00 GB) para mantener el soporte de imagen.

Tras la cuantizacion se aplica destilacion con conciencia de cuantizacion (QAD) frente al modelo profesor, lo que mejora la divergencia KL top-64 de 0,6248 a 0,3773 y el acuerdo top-1 de tokens del 43,73 % al 53,94 %. El pipeline de cuantizacion, el codificador trellis CUDA (beam-Viterbi) y el plugin vLLM adaptado fueron construidos por el autor (bajo el alias "Gemini 4 Neon") sobre Modal, inspirandose en el formato Mirai de trymirai/Qwen4-35B-A3B-S.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text).
- Entrada de imagenes gracias al codificador visual preservado.
- Razonamiento de multiples pasos y modo conversacional.
- Soporte de inferencia mediante vLLM con plugin dedicado (`inkling2_s`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue de un modelo multimodal en GPUs consumer: con 7,28 GB de pesos, cabe en tarjetas de 8-12 GB de VRAM, lo que permite prototipar asistentes con vision en equipos de gama media.
- Asistencia visual en entornos con recursos limitados: el codificador visual preservado permite describir imagenes o responder preguntas sobre ellas sin necesidad de un servidor de gran capacidad.
- Investigacion en cuantizacion extrema: sirve como referencia reproducible para estudiar el impacto de la cuantizacion a 1,5 bpw con QAD sobre un modelo MoE multimodal.
- Servicio de inferencia con vLLM: el plugin incluido permite levantar un endpoint compatible con la API de vLLM para integracion en pipelines existentes.
- Experimentacion con destilacion: la comparativa de KL y acuerdo top-1 antes y despues de QAD es util para validar tecnicas de compresion en otros modelos.
- Pruebas de calidad en produccion: util para evaluar si un modelo comprimido a 2 bits mantiene suficiente fidelidad para tareas de clasificacion o generacion asistida antes de invertir en hardware mayor.

## Benchmarks y rendimiento

| Metrica | Antes de QAD | Despues de QAD |
|---|---|---|
| Divergencia KL (top-64 vs profesor) | 0,6248 | 0,3773 |
| Acuerdo top-1 de tokens | 43,73 % | 53,94 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,3 GB solo para pesos; con overhead de activaciones y cache KV, se recomienda al menos 10-12 GB para contexto moderado.
- GPU recomendadas: NVIDIA Ampere o superior (`sm_80+`), como A100, H100, RTX 3090, RTX 4090, L4 o L40S.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090).
- Opciones de despliegue: vLLM con el plugin `inkling2_s-0.1.0-py3-none-any.whl` incluido en el repositorio. No se mencionan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-XS | no disponible (MoE) | no disponible | 2-bit trellis (1,5 bpw) | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible (MoE) | no disponible | 16-bit (original) | Apache 2.0 | Hugging Face |
| trymirai/Qwen4-35B-A3B-S (referencia de formato) | 35B (MoE, 3B activos segun nombre) | no disponible | trellis Mirai | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,5 bpw implica perdida de fidelidad: el acuerdo top-1 tras QAD es del 53,94 %, por lo que el modelo puede divergir del profesor en tareas sensibles.
- Riesgo elevado de alucinacion y degradacion en razonamiento complejo por la compresion extrema.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Idiomas soportados no especificados; no se garantiza cobertura multilingue.
- Requiere GPU NVIDIA Ampere o superior y el plugin vLLM especifico; no es portable a otros runtimes sin trabajo adicional.
- El autor del modelo es un usuario individual, no el equipo de thinkingmachines; la calidad del empaquetado y del plugin no esta avalada por el creador del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los componentes de terceros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yuanhau/Inkling-2-Mini-XS
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencia de formato Mirai: https://huggingface.co/trymirai/Qwen4-35B-A3B-S
