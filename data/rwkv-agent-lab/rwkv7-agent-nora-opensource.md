# RWKV-Agent-Lab/RWKV7-Agent-NoRA-OpenSource

## Resumen

RWKV7-Agent-NoRA-OpenSource es un repositorio de adaptadores de inferencia (NoRA / Ortho-LoRA) publicado por RWKV-Agent-Lab para modelos base de la familia RWKV-7 (G1L de 13,3B, G1M de 7,2B y 2,9B, y G1N de 7,2B). No es un modelo completo, sino un conjunto de pesos de bajo rango en archivos `.pth` individuales que se montan en caliente sobre checkpoints públicos de RWKV-7 o se fusionan sin pérdida en un BF16 autónomo.

Está orientado a agentes de programación y tool-use multi-turno con memoria O(1): la arquitectura RWKV-7 es de atención lineal recurrente, lo que evita el crecimiento del coste de atención con la longitud de contexto. Los adaptadores habilitan inspección de bases de código, edición anclada y diálogo bilingüe (chino e inglés) sobre la librería `rwkv_lightning_cuda`.

Es relevante porque demuestra que el ajuste de agentes sobre modelos recurrentes puede distribuirse como adaptadores de 90-576 MiB con verificación SHA-256 del modelo base y sin necesidad de parches adicionales, lo que simplifica el despliegue y el versionado reproducible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7, atención lineal de estado recurrente; el repositorio distribuye adaptadores NoRA / Ortho-LoRA sobre proyecciones `att.{r,k,v,o}` y `ffn.{key,value}` |
| Parametros totales | No aplica al adaptador (archivos `.pth` de 90,1 MiB a 576,1 MiB). Modelos base asociados: 2,9B, 7,2B (G1M y G1N) y 13,3B (G1L) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 34.304 tokens en el base G1L 13,3B; 65.536 tokens en G1M 7,2B, G1M 2,9B y G1N 7,2B |
| Tipos de cuantizacion | Base en BF16 y W8A16 (formato `.rwkvq`) según la model card |
| Idiomas soportados | Chino (`zh`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch); los adaptadores NoRA son archivos `.pth` únicos y también se puede fusionar a BF16 con `rwkv_peft_weight_merge` |

Detalle de los adaptadores incluidos:

| Adaptador | Base | Método / rango / objetivos | Tamano | SHA-256 |
|---|---|---|---|---|
| `g1l-13.3b/rwkv7-g1l-13.3b-exp-v2-nora-r64.pth` | RWKV-7 G1L 13,3B (`ctx34304`) | NoRA r64 (α=64, 366 objetivos) | 549,2 MiB | `609917ae…cbccb836b` |
| `g1m-7.2b/rwkv7-g1m-7.2b-exp-v3-nora-r64.pth` | RWKV-7 G1M 7,2B (`ctx65536`) | NoRA r64 (α=64, 192 objetivos) | 288,1 MiB | `9fd70e4b…4db` |
| `g1m-2.9b/rwkv7-g1m-2.9b-dsh-zh-v3-nora-r32.pth` | RWKV-7 G1M 2,9B (`ctx65536`) | NoRA r32 (α=32, 192 objetivos) | 90,1 MiB | `b6fb55f7…fdf8` |
| `g1n-7.2b/rwkv7-g1n-7.2b-stage1-4b-ortho-r128.pth` | RWKV-7 G1N 7,2B (`ctx65536`) | Ortho-LoRA r128 (α=128, 192 objetivos) | 576,1 MiB | `1264ec70…ef9f` |

Bases públicas requeridas, con verificación exacta de SHA-256:

| Directorio | Base `.pth` requerida | Fuente pública | SHA-256 del base |
|---|---|---|---|
| `g1l-13.3b/` | `rwkv7-g1l-13.3b-20261031-ctx34304.pth` | `RWKV/RWKV7-G1l-13.3B-20261031` | `76fb7760…5b27b` |
| `g1m-7.2b/` | `rwkv7-g1m-7.2b-20261130-ctx65536.pth` | `BlinkDL/rwkv7-g1` | `a826471d…0f3c` |
| `g1m-2.9b/` | `rwkv7-g1m-2.9b-20261130-ctx65536.pth` | `BlinkDL/rwkv7-g1` | `1125ce1b…a36e9e` |
| `g1n-7.2b/` | `rwkv7-g1n-7.2b-20261212-ctx65536.pth` | `BlinkDL/rwkv7-g1` | `af28887b…cece974` |

## Arquitectura y entrenamiento

