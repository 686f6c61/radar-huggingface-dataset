# Zzzzooo/Nanbeige4.3-3B-PHOTON

## Resumen

Nanbeige4.3-3B-PHOTON es una release de cuantización GGUF personalizada del modelo Nanbeige/Nanbeige4.3-3B, publicada por el usuario Zzzzooo en Hugging Face. Se trata de un paquete de optimización orientado a GPU de consumo de 8 GB, evaluado sobre una NVIDIA GeForce RTX 4060 8 GB con llama.cpp, en el que se combinan cuantizaciones sensibles a la sensibilidad de cada capa (imatrix propia de 48 chunks), compresión del KV cache, decodificación especulativa DFlash2 y perfiles de ejecución ajustados.

El modelo base emplea una arquitectura Looped Transformer: 22 capas físicas ejecutadas en 2 bucles, lo que equivale a 44 capas lógicas. Esa doble lectura de pesos por token (aproximadamente 6,06 GiB/token) es el principal cuello de botella sobre GPUs con ancho de banda moderado, como la RTX 4060 (272 GB/s), que queda limitada a unos 39 t/s en decodificación single-token. PHOTON ataca ese problema mediante verificación especulativa en bloque (block_size 8), logrando 142-187 t/s (3,7x-4,8x) sin degradación de la distribución objetivo (KLD 0,000000, Top-1 100,000 %, NMSE 0,000000).

Es relevante ahora porque demuestra que un modelo de arquitectura no convencional puede ejecutarse en hardware de consumo con anchos de banda limitados sin perder calidad, ofreciendo además un harness de benchmarks reproducible y scripts listos para usar en Windows PowerShell. El autor declara soporte para inglés, chino y japonés, y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer: 22 capas fisicas x 2 bucles = 44 capas logicas |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K, 64K y 128K segun perfil (ZeroLoss32K, LongCtx64K, LongCtx128K) |
| Tipos de cuantizacion | GGUF: Q5_K_M + imatrix, Hybryd Attn Q6_K / FFN Q5_K, Hybrid Attn Q6_K / FFN Q4_K; output.weight en Q8_0; KV cache q8_0/q8_0; draft KV q4_0/q4_0 |
| Idiomas soportados | en, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B utiliza una arquitectura Looped Transformer en la que un mismo conjunto de 22 capas físicas se aplica dos veces sobre la secuencia, dando 44 capas lógicas efectivas. Esta recurrencia de pesos implica que cada token decodificado lee los pesos aproximadamente dos veces (alrededor de 3,03 GiB por pasada, unos 6,06 GiB por token), lo que convierte la decodificación en un problema dominado por el ancho de memoria. Esta release no modifica los pesos del modelo base, sino que optimiza la forma de servirlos.

