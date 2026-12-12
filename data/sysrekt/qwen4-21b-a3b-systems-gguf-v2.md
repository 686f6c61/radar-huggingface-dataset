# sysrekt/Qwen4-21B-A3B-Systems-GGUF-v2

## Resumen

Qwen4-21B-A3B-Systems-GGUF-v2 es una destilación y cuantización comunitaria del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario sysrekt bajo licencia Apache 2.0. El autor parte del modelo base de Qwen y aplica una poda estructurada de expertos enrutados (REAP, de 128 expertos enrutados con top-8 más un experto compartido), seguida de un proceso de destilación en tres fases y un ajuste con SimPO orientado a código de sistemas (C++23) y a evitar bucles degenerados. El resultado es un modelo MoE híbrido con 23.020.046.208 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B), empaquetado en un único archivo GGUF de 12,792 GiB (13,735 GB decimales).

La propuesta central del autor es permitir inferencia híbrida en hardware de consumo: 8 GB de VRAM más 64 GB de RAM DDR5, con el tronco denso en la GPU en Q8_0 y los expertos FFN descargados a CPU mediante `override-tensor`. El contexto configurado en el ejemplo de despliegue es de 65.536 tokens con caché KV en q8_0, y el autor reporta un pico de VRAM de aproximadamente 3,89 GiB en esa configuración. La arquitectura incorpora componentes de tipo Gated DeltaNet (SSM) junto con atención, lo que el autor denomina inferencia híbrida.

El modelo está pensado para cargas de trabajo agénticas y de programación de sistemas, con énfasis declarado en C++23, razonamiento multi-paso y estabilidad en generaciones largas. Es relevante porque demuestra una ruta de compresión agresiva de un MoE grande hacia un artefacto desplegable en estaciones de trabajo modestas, aunque con un ecosistema de validación muy limitado: cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (atención + componentes SSM Gated DeltaNet), transformer con 128 expertos enrutados top-8 y experto compartido, tras poda REAP |
| Parametros totales | 23.020.046.208 |
| Parametros activos | Aproximadamente 3.000 millones (sufijo A3B; no se detalla cifra exacta) |
| Longitud de contexto | 65.536 tokens en la configuración de referencia del autor; el modelo base Qwen4-35B-A3B podría soportar más, pero no se especifica |
| Tipos de cuantizacion | GGUF con mezcla: tronco denso en Q8_0, `ffn_down_exps` en Q4_K, `ffn_(gate|up)_exps` en IQ4_XS, capa PLE en IQ4_NL; puertas SSM `ssm_beta_alpha` en BF16; caché KV en q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `qwen4-sys-128exp-a3b-v2-Q4K_IQ4XS.gguf`); el repo también incluye safetensors según los tags |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un MoE de Qwen con expertos enrutados. Sobre él, el autor aplica REAP (podado de expertos enrutados) dejando 128 expertos con top-8 más un experto compartido, lo que reduce el total de parámetros hasta los 23.020 millones reportados en safetensors. La arquitectura resultante conserva atención y añade capas de tipo SSM Gated DeltaNet, con puertas de escritura/decaimiento (`ssm_beta_alpha`) mantenidas en BF16 durante la cuantización para preservar estabilidad numérica. El autor describe el proceso como "inferencia híbrida", con el tronco denso en GPU y los expertos FFN en CPU.

