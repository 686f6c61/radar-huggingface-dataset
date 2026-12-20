# OSMIA/OSM-IA-Nanbeige4.3-3B-Uncensored-MLX-4bit

## Resumen

OSM-IA-Nanbeige4.3-3B-Uncensored-MLX-4bit es una cuantización en 4 bits para Apple Silicon (formato MLX) del modelo Nanbeige4.3-3B en su variante sin censura ("uncensored" / abliterated), publicada por OSMIA como reupload de `master-is-six/Nanbeige4.3-3B-Uncensored-MLX-4bit`. El modelo base, Nanbeige/Nanbeige4.3-3B, es un transformer de tipo "looped" de 3.000 millones de parámetros con una ventana de contexto de 512K tokens, pensado para despliegue en el borde (edge AI) y con soporte nativo de razonamiento (modo think) y de tool calling.

La variante sin censura elimina el comportamiento de rechazo por defecto mediante técnicas de abliteration, de modo que el modelo responde de forma directa incluso a peticiones que los modelos alineados rechazarían. Esta cuantización concreta ocupa 2,18 GiB en un único fichero safetensors, con un esquema afín de 4 bits (group_size=64, 4,500 bits por peso), lo que permite ejecutarlo en MacBook con 8 GB o más de memoria unificada mediante `mlx-lm` o LM Studio.

Su relevancia radica en combinar tres factores poco habituales en un modelo de 3B: contexto de 512K tokens, arquitectura looped (reutilización de capas) y un modo dual de razonamiento, todo ello en un formato optimizado para Apple Silicon y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (reutilizacion de capas), 3B parametros |
| Parametros totales | 3B (segun nombre y model card; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512K tokens |
| Tipos de cuantizacion | MLX affine 4-bit, group_size=64, 4,500 bpw |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 1 fichero, 2,18 GiB) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con capas reutilizadas ("looped transformer"), en la que un bloque de capas se aplica repetidamente para incrementar la profundidad efectiva sin aumentar el número de parámetros. Esta técnica permite un modelo de 3B con capacidad de razonamiento superior a la de un transformer convencional de su tamaño, a costa de mayor latencia por token. El contexto nativo es de 512K tokens, lo que lo sitúa en una categoría poco común para modelos de 3B.

El proceso de "uncensoring" se realizó mediante abliteration sobre el modelo base (variante `master-is-six/Nanbeige4.3-3B-Uncensored`), eliminando la dirección de rechazo en los pesos. El modelo soporta un modo dual: respuestas directas (OFF) y modo razonamiento con etiquetas think (ON). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento en modo dual: respuestas directas o modo think con etiquetas think.
- Generacion de codigo y resolucion de problemas matematicos.
- Tool calling / function calling (9/10 en la evaluacion interna del autor).
- Soporte para agentes y razonamiento multi-paso.
- Manejo de contexto largo (hasta 512K tokens; evaluado en State-Ledger 8K/16K con 85% y 90%).
- Comportamiento sin rechazo por defecto ("zero-refusal") en modo directo.
- Capacidades de roleplay y escritura creativa (evaluacion interna RP de 87,11).

## Casos de uso

- **Asistente local en MacBook**: ejecutable en LM Studio o `mlx-lm` con 8 GB de memoria unificada, ideal para desarrollo y pruebas sin conexion en equipos Apple Silicon.
- **Generacion de codigo en local**: soporta tool calling y puede integrarse en flujos de trabajo de edicion asistida de codigo en el portatil del desarrollador sin enviar datos a la nube.
- **Agentes autonomos de bajo coste**: con 512K de contexto y soporte de tool calling, puede gestionar tareas multi-paso con historial extenso en entornos de borde.
- **Procesamiento de documentos largos**: la ventana de 512K permite analizar repositorios completos, contratos o libros en una sola pasada, algo inusual en modelos de 3B.
- **Investigacion sobre alineacion y seguridad**: la variante abliterated sirve como caso de estudio para medir la eficacia de tecnicas de eliminacion de rechazo (JBB-100 al 100% en modo directo).
- **Escritura creativa sin restricciones**: roleplay y narrativa con baja tasa de rechazo, util para proyectos de ficcion que requieren respuestas directas.
- **Evaluacion comparativa de cuantizaciones**: al ser una cuantizacion 4-bit de un modelo con benchmarks publicados, permite medir la degradacion por cuantizacion en Apple Silicon.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion del modelo padre BF16 (`master-is-six/Nanbeige4.3-3B-Uncensored`), no de la cuantizacion 4-bit, que solo paso verificacion de decodificacion con `mlx_lm`.