Las cuantizaciones se generaron a partir de Nanbeige/Nanbeige4.3-3B-GGUF en Q6_K mediante una importance matrix propia de 48 chunks de calibración (imatrix/nanbeige.imatrix.dat, 154 tensores) con --leave-output-tensor, lo que mantiene output.weight en Q8_0. Las variantes híbridas protegen las capas de atención del bucle en Q6_K mientras comprimen la FFN a Q5_K o Q4_K. El proyecto se inspira en el análisis de ancho de memoria del paper Kozuchi PHOTON (arXiv:2512.20687). La decodificación especulativa DFlash2 (block_size 8) verifica bloques en paralelo contra los logits exactos del modelo objetivo, de modo que la distribución final se conserva matemáticamente. No se detalla en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF o DPO).

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y japonés.
- Razonamiento con modo de pensamiento: el perfil de plantilla oficial incluye el flag preserve_thinking y esta release incorpora --no-reasoning-preserve para podar el razonamiento de turnos anteriores.
- Generación de código, con benchmarks propios de HumanEval y MBPP mediante el runner oficial de EvalPlus.
- Flujos agenticos de programación multi-paso: el autor reporta evaluaciones en un workflow agentico de 5 turnos.
- Contexto largo: perfiles validados de 32K, 64K y 128K, con pruebas NIAH a 30,4K.
- Decodificación especulativa degradada con preservación de la distribución objetivo (KLD 0,000000).
- Compresión del KV cache con cuantización q8_0 en K y V bajo FlashAttention en CUDA, más compresión del KV del draft en q4_0/q4_0.
- No se mencionan capacidades de visión, audio ni multimodalidad, y no se explicita soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Programación asistida en local sobre GPU de consumo: con los perfiles de 32K y la cuantización Q5_K_M-imatrix el autor reporta 160,51 t/s con DFlash2 y 12/12 de precisión en evaluación, lo que permite completar código y sugerencias en un portátil o sobremesa con RTX 4060 8 GB.
- Pipelines agenticos de refactorización multi-turno: la opción --no-reasoning-preserve reduce el crecimiento de contexto un 69,2 % (+687 frente a +2.227 tokens en 5 turnos) y el tiempo total un 29,9 %, lo que hace viable mantener sesiones largas de agente sin saturar la VRAM.
- Asistencia conversacional en contexto largo (32K-128K): los perfiles LongCtx64K y LongCtx128K permiten resumir documentos extensos o mantener hilos de soporte con historial amplio, manteniendo la calidad mediante cuantizaciones sensibles a atención en Q6_K.
- Evaluación comparativa de cuantizaciones en producción: el repositorio incluye un harness reproducible (run_experiment.py, eval_dist_metrics.py, run_final_suite.py) que permite reproducir las métricas de KLD, PPL, Top-1 y NMSE antes de fijar una cuantización para despliegue.
- Despliegue de bajo consumo de RAM de host: el autor reporta reducciones del WorkingSet de RAM del sistema entre el 62 % y el 78 % y de tiempo de CPU del 67 %, útil en equipos con 16 GB de RAM donde el proceso de llama.cpp compite con otros servicios.
- Inferencia multilingüe en inglés, chino y japonés con una única GPU de 8 GB, por ejemplo para traducción o atención al cliente en comercios con esos mercados.
- Servidor local HTTP compatible con endpoints: la etiqueta endpoints_compatible y start-server.ps1 permiten exponer el modelo como API local sin infraestructura adicional.

## Benchmarks y rendimiento

Métricas de calidad de las cuantizaciones incluidas (el autor las reporta frente al modelo base):

| Variante GGUF | Tamano | PPL | KLD (q8/q8) | Top-1 | NMSE (LogProb / Prob) |
|---|---:|---:|---:|---:|---:|
| Hybrid-AttnQ6-FfnQ5-imatrix | 3.085,2 MiB | 8,9006 | 0,0329 | 94,51 % / 93,24 % | 0,000052 / 0,0142 |
| Q5_K_M-imatrix | 2.966,5 MiB | 8,9045 | 0,0403 (q8/q5) | 93,14 % / 91,47 % | 0,000070 / 0,0196 |
| Hybrid-AttnQ6-FfnQ4-imatrix | 2.864,7 MiB | 9,0808 | 0,0759 | 91,67 % | 0,000107 / 0,0293 |

Métricas de decodificación especulativa DFlash2 (block_size = 8) frente a decodificación single-token:

| Métrica | Valor |
|---|---|
| Velocidad single-token (RTX 4060) | ~39 t/s |
| Velocidad con DFlash2 | 142-187 t/s (3,7x-4,8x) |
| KLD vs. objetivo | 0,000000 |
| Top-1 | 100,000 % |
| NMSE | 0,000000 |
| Decode con draft KV q4_0 a 30,4K | +11,7 % (9,47 -> 10,58 t/s) |
| PPL con KV FlashAttention q8_0/q8_0 | 8,750 (KLD 0,015, Top-1 96,8 %) |
| Perfil ZeroLoss32K (Q6_K + DFlash2-Q4_K_M) | 12/12 de precisión, 160,51 t/s |

No se han publicado en la información disponible resultados numéricos de MMLU, GSM8K ni de HumanEval/MBPP individuales, aunque el repositorio sí incluye los JSON brutos de HumanEval, MBPP y un benchmark agentico (codex_subagent_results.json) dentro de experiments/benchmarks/.

