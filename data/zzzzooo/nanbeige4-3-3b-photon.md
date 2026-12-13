# Zzzzooo/Nanbeige4.3-3B-PHOTON

## Resumen

Nanbeige4.3-3B-PHOTON es un paquete de optimización y una release de cuantización GGUF personalizada del modelo base Nanbeige/Nanbeige4.3-3B, publicado por el usuario Zzzzooo. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptación orientada al rendimiento en GPUs de consumo de 8 GB (evaluada sobre una NVIDIA GeForce RTX 4060), combinando cuantización sensible a la arquitectura, una matriz de importancia (imatrix) propia y decodificación especulativa.

El proyecto se inspira en el análisis de ancho de banda de memoria del paper PHOTON de Fujitsu (arXiv:2512.20687) y ataca los dos cuellos de botella del modelo base, un Looped Transformer de 2 bucles (22 capas físicas × 2 bucles = 44 capas lógicas): la doble lectura de pesos por token y el coste del KV cache de 44 capas. Mediante verificación en bloque (DFlash2, block_size = 8) y perfiles de ejecución ajustados, el autor reporta aceleraciones de 3,7x a 4,8x sin degradación medible de la distribución objetivo.

El resultado es una familia de GGUF híbridos que protegen las capas de atención en Q6_K y output.weight en Q8_0 mientras comprimen el FFN con imatrix, junto con scripts reproducibles y benchmarks de código (EvalPlus HumanEval/MBPP) ejecutados localmente. Es relevante para desarrolladores que quieran ejecutar un modelo de ~3B con contexto largo en hardware modesto sin renunciar a precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer de 2 bucles (22 capas fisicas × 2 = 44 capas logicas) |
| Parametros totales | 1.421.266 (dato reportado en safetensors del repo); modelo base de ~3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K (perfil ZeroLoss32K); 4K en perfil Photon4K |
| Tipos de cuantizacion | GGUF: hibridos Attn Q6_K + FFN Q5_K / Q4_K, Q5_K_M, output.weight Q8_0, token_embd Q5_K |
| Idiomas soportados | en, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); base original en safetensors |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer de 2 bucles: 22 capas físicas que se recorren dos veces, dando lugar a 44 capas lógicas. Esta estructura implica que cada token decodificado debe leer aproximadamente 3,03 GiB de pesos dos veces (unos 6,06 GiB por token), lo que en una RTX 4060 con 272 GB/s de ancho de banda limita la velocidad a unos 39 t/s. El paquete PHOTON no reentrena el modelo: aplica cuantización GGUF personalizada con una matriz de importancia de 48 chunks (154 tensores) generada sobre un corpus de calibración reservado, usando `--leave-output-tensor` para preservar output.weight en Q8_0.

La innovación principal es la combinación de decodificación especulativa DFlash2 (block_size = 8) con perfiles de ejecución ajustados (`-lm none -np 1 -t 2 --poll 0 -cram 256 -b 1024 -ub 256`) y compresión de contexto local acotada al estilo PHOTON. El autor reporta que la verificación en bloque preserva matemáticamente la distribución objetivo, con KLD = 0.000000, Top-1 = 100.000% y NMSE = 0.000000. No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en inglés, chino y japonés.
- Generación de código, evaluada con EvalPlus HumanEval/HumanEval+ y MBPP/MBPP+.
- Modo thinking con etiquetas think, con presupuestos de tokens configurables (hasta 16384 en la configuración relajada).
- Decodificación especulativa DFlash2 para acelerar la inferencia.
- Perfiles de ejecución predefinidos: Balanced, ZeroLoss32K, FastLight32K, LowVRAM y Photon4K.
- Soporte de contexto largo de hasta 32K en el perfil ZeroLoss32K.
- Ejecución en llama.cpp con cuantización GGUF e imatrix reutilizable.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes multi-step: mencionadas solo a través de la suite Codex CLI Coding Subagent, sin detalle adicional.

## Casos de uso

- Asistencia de código en local: el modelo puede generar funciones completas en Python evaluadas con HumanEval (81,10% en HumanEval+ sin thinking) y ejecutarse en una RTX 4060 de 8 GB, adecuado para entornos de desarrollo sin GPU de datacenter.
- Autocompletado y generación en pipelines de CI/CD: con 187,48 t/s en modo no-thinking y latencia media de 1,74 s por tarea, encaja en flujos que requieren respuestas rápidas y verificables.
- Razonamiento con presupuesto controlado: el modo thinking relajado alcanza 93,29% en HumanEval+ con hasta 16K tokens, útil para tareas que requieren cadena de razonamiento sin renunciar a precisión.
- Despliegue en hardware de consumo: los perfiles LowVRAM y Photon4K reducen VRAM entre un 8% y un 31% y el WorkingSet de RAM del sistema entre un 62% y un 78%, permitiendo ejecución en equipos con 8 GB de VRAM.
- Evaluación reproducible de cuantizaciones: la imatrix de 5,46 MiB y los scripts de `experiments/` permiten reproducir mediciones de KLD, PPL y velocidad para comparar variantes.
- Servicio multilingüe ligero: soporte de inglés, chino y japonés para tareas de generación de texto en aplicaciones que no requieran GPU dedicada.
- Investigación sobre decodificación especulativa: el harness DFlash2 y las métricas de distribución sirven para estudiar el equilibrio entre velocidad y fidelidad en arquitecturas con bucles.

