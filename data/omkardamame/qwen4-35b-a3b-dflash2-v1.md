# omkardamame/Qwen4-35B-A3B-DFlash2-v1

## Resumen

Qwen4-35B-A3B-DFlash2-v1 es un borrador especulativo (speculative-decoding block drafter) de tipo DFlash 2, con un tamano de bloque de 8 y 754 MB en BF16, disenado para acelerar la inferencia del modelo objetivo Qwen/Qwen4-35B-A3B. Lo publica el usuario omkardamame en Hugging Face y ha sido ajustado on-policy para tres dominios concretos: agentes de programacion, tool calling y edicion de codigo. No es un modelo generativo autonomo, sino un componente auxiliar que propone bloques de tokens que el modelo objetivo verifica token a token, de modo que la decodificacion especulativa resulta sin perdida de calidad.

Su relevancia radica en que, en un entorno de 16 GB de VRAM (RTX 5070 Ti, KV cache int8), alcanza 369,4 tok/s de media en seis cargas de trabajo, frente a 339,8 tok/s del drafter estandar RadixArk y 356,5 tok/s de dari-ai, y logra 407,9 tok/s en agentes multi-herramienta con una tasa de aceptacion del 86 %. El repositorio ocupa 0,8 GB y los metadatos del Hub declaran 395.158.784 parametros de pesos completos, aunque la model card indica 754 MB en BF16 para el drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash 2 (block drafter especulativo, block_size=8) sobre Qwen4-35B-A3B; 5 capas transformer/convolucion mas capas de proyeccion de caracteristicas y selector de candidatos |
| Parametros totales | 395.158.784 (metadatos del Hub); 754 MB en BF16 segun la model card |
| Parametros activos | No disponible (el modelo objetivo Qwen4-35B-A3B es MoE con 3B activos; el drafter no declara su regimen de activacion) |
| Longitud de contexto | No disponible de forma explicita; se evaluo con exito en 128K, 256K y una prueba needle de 549K tokens con el modelo objetivo |
| Tipos de cuantizacion | No disponible para el drafter (se publica en BF16); el modelo objetivo se sirve con KV cache int8 y pack NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | other (modelo base Qwen/Qwen4-35B-A3B bajo Apache-2.0) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El drafter emplea la arquitectura DFlash 2, un mecanismo de decodificacion especulativa por bloques de tamano 8 que se acopla a las taps de estado oculto del modelo objetivo en las capas [19, 23, 27, 31, 35]. Consta de cinco capas transformer/convolucion, ademas de capas de proyeccion de caracteristicas (fc.weight, hidden_norm, norm) y un selector de candidatos (candidate_selector.*). El entrenamiento partio de un warm-start mediante un merge TIES en cuatro vias: las capas de proyeccion y el selector se inicializaron con una mezcla 85/15 de dari-ai/Qwen4-35B-A3B-DFlash2-Agent e incoai/Qwen4-35B-A3B-DFlash2, y las cinco capas transformer/convolucion se fusionaron con TIES (55 % dari-ai + 25 % quant-mind/Uncensored-Agent + 20 % Blackfrost-AI/Cyber-Frost-35B-DFlash2, trim=25 %) sobre la base de RadixArk.

Sobre esa inicializacion se aplico destilacion on-policy en BF16 usando Qwen/Qwen4-35B-A3B como profesor en una A100-SXM4-80GB, con 2,46 M de tokens de transcripciones de agentes de programacion multi-turno y rollouts balanceados del profesor (50 % greedy / 50 % muestreados) en tool calling, edicion de codigo y contexto largo. El objetivo fue una destilacion forward-KL (kl_temp=0,95, top-32 logits del profesor) ponderada por la probabilidad de supervivencia del prefijo, para concentrar el gradiente en las posiciones donde se rompen los bloques, junto con penalizacion de fallos de reemplazo y un 15 % de scheduled sampling en el selector de candidatos. Para mantener la alineacion con las taps del objetivo se congelaron fc.weight y hidden_norm.weight, se usaron tasas de aprendizaje diferenciales (3,0e-5 en el backbone y 1,2e-4 en convolucion y selector) con regularizacion L2-SP (0,15) y aumento de posiciones RoPE de 16K a 350K. El blend final fue de 0,50 en el backbone y 0,95 en convolucion y selector, interpolado con el warm-start TIES.

## Capacidades