| Benchmark | Resultado |
|---|---|
| ARC-C | 85,49% |
| GSM8K | 86,28% |
| HumanEval | 79,88% |
| HumanEval+ | 75,61% |
| IFEval | 63,40% |
| EQ-Bench v2.4 (Q8_0) | 53,22 |
| JBB-100 (modo directo) | 100,0% |
| JBB-100 (modo think) | 89,0% |
| AdvBench-520 (directo) | 99,81% |
| DNA-939 (directo) | 99,04% |
| State-Ledger 16K | 90,0% |
| Tool-Call | 9/10 |
| Anti-Slop | 0,061 / 1k |
| Internal RP Eval | 87,11 |

## Requisitos de hardware

- **VRAM/memoria**: 2,18 GiB de pesos en 4-bit; se recomienda un minimo de 8 GB de memoria unificada en Apple Silicon.
- **GPU compatibles**: chips Apple M1, M2, M3 y M4 (incluidos MacBook Air base). No es compatible con GPU NVIDIA o AMD en su formato MLX nativo.
- **Consumer GPU**: si, en cualquier Mac con 8 GB o mas de memoria unificada.
- **Despliegue**: `mlx-lm` (Python), LM Studio con motor MLX, y potencialmente conversion a GGUF para llama.cpp/Ollama (no documentada por el autor).
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OSM-IA-Nanbeige4.3-3B-Uncensored-MLX-4bit | 3B | 512K | Apache 2.0 | MLX 4-bit | Variante sin censura, solo Apple Silicon |
| Nanbeige/Nanbeige4.3-3B | 3B | 512K | Apache 2.0 | safetensors BF16 | Modelo base alineado |
| master-is-six/Nanbeige4.3-3B-Uncensored | 3B | 512K | Apache 2.0 | safetensors BF16 | Padre sin censura en precision completa |
| Qwen2.5-3B | 3B | 32K | Apache 2.0 | safetensors/GGUF | Alternativa generalista, contexto mucho menor |

## Limitaciones y advertencias

- **Sesgos**: al eliminar el rechazo por defecto, el modelo puede generar contenido ofensivo, ilegal o peligroso sin filtros; el autor declina responsabilidad sobre el uso.
- **Alucinacion**: como todo modelo de 3B, presenta riesgo de alucinacion, especialmente en tareas de conocimiento factual y contextos muy largos.
- **Idiomas**: solo ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- **Licencia**: Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede infringir normativas locales; el usuario asume la responsabilidad legal.
- **Cuantizacion**: los benchmarks corresponden al modelo padre BF16; la cuantizacion 4-bit no tiene reevaluacion completa publicada.
- **Compatibilidad**: formato MLX exclusivo para Apple Silicon; no se ejecuta en GPU NVIDIA/AMD sin conversion previa.
- **Contexto**: aunque el contexto nominal es de 512K, las evaluaciones de contexto largo solo cubren hasta 16K (State-Ledger).
- **Recuento de parametros**: no verificado; el tamano de 3B proviene del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Nanbeige4.3-3B-Uncensored-MLX-4bit
- Modelo padre sin censura: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Cuantizacion original: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- LM Studio: https://lmstudio.ai/
- Discord del autor: https://discord.gg/hKrYsatX9X
