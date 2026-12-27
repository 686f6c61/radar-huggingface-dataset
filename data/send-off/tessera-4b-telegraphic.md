# Send-Off/Tessera-4B-Telegraphic

## Resumen

Tessera-4B-Telegraphic es un fine-tune del modelo Send-Off/Tessera-4B (linaje Qwen3-4B, 36 capas, 3.699.654.144 parametros) especializado en razonamiento visual abstracto sobre rejillas 2D para el benchmark ARC-AGI-2. Lo desarrolla el usuario Send-Off y su innovacion principal es un formato de salida "telegrafico" de 16 tokens: en lugar de dibujar directamente la rejilla de salida, el modelo predice primero un plan estructural numerico de dos lineas (altura y anchura con dos digitos cada una, mas la paleta de colores ordenada) separado por una linea en blanco, y despues genera la rejilla condicionada por ese plan almacenado en su KV-cache.

El modelo se entrena mediante rsLoRA (r=32, alpha=32) sobre todas las proyecciones lineales del checkpoint base, con un dataset de 5.799 muestras derivadas de 6.000 tareas BARC, y el coste total de entrenamiento fue de aproximadamente 3,50 USD en una unica NVIDIA L40S durante 1 hora y 57 minutos. Su relevancia actual radica en que demuestra que un formato de razonamiento estructurado y muy compacto puede mejorar el Pass@2 en ARC-AGI-2 respecto al checkpoint base (11,39% frente a 9,58%) con un presupuesto de entrenamiento minimo, y que aporta 7 resoluciones unicas que ni el base ni la variante MultiPuzzle consiguen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, 36 capas, 32 cabezas Q, 8 cabezas KV, hidden_size=2560) |
| Parametros totales | 3.699.654.144 (3,7B) segun la model card; 3.633.593.856 segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (max_position_embeddings), rope_theta=5.000.000 |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), libreria transformers; incluye pesos auxiliares congelados jepa_projector.pt (66,9 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Send-Off/Tessera-4B, que a su vez desciende de la familia Qwen3-4B: decoder-only transformer con 36 capas, 32 cabezas de atencion y 8 cabezas KV (GQA), dimension oculta de 2560 y una ventana de contexto de 262.144 tokens con RoPE de theta 5.000.000. La diferencia mas notable respecto a un modelo Qwen3 estandar es el vocabulario reducido a 16 tokens (digitos 0-9, salto de linea, roles user y assistant, y los tokens especiales endoftext, im_start e im_end), lo que convierte al modelo en un sistema efectivamente especializado en rejillas numericas y reduce la cabeza de salida a un espacio minimo. El checkpoint incluye ademas un proyector JEPA congelado (66,9 MB) copiado del modelo base.

El ajuste se realizo con rsLoRA (r=32, lora_alpha=32, use_rslora=True, dropout 0,05) sobre todas las proyecciones lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj), con 66.060.288 parametros entrenables (1,7856% del total) fusionados posteriormente con merge_and_unload(). El dataset fue shriom23/tessera-v7-datasets (arc_telegraphic_train.jsonl): 6.000 tareas BARC brutas de las que quedaron 5.799 muestras tras filtrar por max_len=3584 (201 descartadas), con un maximo de 3 demos por tarea. Se entrenaron 2 epocas (726 pasos de optimizador) con batch efectivo 16 (2 x 8 de acumulacion de gradiente), lr=3e-5, schedule coseno con warmup_ratio=0,05, adamw_torch_fused y bf16. La perdida evoluciono de 0,1446 (paso 25) a 0,0372 en la epoca 1 y 0,0236-0,0291 en la epoca 2, con train_loss global de 0,0416. Todo el entrenamiento consumio 7.048 segundos (1 h 57 min) en una NVIDIA L40S, con un coste de aproximadamente 3,50 USD.

## Capacidades

- Razonamiento sobre rejillas visuales 2D abstractas: recibe pares de entrada/salida en formato numerico y predice la rejilla de salida, orientado especificamente a tareas ARC-AGI y ARC-AGI-2.
- Formato de razonamiento telegrafico de 16 tokens: primera linea HHWW (altura y anchura con dos digitos cada una), segunda linea con la paleta de colores unica ordenada, separadas por doble salto de linea y seguidas de la rejilla predicha. La conformidad de formato alcanzo el 100,0% en los 322 pares de test evaluados.
- Generacion de texto en sentido estricto no aplicable: el vocabulario de 16 tokens limita la salida a digitos y tokens de control, de modo que el modelo no produce lenguaje natural.
- Razonamiento multi-paso implícito via plan estructural: el plan se escribe en el KV-cache y condiciona la generacion posterior de la rejilla, lo que permite invocar el mismo checkpoint con decodificacion greedy o con TTA.
- Capacidad de inferencia con few-shot: admite pares de demostracion dentro del prompt (hasta 3 demos por tarea en entrenamiento) y soporta prompts con transposicion como TTA determinista en el segundo intento.
- Multilingue: no disponible (solo ingles en metadatos; en la practica el modelo no genera lenguaje).
- Sin soporte documentado de tool calling, function calling ni uso como agente conversacional.