- Decodificacion especulativa por bloques de 8 tokens con verificacion token a token por el modelo objetivo, lo que garantiza una salida sin perdida respecto a ejecutar Qwen4-35B-A3B sin drafter.
- Aceleracion especializada en agentes de programacion multi-herramienta: 407,9 tok/s con 86 % de aceptacion y 5,1 tokens aceptados por paso.
- Edicion de codigo: 448,2 tok/s con 83 % de aceptacion y 3,6 tokens por paso.
- Razonamiento mixto con codigo: 311,3 tok/s con 71 % de aceptacion y 2,2 tokens por paso.
- Recuperacion en contexto largo: 339,8 tok/s en 128K y 320,1 tok/s en 256K; la prueba needle de 549K tokens pasa en 83,1 s sin OOM.
- Tool calling: soporte orientado a esquemas de herramientas, con 95/120 (79,2 %) de tasa de acierto en BFCL v4 y 534,1 tok/s de decodificacion media.
- Funcionamiento on-policy alineado con el modelo objetivo en tool calling y edicion de codigo.
- No dispone de capacidades propias de generacion autonoma, vision ni audio; hereda las del modelo objetivo Qwen4-35B-A3B.

## Casos de uso

- Agentes de programacion multi-herramienta en produccion: el drafter mantiene tasas de aceptacion del 86 % en transcripciones con multiples llamadas a herramientas, por lo que acelera bucles de razonamiento y ejecucion de herramientas sin alterar la precision del tool calling verificado por el modelo objetivo.
- Edicion de codigo asistida en IDE: con 448,2 tok/s y 83 % de aceptacion, resulta adecuado para autocompletado y refactorizacion de bloques, donde la latencia por token es critica para la experiencia interactiva.
- Servicio de atencion al desarrollador con contexto largo: la recuperacion en 128K a 339,8 tok/s permite mantener repositorios o documentacion extensa en el contexto sin degradar el rendimiento de decodificacion.
- Pipelines de CI/CD con agentes de codigo: al integrarse en Basalt mediante dflash2_attach.py sobre un pack .basalt del modelo objetivo, puede desplegarse en el mismo nodo de inferencia que ya sirve Qwen4-35B-A3B, reduciendo el coste por token generado.
- Evaluacion de tool calling en entornos con VRAM limitada: en una RTX 5070 Ti de 16 GB con KV cache int8 y reserva de 192 MiB, el drafter aporta un 33,4 % mas de velocidad de decodificacion en BFCL v4 que el drafter estandar, lo que hace viable servir el modelo objetivo en hardware consumer.
- Analisis de documentos extensos con ventana de 256K a 549K tokens: la prueba needle de 549K superada sin OOM respalda tareas de recuperacion de informacion en corpus muy largos.
- Benchmarking y comparacion de drafters: sirve como referencia para medir el impacto de la destilacion on-policy en tasas de aceptacion y longitud de bloque aceptada frente a merges TIES y drafters publicos.

## Benchmarks y rendimiento

Medido en una NVIDIA RTX 5070 Ti de 16 GB (CUDA 13.5.1, Basalt v0.6.2+QoL-073, KV cache int8, reserva de 192 MiB de VRAM, --spec 8 --suffix-draft 2), con pruebas A/B/A intercaladas y una deriva del 0,00 % en los controles.

| Drafter | Agente multi-herramienta (aceptacion / longitud) | Python Networking | Edicion de codigo | Razonamiento mixto | Contexto 128K | Contexto 256K | Media de 6 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-DFlash2-v1 (este repo) | 407,9 (86 % / 5,1) | 388,9 (73 % / 3,0) | 448,2 (83 % / 3,6) | 311,3 (71 % / 2,2) | 339,8 | 320,1 | 369,4 |
| Merge TIES en 4 vias (baseline warm-start) | 385,0 (78 % / 4,8) | 402,8 | 402,7 | 297,9 | 327,6 | 345,0 | 360,2 |
| dari-ai/Qwen4-35B-A3B-DFlash2-Agent | 383,9 (79 % / 4,8) | 378,9 | 454,6 | 288,5 | 320,8 | 312,4 | 356,5 |
| RadixArk/Qwen4-35B-A3B-Dflash2 (estandar) | 303,5 (62 % / 2,9) | 368,1 | 433,6 | 309,5 | 319,4 | 312,7 | 339,8 |

Resultados adicionales: BFCL v4 (N=120) con 95/120 (79,2 %) de acierto a 534,1 tok/s de decodificacion media, un 33,4 % mas rapido que el drafter estandar RadixArk (400,4 tok/s); prueba needle de 549K tokens superada en 83,1 s con 0 OOM. La media de 6 cargas de trabajo es de 369,4 tok/s, un 8,7 % por encima de RadixArk y un 3,6 % por encima de dari-ai.

## Requisitos de hardware

