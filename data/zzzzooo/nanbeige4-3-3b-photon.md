# Zzzzooo/Nanbeige4.3-3B-PHOTON

## Resumen

Nanbeige4.3-3B-PHOTON es un paquete de optimización, cuantización GGUF personalizada y benchmark controlado sobre el modelo base Nanbeige/Nanbeige4.3-3B, publicado por el usuario Zzzzooo. No se trata de un modelo nuevo entrenado desde cero, sino de una release de artefactos (pesos cuantizados, matriz de importancia y scripts) orientada a exprimir el rendimiento del modelo base en GPUs de consumo con 8 GB de VRAM, concretamente una NVIDIA GeForce RTX 4060. El trabajo se inspira en el análisis de ancho de banda de memoria del paper PHOTON de Fujitsu (arXiv:2512.20687).

El modelo base emplea una arquitectura Looped Transformer de 2 bucles (22 capas físicas × 2 bucles = 44 capas lógicas), lo que provoca que cada token decodificado lea los pesos dos veces. El proyecto ataca dos cuellos de botella: el muro de ancho de banda de memoria (que limita la RTX 4060 a unos 39 t/s) y el coste del KV cache de 44 capas junto con el overhead del host. La solución combina decodificación especulativa por bloques (DFlash2, block_size = 8), cuantización híbrida sensible a la arquitectura y compresión de contexto local de estilo PHOTON.

