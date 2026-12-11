# Nhckdvrl/cvis-ablate

## Resumen

C-VIS ablation checkpoints (cvis_ablate) es un repositorio de pesos publicado por el usuario Nhckdvrl que recoge los resultados de un estudio de ablacion sobre el metodo C-VIS (curriculum visual para razonamiento multimodal). Cada carpeta del repositorio contiene un fine-tune completo de Qwen3.5-9B tras 160 pasos del optimizador GRPO, entrenado con la libreria ms-swift. No se trata de un modelo unico, sino de una coleccion de 20 checkpoints organizados en cinco experimentos y cuatro rondas por experimento.

El objetivo del repositorio es documentar el efecto de distintas estrategias de curriculum y filtrado de datos sobre el rendimiento en razonamiento matematico y multimodal. Los checkpoints se evaluan sobre tres benchmarks: MathVision (304 ejemplos), MathVista (1000 ejemplos) y MMMU (900 ejemplos), con muestreo a temperatura 0.7. Los resultados se presentan como porcentaje de acierto por ronda y experimento.

El modelo base es Qwen3.5-9B, un transformer denso de aproximadamente 9 mil millones de parametros con capacidades multimodales. El repositorio tiene un tamano de 752,8 GB, coherente con almacenar 20 copias completas de los pesos en safetensors. La licencia no esta declarada en la informacion disponible, lo que supone una advertencia importante para cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-9B) |
| Parametros totales | aproximadamente 9 mil millones (modelo base Qwen3.5-9B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (shards), con config, tokenizer, processor, chat template y trainer_state.json |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso multimodal. Sobre esa base se aplica un fine-tune completo (no LoRA) con GRPO (Group Relative Policy Optimization) durante 160 pasos del optimizador por ronda, usando ms-swift como framework de entrenamiento. Cada checkpoint corresponde a una ronda terminada de un experimento de curriculum concreto.

Los cinco experimentos de ablacion son: `a4_fixed_images` (pool de imagenes fijo), `c1_no_history` (curriculum sin historial), `c2_uniform_difficulty` (curriculum de dificultad uniforme), `c3_uniform_category` (curriculum de categoria uniforme) y `c4_no_difficulty_filter` (sin filtro de dificultad). Cada experimento tiene cuatro rondas. El repositorio no incluye estados del optimizador, solo los pesos finales de cada ronda junto con el historial de entrenamiento en `trainer_state.json`. No se detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados.

## Capacidades

- Razonamiento matematico multimodal: los checkpoints se evaluan especificamente en MathVision, MathVista y MMMU, lo que indica entrenamiento orientado a problemas matematicos con entrada visual.
- Procesamiento de vision y texto: el repositorio incluye processor y chat template, coherente con un modelo multimodal que acepta imagenes y texto.
- Razonamiento multi-paso: el uso de GRPO sugiere optimizacion sobre cadenas de razonamiento, aunque la model card no lo detalla explicitamente.
- Generacion de texto: heredada del modelo base Qwen3.5-9B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en curriculum learning para RL: el repositorio permite reproducir y comparar cinco estrategias de curriculum (sin historial, dificultad uniforme, categoria uniforme, sin filtro de dificultad, imagenes fijas) sobre el mismo modelo base, lo que facilita analisis controlados del efecto de cada estrategia.
- Estudio de ablacion de datos multimodales: util para investigadores que quieran aislar el impacto del filtrado por dificultad en el rendimiento de razonamiento matematico visual, comparando `c4_no_difficulty_filter` frente a `c2_uniform_difficulty`.
- Evaluacion de estabilidad entre rondas: al publicar cuatro rondas por experimento, permite analizar la varianza del rendimiento a lo largo del entrenamiento y detectar sobreajuste o degradacion (por ejemplo, la caida de `c1_no_history` de 54,28% a 50,33% en MathVision entre las rondas 3 y 4).
- Baseline para nuevas tecnicas de RL multimodal: los checkpoints sirven como punto de partida o comparacion para propuestas de GRPO con vision, dado que cubren un rango de configuraciones de curriculum.
- Analisis de trade-off entre benchmarks: los datos permiten estudiar si mejorar MathVision degrada MMMU o MathVista, util para disenar funciones de recompensa en RL.
- Reproduccion de pipelines con ms-swift: el repositorio documenta el flujo de entrenamiento (GRPO, 160 pasos, fine-tune completo) y puede servir como referencia practica para montar experimentos similares con la misma herramienta.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentaje de acierto, temperatura 0.7). Se muestran las cuatro rondas por experimento.

