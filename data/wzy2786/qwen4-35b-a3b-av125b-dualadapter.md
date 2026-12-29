# wzy2786/Qwen4-35B-A3B-AV125B-DualAdapter

## Resumen

Qwen4-35B-A3B-AV125B-DualAdapter (también denominado AV125P02) es un adaptador residual de tipo plugin desarrollado por el usuario wzy2786 que trasplanta parte del conocimiento de un modelo de 125B (Agent-Venus-125BA6B) a un MoE de 35B (Qwen4-35B-A3B) sin modificar los pesos base. El mecanismo consiste en conectar la tabla PLE de n-gramas en BF16 de 95,43 GiB del modelo grande mediante un plugin residual sin estado de 89,7M de parámetros aplicado en dos puntos (capas L1 y L14).

El resultado publicado por el autor es una reducción de la perplejidad en conjuntos held-out del 15,93% (20,46% en chino, 18,30% en inglés, 3,88% en código) y una mejora de +15 puntos porcentuales en recuperación de entidades raras en inglés, manteniendo paridad exacta en C-Eval (88,83%). El adaptador ocupa 183,66 MiB en disco y añade 198,9 MiB de VRAM, por lo que se puede servir junto a pesos NVFP4 en una única RTX 5060 Ti de 16 GB con contexto KV de 262K en INT8.

Es relevante porque propone una técnica de transferencia de conocimiento entre modelos de distinta escala con coste de memoria mínimo y base congelada al 100%, publicada bajo licencia MIT con pesos en safetensors y un binario propietario Basalt. El repositorio lleva apenas dos días publicado y acumula 103 descargas y 3 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual sin estado en dos puntos (L1 + L14) sobre un MoE de base (Qwen4-35B-A3B); fusión FiLM-SwiGLU con flujos hyper-connection (hc=4) |
| Parametros totales | 89,7M en el adaptador (39,3M reportados en la receta de entrenamiento); el modelo base Qwen4-35B-A3B tiene 35B totales |
| Parametros activos | No disponible para el adaptador; el modelo base activa 3B según el identificador A3B |
| Longitud de contexto | 262K en la configuración informada (con KV cache INT8 en RTX 5060 Ti 16 GB) |
| Tipos de cuantizacion | No se listan cuantizaciones del adaptador; el autor reporta el parche como BF16/FP32 en safetensors y ha servido el modelo junto a pesos NVFP4 y evaluación en FP8 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | `adapter_model.safetensors` (23 tensores, BF16/FP32) y binario Basalt `av125_dual_final_39m.av125` |

## Arquitectura y entrenamiento

El adaptador no modifica el modelo base: los pesos de Qwen4-35B-A3B permanecen congelados y, al desactivar las variables de entorno que controlan el plugin, el comportamiento vuelve bit a bit al modelo original. Los dos puntos de inyección tienen funciones distintas. La capa L1 (val_hidden=2048, key_rank=512, s1=1,00) inserta sesgos léxicos y de entidades justo posterior al embedding y al PLE nativo, antes de que la atención construya representaciones de frase. La capa L14 (val_hidden=3072, key_rank=512, s14=1,15) realiza una fusión FiLM-SwiGLU condicionada por contexto sobre los cuatro flujos hyper-connection cuando ya existe semántica intermedia.

La receta de entrenamiento reportada usa 39,3M de tokens sin contaminación: un warm-start local de 3,28M de tokens (Step 400), seguido de entrenamiento distribuido en 4× RTX 5090 en dos fases (Stage 1 de 6,0M de tokens con warmup de L14, y Stage 2 de 30,0M de tokens con L1 y L14 conjuntamente y objetivo CE asimétrico por confianza más destilación KL con `--kl-mult 2.0`, decaimiento coseno de LR y GEMM agrupado en Block-FP8 Triton para sm_120). Tras el entrenamiento se realiza un barrido 2D de 10 puntos sobre (scale_l1, scale_l14), del que se elige el Step 2.198 RAW con (1,00, 1,15) como óptimo de Pareto.

## Capacidades

- Generación de texto con transferencia de conocimiento léxico y de entidades desde el modelo de 125B.
- Razonamiento y conocimiento factual en chino e inglés, con mejoras medidas de perplejidad y de recuperación de entidades.
- Generación de código con HumanEval de 93,29% en `pass@1` sobre las 164 tareas publicadas.
- Razonamiento matemático: MATH-500 reportado con 100% verificado (93% raw), además de resultados BFCL v3 en 85,50%.
- Soporte de tool calling inferido por la evaluación BFCL v3 (85,50%).
- Capacidad de servir con pesos NVFP4 cuantizados y KV cache en INT8 hasta 262K de contexto.
- Modo de razonamiento `xhigh` usado en la evaluación pública del autor.
- El adaptador es específicamente un plugin de n-gramas PLE y no introduce por sí mismo capacidades multimodales, de audio ni visión.

## Casos de uso

- Servicio de inferencia bilingüe chino-inglés en GPU de consumo: el plugin añade solo 198,9 MiB de VRAM y permite operar en una RTX 5060 Ti 16 GB junto a pesos NVFP4 con contexto extendido, lo que reduzca el coste de despliegue frente al modelo de 125B.
- Recuperación de entidades raras en inglés en aplicaciones de extracción estructurada: el autor reporta +15 puntos porcentuales en recall de entidades raras, útil en NER y en enriquecimiento de registros.
- Asistentes de razonamiento matemático: MATH-500 al 100% verificado en el protocolo evaluado, adecuado para tutoría y generación de pasos intermedios.
- Integración en pipelines de código: HumanEval 93,29% en `pass@1` con una sola GPU permite usarlo como generador de código en herramientas internas o en entornos CI de bajo presupuesto.
- Agentes con tool calling: BFCL v3 85,50% lo habilita para flujos multi-paso con llamadas a funciones en backends de bajo coste.
- Ajuste fino de modelos Qwen4-35B: el `adapter_model.safetensors` se puede cargar en PyTorch para inspección o para inicializar en caliente otros modelos de la familia Qwen4-35B.
- Evaluación de investigación en transferencia de conocimiento entre modelos MoE de distinta escala: la receta y el barrido 2D permiten reproducir el experimento y comparar curvas de perplejidad frente a la línea base.

