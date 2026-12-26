# wzy2786/Qwen4-35B-A3B-AV125B-DualAdapter

## Resumen

Qwen4-35B-A3B-AV125B-DualAdapter (denominado AV125P02 por su autor) es un adaptador residual de doble punto que inyecta conocimiento de la tabla n-gram PLE del modelo insignia inclusionAI/Agent-Venus-125BA6B (125B, 95,43 GiB en BF16) dentro del modelo MoE Qwen/Qwen4-35B-A3B, manteniendo los pesos base 100 % congelados. Lo publica el usuario wzy2786 en Hugging Face bajo licencia MIT y con librería basalt.

El plugin, de unos 89,7M de parámetros entrenables y 183,66 MiB en disco, se acopla en dos puntos de la red: la capa 1 (priors léxicos y de entidades, justo tras el embedding y el PLE nativo) y la capa 14 (fusión FiLM-SwiGLU condicionada por contexto sobre los flujos hyper-connection). El repositorio se creó y actualizó el 26 de diciembre de 2026 y tiene 0 descargas y 0 likes en el momento de la consulta.

Su relevancia radica en que demuestra transferencia de conocimiento entre modelos de distinto tamaño con un coste de VRAM extra de 198,9 MiB, reduciendo la perplejidad en un 15,93 % global y un 20,46 % en Wikipedia en chino sin degradar C-Eval. Es un modelo de investigación con solo dos idiomas declarados (chino e inglés) y sin datos de pipeline publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (modelo base Qwen4-35B-A3B) con adaptador residual estato (sin estado) de doble punto en las capas L1 y L14; fusión FiLM-SwiGLU sobre flujos hyper-connection (hc=4) |
| Parámetros totales | Modelo base: no disponible (Qwen4-35B-A3B) · Adaptador: 89,7M entrenables |
| Parámetros activos | No disponible (el base es MoE con notación "A3B", pero la cifra exacta no se aporta) |
| Longitud de contexto | 262K tokens con KV cache en INT8 (según la model card) |
| Tipos de cuantización | NVFP4 (pesos del base) y FP8 (evaluación); el adaptador viaja en BF16/FP32 y como binario basalt `.av125` |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | `adapter_model.safetensors` (23 tensores, BF16/FP32) y binario Basalt `av125_dual_final_39m.av125` |

## Arquitectura y entrenamiento

El modelo no es un transformer entrenado desde cero, sino un adaptador acoplado a Qwen4-35B-A3B. Los pesos base permanecen 100 % congelados: al desactivar las variables de entorno correspondientes se recupera Qwen4-35B en su estado original bit a bit. La capa 1 (val_hidden=2048, key_rank=512, escala s1=1.00) inyecta priors léxicos y de entidades antes de que la atención construya representaciones de frase; la capa 14 (val_hidden=3072, key_rank=512, escala s14=1.15) realiza la fusión profunda condicionada por contexto una vez formada la semántica de capa media. El adaptador conecta la tabla n-gram PLE (95,43 GiB en BF16) de Agent-Venus-125BA6B con Qwen4-35B-A3B.

El entrenamiento se realizó con 39,3M de tokens "zero-contamination": un warm-start local de 3,28M de tokens (paso 400), seguido de 36,01M de tokens en DDP con 4× RTX 5090 durante 3,07 h repartidos en dos etapas (6,0M de tokens con calentamiento de L14 y 30,0M con L1+L14 conjuntos). La pérdida combina entropía cruzada asimétrica en confianza con destilación KL (`--kl-mult 2.0`), decaimiento de LR coseno y GEMM agrupado de bloques FP8 en Triton para `sm_120`. Un barrido 2D de 10 puntos sobre (scale_l1, scale_l14) seleccionó el paso 2.198 RAW en (1.00, 1.15) como óptimo de Pareto (sc = -1.0254).

## Capacidades

- Generación de texto en chino e inglés, con mejoras destacadas en recuperación de entidades raras en inglés (+15,0 pp de recall Top-1) y en log-prob medio de entidades en chino (+0,39 nats).
- Reducción de perplejidad en dominios de texto general y código (-3,88 % en `code`), indicativa de mejor modelado lingüístico y de código.
- Razonamiento y matemáticas evaluados en MATH-500 (nivel L1–L5) y conocimiento en C-Eval.
- Generación de código evaluada con el protocolo HumanEval pass@1 en sandbox de Python.
- Soporte de llamadas a herramientas y funciones, evaluado con BFCL v3 (85,50 %).
- Comportamiento N-gram / PLE nativo del base, complementado por el adaptador residual.
- Compatibilidad con cuantización NVFP4 del modelo base para despliegue en GPU de consumo.
- Modo de evaluación con esfuerzo `xhigh` y temperatura 0 citado en la model card.

## Casos de uso

