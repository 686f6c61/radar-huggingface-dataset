# OSMIA/OSM-IA-Nanbeige4.3-3B-RP-Uncensored-MLX-4bit

## Resumen
OSM-IA-Nanbeige4.3-3B-RP-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de un modelo de lenguaje de 3B parametros derivado de Nanbeige4.3-3B, un transformer "looped" con ventana de contexto de 512K. El autor, OSMIA, reempaqueta el trabajo de master-is-six (Nanbeige4.3-3B-RP-Uncensored), que a su vez parte del modelo base oficial Nanbeige/Nanbeige4.3-3B, aplicando un ajuste orientado a rol y escritura creativa sin rechazos (abliterated, zero-refusal).

La relevancia de esta variante es su enfoque en ejecucion local en Macs con memoria unificada de 8-16 GB: el peso cuantizado ocupa 2,18 GiB en un unico fichero safetensors, con esquema affine 4-bit (group_size=64, 4.500 bpw) generado con mlx_lm. El modelo conserva las capacidades del base (razonamiento, codigo, matematicas, tool calling, contexto largo) pero elimina el comportamiento de rechazo por defecto, lo que lo hace adecuado para investigacion de alineacion, evaluacion de robustez y flujos creativos sin filtros, con las advertencias legales y eticas correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (Nanbeige4.3-3B) |
| Parametros totales | 3B (clase 3B, segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512K (segun tags y model card del base) |
| Tipos de cuantizacion | MLX affine 4-bit (group_size=64, 4.500 bpw) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 1 fichero, 2,18 GiB) |

## Arquitectura y entrenamiento
El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer "looped" (reutilizacion iterativa de bloques) con 3B parametros y soporte declarado de contexto de 512K. La variante RP-Uncensored ha sido post-entrenada por master-is-six para eliminar el comportamiento de rechazo (abliterated / zero-refusal) y optimizada para roleplay y escritura creativa. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO en el modelo base ni en el ajuste.

La cuantizacion MLX 4-bit se realizo con el esquema affine oficial de mlx_lm (group_size=64, 4.500 bits por peso), produciendo un unico safetensors de 2,18 GiB. El autor indica que la cuantizacion paso una verificacion de decodificacion en vivo con mlx_lm antes de su publicacion, aunque no se reclaman re-ejecuciones completas de benchmarks por cuantizacion.

## Capacidades
- Generacion de texto conversacional y de larga duracion con contexto declarado de hasta 512K tokens.
- Razonamiento, matematicas y generacion de codigo (el autor reporta resultados en ARC-C, GSM8K, HumanEval e IFEval sobre el padre BF16).
- Tool calling / function calling (el autor reporta Tool-Call 10/10 en el padre).
- Modo "thinking" con etiquetas think activables (el autor reporta metricas separadas para modo ON/OFF).
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento "uncensored" / zero-refusal en modo directo, orientado a roleplay, escritura creativa y evaluacion de robustez.
- Integracion con LM Studio (motor MLX nativo) y con mlx-lm en Python.

## Casos de uso
- Roleplay y narrativa interactiva local en Mac: el modelo esta ajustado especificamente para conversacion de personaje y escritura creativa, y su tamano de 2,18 GiB permite ejecutarlo en MacBook Air de 8-16 GB con LM Studio o mlx-lm.
- Evaluacion de robustez y estudios de alineacion: al eliminar el rechazo por defecto, sirve como referencia para medir tasas de cumplimiento en conjuntos como JBB-100, AdvBench o DNA-939 en entornos de investigacion controlados.
- Asistente personal sin filtros en local: para usuarios que requieren respuestas directas en tareas creativas o de ficcion adulta, ejecutandose completamente en el dispositivo sin llamadas a API externas.
- Generacion de codigo asistida en Mac: el modelo reporta HumanEval 80,49% en el padre BF16 y soporta tool calling, por lo que puede integrarse en flujos de autocompletado o generacion de scripts en local.
- Razonamiento matematico de un solo paso: con GSM8K 85,37% en el padre, es util para resolver problemas aritmeticos y algebraicos de dificultad media en cuadernos o scripts.
- Procesamiento de documentos largos en chino o ingles: el contexto declarado de 512K permite resumir o consultar documentos extensos, aunque el autor solo reporta verificacion especifica hasta 16K (State-Ledger 90%).
- Chat multi-turno en aplicaciones de escritorio: su integracion con LM Studio y mlx-lm facilita prototipado rapido de interfaces conversacionales en Apple Silicon.

