# Zzzzooo/Nanbeige4.3-3B-PHOTON

## Resumen

Nanbeige4.3-3B-PHOTON es un paquete de optimizacion, cuantizacion GGUF personalizada y benchmark controlado sobre el modelo base Nanbeige/Nanbeige4.3-3B, publicado por el usuario Zzzzooo. No es un modelo nuevo: es una release de pesos cuantizados con una matriz de importancia (imatrix) propia de 48 chunks, disenada para preservar la precision del transformer con arquitectura de bucle doble (22 capas fisicas x 2 loops = 44 capas logicas) en GPUs de consumo de 8 GB, evaluada sobre una NVIDIA GeForce RTX 4060 con CUDA 13.5 y llama.cpp 1.1.1-dev.

El proyecto se inspira en el analisis de ancho de banda de memoria del paper de Fujitsu Kozuchi PHOTON (arXiv:2512.20687) y ataca dos cuellos de botella concretos: la doble lectura de pesos por token que impone el bucle doble del modelo base (unos 6,06 GiB/token, que limitan la RTX 4060 a unos 39 t/s) y el coste del KV cache de 44 capas junto con el overhead de host. Mediante decodificacion especulativa en bloque (DFlash2, block_size = 8), cuantizacion hibrida consciente del bucle (atencion en Q6_K, output.weight en Q8_0, FFN en Q5_K o Q4_K con imatrix) y ajustes de runtime, el autor reporta entre 142 y 187 t/s (3,7x a 4,8x) con KLD = 0,000000 y Top-1 = 100,000 % en la verificacion especulativa, ademas de reducciones de VRAM (-8 % a -31 %), RAM de sistema (-62 % a -78 %) y tiempo de CPU (-67 %).

Su relevancia actual es practica: ofrece una via reproducible para ejecutar un modelo de 3B con arquitectura de bucle y contexto largo en hardware consumer, con scripts de despliegue para Windows PowerShell, perfiles prevalidados y un arnes de benchmark completo. El modelo base soporta generacion de texto en ingles, chino y japones y esta orientado a tareas de codigo y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (2 loops, 22 capas fisicas x 2 = 44 capas logicas) |
| Parametros totales | 3B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 128K (perfil LongCtx128K); perfiles validados de 32K, 64K y 128K |
| Tipos de cuantizacion | GGUF: Q6_K, Q5_K_M, Q5_K, Q4_K, Q8_0 (output tensor), imatrix personalizada; KV cache q8_0/q8_0 y draft KV q4_0/q4_0 |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de Looped Transformer con 22 capas fisicas ejecutadas dos veces, lo que equivale a 44 capas logicas y duplica la lectura de pesos por token en decodificacion autoregresiva. Esta release no modifica la arquitectura: cuantiza los pesos del modelo base (partiendo de Nanbeige/Nanbeige4.3-3B-GGUF en Q6_K) con una matriz de importancia de 154 tensores calculada sobre 48 chunks de un corpus de calibracion held-out, usando `--leave-output-tensor` para mantener output.weight en Q8_0. La sensibilidad se trata de forma asimetrica: las capas de atencion del bucle se protegen en Q6_K, el FFN se comprime a Q5_K o Q4_K y token_embd queda en Q5_K.

Sobre esa base se aplican optimizaciones de runtime en llama.cpp: decodificacion especulativa DFlash2 con block_size = 8 para amortizar la doble lectura de pesos, FlashAttention KV nativo en CUDA con cuantizacion q8_0/q8_0 (que evita el fallback lento de conversion a f16 que dispara q8_0/q5_1), compresion sin perdida del KV del draft a q4_0/q4_0 (verificada contra los logits exactos del target), poda del pensamiento de turnos previos con `--no-reasoning-preserve` (que reduce un 69,2 % el crecimiento del contexto en 5 turnos manteniendo el 98,9 % de aciertos de cache LCP) y compresion de contexto local acotada al estilo PHOTON. Los ajustes de servidor validados incluyen `-lm none -np 1 -t 2 --poll 0 -cram 256 -b 1024 -ub 256`.

## Capacidades