## Benchmarks y rendimiento

Evaluación de perplejidad y razonamiento en suite FP8:

| Metrica | Direccion | Qwen4-35B-A3B nativo | Dual-Point 39,3M (1,00; 1,15) | Mejora |
|---|---|---|---|---|
| Overall Perplexity | menor es mejor | 5,6944 | 4,7874 | -15,93% |
| zh_wiki | menor es mejor | 6,9485 | 5,527 | -20,46% |
| en_wiki | menor es mejor | 5,8915 | 4,814 | -18,30% |
| code | menor es mejor | 3,9221 | 3,770 | -3,88% |
| C-Eval (188 preguntas) | mayor es mejor | 88,83% (167/188) | 88,83% (167/188) | 0,00pp |
| Knowledge Probes (60) | mayor es mejor | 61,67% (37/60) | 66,67% (40/60) | +5,00pp |
| en_entity Top-1 | mayor es mejor | 55,0% (-1,594) | 70,0% (-0,894) | +15,0pp / +0,70 nats |
| zh_entity log-prob media | mayor es mejor | -3,440 | -3,051 | +0,39 nats |

Benchmarks públicos en RTX 5060 Ti 16 GB, NVFP4, `xhigh`, temperatura 0, 664 preguntas:

| Benchmark | Subconjunto y protocolo | Direccion | Puntuacion | Anexo |
|---|---|---|---|---|
| HumanEval | 164 tareas, `pass@1` en sandbox Python | mayor es mejor | 93,29% (153/164) | 322,6 tok/s medios, 5 min 31 s |
| MATH-500 | Protocolo evaluado por el autor | mayor es mejor | 100% verificado (93% raw) | no disponible |
| BFCL v3 | - | mayor es mejor | 85,50% | no disponible |

## Requisitos de hardware

- VRAM del adaptador: 198,9 MiB de sobrecoste, con 183,66 MiB en disco.
- Despliegue de referencia: una sola RTX 5060 Ti 16 GB con pesos NVFP4 y KV cache INT8 a 262K de contexto, con rendimiento de 323 a 1.488 tok/s.
- Sí cabe en GPU de consumo: la configuración reportada cabe en RTX 5060 Ti 16 GB; no se especifica VRAM mínima para el modelo base Qwen4-35B-A3B en BF16.
- GPU usadas en entrenamiento: 4× RTX 5090 con DDP (3,07 horas) y warm-start local.
- Opciones de despliegue: motor Basalt mediante el binario `av125_dual_final_39m.av125`; no se listan vLLM, llama.cpp, Ollama ni TGI como compatibles de forma explícita en la documentación proporcionada.
- Latencia y throughput: 322,6 tok/s medios en HumanEval (164 tareas, 5 min 31 s) y rango 323–1.488 tok/s según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (segun autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wzy2786/Qwen4-35B-A3B-AV125B-DualAdapter | Adaptador 89,7M sobre MoE de 35B (3B activos) | 262K | PPL 4,787; C-Eval 88,83%; HumanEval 93,29%; BFCL v3 85,50% | MIT | HF, 103 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | PPL 5,694; C-Eval 88,83% | no disponible en esta ficha | HF |
| inclusionAI/Agent-Venus-125BA6B | 125B (A6B) | no disponible | Tabla PLE BF16 de 95,43 GiB origen del trasplante | no disponible en esta ficha | HF |

No se han encontrado en la información disponible otras alternativas comparables con la misma técnica de plugin dual-point.

## Limitaciones y advertencias

- El repositorio se publicó el 26 de diciembre de 2026 y tiene 103 descargas; no hay validación independiente de los resultados reportados.
- El documento del autor está en inglés y no incluye evaluación humana ni pruebas de sesgo; no hay datos sobre sesgos conocidos.
- La longitud de contexto de 262K se ha medido con KV cache INT8 en una configuración específica (NVFP4 + RTX 5060 Ti); no se garantiza la misma capacidad en otras combinaciones.
- El adaptador solo transfiere conocimiento léxico y de n-gramas; no añade visión, audio ni capacidades multimodales.
- La técnica requiere el binario Basalt para el formato `av125_dual_final_39m.av125`; la integración con motores estándar (vLLM, llama.cpp, TGI) no se documenta.
- La licencia MIT cubre el adaptador, pero el uso de los modelos base Qwen4-35B-A3B y Agent-Venus-125BA6B está sujeto a sus propios términos, no disponibles en esta ficha.
- Los benchmarks reportados se ejecutaron con temperatura 0, lo que puede no reflejar el comportamiento en uso real.
- Los idiomas soportados son solo chino e inglés; no hay información sobre cobertura de castellano u otros idiomas.
- Riesgo de alucinación: aunque la perplejidad baja, el modelo base mantiene su comportamiento generativo; el adaptador no aplica por sí mismo filtros de veracidad.

## Enlaces

- Hugging Face: https://huggingface.co/wzy2786/Qwen4-35B-A3B-AV125B-DualAdapter
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo origen del conocimiento: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
