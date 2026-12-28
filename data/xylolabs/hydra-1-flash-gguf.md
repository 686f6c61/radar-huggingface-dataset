# Xylolabs/hydra-1-flash-GGUF

## Resumen

Hydra 1 Flash es un modelo MoE de 321 000 millones de parámetros (288 expertos por capa, 8 activos por token) desarrollado por Perplexity AI y post-entrenado mediante refuerzo asíncrono a gran escala sobre GLM-5.3-Flash para investigación web en modo agente único y multiagente. La versión aquí descrita es la cuantización GGUF publicada por Xylolabs, disponible en doce tamaños distintos (desde IQ1_S de 90,79 GB hasta Q8_0 de 333,58 GB) y con proyector de visión separado para llama.cpp. El modelo es multimodal (image-text-to-text) y su licencia MIT permite uso comercial sin restricciones.

Su relevancia radica en la combinación de un entrenamiento puramente por RL (sin supervisión sobre los mensajes entre agentes) con una arquitectura multiagente coordinada: los pares comparten los mismos pesos de política, ejecutan búsquedas web y código en un sandbox JavaScript y se coordinan de forma asíncrona sobre un tablón de mensajes compartido. El modelo escala de K=1 a K=4 con ganancias de recompensa de 65,5 % a 80,6 % y generaliza zero-shot hasta K=16.

La cuantización de Xylolabs está optimizada con imatrix y ofrece doce niveles cuantizados documentados con métricas objetivas de KL y Top-1 sobre Wikipedia, chat y datos held-out, lo que permite elegir un compromiso concreto entre precisión y memoria en función del hardware disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal (image-text-to-text) |
| Parámetros totales | 321B (según model card: 321B; metadatos Hub: 313 326 811 966) |
| Parámetros activos | 8 expertos de 288 por token |
| Longitud de contexto | Hasta 256K (128K con IQ1_S en 96 GB; 256K en configuraciones de 128 GB o más) |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, Q2_K_XL, IQ3_XXS, Q3_K_XL, IQ4_XS, Q4_K_M, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_0; así como NVFP4, MLX 8/6/4/3-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), FP8-GPTQ (original), NVFP4, MLX |

## Arquitectura y entrenamiento

El modelo parte de GLM-5.3-Flash (321B totales, 288 expertos por capa, 8 activos por token) y se post-entrena mediante RL puro con LoRA de rango 32, CISPO con centrado top-k de puntuaciones, entrenamiento mixto de esfuerzo y modelado crítico de latencia y coste de herramientas. No hay supervisión sobre los mensajes entre agentes: la coordinación emerje del refuerzo. El cómputo total contempló aproximadamente 212B de tokens entrenados sobre 12 000 sandboxes en 1000 GPU NVIDIA GB300 durante unos 5 días.

Los pesos originales se distribuyen en formato FP8-GPTQ fusionado. La cuantización de Xylolabs usa imatrix (importance matrix) y está particionada en ficheros de 45 GB. Se incluyen proyectores de visión independientes: mmproj-Q8_0.gguf (0,62 GB), mmproj-F16.gguf (1,13 GB) y mmproj-BF16.gguf (1,16 GB).

## Capacidades

- Generación de texto y razonamiento en modo single-agent y multi-agent (K=1, K=4, y generalización zero-shot a K=8 y K=16).
- Capacidad multimodal: entrada de imagen y texto (pipeline image-text-to-text).
- Ejecución de búsquedas web y código en un sandbox JavaScript como parte del bucle de razonamiento.
- Coordinación asíncrona entre pares sobre un tablón de mensajes compartido.
- Modos de esfuerzo de razonamiento configurables (low, high, max).
- Uso con agentes de programación y harness/CLI específico (Perplexity hydra).
- Licencia MIT que permite integración y uso comercial.

## Casos de uso

- Investigación web automatizada: el modelo ejecuta búsquedas y síntesis iterativas aprovechando el contexto de hasta 256K tokens y el entrenamiento específico para tareas de research web.
- Investigación legal y financiera de múltiples pasos: validado en Vals AI Legal Research Bench v2 y Finance Agent v2.1 con harnesses externos, adecuado para flujos de retrieval + razonamiento con tool calling.
- Investigación multiagente orquestada: desplegando K=4 pares que se coordinan sobre un tablón compartido para reducir latencia (de 97 a 69,3 minutos modelados) y aumentar la recompensa media de 65,5 % a 80,6 %.
- Agentes de programación con ejecución en sandbox: el modelo invoca herramientas de código y busca resultados en bucles largos, integrándose en pipelines que requieren ejecución aislada.
- Análisis de documentos con imagen y texto combinados: el proyector mmproj permite procesar capturas, gráficos o páginas escaneadas junto a texto en el mismo bucle de conversación.
- Evaluación de agentes de investigación en entornos controlados: el harness y CLI públicos (github.com/perplexityai/hydra) permiten reproducir configuraciones de esfuerzo y tamaño de equipo para benchmarking interno.

## Benchmarks y rendimiento

Métricas de precisión de las cuantizaciones GGUF de Xylolabs (KL y Top-1):