## Casos de uso

- Evaluacion e investigacion en ARC-AGI-2: el modelo sirve como linea de base reproductible con Pass@2 del 11,39% en tareas y 9,88% en pares, y con 7 resoluciones unicas frente a los checkpoints base y MultiPuzzle, lo que lo hace util en experimentos de complementariedad mediante ensembles (union oraculo de 23/172 en Pass@2).
- Ensembles de inferencia sobre ARC-AGI: combinado en un ensamble de dos intentos con Send-Off/Tessera-4B (v4) o MultiPuzzle, alcanza 14/172 en Pass@1+Pass@1 (8,14%), lo que permite construir soluciones por voto o por interseccion de planes de salida.
- Investigacion en formatos de razonamiento comprimido: su salida telegrafica de dos lineas es un caso de estudio de planificacion estructural en cadena, util para comparar coste de tokens frente a cadenas de pensamiento largas.
- Transferencia OOD a dominios de puzzles: aunque con rendimiento bajo (3,3% Pass@2 sobre 150 multi-puzzles no vistos), sirve para analizar fidelidad de plan (100% de forma exacta en Nonogram y Sudoku) y para diagnosticar donde fallan los modelos de rejillas.
- Generacion controlada de rejillas de tamano y paleta fijos: el plan explicito HHWW + paleta permite parsear y validar la salida antes de desplegar, util en pipelines que requieren exactitud de dimensiones y control de colores.
- Estudio de eficiencia en ajuste fino: el modelo documenta un pipeline completo de rsLoRA (32 rango, ~1,79% de parametros entrenables) con coste de 3,50 USD, replicable como ejemplo de bajo presupuesto para tareas especializadas.
- Evaluacion de robustez de formato: su 100% de conformidad con el doble salto de linea en 322 pares permite utilizarlo como referencia de control al comparar modelos que no mantienen formato estructurado.

## Benchmarks y rendimiento

Evaluacion completa de ARC-AGI-2 (120 tareas, 172 pares de test), sin Test-Time Training, en Kaggle 2x T4 fp16. Metodo: Greedy Identity en intento 1 y Greedy con TTA de transposicion en intento 2.

| Modelo | Task Pass@1 | Task Pass@2 | Pair Pass@1 | Pair Pass@2 | Grid Shape% | Cell Acc | Resoluciones P@2 unicas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Send-Off/Tessera-4B (v4) | 7,50% | 9,58% | 7,0% (12/172) | 8,72% (15/172) | 87,2% | 74,5% | 1 |
| Send-Off/Tessera-4B-MultiPuzzle | 7,08% | 7,50% | 6,4% (11/172) | 6,98% (12/172) | 86,6% | 73,3% | 1 |
| Send-Off/Tessera-4B-Telegraphic | 6,25% | 11,39% | 5,2% (9/172) | 9,88% (17/172) | 84,9% | 71,4% | 7 |

Diagnosticos del plan telegrafico sobre los 172 pares: Double-NL 100,0%; Plan-Shape-Exact 26,7%; Plan-Color-Exact 61,0%. Union oraculo de los tres modelos: 23/172 (13,37%) en Pass@2. Ensembles de dos intentos: v4 + Telegraphic 14/172 (8,14%); MultiPuzzle + Telegraphic 14/172 (8,14%); v4 + MultiPuzzle 13/172 (7,56%).

Transferencia zero-shot sobre 150 multi-puzzles OOD no vistos (rejillas de hasta 10x10):

| Dominio | N | Tele P@1 | Tele P@2 | Grid Shape% | Cell% | Double-NL% | Plan-Shape% | Plan-Color% | v4 P@2 | MultiPuzzle P@2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nonogram | 50 | 0,0% | 0,0% | 100,0% | 55,4% | 100,0% | 100,0% | 100,0% | 0,0% | 0,0% |
| Sudoku | 50 | 0,0% | 0,0% | 100,0% | 59,0% | 100,0% | 100,0% | 90,0% | 0,0% | 0,0% |
| Raven (rot_color) | 50 | 4,0% | 10,0% | 100,0% | 67,0% | 100,0% | 100,0% | 16,0% | 4,0% | 16,0% |
| Total | 150 | 1,3% | 3,3% | 100,0% | 60,5% | 100,0% | 100,0% | 68,7% | 1,3% | 5,3% |