## Requisitos de hardware

- GPU objetivo: NVIDIA GeForce RTX 4060 8 GB, con CUDA 13.5 y llama.cpp 1.1.1-dev. El autor valida siete perfiles específicamente sobre esa tarjeta.
- Pesos en VRAM: las cuantizaciones ocupan entre 2.864,7 MiB y 3.085,2 MiB en disco, por lo que caben holgadamente en 8 GB dejando espacio para KV cache de contexto largo.
- Reducción de VRAM reportada: entre -8 % y -31 % según perfil, además de -128 a -206 MiB adicionales al pasar el draft KV de q8_0 a q4_0.
- Cabe en GPUs de consumo de 8 GB (RTX 4060, RTX 3060 Ti, RTX 4070); no se han publicado requisitos verificados para A100, H100 o GPUs de gama inferior.
- Opciones de despliegue: llama.cpp, incluido el servidor HTTP local abierto por start-server.ps1 (endpoints_compatible). No se menciona compatibilidad directa con vLLM, TGI ni Ollama en la información disponible.
- Ajustes de rendimiento del autor: -lm none -np 1 -t 2 --poll 0 -cram 256 -b 1024 -ub 256, junto con FlashAttention KV en q8_0/q8_0.
- Throughput estimado: 142-187 t/s con DFlash2 en decodificación de bloques; 160,51 t/s en el perfil ZeroLoss32K; 10,58 t/s en decodificación de 30,4K con draft KV comprimido.
- Reducción de RAM de sistema del 62 % al 78 % y de tiempo de CPU del 67 % frente a la configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-PHOTON | 4,17 B | 32K / 64K / 128K por perfil | Apache 2.0 | Cuantizaciones GGUF imatrix propias, DFlash2, KV cache optimizado, perfiles para 8 GB |
| Nanbeige/Nanbeige4.3-3B | 4,17 B | configuracion del modelo base | Apache 2.0 (heredada) | Pesos originales sin las optimizaciones de inferencia |
| Nanbeige/Nanbeige4.3-3B-GGUF | 4,17 B | igual que el base | Apache 2.0 | Cuantizaciones estandar; el autor reporta -29 % KLD en la variante híbrida Q6 dentro de PHOTON frente a Q5_K_M estandar |

No se han identificado en la información disponible modelos de terceros equivalentes en la misma categoría (Looped Transformer de ~4 B cuantizado para 8 GB) para comparar rendimiento de referencia.

## Limitaciones y advertencias

- Todos los benchmarks son auto-reportados por el autor en un único entorno (RTX 4060 8 GB, CUDA 13.5, llama.cpp 1.1.1-dev); no consta replicación externa independiente.
- El autor declara soporte solo para inglés, chino y japonés; no se ha validado el rendimiento en castellano ni otros idiomas.
- Al ser una cuantización GGUF, los pesos no son exactamente los del modelo base: la variante con FFN en Q4_K sube la PPL a 9,0808 y baja el Top-1 al 91,67 %, lo que implica degradación medible fuera de la configuración de referencia.
- La compresión del KV cache y del draft KV es específica de llama.cpp y se apoya en FlashAttention en CUDA; en backends alternativos (vLLM, TGI) no se ha validado y podría no ser trasladable.
- Los scripts de lanzamiento incluidos son de PowerShell para Windows; no se mencionan equivalentes para Linux.
- No se documentan sesgos conocidos del modelo base ni evaluaciones de alucinación; conviene tratarlos como no disponibles.
- Las etiquetas de razonamiento del modelo y la poda con --no-reasoning-preserve pueden afectar a la continuidad del razonamiento en conversaciones largas si no se revisa la plantilla oficial.
- El tamaño del repositorio (9,4 GB) incluye artefactos de experimentación y benchmarks, no solo los pesos GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/Zzzzooo/Nanbeige4.3-3B-PHOTON
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Paper de referencia citado (Kozuchi PHOTON): arXiv:2512.20687
- Repositorio del proyecto y scripts: incluidos en el propio repositorio de Hugging Face (start-server.ps1, chat.ps1, experiments/)