El pipeline de entrenamiento declarado consta de varias fases: una reparación de prefijos en tres pasadas (3-Pass Prefix Repair), un currículo en tres niveles (3-Tier Curriculum), destilación enmascarada sobre 248K ejemplos, ajuste SimPO verificable sobre C++23 y con penalización anti-bucle, y una sincronización MTP posterior al RL. No se especifican el número total de tokens de entrenamiento, la composición del dataset ni detalles del RLHF más allá de la mención a SimPO. Tampoco se documenta el proceso de destilación más allá de la cifra de 248K.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno.
- Programación de sistemas, con énfasis declarado en C++23 y código verificable.
- Razonamiento multi-paso y flujos agénticos (el prompt de referencia se llama `box-agent`).
- Estabilidad en generaciones largas gracias al ajuste anti-bucle (SimPO).
- Modo de razonamiento con `reasoning_content` en turnos activos, según la configuración de `gateway`.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de programación en C++23: el ajuste SimPO verificable sobre C++23 y la penalización anti-bucle lo hacen adecuado para generar y revisar código de sistemas en pipelines de CI, donde la compilación actúa como verificación automática.
- Agente local en estación de trabajo: con 8 GB de VRAM y 64 GB de RAM, se puede ejecutar un agente multi-paso con 65.536 tokens de contexto sin depender de la nube, útil para entornos con requisitos de privacidad.
- Reparación y refactorización de código legacy: el contexto largo permite cargar módulos completos y trabajar sobre ellos en una sola sesión.
- Automatización de tareas de sistemas (scripts de build, gestión de configuración): el modelo puede generar y depurar scripts gracias a su orientación declarada a código de sistemas.
- Chat técnico multi-turno con historial largo: la ventana de 65.536 tokens y la caché KV en q8_0 permiten conversaciones extensas con consumo de VRAM contenido.
- Evaluación comparativa de estrategias de cuantización: el artefacto sirve como caso de estudio reproducible (SHA-256 publicado, PPL medido) para investigar mezclas de cuantización en MoE con descarga de expertos a CPU.
- Despliegue en hardware heterogéneo: la configuración `override-tensor` permite repartir tronco y expertos entre GPU y CPU, útil en clústeres de estaciones de trabajo sin GPUs de datacenter.

## Benchmarks y rendimiento

El autor solo publica perplejidad sobre 32 chunks para el artefacto GGUF. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

| Metrica | Valor |
|---|---|
| Perplejidad (32-chunk) | 1,7283 |
| Tamano del archivo | 12,792 GiB (13,735 GB) |
| Pico de VRAM reportado | Aproximadamente 3,89 GiB (contexto 65.536, KV q8_0) |
| SHA-256 | `8efbe28350b95ed4c082eb0810d5165ccd9a4bfc02149ab618d123d3df80738d` |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,89 GiB de pico en la configuración de referencia (tronco denso Q8_0 en GPU, expertos en CPU, contexto 65.536 con KV q8_0).
- RAM: 64 GB DDR5 recomendados por el autor para alojar los expertos FFN en CPU.
- GPU recomendadas: el autor valida con 8 GB de VRAM; no especifica modelos concretos. Cualquier GPU con al menos 8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 3070, etc.) debería encajar según la configuración declarada.
- Cabe en GPU de consumo: sí, en el rango de 8 GB, siempre que se descarguen los expertos a CPU.
- Opciones de despliegue: llama.cpp build `b13034` (validado por el autor), con `override-tensor`, `load-mode = mmap` y `lazy-mode = on`. No se confirman vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-21B-A3B-Systems-GGUF-v2 | 23.020 millones | ~3.000 millones | 65.536 (config. referencia) | Apache 2.0 | GGUF, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35.000 millones (aprox.) | ~3.000 millones | No disponible en la información | Apache 2.0 (según modelo derivado) | Safetensors en Hugging Face |
| Alternativas de ~20-30B densas o MoE | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo comunitario sin validación independiente: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de verificación por terceros.
- Solo inglés: la model card declara únicamente `en`, lo que limita su uso en entornos hispanohablantes sin adaptación.
- Perplejidad reportada por el propio autor (1,7283) sin comparación con el modelo base ni con otras cuantizaciones, por lo que no permite evaluar la pérdida real de calidad.
- La poda REAP de expertos puede degradar capacidades específicas del modelo base de forma no documentada; no hay evaluación por tarea.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad ni de tasas de error.
- La configuración de despliegue depende de una build concreta de llama.cpp (`b13034`) y de opciones avanzadas (`override-tensor`, `mmap`, `lazy-mode`); cambios de versión pueden romper la reproducibilidad.
- El proceso de entrenamiento (destilación enmascarada, currículo, SimPO) está descrito solo a alto nivel, sin hiperparámetros ni datos de composición del dataset, lo que dificulta auditar sesgos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado para confirmar compatibilidad de licencias en producción.
- El repositorio ocupa 160,1 GB, muy por encima del tamaño del artefacto GGUF principal, lo que puede complicar la descarga selectiva.

## Enlaces

- Hugging Face: https://huggingface.co/sysrekt/Qwen4-21B-A3B-Systems-GGUF-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper de REAP (referencia general): no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