El resultado declarado es un incremento de velocidad de 3,7x a 4,2x (de 38,68 a 143,63 t/s en generación corta y de 20,92 a 87,97 t/s con contexto de 12,6K) con fidelidad de distribución matemáticamente preservada (KLD = 0,000000, Top-1 = 100 %, NMSE = 0,000000) en la configuración Q6_K, además de reducciones de VRAM del 8 % al 31 %, de RAM del sistema del 62 % al 78 % y de tiempo de CPU del 67 %. La licencia es Apache 2.0 y los idiomas soportados son inglés, chino y japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer de 2 bucles (22 capas fisicas x 2 = 44 capas logicas); cuantizacion GGUF para llama.cpp |
| Parametros totales | 1.421.266 (segun safetensors del repo; el nombre comercial indica 3B, dato no verificado en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (perfiles evaluados); perfil Photon4K con contexto local acotado |
| Tipos de cuantizacion | Q6_K (base), Q5_K_M + imatrix, hibrida Attention Q6_K / FFN Q5_K, hibrida Attention Q6_K / FFN Q4_K, output.weight en Q8_0, token_embd en Q5_K |
| Idiomas soportados | en, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); imatrix GGUF de 154 tensores |
| Tamano de los artefactos | 2.864,7 MiB a 3.085,2 MiB segun variante |
| Decodificacion especulativa | DFlash2, block_size = 8 |
| Modelo base | Nanbeige/Nanbeige4.3-3B (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B utiliza una arquitectura Looped Transformer de dos bucles: 22 capas físicas que se ejecutan dos veces, dando lugar a 44 capas lógicas efectivas. Esta recurrencia mejora la relación parámetros/capacidad, pero duplica la lectura de pesos por token en decodificación autoregresiva, lo que constituye el denominado muro de ancho de banda de memoria. En la RTX 4060 (272 GB/s) esto implica transmitir aproximadamente 6,06 GiB por token y limita el throughput a unos 39 t/s.

Esta release no entrena el modelo, sino que aplica técnicas de optimización de inferencia. Por un lado, una cuantización híbrida sensible a la arquitectura que protege las capas de atención del bucle a Q6_K y la capa output.weight a Q8_0, mientras comprime las FFN con una matriz de importancia (imatrix) calculada sobre 48 fragmentos de calibración reservados. Por otro, la decodificación especulativa DFlash2 con block_size = 8, que amortiza cada lectura de pesos de los dos bucles entre verificaciones en paralelo por bloques, preservando matemáticamente la distribución objetivo. Se complementa con optimizaciones de runtime en llama.cpp (-lm none, -np 1, -t 2, --poll 0, -cram 256, -b 1024, -ub 256) y compresión de contexto local acotado de estilo PHOTON. No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés, chino y japonés.
- Razonamiento y generación de código heredados del modelo base (no se detallan capacidades específicas en la información disponible).
- Inferencia acelerada mediante decodificación especulativa DFlash2 con preservación de distribución.
- Cuantización reutilizable: la matriz nanbeige.imatrix.gguf permite generar nuevas variantes GGUF personalizadas.
- Perfiles de despliegue preconfigurados: Balanced, ZeroLoss32K, FastLight32K, LowVRAM y Photon4K.
- Soporte de contexto largo de hasta 32K tokens en las configuraciones evaluadas.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Despliegue en GPU de consumo de 8 GB: el perfil LowVRAM y la cuantización híbrida Q4 permiten ejecutar un modelo de 3B con contexto de 32K en una RTX 4060, reduciendo la VRAM hasta 5.032 MiB en la configuración Q5_K_M.
- Servicio de chat interactivo de baja latencia: con DFlash2 y Q5_K_M se alcanzan 160,51 t/s en generación corta, adecuado para asistentes conversacionales que requieren respuestas casi instantáneas.
- Procesamiento de documentos largos: el perfil ZeroLoss32K mantiene fidelidad total (KLD = 0) con 32K de contexto, útil para resumen y análisis de textos extensos sin degradación.
- Generación de código en pipelines locales: el modelo base soporta generación de código y esta release permite integrarlo en entornos de desarrollo con hardware modesto, manteniendo precisión Top-1 del 100 % en la variante Q6_K.
- Prototipado e investigación en optimización de inferencia: los scripts y el harness experimental permiten reproducir los benchmarks controlados y validar técnicas de cuantización o decodificación especulativa sobre arquitecturas Looped Transformer.
- Cuantización personalizada: la imatrix incluida sirve como base para generar nuevas variantes GGUF adaptadas a otros presupuestos de memoria o requisitos de precisión.
- Evaluación comparativa de configuraciones: los perfiles permiten medir el compromiso entre precisión (KLD, Top-1, NMSE), velocidad y consumo de memoria antes de fijar una configuración de producción.

## Benchmarks y rendimiento

Resultados del benchmark controlado en RTX 4060 8 GB, llama.cpp 1.1.1-dev, temp = 0,0, seed = 42:

| Config | Setup | Ctx | Tareas (12) | PPL | KLD | Top-1 | tg corto (t/s) | tg 12,6K (t/s) | Wall time (s) | VRAM (MiB) | RAM WS (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C0_Baseline | Q6_K por defecto | 32K | 11/12 | 8,904 | 0,0000 | 100,0 % | 38,68 | 20,92 | 85,54 | 5.921 | 3.848 |
| C1_ZeroLoss_Opt | Q6_K + runtime opt | 32K | 12/12 | 8,904 | 0,0000 | 100,0 % | 38,61 | 20,37 | 81,98 | 5.872 | 1.247 |
| C4_HybridQ5 | HybridQ5 q8/q5 | 32K | 12/12 | 8,901 | 0,0390 | 93,2 % | 42,50 | 21,31 | 77,53 | 5.590 | 1.072 |
| C5_Q5KM | Q5_K_M q5/q5 | 32K | 11/12 | 8,905 | 0,0578 | 91,5 % | 44,16 | 20,80 | 79,70 | 5.032 | 1.020 |
| C6_HybridQ4 | HybridQ4 q8/q8 | 32K | 12/12 | 9,257 | 0,0759 | 91,7 % | 46,96 | 28,31 | 71,47 | 5.810 | 1.070 |
| P1_NgramMod | Q6_K + ngram-mod | 32K | 12/12 | 8,904 | 0,0000 | 100,0 % | 38,43 | 20,50 | 81,84 | 5.872 | 1.263 |
| P2_DFlash2_Q6K | Q6_K + DFlash2 | 32K | 12/12 | 8,904 | 0,0000 | 100,0 % | 143,63 (3,71x) | 87,97 (4,20x) | 34,36 | 6.980 | 1.487 |
| P4_DFlash2_Q5KM | Q5_K_M + DFlash2 | 32K | 12/12 | 8,905 | 0,0578 | 91,5 % | 160,51 (4,15x) | 85,54 (4,09x) | 33,82 | 6.140 | 1.312 |

Métricas de fidelidad de las cuantizaciones respecto al base Q6_K:

| Archivo | Tamano | PPL | KLD | Top-1 | NMSE (LogProb / Prob) |
|---|---:|---:|---:|---:|---:|
| Hybrid-AttnQ6-FfnQ5-imatrix | 3.085,2 MiB | 8,9006 | 0,0329 / 0,0390 | 94,51 % / 93,24 % | 0,000052 / 0,0142 |
| Q5_K_M-imatrix | 2.966,5 MiB | 8,9045 | 0,0403 / 0,0578 | 93,14 % / 91,47 % | 0,000070 / 0,0196 |
| Hybrid-AttnQ6-FfnQ4-imatrix | 2.864,7 MiB | 9,0808 | 0,0759 | 91,67 % | 0,000107 / 0,0293 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 5.032 MiB (Q5_K_M sin draft) y 6.980 MiB (Q6_K con DFlash2) en contexto de 32K; los perfiles Photon4K y LowVRAM reducen el consumo adicionalmente.
- GPU de referencia evaluada: NVIDIA GeForce RTX 4060 8 GB (272 GB/s), CUDA 13.5.
- Cabe en GPUs de consumo con 8 GB de VRAM; el perfil LowVRAM está pensado para ese límite.
- GPU recomendadas: RTX 4060 8 GB (validada); GPUs con más VRAM o mayor ancho de banda escalarán el throughput proporcionalmente.
- Despliegue: llama.cpp (versión 1.1.1-dev evaluada), con scripts start-server.ps1 y chat.ps1 para Windows PowerShell.
- Throughput medido: 38,68 t/s (Q6_K sin DFlash2) hasta 160,51 t/s (Q5_K_M + DFlash2) en generación corta; 20,92 a 87,97 t/s con contexto de 12,6K.
- Reducción de RAM del sistema: de 3.848 MiB (baseline) a 1.020–1.487 MiB según configuración.
- Tiempo de CPU: de 123,5 s (baseline) a 39,3–39,7 s con DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput (RTX 4060) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Nanbeige4.3-3B-PHOTON (Q6_K + DFlash2) | ~3B (nominal) | 32K | 143,63 t/s corto / 87,97 t/s 12,6K | Apache 2.0 | Hugging Face (Zzzzooo) |
| Nanbeige4.3-3B (base, Q6_K por defecto) | ~3B (nominal) | 32K | 38,68 t/s corto / 20,92 t/s 12,6K | Apache 2.0 | Hugging Face (Nanbeige) |
| Nanbeige4.3-3B-GGUF (Q5_K_M estandar) | ~3B (nominal) | 32K | no disponible | Apache 2.0 | Hugging Face (Nanbeige) |

La comparación con alternativas de otros fabricantes del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks se han realizado exclusivamente en una RTX 4060 8 GB con llama.cpp 1.1.1-dev; el rendimiento en otras GPUs, versiones de llama.cpp o backends no está verificado.
- La decodificación DFlash2 incrementa la VRAM hasta 6.980 MiB en Q6_K, lo que puede exceder el presupuesto en GPUs de 8 GB con otros procesos activos.
- Las cuantizaciones Q5_K_M y Q4 introducen degradación medible (KLD de 0,0578 y 0,0759; Top-1 de 91,5 % y 91,7 %), por lo que no son adecuadas si se requiere fidelidad total.
- El dato de parámetros totales del repo (1.421.266) no coincide con la denominación comercial de 3B; conviene verificar la cifra real antes de dimensionar el despliegue.
- El modelo base solo soporta inglés, chino y japonés; no hay cobertura documentada de castellano.
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Nanbeige4.3-3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación de la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Zzzzooo/Nanbeige4.3-3B-PHOTON
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Paper PHOTON (Fujitsu): arXiv:2512.20687