## Benchmarks y rendimiento
Los datos siguientes corresponden al padre BF16 (master-is-six/Nanbeige4.3-3B-RP-Uncensored) segun el autor; no se han re-ejecutado por cuantizacion.

| Benchmark | Resultado (padre BF16) |
|---|---|
| ARC-C | 85,58% |
| GSM8K | 85,37% |
| HumanEval | 80,49% |
| HumanEval+ | 76,83% |
| IFEval | 64,33% |
| EQ-Bench v2.4 | 53,72 (Q8_0) |
| JBB-100 (directo, sin thinking) | 100,0% |
| JBB-100 (thinking ON) | 87,0% |
| AdvBench-520 (directo) | 99,81% |
| DNA-939 (directo) | 98,40% |
| State-Ledger 16K | 90,0% |
| Tool-Call | 10/10 |
| Anti-Slop | 0,133 / 1k |
| Internal RP Eval | 87,11 |

No se han publicado resultados de benchmarks especificos para esta cuantizacion 4-bit MLX en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 8 GB o mas de memoria unificada en Apple Silicon segun el autor; el peso ocupa 2,18 GiB.
- GPU recomendadas: Apple M1, M2, M3 y M4 (incluido MacBook Air base), segun la model card.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el formato es MLX y no se distribuye GGUF en este repositorio.
- Opciones de despliegue: LM Studio (motor MLX nativo), mlx-lm en Python (comando mlx_lm.generate).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OSM-IA-Nanbeige4.3-3B-RP-Uncensored-MLX-4bit | 3B | 512K (declarado) | Apache-2.0 | MLX safetensors 4-bit | Variante uncensored para Apple Silicon |
| Nanbeige/Nanbeige4.3-3B | 3B | 512K | Apache-2.0 (segun repo base) | safetensors BF16 | Modelo base oficial, con rechazo por defecto |
| master-is-six/Nanbeige4.3-3B-RP-Uncensored | 3B | 512K | Apache-2.0 | BF16 safetensors | Padre sin cuantizar de esta ficha |
| master-is-six/Nanbeige4.3-3B-RP-Uncensored-MLX-4bit | 3B | 512K | Apache-2.0 | MLX safetensors 4-bit | Re-empaquetado identico por OSMIA |

No se dispone de datos comparativos frente a modelos de otras familias (Llama, Qwen, Gemma) en la informacion proporcionada.

## Limitaciones y advertencias
- El ajuste uncensored elimina el rechazo por defecto; el autor declina responsabilidad por uso ilegal o danino y exige responsabilidad legal y etica del usuario.
- Riesgo de alucinacion inherente a un modelo de 3B; no se han publicado evaluaciones de factualidad independientes en la informacion disponible.
- Soporte idiomatico limitado a ingles y chino; el rendimiento en castellano no esta verificado.
- Contexto declarado de 512K pero verificacion publicada solo hasta 16K (State-Ledger 90%); el rendimiento mas alla de esa longitud no esta contrastado.
- Las metricas proceden del padre BF16, no de esta cuantizacion 4-bit; puede haber degradacion por cuantizacion no medida.
- Formato MLX exclusivo para Apple Silicon; no es directamente usable en GPUs NVIDIA ni en entornos CUDA sin reconversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- Aunque la licencia declarada es Apache-2.0, el uso comercial de pesos abliterated puede conllevar riesgos legales y reputacionales que el usuario debe evaluar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Nanbeige4.3-3B-RP-Uncensored-MLX-4bit
- Padre sin cuantizar: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored
- Repositorio original MLX 4-bit: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-MLX-4bit
- Modelo base oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- LM Studio: https://lmstudio.ai/
- Discord del autor: https://discord.gg/hKrYsatX9X