Cada adaptador contiene únicamente pares de factores de bajo rango `(B, A)` aplicados a las 192 proyecciones `att.{r,k,v,o}` y `ffn.{key,value}` en los modelos de 2,9B y 7,2B, y a 366 objetivos en el 13,3B. Incorpora un manifiesto embebido `archive/nora.json` con la huella SHA-256 exacta del modelo base, de modo que la carga falla si el checkpoint no coincide.

El adaptador más reciente, `g1n-7.2b-stage1-4b-ortho-r128`, usa Ortho-LoRA: rango 128 con inicialización ortonormal por filas en FP64 mediante dos pasadas de Gram-Schmidt modificado ($A A^\top = I_r$, con $\max|A A^\top - I| = 4,45 \times 10^{-9}$), tasa de aprendizaje asimétrica de LoRA+ (`lr_a_mult=2.5`), `adam_eps=1e-10` y escalado del LR por rango $O(r)$. El objetivo declarado es eliminar el cuello de botella de BF16 con $A$ congelada (`BF16_active_A = 97.52%`) y la distorsión de norma espectral por capas, manteniendo compatibilidad total con las herramientas estándar de inferencia y fusión NoRA. Se entrenó sobre 4B tokens según la model card; el resto de detalles del corpus de entrenamiento (composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso en contextos de hasta 34.304 tokens (13,3B) o 65.536 tokens (7,2B y 2,9B), con estado recurrente de memoria constante.
- Agentes de programación: inspección de bases de código, edición anclada, resolución de tareas de test-suite y sub-agentes (el adaptador G1M 7,2B reporta RGI-Subagent v1 del 71,16%).
- Tool calling y function calling en bucle de agente.
- Conversación multi-turno bilingüe chino-inglés; el adaptador de 2,9B está especializado en diálogo en chino y actúa como "Thinker backbone" del sistema RWKV-Duplex.
- Carga en caliente sobre el base mediante `/v1/adapters` y fusión offline con `rwkv_peft_weight_merge`.
- Verificación de integridad criptográfica del base en tiempo de carga.
- No se documenta soporte de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Agente de codificación en producción: montar el adaptador G1L 13,3B sobre el base en BF16 o W8A16 y exponerlo detrás de `/v1/adapters` para tareas de resolución de bugs verificadas por suite de tests, aprovechando los 34.304 tokens de contexto para cargar archivos y trazas completas.
- Asistente de revisión de cambios en CI/CD: integrar el adaptador G1M 7,2B en un pipeline que inspecciona diffs y propone ediciones ancladas, con coste de memoria constante al crecer el archivo revisado.
- Sistema multi-agente jerárquico: usar el adaptador G1M 7,2B como sub-agente especializado (71,16% en RGI-Subagent v1) coordinado por un planificador, donde cada sub-agente parte de un prefijo de código o especificación.
- Chatbot de atención al cliente en chino: desplegar el adaptador de 2,9B por su bajo footprint (90,1 MiB) y su especialización conversacional en `zh`, con ventana de 65.536 tokens para historiales largos.
- Edición asistida de documentación técnica y bases de código heredadas: usar la capacidad de edición anclada del adaptador 13,3B para aplicar cambios localizados sin reescribir archivos completos.
- Investigación sobre adaptadores de bajo rango en arquitecturas recurrentes: utilizar los cuatro adaptadores como conjunto de referencia para comparar NoRA r32/r64 frente a Ortho-LoRA r128 en tareas reproducibles con verificación SHA-256.
- Prototipado en hardware modesto: el adaptador de 2,9B permite validar flujos de agente y tool-use antes de escalar al modelo de 13,3B.

## Benchmarks y rendimiento

Resultados declarados por el autor en benchmarks de agente con verificación objetiva por test-suite (sin LLM-as-a-judge):

| Adaptador | Suite | Entorno / precisión | Puntuación agregada |
|---|---|---|---|
| `g1l-13.3b-exp-v2-nora-r64` | RGI-Bench v1.1 (630 tareas / 6.300 pts) | DSH, W8A16 (`ctx22.5k`) | 2.016,47 / 6.300 (32,01%) |
| `g1m-7.2b-exp-v3-nora-r64` | RGI-Main v2 | No disponible salvo el porcentaje de Highlights | 33,82% |
| `g1m-7.2b-exp-v3-nora-r64` | RGI-Subagent v1 | No disponible | 71,16% |
| `g1n-7.2b-stage1-4b-ortho-r128` | `fast-v2-240` | BF16, 0 errores de infraestructura | 28,40% |

En la información proporcionada, el bloque de benchmarks queda truncado tras el detalle del adaptador 13,3B ("Offline 585 tareas: 1.991,47 / …"), por lo que no se dispone de cifras completas para esa fila. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones publicadas con modelos de otros autores.

## Requisitos de hardware

- Tamaño del adaptador en disco: 90,1 MiB (2,9B), 288,1 MiB (G1M 7,2B), 549,2 MiB (G1L 13,3B) y 576,1 MiB (G1N 7,2B); el espacio en VRAM adicional al del base es el correspondiente a esos pesos y a su activación.
- Modelo base 2,9B en BF16: aproximadamente 5,8 GB de pesos; en W8A16, en torno a 3 GB. Cabe en GPU de consumo de 8-12 GB.
- Modelo base 7,2B en BF16: aproximadamente 14,4 GB de pesos; en W8A16, en torno a 7-8 GB. Ajustado en GPU de consumo de 16-24 GB (RTX 4090, RTX 5090) en cuantizaciones reducidas.
- Modelo base 13,3B en BF16: aproximadamente 26,6 GB de pesos; en W8A16, en torno a 13-14 GB. Requiere GPU de 24 GB o superior en W8A16, y A100 40/80 GB o H100 en BF16.
- La evaluación del 13,3B se realizó con W8A16 y ventana de 22,5k tokens, lo que sugiere que el despliegue de referencia no usa BF16 completo.
- Librería de despliegue: `rwkv_lightning_cuda` con montaje de adaptadores vía `/v1/adapters` y fusión con `rwkv_peft_weight_merge`. No se documentan en la información disponible opciones como vLLM, llama.cpp, Ollama o TGI para estos adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | RWKV7-Agent-NoRA (adaptadores) | LoRA estándar sobre transformers | Checkpoint completo abierto de RWKV-7 G1n 2,9B |
|---|---|---|---|
| Formato | `.pth` NoRA / Ortho-LoRA de archivo único | Múltiples safetensors por adaptador | Pesos completos del modelo |
| Tamano | 90,1-576,1 MiB | Variable según rango | Según modelo (2,9B en BF16 ≈ 5,8 GB) |
| Montaje en caliente | Sí, vía `/v1/adapters` | Depende del framework | No aplica |
| Verificación de integridad del base | Sí, SHA-256 en `archive/nora.json` | No documentada | No aplica |
| Fusión sin pérdida | Sí, con `rwkv_peft_weight_merge` a BF16 | Depende de la implementación | No aplica |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Idiomas | `zh`, `en` | Según base | Según base |

No se dispone de datos para comparar el rendimiento frente a adaptadores de agentes para modelos transformer de tamaño equivalente; no disponible.

## Limitaciones y advertencias

- Los adaptadores no son modelos autónomos: sin el checkpoint base exacto con el SHA-256 indicado en `archive/nora.json` la carga no es válida. La model card advierte explícitamente sobre la disponibilidad de `g1l-13.3b-20261031-ctx34304.pth`.
- Cobertura lingüística limitada a chino e inglés; no hay evidencia de rendimiento en castellano.
- Las ventanas de 34.304 y 65.536 tokens son nominales del modelo base, pero las evaluaciones publicadas se hicieron con `ctx22.5k` y subconjuntos offline, por lo que el rendimiento en el extremo del contexto no está verificado.
- Riesgo de alucinación en código y en llamadas a herramientas: los datos agregados del 13,3B indican un 32,01% en RGI-Bench v1.1, lo que implica que dos de cada tres tareas evaluadas no se superan. No debe asumirse fiabilidad en producción sin validación propia.
- El bloque de benchmarks está truncado en la información proporcionada; no se deben extrapolar las cifras de `RGI-Main v2` y `fast-v2-240` a otros entornos o precisiones.
- La librería requerida (`rwkv_lightning_cuda`) es de nicho, con soporte limitado fuera del ecosistema del autor; no hay integración documentada con servidores estándar.
- Detalles del corpus de entrenamiento y de cualquier post-entrenamiento (RLHF/DPO) no disponibles, lo que dificulta evaluar sesgos y contaminación de benchmarks.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta, por lo que no existe validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RWKV-Agent-Lab/RWKV7-Agent-NoRA-OpenSource
- Checkpoint completo 2,9B de agentes: https://huggingface.co/RWKV-Agent-Lab/RWKV7-G1n-2.9B-Agent-OpenSource
- Modelo base G1L 13,3B: https://huggingface.co/RWKV/RWKV7-G1l-13.3B-20261031
- Modelo base G1: https://huggingface.co/BlinkDL/rwkv7-g1
- Librería de inferencia: https://github.com/Alic-Li/rwkv_lightning_cuda
