# Youssofal/MiMo-V2.6-Qwen-9B-MTPLX-Optimized-Speed

## Resumen

MiMo-V2.6-Qwen-9B-MTPLX-Optimized-Speed es un empaquetado cuantizado de MiMo-V2.6-Distill-Qwen-9B, el modelo abierto de Xiaomi para programación y uso agéntico derivado de Qwen 3.5 9B. El pack, publicado por el usuario Youssofal, está pensado para ejecutarse en Apple Silicon mediante MTPLX, una librería de inferencia MLX que aprovecha decodificación especulativa con multi-token prediction (MTP).

El modelo base tiene 9.000 millones de parámetros y una ventana de contexto nativa de 262.144 tokens. Esta variante lo cuantiza a 6 bits por matriz en grupos de 64, manteniendo en 16 bits las convoluciones, las normas y la torre de visión, lo que da un repositorio de 8,70 GB con capacidades de visión e image-text-to-text intactas. Incluye un draft head en 16 bits heredado de Qwen 3.5 9B para acelerar la generación sin alterar las probabilidades del modelo completo.

Es relevante porque permite ejecutar localmente en MacBook Air, MacBook Pro, Mac Mini y Mac Studio (chips M3, M4 y M5 con 16 GB o más) un modelo con rendimiento declarado superior al de Qwen 3.5 9B en tareas de programación agéntica y uso de herramientas, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cuantizado (base qwen3_5) con decodificacion especulativa MTP |
| Parametros totales | 9B (heredados del modelo base; no se desglosa el recuento del pack) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; en MTPLX se planifica segun memoria: 20.480 (16 GB), 45.056 (18 GB), 192.512 (24 GB), 262.144 (32 GB o mas) |
| Tipos de cuantizacion | 6 bits en grupos de 64 para matrices; 16 bits para convoluciones, normas, torre de vision (333 tensores) y draft head |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (pack MLX para MTPLX) |

## Arquitectura y entrenamiento

El modelo base, XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, es un destilado de Xiaomi sobre Qwen/Qwen3.5-9B (Apache 2.0) orientado a programación y agentes. La model card del pack no detalla el esquema de destilación, el número de tokens de entrenamiento ni si hubo RLHF o DPO; esa información corresponde a la documentación de Xiaomi. Lo que sí se documenta es el pipeline de cuantización aplicado en este pack: matrices a 6 bits con tamaño de grupo 64, convoluciones, capas de normalización y torre de visión en bf16/fp16, más un draft head en 16 bits procedente de Qwen 3.5 9B.

La innovación técnica del pack reside en la combinación con MTPLX: la decodificación especulativa propone dos tokens por paso mediante el draft head y el modelo completo verifica cada token con la regla exacta de rechazo, de modo que las respuestas conservan las probabilidades originales del modelo. Según el autor, la cuantización conserva el top-1 del modelo en precisión completa en el 97,3 % de las posiciones, con una divergencia KL media de 0,0054.

## Capacidades

- Generación de texto conversacional multi-turno, con gestión incremental del contexto en el chat (la siguiente vuelta lee solo lo nuevo).
- Programación y tareas agénticas de código: el pack está orientado a coding agents y se integra con Claude Code, Codex, OpenCode, Pi y Hermes.
- Soporte de tool calling y function calling, con APIs compatibles OpenAI y Anthropic expuestas por `mtplx serve` en `127.0.0.1:8000`.
- Capacidades de visión: pipeline image-text-to-text; lee capturas de pantalla, diagramas y fotografías (torre de visión completa incluida en el pack).
- Razonamiento en varios pasos orientado a agentes y tareas de terminal.
- Parámetros de muestreo por defecto de Xiaomi: temperatura 0,6, top-p 0,95, top-k 20.
- Multi-token prediction para acelerar la generación local mediante decodificación especulativa verificada.

## Casos de uso

- Asistentes de programación locales en macOS: ejecutar `mtplx start claude-code --model Youssofal/MiMo-V2.6-Qwen-9B-MTPLX-Optimized-Speed` levanta Claude Code sobre el modelo en un Mac con 16 GB o más, sin enviar código a servicios externos.
- Revisión de capturas y diagramas en un chat técnico: al incluir la torre de visión, el modelo puede interpretar pantallazos de errores, mockups de interfaces o diagramas de arquitectura junto al texto del prompt.
- Agentes de automatización de terminal: con tool calling y un rendimiento declarado de 37,1 en Terminal Bench 2.1, encaja en flujos de ejecución de comandos supervisados en local.
- Automatización de tareas de mantenimiento de repositorios (SWE Verified 61,1): localización de fallos, generación de parches y resúmenes de cambios sobre conversaciones de hasta 192.512 tokens con 24 GB de memoria.
- Uso en portátiles sin GPU dedicada: en un MacBook Air con chip M3/M4 y 16 GB se puede mantener una sesión de agente de aproximadamente 20.000 tokens, suficiente para tareas cortas de código.
- Integración como backend compatible con OpenAI/Anthropic: `mtplx serve` permite conectar herramientas existentes (por ejemplo, editores o clientes de chat) apuntando a la API local, aprovechando la compatibilidad de interfaces.
- Desarrollo y evaluación en entornos aislados: la licencia MIT y la ejecución local permiten usar el modelo en entornos sin salida a internet y redistribuirlo dentro de productos internos.

