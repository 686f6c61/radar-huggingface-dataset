# Send-Off/Tessera-4B-MultiPuzzle

## Resumen

Tessera-4B-MultiPuzzle es un ajuste fino (fine-tune) multi-dominio de Send-Off/Tessera-4B (lineage Qwen3-4B, ~3,7B parametros) desarrollado por Send-Off. Su objetivo es evaluar la generalizacion cruzada entre dominios mas alla de ARC-AGI, extendiendo el razonamiento sobre rejillas 2D a puzles fuera de distribucion (OOD) de tipo visual y de satisfaccion de restricciones: Sudoku, Nonogram y matrices progresivas de Raven composicionales.

El checkpoint conserva el formato de salida directo de rejilla 2D del modelo base, por lo que actua como reemplazo directo sin cambios en el prompt ni en el parser. La arquitectura es Qwen3ForCausalLM con 36 capas, 32 cabezas Q y 8 cabezas KV (hidden_size=2560), y un vocabulario extremadamente reducido de 16 tokens que codifica digitos 0-9, saltos de linea y tokens de rol.

La relevancia actual radica en que demuestra generalizacion composicional genuina en tareas visuales no vistas: en matrices de Raven con reglas de rotacion y color combinadas, pasa de 2,0% a 16,0% de Pass@1 frente al modelo base, aunque tambien expone el techo del razonamiento autoregresivo de una sola pasada en problemas CSP globales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, 36 capas, 32 Q heads, 8 KV heads, hidden_size=2560) |
| Parametros totales | 3.699.654.144 (~3,7B en bfloat16 safetensors; metadatos Hub: 3.633.593.856) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (max_position_embeddings), rope_theta=5.000.000 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16; evaluado en fp16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); incluye jepa_projector.pt congelado de 66,9 MB |
| Vocabulario | 16 tokens (0-9 digitos, \n, user, assistant, endoftext, im_start, im_end) |
| Modelo base | Send-Off/Tessera-4B (v4) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3ForCausalLM de Send-Off/Tessera-4B con adaptacion mediante rsLoRA (r=32, use_rslora=True) aplicada a todas las proyecciones lineales de atencion y MLP, con los pesos fusionados en el modelo base mediante merge_and_unload(). El vocabulario de 16 tokens restringe la generacion a rejillas 2D de digitos, con tokens especiales para turnos de usuario/asistente e inicio/fin de secuencia. Se incluye un proyector JEPA congelado (jepa_projector.pt, 66,9 MB) copiado tal cual del modelo base.

El entrenamiento se realizo sobre el dataset shriom23/tessera-v7-datasets, compuesto por puzles sinteticos multi-dominio (Sudoku, Nonogram, Raven) mezclados con replay de tareas BARC de ARC. Al filtrar secuencias largas de BARC con max_len=3584 se descartaron aproximadamente 4.491 tareas ARC sin procesar, lo que dejo una mezcla efectiva de ~80% Multi-Puzzle y ~20% ARC replay. El computo fue de 1x NVIDIA L40S (Hugging Face Jobs), con una duracion aproximada de 1 hora y 10 minutos (coste ~2,10 USD).

## Capacidades

- Razonamiento sobre rejillas 2D con salida directa en formato de rejilla de digitos.
- Resolucion de puzles de satisfaccion de restricciones: Sudoku y Nonogram.
- Razonamiento visual composicional en matrices progresivas de Raven (incluyendo reglas combinadas de rotacion y color no vistas en entrenamiento).
- Tareas de ARC-AGI y ARC-AGI-2 (replay de tareas BARC).
- Generacion de texto restringida al espacio de 16 tokens (no es un modelo de lenguaje general).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo opera en una unica pasada autoregresiva sin scratchpad).
- Capacidades multilingues: solo ingles en metadatos, aunque el espacio de tokens es numerico.
- Capacidad especial: modo de razonamiento sobre rejillas con formato de salida directo compatible con el modelo base.

## Casos de uso

- Evaluacion de generalizacion OOD en investigacion: el modelo sirve como banco de pruebas para medir si un modelo entrenado en ARC-AGI transfiere a puzles visuales y CSP no vistos, con metricas de Pass@1, Pass@2 y precision por celda ya reportadas.
- Investigacion en matrices de Raven composicionales: util para estudiar si un modelo de 3,7B con vocabulario de 16 tokens puede componer reglas espaciales y de color nunca combinadas en entrenamiento (16,0% Pass@1 en rot_color).
- Reemplazo directo en pipelines existentes de Tessera-4B: al conservar el formato de salida y el tokenizador, se puede sustituir el checkpoint sin cambiar prompts ni parsers, manteniendo 86,6% de precision de forma y 73,3% de precision por celda en ARC-AGI-2.
- Analisis de limites del razonamiento autoregresivo: permite cuantificar el techo de una sola pasada en CSP globales (0/50 en Sudoku y Nonogram exactos pese a ~70% de precision por celda), informando el diseno de sistemas con backtracking o refinamiento iterativo.
- Ensamblaje de oraculos multi-modelo: combinado con Tessera-4B y Tessera-4B-Telegraphic alcanza un 13,37% de Pass@2 en ARC-AGI-2 (23/172), con 1 solucion unica aportada por este checkpoint.
- Generacion de datos sinteticos de puzles: el modelo puede emplearse para validar o filtrar rejillas generadas en pipelines de datos sinteticos de Sudoku, Nonogram y Raven antes de incorporarlas a entrenamiento.
- Estudio de olvido catastrofico: la comparacion con el modelo base y con Telegraphic permite medir el impacto de la mezcla 80/20 en el rendimiento sobre ARC-AGI-2.