| Cuantización | Tamaño (GB) | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 333,58 | 0,021570 | 0,158246 | 0,022754 | 0,067523 | 95,27 % | 94,34 % |
| Q6_K_XL | 285,60 | 0,020405 | 0,166763 | 0,026734 | 0,071301 | 95,08 % | 94,18 % |
| Q5_K_XL | 235,30 | 0,027597 | 0,180628 | 0,031031 | 0,079752 | 94,47 % | 93,53 % |
| Q4_K_XL | 195,62 | 0,051520 | 0,230511 | 0,043630 | 0,108554 | 92,48 % | 92,38 % |
| Q4_K_M | 189,56 | 0,073946 | 0,304371 | 0,063280 | 0,147199 | 90,88 % | 90,99 % |
| IQ4_XS | 153,68 | 0,117450 | 0,349842 | 0,090612 | 0,185968 | 88,51 % | 89,05 % |
| Q3_K_XL | 144,39 | 0,156545 | 0,386308 | 0,104358 | 0,215737 | 86,75 % | 88,07 % |
| IQ3_XXS | 118,06 | 0,283040 | 0,526847 | 0,175156 | 0,328347 | 82,54 % | 84,99 % |
| Q2_K_XL | 106,43 | 0,377732 | 0,582126 | 0,223489 | 0,394449 | 79,31 % | 82,80 % |
| IQ2_XXS | 99,55 | 0,447519 | 0,608439 | 0,274416 | 0,443458 | 77,14 % | 81,39 % |
| IQ1_M | 95,29 | 0,567680 | 0,717445 | 0,341016 | 0,542047 | 73,91 % | 78,82 % |
| IQ1_S | 90,79 | 0,670937 | 0,777560 | 0,388356 | 0,612284 | 71,22 % | 77,54 % |

Resultados de WANDR reportados en el informe técnico del modelo base: Hydra con K=1 supera a GLM-5.3-Flash en más de 35 puntos porcentuales a esfuerzo equivalente, supera a Claude Sonnet 5.5 y alcanza a Claude Opus 5.5 con menor coste por tarea. En escalado multiagente, K=1 pasa de 65,5 % a 80,6 % con K=4 a esfuerzo high, con latencia modelada reducida de 97 a 69,3 minutos. Evaluaciones independientes de Vals AI en Legal Research Bench v2 y Finance Agent v2.1 muestran fronteras de Pareto precisión-coste frente a GPT-6.2 Sol y modelos de referencia.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM recomendada según la tabla del autor:
  - 96 GB (RTX PRO 6000): IQ1_S (90,8 GB), contexto 128K.
  - 128 GB (DGX Spark): Q2_K_XL (106,4 GB), contexto 256K.
  - 141 GB (H200): IQ3_XXS (118,1 GB), contexto 256K.
  - 180 GB (B200) o Mac Studio de 256 GB: IQ4_XS (153,7 GB), contexto 256K.
  - 288 GB (B300): Q5_K_XL (235,3 GB), contexto 256K.
  - 512 GB (Mac Studio): Q8_0 (333,6 GB), contexto 256K.
- Cada fichero indicado es el de menor Mean KL que cabe junto con su caché KV, el proyector de imagen (~1 GB) y 1 GB de buffers.
- No cabe en GPU de consumo tipo RTX 4090; requiere GPU de centro de datos o Apple Silicon con memoria unificada elevada.
- Despliegue con llama.cpp (b13681 o superior); también hay formatos NVFP4 y MLX para otros runtimes.
- Throughput reportado: con IQ1_S en H200, `-np 1` eleva una única petición de 60 a 85 tokens/s. Sin `-np 1` está pensado para múltiples usuarios.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Hydra 1 Flash (GGUF) | 321B (MoE, 8/288 activos) | hasta 256K | Frontera Pareto WANDR y Vals AI; supera a Claude Sonnet 5.5 en WANDR | MIT | Hugging Face (GGUF, NVFP4, MLX) |
| GLM-5.3-Flash | 321B (MoE, 8/288) | no disponible | Base del modelo; Hydra lo supera en >35 pp en WANDR a esfuerzo equivalente | no disponible | Hugging Face |
| Claude Opus 5.5 | no disponible (propietario) | no disponible | Referencia WANDR; Hydra K=1 lo iguala con menor coste | Propietaria | API |
| GPT-6.2 Sol | no disponible (propietario) | no disponible | Referencia en fronteras Vals AI | Propietaria | API |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; los benchmarks proporcionados (KL, Top-1, WANDR, Vals AI) no miden tasa de alucinación.
- Idiomas soportados no declarados en los metadatos del Hub; no se garantiza cobertura multilingüe fuera de los idiomas de entrenamiento.
- Las cuantizaciones por debajo de 4,5 bpw (marcadas con asterisco en la tabla: IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_XXS, IQ1_M, IQ1_S) degradan notablemente el Mean KL y el Top-1; usar solo cuando la memoria lo exija y validar en la tarea concreta.
- El modelo se ha entrenado para investigación web y agentes; su uso en tareas generales no está evaluado en los resultados publicados.
- El harness de coordinación multiagente requiere el CLI de Perplexity (github.com/perplexityai/hydra) y un sandbox JavaScript; fuera de ese entorno las capacidades multiagente no están garantizadas.
- Licencia MIT: permite uso comercial sin restricción, pero el NOTICE del repo puede contener atribuciones adicionales que conviene revisar.
- Requisitos de memoria muy altos: la cuantización mínima (IQ1_S, 90,8 GB) ya excede cualquier GPU de consumo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Base original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Harness y CLI: https://github.com/perplexityai/hydra
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/hydra-1-flash-gguf/
- NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- MLX 8-bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- MLX 6-bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- MLX 4-bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- MLX 3-bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
