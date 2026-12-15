# UraionLabs/MiniCPM5-2B-oQ3.5e

## Resumen

MiniCPM5-2B-oQ3.5e es una cuantizacion mixta de precision en formato MLX del modelo OpenBMB/MiniCPM5-2B, publicada por Uraion Labs para inferencia local en Macs con Apple Silicon. El checkpoint emplea el flujo de cuantizacion oMLX oQe con asignacion de sensibilidad guiada por matriz de importancia, y es compatible directamente con oMLX y mlx-lm. El modelo base es un transformer estandar de tipo LlamaForCausalLM con atencion GQA (16 cabezas Q, 2 cabezas KV, dimension de cabeza 128) y 42 capas.

El modelo resuelve el problema de ejecutar un LLM de clase 2B con contexto nativo de 131.072 tokens en hardware de consumo Apple, reduciendo el peso a 1,17 GB mediante una mezcla de 3, 5 y 6 bits (29 capas a 5 bits, 7 capas a 6 bits y lm_head a 6 bits), con un promedio efectivo de ~3,8 bits por peso. Es relevante porque ocupa un hueco intermedio entre las variantes de 3 y 4 bits de la familia oQ de Uraion Labs, manteniendo la cabeza de salida en 6 bits para preservar la calidad de generacion.

El modelo base MiniCPM5-2B, desarrollado por OpenBMB, alcanza un promedio de 53,9 en el conjunto de evaluacion de OpenBMB, compitiendo con modelos de clase 3B y 4B, y esta orientado a razonamiento, codigo, tool calling y flujos agenticos. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only con GQA: 16 cabezas Q, 2 cabezas KV, head dim 128) |
| Parametros totales | 2.516.756.480 (~2,52B); no-embedding: 1.981.982.720 (~1,98B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | MLX mixed-precision: base 3-bit, perfil mixto 3/5/6-bit (29 capas a 5 bits, 7 capas a 6 bits, lm_head a 6 bits); modo affine, group size 64; tensores no cuantizados en BF16; ~3,8 bits efectivos por peso |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (1,17 GB / 1.200,44 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only estandar de 42 capas con Grouped-Query Attention (16 cabezas de consulta y 2 de clave/valor, dimension de cabeza 128), lo que permite ejecucion directa en runtimes estandar de inferencia. La cuantizacion oQ3.5e aplica precision mixta guiada por matriz de importancia: 29 capas se elevan a 5 bits, 7 capas a 6 bits y la cabeza de salida lm_head se mantiene a 6 bits, con cuantizacion affine de grupo 64 y pesos no cuantizados (LayerNorm, escalas y sesgos de embedding) en BF16. La calibracion se realizo con el dataset oqe_code_multilingual (294 muestras).

El modelo base MiniCPM5-2B fue entrenado por OpenBMB con el curriculum de datos UltraData, que incluye Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La informacion disponible no detalla el numero total de tokens de entrenamiento ni si se aplicaron tecnicas especificas de RLHF o DPO, aunque la presencia de datasets de tipo SFT y RL sugiere fases de ajuste supervisado y refuerzo. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y resolucion de problemas, con enfasis en tareas de codigo y matematicas (datasets UltraData-Math y UltraData-Code).
- Soporte de tool calling y function calling, con generacion de salida estructurada.
- Capacidades agenticas: razonamiento multi-paso y flujos de asistente de codigo.
- Contexto largo nativo de 131.072 tokens para sintesis de documentos, razonamiento sobre repositorios completos e hilos de conversacion extensos.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede autocompletar, explicar y refactorizar codigo en un entorno sin conexion, aprovechando su entrenamiento con UltraData-Code y su soporte de tool calling para integrarse en editores mediante mlx-lm u oMLX.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto de hasta 131.072 tokens, lo que permite mantener historial extenso y documentacion de producto en la misma ventana.
- Agentes autonomos de escritorio: su soporte de function calling y razonamiento multi-paso lo hace adecuado para orquestar herramientas locales (sistema de archivos, terminal, APIs) en flujos agenticos sobre macOS.
- Analisis de repositorios completos: con 131k tokens de contexto puede procesar varios archivos de codigo simultaneamente para tareas de revision, busqueda de bugs o generacion de documentacion tecnica.
- Resumen y sintesis de documentos largos: informes, contratos o articulos que superen la ventana tipica de 8k-32k tokens se pueden procesar en una sola pasada.
- Prototipado de pipelines RAG en local: la combinacion de contexto largo y cuantizacion de 1,17 GB permite montar un sistema de recuperacion y generacion en un portatil Apple Silicon sin GPU dedicada.
- Clasificacion y extraccion estructurada: la generacion de salida estructurada y el tool calling facilitan tareas de extraccion de entidades o conversion de texto a JSON en aplicaciones de back-office.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra mencionada es el promedio de 53,9 en el conjunto de evaluacion de OpenBMB para el modelo base MiniCPM5-2B, sin desglose por tarea ni datos de la version cuantizada.

## Requisitos de hardware

- VRAM/unified memory estimada: ~1,17 GB solo para pesos; con overhead de contexto KV y runtime, se recomienda al menos 2-3 GB de memoria unificada para ventanas cortas y mas para contexto de 131k tokens (el coste de KV cache con GQA de 2 cabezas KV es reducido, pero crece linealmente con la longitud).
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y superiores); el formato MLX no es compatible con CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no esta pensado para GPUs NVIDIA/AMD.
- Opciones de despliegue: oMLX (https://github.com/jundot/omlx) y mlx-lm (https://github.com/ml-explore/mlx-examples/tree/main/llms/mlx_lm).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-oQ3.5e (este) | ~2,52B | 131.072 | 1,17 GB | Apache-2.0 | MLX mixed 3/5/6-bit, lm_head 6-bit |
| MiniCPM5-2B-oQ4e | ~2,52B | 131.072 | 1,38 GB | Apache-2.0 | MLX mixed 4/5/6-bit, lm_head 4-bit |
| MiniCPM5-2B-oQ3e | ~2,52B | 131.072 | 1,08 GB | Apache-2.0 | MLX mixed 3/5/6-bit, lm_head 3-bit |
| MiniCPM5-2B-oQ2.7e | ~2,52B | 131.072 | 0,98 GB | Apache-2.0 | MLX mixed 2/5/6/8-bit, lm_head 8-bit |

La comparativa se limita a las variantes de la misma familia oQ de Uraion Labs, ya que no se dispone de datos de rendimiento de modelos de otros autores en la informacion proporcionada. Frente a oQ3e, este modelo mantiene lm_head en 6 bits en lugar de 3, lo que deberia reducir la degradacion de la salida a cambio de 0,09 GB adicionales. Frente a oQ4e, sacrifica precision base (3 bits frente a 4) para ahorrar 0,21 GB.

## Limitaciones y advertencias

- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La cuantizacion a 3 bits base con mezcla 3/5/6 puede introducir degradacion en tareas de razonamiento y codigo respecto al modelo original en BF16; no hay benchmarks publicados que cuantifiquen esta perdida.
- Riesgo de alucinacion inherente a modelos de 2B, especialmente en tareas de conocimiento factual y contextos muy largos.
- El formato MLX restringe el despliegue a Apple Silicon; no es ejecutable en CUDA ni en CPU x86 sin conversion previa.
- El contexto de 131.072 tokens es el maximo nativo del modelo base; el uso efectivo puede degradarse en los extremos de la ventana.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base OpenBMB/MiniCPM5-2B y de los datasets de entrenamiento.
- El recuento de parametros figura sin verificar en la informacion de Hugging Face; no se debe inferir VRAM a partir de el.
- No se documentan mecanismos de seguridad, filtros de contenido ni evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3.5e
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- oMLX: https://github.com/jundot/omlx
- mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms/mlx_lm
- Web de Uraion Labs: https://www.uraionlabs.com
- Variante oQ8e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ8e
- Variante oQ6e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ6e
- Variante oQ5e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ5e
- Variante oQ4e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ4e
- Variante oQ3e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3e
- Variante oQ2.7e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2.7e
- Variante oQ2e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2e