## Benchmarks y rendimiento

Evaluacion zero-TTT en Kaggle 2x T4 fp16, con Greedy Identity (intento 1) y Transpose TTA Greedy determinista (intento 2).

### 150 puzles OOD no vistos (rejillas <= 10x10)

| Dominio | N | v4 P@1 | v4 P@2 | v4 Cell% | MultiPuzzle P@1 | MultiPuzzle P@2 | MultiPuzzle Cell% | Telegraphic P@2 | Telegraphic Cell% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nonogram | 50 | 0,0% | 0,0% | 55,9% | 0,0% | 0,0% | 70,4% (+14,5%) | 0,0% | 55,4% |
| Raven (rot_color) | 50 | 2,0% | 4,0% | 71,8% | 16,0% | 16,0% (8/50) | 74,3% (+2,5%) | 10,0% (5/50) | 67,0% |
| Sudoku | 50 | 0,0% | 0,0% | 58,8% | 0,0% | 0,0% | 67,4% (+8,6%) | 0,0% | 59,0% |
| Overall | 150 | 0,7% | 1,3% | 62,1% | 5,3% | 5,3% (8/150) | 70,7% (+8,6%) | 3,3% (5/150) | 60,5% |

### ARC-AGI-2 completo (120 tareas / 172 pares de test)

| Modelo | Task P@1 | Task P@2 | Pair P@1 | Pair P@2 | Shape% | Cell Acc | Soluciones unicas P@2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Send-Off/Tessera-4B (v4) | 7,50% | 9,58% | 7,0% (12/172) | 8,72% (15/172) | 87,2% | 74,5% | 1 |
| Send-Off/Tessera-4B-MultiPuzzle | 7,08% | 7,50% | 6,4% (11/172) | 6,98% (12/172) | 86,6% | 73,3% | 1 |
| Send-Off/Tessera-4B-Telegraphic | 6,25% | 11,39% | 5,2% (9/172) | 9,88% (17/172) | 84,9% | 71,4% | 7 |

Union de oraculo de los tres modelos en ARC-AGI-2 Pass@2: 23/172 (13,37%); resueltas por los tres: 7/172.

## Requisitos de hardware

- VRAM estimada para inferencia: ~7,3 GB en bfloat16/fp16 (tamano del repo 7,3 GB); el modelo se evaluo en 2x T4 con fp16, por lo que cabe en GPU de 16 GB.
- GPU recomendadas: NVIDIA L40S (usada en entrenamiento), A100, H100 para mayor throughput; T4 16 GB suficiente para evaluacion.
- Cabe en GPU de consumo: si, en tarjetas con >= 8 GB de VRAM en fp16 (por ejemplo RTX 3060 Ti 8 GB en el limite, RTX 4070/4080/4090 sin problema).
- Opciones de despliegue: transformers, text-generation-inference (tags endpoints_compatible), vLLM y llama.cpp/Ollama no confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ARC-AGI-2 Pair P@2 | OOD Multi-Puzzle P@2 | Licencia |
|---|---:|---:|---:|---:|---|
| Send-Off/Tessera-4B (v4) | ~3,7B | 262.144 | 8,72% (15/172) | 1,3% (2/150) | apache-2.0 |
| Send-Off/Tessera-4B-MultiPuzzle | ~3,7B | 262.144 | 6,98% (12/172) | 5,3% (8/150) | apache-2.0 |
| Send-Off/Tessera-4B-Telegraphic | ~3,7B | 262.144 | 9,88% (17/172) | 3,3% (5/150) | apache-2.0 |

Los tres comparten arquitectura Qwen3-4B y vocabulario de 16 tokens. MultiPuzzle maximiza el rendimiento OOD (4x el Pass@2 de v4 en multi-puzles) a costa de una ligera perdida en ARC-AGI-2 (-2,08% en Task Pass@1); Telegraphic prioriza ARC-AGI-2 con mayor Pass@2 pero menor generalizacion OOD.

## Limitaciones y advertencias

- Techo autoregresivo en CSP globales: sin backtracking, scratchpad ni refinamiento iterativo, el Pass exacto es 0/50 en Sudoku y Nonogram OOD pese a ~70% de precision por celda; la probabilidad de cero errores en 81-100 celdas acopladas es practicamente nula.
- Olvido catastrofico leve en ARC-AGI-2: la mezcla ~80% Multi-Puzzle / ~20% ARC replay provoca una caida de -2,08% en Task Pass@1 respecto al modelo base.
- Vocabulario restringido a 16 tokens: no es un modelo de lenguaje general; no puede generar texto libre, codigo ni conversacion fuera del espacio de rejillas y tokens de rol.
- Idioma: metadatos solo en ingles; el espacio de tokens es numerico, por lo que las capacidades multilingues son irrelevantes en la practica.
- Riesgo de alucinacion: en el contexto de rejillas, se manifiesta como celdas incorrectas que no respetan las restricciones del puzle.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion; verificar obligaciones de la licencia del modelo base Qwen3.
- Caveat de produccion: las metricas se obtuvieron con zero-TTT y TTA determinista; resultados en produccion pueden variar segun el pipeline de decodificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Send-Off/Tessera-4B-MultiPuzzle
- Modelo base: https://huggingface.co/Send-Off/Tessera-4B
- Checkpoint hermano Telegraphic: https://huggingface.co/Send-Off/Tessera-4B-Telegraphic
- Dataset de entrenamiento: https://huggingface.co/datasets/shriom23/tessera-v7-datasets
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