- Generacion de texto en ingles, chino y japones.
- Razonamiento con modo de pensamiento (thinking mode), con etiquetas think en la plantilla oficial y flag `preserve_thinking`.
- Generacion de codigo, con evaluacion reportada sobre EvalPlus HumanEval/HumanEval+ y MBPP.
- Flujos agenticos multi-turno y multi-step, con soporte de tool calling segun el modelo base.
- Decodificacion especulativa DFlash2 integrada en llama.cpp para acelerar la inferencia.
- Contexto largo validado hasta 128K con perfiles de runtime especificos (32K, 64K, 128K) y prueba NIAH superada a 30,4K.
- Ejecucion en GPU de 8 GB con cuantizacion hibrida y KV cache cuantizado.
- Perfiles de despliegue listos para usar: Balanced, ZeroLoss32K, LongCtx64K, LongCtx128K, FastLight32K, LowVRAM y Photon4K.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con los perfiles ZeroLoss32K o FastLight32K el modelo cabe en una GPU de 8 GB y genera codigo con tool calling, util para autocompletado y refactorizacion sin enviar codigo a la nube.
- Agentes de codigo multi-turno: la poda de pensamiento previo (`--no-reasoning-preserve`) reduce un 69,2 % el crecimiento del contexto en 5 turnos, lo que permite mantener sesiones agenticas largas con menor consumo de VRAM y menor tiempo total de pared (1,43x mas rapido en la medicion controlada).
- Procesamiento de documentos largos en chino, japones o ingles: los perfiles LongCtx64K y LongCtx128K habilitan resumen, extraccion y preguntas y respuestas sobre documentos extensos, con NIAH superado a 30,4K y FlashAttention KV nativo para evitar el fallback lento.
- Despliegue en portatil o PC de gama media con 8 GB de VRAM: los GGUF hibridos (AttnQ6-FfnQ5 y AttnQ6-FfnQ4) reducen KLD entre un 29 % y un 44 % frente a cuantizaciones estandar Q5_K_M y Q4_K_M, permitiendo servir el modelo con calidad cercana al base.
- Evaluacion y reproduccion de investigacion: el repositorio incluye el arnes `experiments/` con corpus disjuntos de calibracion y evaluacion, scripts de benchmark de HumanEval y MBPP y JSONs crudos, util para validar tecnicas de cuantizacion y decodificacion especulativa.
- Servidor de chat local en Windows: los scripts `start-server.ps1` y `chat.ps1` permiten levantar un servidor llama.cpp con perfiles prevalidados, adecuado para uso personal o prototipado interno.
- Cuantizacion personalizada posterior: la matriz de importancia `nanbeige.imatrix.gguf` (154 tensores, 48 chunks) es reutilizable para generar nuevas cuantizaciones del modelo base con otras combinaciones de bits.

## Benchmarks y rendimiento

Resultados autodeclarados por el autor en evaluacion local sobre RTX 4060 8 GB (Q6_K + DFlash2-Q4_K_M, perfil ZeroLoss32K, seed=42):

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion (base, 1 token) | ~39 t/s (limitada por ancho de banda, 272 GB/s) |
| Velocidad con DFlash2 (block_size = 8) | 142-187 t/s (3,7x-4,8x) |
| KLD de verificacion especulativa | 0,000000 |
| Top-1 de verificacion especulativa | 100,000 % |
| NMSE de verificacion especulativa | 0,000000 |
| Mejora de velocidad con draft KV q4_0/q4_0 | +11,7 % a 30,4K (9,47 -> 10,58 t/s) |
| Ahorro de VRAM con draft KV q4_0/q4_0 | -128 a -206 MiB |
| Reduccion de crecimiento de contexto multi-turno | -69,2 % (+687 vs +2.227 tokens en 5 turnos) |
| Reduccion de tiempo total multi-turno | -29,9 % (1,43x) |
| Aciertos de cache LCP | 98,9 % |

Metricas de calidad de las cuantizaciones (frente al base):

| Fichero | Tamano | PPL | KLD | Top-1 | NMSE (LogProb / Prob) |
|---|---:|---:|---:|---:|---:|
| Hybrid-AttnQ6-FfnQ5-imatrix | 3.085,2 MiB | 8,9006 | 0,0329 (q8/q8) / 0,0390 (q8/q5) | 94,51 % / 93,24 % | 0,000052 / 0,0142 |
| Q5_K_M-imatrix | 2.966,5 MiB | 8,9045 | 0,0403 (q8/q5) / 0,0578 (q5/q5) | 93,14 % / 91,47 % | 0,000070 / 0,0196 |
| Hybrid-AttnQ6-FfnQ4-imatrix | 2.864,7 MiB | 9,0808 | 0,0759 (q8/q8) | 91,67 % | 0,000107 / 0,0293 |