## Benchmarks y rendimiento

Resultados publicados por Xiaomi en su model card y reproducidos en este README (comparación MiMo V2.6 Qwen 9B frente a Qwen 3.5 9B):

| Benchmark | Qwen 3.5 9B | MiMo V2.6 Qwen 9B |
|---|---:|---:|
| SWE Pro | 32,0 | 44,6 |
| Terminal Bench 2.1 | 27,0 | 37,1 |
| Toolathlon-Verified | 25,9 | 35,2 |
| SWE Verified | 60,0 | 61,1 |

Métrica de fidelidad de la cuantización frente al modelo original en precisión completa: 97,3 % de coincidencia en top-1 y divergencia KL media de 0,0054.

La velocidad de este pack no se ha medido de forma aislada; según el autor, comparte tamaño y receta con Qwen 3.5 9B Optimized Speed. El README no publica resultados de benchmarks del pack cuantizado en tareas generales (MMLU, HumanEval, GSM8K) distintos de los anteriores.

## Requisitos de hardware

- VRAM/memoria unificada: 8,70 GB de pesos en disco; el autor indica que funciona con 16 GB o más de memoria unificada en Apple Silicon (M3, M4, M5), y recomienda 24 GB o más para contexto largo.
- GPU recomendadas: chips Apple M3, M4 y M5 (MacBook Air, MacBook Pro, Mac Mini, Mac Studio). No hay build para M1 ni M2; en esos chips MTPLX sugiere Qwen 3.5 9B FP16.
- Cabe en GPU de consumo: sí, en los chips Apple Silicon mencionados; con 16 GB de memoria el contexto planificado es de 20.480 tokens, con 18 GB de 45.056, con 24 GB de 192.512 y con 32 GB o más de 262.144.
- Opciones de despliegue: MTPLX 2.12 o superior sobre macOS 14 o superior (`brew install youssofal/mtplx/mtplx` o `pip install mtplx`), con `mtplx serve` para exponer APIs OpenAI y Anthropic en `127.0.0.1:8000`. El pack está hecho para MTPLX y no se ha probado en otras herramientas MLX.
- Latencia y throughput: no hay mediciones publicadas de este pack; el autor remite a las métricas de Qwen 3.5 9B Optimized Speed como referencia de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo V2.6 Qwen 9B (pack MTPLX) | 9B | 262.144 (reducido segun memoria) | SWE Pro 44,6; Terminal Bench 2.1 37,1; SWE Verified 61,1 | MIT | Hugging Face (MTPLX/MLX) |
| Qwen 3.5 9B | 9B | no disponible en la informacion | SWE Pro 32,0; Terminal Bench 2.1 27,0; Toolathlon 25,9; SWE Verified 60,0 | Apache 2.0 (QWEN3.5-9B) | Hugging Face |
| Qwen 3.5 9B FP16 (pack MTPLX) | 9B | no disponible | no disponible (mismo linaje Qwen 3.5 9B) | Apache 2.0 (modelo base) | Hugging Face, para M1/M2 segun MTPLX |
| Qwen 3.5 4B (pack MTPLX) | 4B | no disponible | no disponible | no disponible | Hugging Face, recomendado para 8 GB |

## Limitaciones y advertencias

- Sesgos conocidos: la model card no documenta sesgos; procede evaluar los del modelo base de Xiaomi y Qwen antes de uso en producción.
- Alucinación: no se publican tasas de alucinación ni evaluaciones de factualidad; en tareas agénticas conviene mantener supervisión humana.
- Contexto efectivo dependiente de la memoria: con 16 GB el contexto planificado baja a 20.480 tokens, muy lejos de los 262.144 nativos; el autor advierte que 16 GB es justo para agentes de código.
- Idiomas: no disponibles en la información de la ficha; no se garantiza un comportamiento equivalente al castellano.
- Plataforma restringida: requiere macOS 14 o superior, chip M3/M4/M5 y MTPLX 2.12 o superior; no hay build para M1/M2 y el pack no se ha probado en otros programas MLX.
- Compatibilidad de API: las APIs expuestas son compatibles con OpenAI y Anthropic, pero no hay garantía de soporte en runtimes distintos de MTPLX.
- Licencia MIT: permite uso comercial y redistribución; el modelo base Qwen 3.5 9B se distribuye bajo Apache 2.0, por lo que conviene mantener los avisos de licencia correspondientes.
- Alta probabilidad de que los benchmarks de Xiaomi correspondan al modelo sin cuantizar; la única medida del pack frente al original es la fidelidad top-1 (97,3 %) y la KL (0,0054).

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/MiMo-V2.6-Qwen-9B-MTPLX-Optimized-Speed
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Modelo origen Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- MTPLX: https://mtplx.com
- Qwen 3.5 9B Optimized Speed: https://huggingface.co/Youssofal/Qwen3.5-9B-MTPLX-Optimized-Speed
- Qwen 3.5 9B Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen3.5-9B-MTPLX-Optimized-Speed-FP16
- Qwen 3.5 4B Optimized Speed: https://huggingface.co/Youssofal/Qwen3.5-4B-MTPLX-Optimized-Speed
- Inkling 2 Mini Bare Speed: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed
- Otros packs del autor: https://huggingface.co/Youssofal