- Recuperación y respuesta sobre entidades raras en inglés: el +15,0 pp en el probe de entidades raras lo hace adecuado para asistentes de conocimiento factual, ya que el adaptador refuerza los priors léxicos en la capa 1 antes de la atención.
- Investigación en transferencia de conocimiento entre modelos: el adaptador sirve como banco de pruebas reproducible para estudiar cómo inyectar una tabla PLE de 95 GiB en un MoE de 35B sin modificar el base y con un coste de 198,9 MiB.
- Generación de código en pipelines de revisión: los 93,29 % en HumanEval pass@1 y la mejora del -3,88 % de perplejidad en código lo hacen aplicable a tareas de autocompletado y corrección de código Python en entornos con GPU de consumo.
- Atención de código en contextos largos: con 262K tokens de contexto y KV cache INT8, puede usarse en revisión de repositorios o análisis de ficheros extensos completos.
- Asistentes tool-calling: con BFCL v3 del 85,50 % puede gestionar agentes de un solo paso y llamadas a funciones en flujos de automatización con API.
- Evaluación y benchmarking de cuantización NVFP4: el respaldo BF16/FP32 del adaptador permite validar exactitud numérica frente al binario Basalt y medir el impacto de FP8/NVFP4.
- Prototipado de investigación en aritmética y matemáticas: con MATH-500 al 100 % verificado en L1–L5, admite experimentos de razonamiento con temperatura 0.
- Base para fine-tuning: al ser un adaptador ligero con safetensors inspeccionable, puede usarse como punto de partida para ajuste específico en otros modelos Qwen4-35B.

## Benchmarks y rendimiento

Evaluación FP8 emparejada frente al Qwen4-35B-A3B nativo:

| Métrica | Qwen4-35B-A3B nativo | Dual-Point 39,3M (1.00, 1.15) | Mejora |
|---|---:|---:|---:|
| Perplejidad global | 5,6944 | 4,7874 | -15,93 % |
| `zh_wiki` PPL | 6,9485 | 5,527 | -20,46 % |
| `en_wiki` PPL | 5,8915 | 4,814 | -18,30 % |
| `code` PPL | 3,9221 | 3,770 | -3,88 % |
| C-Eval (188 preguntas) | 88,83 % (167/188) | 88,83 % (167/188) | 0,00 pp |
| Knowledge probes (60 preguntas) | 61,67 % (37/60) | 66,67 % (40/60) | +5,00 pp |
| `en_entity` Top-1 / log-prob | 55,0 % / -1,594 | 70,0 % / -0,894 | +15,0 pp / +0,70 nats |
| `zh_entity` log-prob medio | -3,440 | -3,051 | +0,39 nats |

Evaluación pública en vivo con una única RTX 5060 Ti de 16 GB, NVFP4, modo `xhigh`, temperatura 0, 664 preguntas:

| Benchmark | Subconjunto y protocolo | Puntuación | Notas |
|---|---|---:|---|
| HumanEval | 164 tareas completas, sandbox Python pass@1 | 93,29 % (153/164) | 322,6 tok/s de media, 5 min 31 s totales |
| MATH-500 | Estratificado L1–L5 × 20 = 100, `sympy` + auditoría | 93,0 % bruto / 100,0 % verificado | — |
| BFCL v3 | — | 85,50 % | — |

## Requisitos de hardware

- VRAM del adaptador: 183,66 MiB en disco y 198,9 MiB de VRAM adicional, según la model card.
- Modelo base: requiere el despliegue completo de Qwen4-35B-A3B (peso total no disponible en la información); el adaptador no sustituye a la base.
- GPU recomendadas: RTX 5060 Ti de 16 GB validada en la model card con NVFP4; entrenamiento realizado con 4× RTX 5090.
- Cabe en GPU de consumo: sí, confirmado en RTX 5060 Ti 16 GB con contexto de 262K y KV cache INT8, con 323–1.488 tok/s.
- Opciones de despliegue: binario Basalt `.av125` mediante la librería basalt; no hay datos de soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: HumanEval a 322,6 tok/s medios y rango general de 323–1.488 tok/s en RTX 5060 Ti 16 GB con NVFP4; el dataset de evaluación completo de 664 preguntas tardó 5 min 31 s en HumanEval.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, sin adaptador) | MoE 35B (activos no disponibles) | no disponible (el adaptador reporta 262K con el base) | PPL global 5,6944; C-Eval 88,83 %; HumanEval no reportado | no disponible en la información | Hugging Face (referenciado) |
| Agent-Venus-125BA6B (fuente de conocimiento) | 125B | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| Qwen4-35B-A3B-AV125B-DualAdapter | Base 35B + adaptador 89,7M | 262K (INT8 KV) | PPL global 4,7874; C-Eval 88,83 %; HumanEval 93,29 %; MATH-500 100 % verificado; BFCL v3 85,50 % | MIT | Hugging Face (0 descargas) |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo se declaran dos idiomas (chino e inglés); no hay garantías para otros idiomas ni datos de evaluación fuera de `zh_wiki` y `en_wiki`.
- Las cifras de benchmarks proceden del propio autor (0 descargas, 0 likes, publicación reciente) y no han sido replicadas de forma independiente.
- El adaptador requiere una implementación compatible con Basalt y las variables de entorno del autor; sin ese soporte no puede cargarse en stacks estándar.
- El modelo base debe estar presente: no es un modelo autónomo y hereda limitaciones y sesgos del Qwen4-35B-A3B.
- Aunque la licencia del adaptador es MIT, debe verificarse la condición de la licencia del modelo base antes de uso comercial, y en la información disponible no consta.
- C-Eval no mejora (0,00 pp), lo que indica que la transferencia de conocimiento se concentra en perplejidad y recuperación de entidades, no en razonamiento de evaluación.
- Riesgo de alucinación no evaluado explícitamente; los resultados de entity recall sugieren mejor recuperación, pero no descartan confusiones factuales.
- La evaluación con temperatura 0 y modo `xhigh` no refleja necesariamente el comportamiento en producción con decodificación estocástica.

## Enlaces

- Hugging Face: https://huggingface.co/wzy2786/Qwen4-35B-A3B-AV125B-DualAdapter
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo fuente del conocimiento: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