El perfil Q5_K_M-imatrix reporta 160,51 t/s a 32K con DFlash2 y 12/12 de precision en la prueba referida. Los resultados de HumanEval/HumanEval+ y MBPP se mencionan como ejecutados con EvalPlus, pero los valores numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: los ficheros GGUF ocupan entre 2.864,7 MiB y 3.085,2 MiB en disco; con KV cache q8_0/q8_0 y draft KV q4_0/q4_0 el modelo esta disenado para caber en 8 GB de VRAM, con reducciones reportadas del 8 % al 31 % frente a configuraciones no optimizadas.
- GPU recomendadas: evaluado en NVIDIA GeForce RTX 4060 8 GB; las optimizaciones de runtime son agnosticas al hardware, por lo que son aplicables a cualquier GPU con soporte CUDA en llama.cpp. No se han publicado mediciones para A100, H100 u otras GPUs.
- Cabe en GPU consumer: si, en GPUs de 8 GB como la RTX 4060, con los perfiles LowVRAM y Photon4K para escenarios mas ajustados.
- Opciones de despliegue: llama.cpp (formato GGUF nativo) con servidor integrado, scripts `start-server.ps1` y `chat.ps1` para Windows PowerShell. No se menciona soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: 142-187 t/s con DFlash2 en RTX 4060 (frente a ~39 t/s sin especulacion); 160,51 t/s a 32K con el perfil Q5_K_M; 10,58 t/s a 30,4K con draft KV q4_0/q4_0 en el escenario medido.
- RAM de sistema: reduccion reportada del 62 % al 78 % en WorkingSet con los ajustes de runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-PHOTON | 3B (no verificado) | Hasta 128K | GGUF hibrido con imatrix | Apache-2.0 | Paquete de optimizacion y benchmark sobre el base |
| Nanbeige/Nanbeige4.3-3B (base) | 3B (no verificado) | No disponible | Safetensors / GGUF Q6_K | Apache-2.0 | Modelo original sin las optimizaciones de runtime |
| Nanbeige/Nanbeige4.3-3B-GGUF | 3B (no verificado) | No disponible | GGUF Q6_K | Apache-2.0 | Punto de partida de la cuantizacion de esta release |

No se dispone de datos de benchmarks comparativos frente a otros modelos de 3B en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks y metricas de velocidad son autodeclarados por el autor y se han medido en un unico entorno (RTX 4060 8 GB, CUDA 13.5, llama.cpp 1.1.1-dev); no hay validacion independiente.
- El recuento de parametros de 3B procede del nombre del modelo base y no esta verificado; no debe inferirse VRAM a partir de el.
- El soporte multilingue se limita a ingles, chino y japones; no se garantiza calidad en castellano ni en otras lenguas.
- El modelo base puede presentar sesgos y alucinaciones propios de un modelo de 3B; no se han publicado evaluaciones de seguridad ni de sesgo en esta release.
- La licencia Apache-2.0 permite uso comercial, pero las optimizaciones dependen de llama.cpp y de scripts especificos para Windows PowerShell; el soporte en Linux u otros entornos no esta documentado.
- El rendimiento con contexto largo (64K y 128K) depende de perfiles concretos y de la VRAM disponible; fuera de los perfiles validados no hay garantias de precision.
- El uso de decodificacion especulativa DFlash2 requiere el runtime llama.cpp en la version indicada; versiones distintas pueden no soportar las opciones empleadas.
- El repositorio ocupa 9,4 GB, muy por encima del tamano de un unico GGUF, por lo que la descarga completa incluye multiples cuantizaciones, scripts y resultados de benchmark.

## Enlaces

- Hugging Face: https://huggingface.co/Zzzzooo/Nanbeige4.3-3B-PHOTON
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Paper de referencia PHOTON (Fujitsu Kozuchi): arXiv:2512.20687