| Experimento | Ronda | MathVision | MathVista | MMMU |
|---|---|---|---|---|
| a4_fixed_images | 1 | 50,66% | 81,80% | 68,67% |
| a4_fixed_images | 2 | 51,64% | 82,60% | 68,44% |
| a4_fixed_images | 3 | 53,95% | 82,80% | 68,22% |
| a4_fixed_images | 4 | 52,30% | 82,90% | 68,56% |
| c1_no_history | 1 | 53,29% | 82,60% | 69,22% |
| c1_no_history | 2 | 53,29% | 82,40% | 69,00% |
| c1_no_history | 3 | 54,28% | 83,20% | 70,11% |
| c1_no_history | 4 | 50,33% | 82,80% | 70,89% |
| c2_uniform_difficulty | 1 | 52,63% | 81,80% | 70,33% |
| c2_uniform_difficulty | 2 | 54,61% | 83,20% | 71,44% |
| c2_uniform_difficulty | 3 | 54,61% | 82,90% | 69,00% |
| c2_uniform_difficulty | 4 | 51,97% | 82,50% | 69,78% |
| c3_uniform_category | 1 | 53,29% | 83,70% | 70,11% |
| c3_uniform_category | 2 | 53,95% | 81,80% | 70,67% |
| c3_uniform_category | 3 | 53,95% | 82,80% | 69,78% |
| c3_uniform_category | 4 | 54,61% | 83,40% | 71,44% |
| c4_no_difficulty_filter | 1 | 54,93% | 82,00% | 69,78% |
| c4_no_difficulty_filter | 2 | 56,25% | 82,10% | 69,00% |
| c4_no_difficulty_filter | 3 | 55,59% | 83,20% | 70,00% |
| c4_no_difficulty_filter | 4 | 57,57% | 82,30% | 70,11% |

El mejor resultado en MathVision corresponde a `c4_no_difficulty_filter/round_4` (57,57%). En MathVista el maximo es 83,70% (`c3_uniform_category/round_1`) y en MMMU el maximo es 71,44% (`c2_uniform_difficulty/round_2` y `c3_uniform_category/round_4`). No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 9 mil millones de parametros en precision completa (fp16/bf16), se necesitan del orden de 18-20 GB solo para los pesos, mas memoria para el procesador visual y el KV cache. En cuantizacion de 8 bits el requisito baja a unos 10-11 GB; en 4 bits, a unos 6-7 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia en precision completa con contexto largo; L40S o RTX 6000 Ada para despliegues de produccion en fp16.
- GPU de consumo: cabe en RTX 4090 (24 GB) en fp16 con contexto moderado, y en RTX 3090/4080 en cuantizacion de 8 o 4 bits. En GPUs de 16 GB o menos sera necesario cuantizar.
- Opciones de despliegue: transformers (carga por subcarpeta con `from_pretrained`), vLLM y TGI para servido de alto rendimiento, llama.cpp/Ollama si se generan versiones GGUF (no incluidas en el repositorio). El repositorio esta etiquetado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MathVision | MathVista | MMMU | Licencia |
|---|---|---|---|---|---|---|
| C-VIS ablation (c4/round_4) | aprox. 9B | no disponible | 57,57% | 82,30% | 70,11% | no disponible |
| Qwen3.5-9B (base) | aprox. 9B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo base Qwen3.5-9B ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del repositorio ni la del modelo base, lo que impide determinar si el uso comercial esta permitido. Es imprescindible contactar con el autor o consultar la licencia de Qwen3.5-9B antes de cualquier despliegue en produccion.
- Repositorio de investigacion, no de produccion: los checkpoints son resultados intermedios de un estudio de ablacion (cuatro rondas por experimento), sin garantia de ser la version optima ni de estar alineados para uso general.
- Varianza entre rondas: los resultados fluctuan de forma notable entre rondas del mismo experimento (por ejemplo, `c1_no_history` cae de 54,28% a 50,33% en MathVision entre las rondas 3 y 4), lo que indica inestabilidad del entrenamiento y riesgo de sobreajuste.
- Sesgos conocidos: no documentados en la model card; al heredar el modelo base Qwen3.5-9B, arrastra los sesgos de sus datos de preentrenamiento, no evaluados aqui.
- Riesgo de alucinacion: no cuantificado; el fine-tune con GRPO sobre tareas matematicas puede incrementar la confianza en razonamientos incorrectos si la recompensa no penaliza adecuadamente los errores.
- Limitaciones de contexto e idioma: no disponibles. La model card no detalla la ventana de contexto efectiva ni los idiomas cubiertos.
- Idiomas: no se especifica que idiomas soporta el fine-tune; el entrenamiento parece centrado en benchmarks en ingles.
- Ausencia de estados del optimizador: el repositorio no permite reanudar el entrenamiento desde estos checkpoints, solo inferencia o evaluacion.
- Tamano del repositorio: 752,8 GB, lo que dificulta su descarga y almacenamiento; conviene descargar solo la subcarpeta de la ronda de interes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Nhckdvrl/cvis-ablate
- Modelo base Qwen3.5-9B: no disponible en la informacion proporcionada
- Paper de C-VIS: no disponible en la informacion proporcionada
- Repositorio de ms-swift: no disponible en la informacion proporcionada
- Documentacion de GRPO: no disponible en la informacion proporcionada
- Demos o blogs adicionales: no disponibles en la informacion proporcionada