No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (MMLU, HumanEval, GSM8K y similares), lo cual es coherente con el vocabulario de 16 tokens, que impide evaluaciones de lenguaje general.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,4 GB solo de pesos (3,7B x 2 bytes), mas KV-cache y activaciones. El tamano del repositorio es de 7,3 GB.
- En fp16 en una 2x T4 (16 GB por tarjeta) el autor realizo la evaluacion completa de ARC-AGI-2, lo que sugiere que cabe en GPU consumer con 16 GB o mas.
- GPU recomendadas: NVIDIA L40S (usada para entrenamiento en 1 h 57 min), H100 o A100 para throughput alto; RTX 4090 con 24 GB es suficiente para inferencia en bf16 con lotes pequenos.
- Cabe en consumer GPU: si, en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 3090, T4 doble). No se documentan requisitos para GPUs de 8 GB.
- Opciones de despliegue: transformers (libreria de referencia), text-generation-inference (soportado segun tags), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM, y la cuantizacion (GGUF, AWQ, GPTQ) no esta disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El unico dato de tiempo es el entrenamiento completo (7.048 s en una L40S).
- Se recomienda asignar +20 tokens extra de max_new_tokens respecto a checkpoints de salida directa (por ejemplo, 980 para ARC-AGI-2) para acomodar el plan de dos lineas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Task Pass@2 (ARC-AGI-2) | Pair Pass@2 | Grid Shape% | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Send-Off/Tessera-4B-Telegraphic | ~3,7B | 262.144 | 11,39% | 9,88% (17/172) | 84,9% | Apache 2.0 | Hugging Face |
| Send-Off/Tessera-4B (v4) | ~3,7B | 262.144 | 9,58% | 8,72% (15/172) | 87,2% | Apache 2.0 | Hugging Face |
| Send-Off/Tessera-4B-MultiPuzzle | ~3,7B | 262.144 | 7,50% | 6,98% (12/172) | 86,6% | Apache 2.0 | Hugging Face |
| Qwen3-4B (linea base arquitectonica) | ~3,7B | 262.144 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

Otros modelos comparables en ARC-AGI-2 no estan disponibles en la informacion proporcionada. Los tres checkpoints comparados comparten arquitectura y base, difiriendo en el formato de salida y el ajuste: Telegraphic prioriza Pass@2 y cobertura unica mediante plan estructurado, mientras que v4 mantiene mejor Pass@1 y exactitud de celda (74,5% frente a 71,4%).

## Limitaciones y advertencias

- Vocabulario restringido a 16 tokens: el modelo no puede generar lenguaje natural ni responder instrucciones textuales; solo produce digitos, saltos de linea y tokens de control. Cualquier uso conversacional esta descartado.
- Pass@1 inferior al checkpoint base (6,25% frente a 7,50%) y menor precision de celda (71,4% frente a 74,5%): el modelo sacrifica precision en el primer intento para mejorar con TTA y ensambles.
- Plan-Shape-Exact bajo (26,7% en ARC-AGI-2): aunque el formato de doble salto de linea se cumple al 100%, la forma planificada coincide con la real en poco mas de una cuarta parte de los casos, lo que indica que el modelo sobreestima su capacidad de planificacion estructural.
- Rendimiento nulo en Nonogram y Sudoku (0,0% Pass@2) y muy bajo en Raven (10% Pass@2) en transferencia zero-shot a dominios OOD; no apto para puzzles logicos sin fine-tuning adicional.
- Riesgo de alucinacion estructural: la rejilla generada puede no respetar el plan que el propio modelo escribio, o tener dimensiones distintas a las declaradas; conviene validar la forma tras la generacion.
- Unicos datos de idioma: solo ingles en metadatos, aunque el vocabulario de 16 tokens impide de facto cualquier evaluacion multilingue.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el checkpoint base Send-Off/Tessera-4B y los datasets (shriom23/tessera-v7-datasets) deben revisarse por separado por si imponen condiciones adicionales.
- Dependencia de un parser estricto: la salida debe dividirse en el primer doble salto de linea y parsearse como rejilla; cualquier cambio de formato invalida la inferencia.
- Modelo con 3 descargas y 0 likes en el momento de la consulta, creado el 23 de diciembre de 2026: no existe validacion comunitaria extensa ni soporte garantizado.
- La evaluacion se realizo sin Test-Time Training y con decodificacion greedy; los resultados con muestreo, best-of-n u otras TTA no estan documentados y no deben extrapolarse.

## Enlaces

- Hugging Face: https://huggingface.co/Send-Off/Tessera-4B-Telegraphic
- Modelo base: https://huggingface.co/Send-Off/Tessera-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/shriom23/tessera-v7-datasets
- Model card de la variante MultiPuzzle: https://huggingface.co/Send-Off/Tessera-4B-MultiPuzzle
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.