## Benchmarks y rendimiento

Resultados auto-reportados en local sobre RTX 4060 8 GB, perfil ZeroLoss32K, seed=42.

| Benchmark | Modo y muestreo | Tareas | Base pass@1 | EvalPlus+ pass@1 | Tasa no truncada | Velocidad media | Latencia media |
|---|---|---:|---:|---:|---:|---:|---:|
| HumanEval / HumanEval+ | No-thinking (temp=0.0, max=1024) | 164 | 84,15% | 81,10% | 100,0% | 187,48 t/s | 1,74 s |
| HumanEval / HumanEval+ | Thinking limitado (max=3072) | 164 | 75,00% | 73,78% | 76,2% | 106,00 t/s | 16,14 s |
| HumanEval / HumanEval+ | Thinking relajado (max=16384) | 164 | 96,34% | 93,29% | 98,2% | 86,1–106,0 t/s | no disponible |
| MBPP / MBPP+ | No-thinking (temp=0.0, max=1024) | 378 | 79,89% | 67,72% | 100,0% | 148,50 t/s | 1,13 s |
| MBPP / MBPP+ (subconjunto) | No-thinking | 50 | 84,00% | 78,00% | 100,0% | 148,50 t/s | 1,13 s |
| MBPP / MBPP+ (subconjunto) | Thinking (max=12288) | 50 | 92,00% | 86,00% | 96,0% | 87,89 t/s | 27,26 s |

Métricas de cuantización:

| Fichero | Tamano | PPL | KLD | Top-1 | NMSE |
|---|---:|---:|---:|---:|---:|
| Hybrid-AttnQ6-FfnQ5-imatrix | 3.085,2 MiB | 8,9006 | 0,0329 | 94,51% | 0,000052 |
| Q5_K_M-imatrix | 2.966,5 MiB | 8,9045 | 0,0403 | 93,14% | 0,000070 |
| Hybrid-AttnQ6-FfnQ4-imatrix | 2.864,7 MiB | 9,0808 | 0,0759 | 91,67% | 0,000107 |

## Requisitos de hardware

- VRAM estimada: entre 2,8 y 3,1 GiB para los pesos GGUF; el perfil Photon4K reduce VRAM un 8% y el perfil LowVRAM hasta un 31%.
- GPU evaluada: NVIDIA GeForce RTX 4060 8 GB (CUDA 13.5, llama.cpp 1.1.1-dev).
- Cabe en GPUs de consumo de 8 GB; no se especifican otros modelos probados.
- Despliegue mediante llama.cpp; los scripts `start-server.ps1` y `chat.ps1` son para Windows PowerShell.
- Throughput: 142–187 t/s con DFlash2 block_size = 8 (frente a ~39 t/s sin optimización); 187,48 t/s en HumanEval no-thinking.
- Reducción de CPU time del 67% y de carga del bus de memoria GPU de 15 a 18 puntos porcentuales según el autor.
- Opciones de despliegue adicionales (vLLM, TGI, Ollama): no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-PHOTON | ~3B (1.421.266 reportados en safetensors) | hasta 32K | apache-2.0 | GGUF | Optimizado para 8 GB, DFlash2, imatrix |
| Nanbeige4.3-3B (base) | ~3B | no disponible | apache-2.0 | safetensors | Modelo original sin optimizar |
| Nanbeige4.3-3B-GGUF (Q6_K) | ~3B | no disponible | apache-2.0 | GGUF | Punto de partida de la cuantización PHOTON |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Los benchmarks son auto-reportados en local sobre una única GPU (RTX 4060 8 GB) y no han sido verificados de forma independiente.
- El modo thinking limitado a max=3072 presenta una tasa de truncamiento elevada (solo 76,2% no truncado), lo que degrada la precisión aparente.
- El soporte de tool calling y de agentes multi-step no está documentado; la suite Codex CLI es de solo 5 tareas.
- Solo se declaran los idiomas inglés, chino y japonés; el castellano no está soportado explícitamente.
- Riesgo de alucinación inherente a modelos de ~3B, no cuantificado en la información disponible.
- Los scripts de despliegue están orientados a Windows PowerShell, lo que limita su uso directo en Linux.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Nanbeige4.3-3B.
- El dato de parámetros totales (1.421.266) resulta inconsistente con un modelo de ~3B; debe tratarse con cautela.
- La reducción de VRAM y RAM depende de perfiles de ejecución concretos y no se garantiza en otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/Zzzzooo/Nanbeige4.3-3B-PHOTON
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF de partida: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Paper PHOTON (arXiv): https://arxiv.org/abs/2512.20687