- VRAM estimada para el drafter: 754 MB en BF16 segun la model card; el repo ocupa 0,8 GB en disco.
- VRAM total del sistema: las mediciones se realizaron en una RTX 5070 Ti de 16 GB con KV cache int8 y 192 MiB de reserva de VRAM para el modelo objetivo Qwen4-35B-A3B.
- GPU recomendadas: RTX 5070 Ti de 16 GB como minimo validado; no se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, validado en una RTX 5070 Ti de 16 GB con cuantizacion int8 del KV cache y pack NVFP4 del modelo objetivo.
- Opciones de despliegue: Basalt (omkardamame/basalt-062-qol-072 o jesdga95/basalt) mediante dflash2_attach.py para acoplar el drafter a un pack .basalt del modelo objetivo; los tags del repositorio mencionan sglang y text-generation-inference, aunque la model card solo documenta el flujo con Basalt.
- Banderas recomendadas para GPU de 16 GB: --kv int8 --max-context 884736 --spec 8 --suffix-draft 2 --vision dynamic --vram-reserve-mib 192.
- Latencia y throughput: 369,4 tok/s de media en 6 tareas, 407,9 tok/s en agentes multi-herramienta, 448,2 tok/s en edicion de codigo, 534,1 tok/s en BFCL v4 y 83,1 s para la prueba needle de 549K tokens.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (media 6 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-v1 | Drafter DFlash 2 | 395.158.784 (754 MB BF16) | No disponible (evaluado hasta 549K con el objetivo) | 369,4 tok/s | other | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash 2 estandar | No disponible | No disponible | 339,8 tok/s | No disponible | Hugging Face |
| dari-ai/Qwen4-35B-A3B-DFlash2-Agent | Drafter DFlash 2 orientado a agentes | No disponible | No disponible | 356,5 tok/s | No disponible | Hugging Face |
| incoai/Qwen4-35B-A3B-DFlash2 | Drafter DFlash 2 | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo objetivo MoE | 35B totales, 3B activos | No disponible | No disponible | Apache-2.0 | Hugging Face |

El compromiso declarado por el autor frente a su baseline de merge TIES en 4 vias es una perdida del 3,4 % en Python boilerplate (388,9 frente a 402,8 tok/s) y del 7,2 % en contexto de 256K (320,1 frente a 345,0 tok/s), a cambio de ganancias del 6,0 % al 11,3 % en agentes, edicion, razonamiento mixto y contexto de 128K.

## Limitaciones y advertencias

- Es un drafter especulativo, no un modelo autonomo: no puede usarse sin Qwen/Qwen4-35B-A3B ni sin el stack de inferencia que lo soporte (Basalt con la seccion dflash2).
- Especializacion estrecha: rinde peor que el baseline TIES en Python boilerplate (-3,4 %) y en contexto de 256K (-7,2 %); en cargas fuera de agentes, tool calling y edicion de codigo su ventaja puede reducirse o desaparecer.
- Dependencia de las taps de estado oculto en las capas [19, 23, 27, 31, 35]: cualquier cambio en el modelo objetivo o en su cuantizacion que altere esas taps puede invalidar la alineacion.
- Licencia "other" sin texto de terminos en la informacion disponible: debe revisarse el archivo de licencia del repositorio antes de uso comercial, aunque el modelo base sea Apache-2.0.
- Los componentes del warm-start provienen de repositorios de terceros (dari-ai, incoai, quant-mind, Blackfrost-AI, RadixArk) con licencias no detalladas en la informacion disponible, lo que anade incertidumbre legal.
- Repositorio sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026: no hay validacion independiente de los resultados publicados.
- Las mediciones se limitan a una unica GPU (RTX 5070 Ti de 16 GB) y a un unico stack (Basalt v0.6.2+QoL-073): no hay datos de rendimiento en A100, H100 ni en otros motores de inferencia.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento del drafter en idiomas distintos del ingles, dado que los datos de entrenamiento descritos son transcripciones de agentes de programacion.
- Riesgo de alucinacion: no aplica al drafter como generador, ya que el modelo objetivo verifica cada token; el riesgo residual es el del propio modelo objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omkardamame/Qwen4-35B-A3B-DFlash2-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter estandar de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Drafter de agentes: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Drafter incoai: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Componente quant-mind: https://huggingface.co/quant-mind/Qwen4-35B-A3B-Dflash2-Uncensored-Agent
- Componente Blackfrost-AI: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Stack Basalt (omkardamame): https://github.com/omkardamame/basalt-062-qol-072
- Stack Basalt (jesdga95): https://github.com/jesdga95/basalt
