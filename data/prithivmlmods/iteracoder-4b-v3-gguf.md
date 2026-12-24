# prithivMLmods/IteraCoder-4B-v3-GGUF

## Resumen

IteraCoder-4B-v3-GGUF es la distribucion cuantizada en formato GGUF de IteraCoder-4B-v3, un modelo de 4.326.350.848 parametros (~4,33 mil millones) desarrollado por IteraCompute y publicado en el Hub por prithivMLmods. Parte de Qwen/Qwen3.5-4B (commit fijado 851bf6e8) y se ha afinado mediante un pipeline de LoRA SFT en dos etapas mas ORPO monolitico para tareas de programacion, ingenieria de software y uso estructurado de herramientas con razonamiento adaptativo. Es relevante porque conserva intactos los tensores del codificador visual (297 tensores `model.visual.*`) y los de Multi-Token Prediction para decodificacion especulativa (15 tensores `mtp.*`), algo que los utilitarios de exportacion habituales suelen descartar, lo que le permite ejecutar inferencia multimodal y aceleracion especulativa en local sin modelo borrador separado.

El modelo base logra un 75,0% de Pass@1 en la suite IteraCoder-36-Deterministic-Eval-v1 (frente al 58,3% del modelo de partida, +16,7 pp) y reduce un 24,0% los tokens de razonamiento (428,1 a 325,4), con una mejora de velocidad de 1,28 veces por peticion. Esta distribucion GGUF ofrece cuantizaciones desde 3 bits (2,02 GB) hasta BF16 completo (8,67 GB), lo que lo sitúa en el rango de GPU de consumo y dispositivos edge. Se publica bajo licencia Apache 2.0 y en idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B con vision encoder (`model.visual.*`), cabezas Multi-Token Prediction (`mtp.*`) y razonamiento adaptativo; 738 tensores en BF16, 8,68 GiB |
| Parametros totales | 4.326.350.848 (~4,33 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M (quantizados con importance matrix / imatrix) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo con 78,8 GB de tamano total); el modelo base se distribuye tambien en BF16 nativo, NVFP4 (`IteraCoder-4B-v3-FP8`) y OCP MXFP4 |

## Arquitectura y entrenamiento

IteraCoder-4B-v3 se construye sobre Qwen/Qwen3.5-4B (commit 851bf6e8) mediante un afinado en dos etapas: LoRA SFT seguido de ORPO monolitico, con rango r=16 y alpha=16 aplicado sobre 200 proyecciones lineales del backbone linguistico. El dataset de entrenamiento es IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, compuesto por 1.445 ventanas SFT y 505 pares contrastivos ORPO; conviene notar que la etapa 2 registro 0 pasos de optimizador en `training-run.json`, por lo que el efecto real del refinamiento ORPO puede ser limitado. Los tags del modelo mencionan tambien rslora, LoRA+, RLVR y GRPO como tecnicas asociadas al desarrollo.

La innovacion tecnica principal es la fusion de deltas directamente sobre los shards `safetensors` en bruto en lugar de usar utilitarios de exportacion estandar. Asi se preservan bit a bit los 297 tensores del codificador visual y los 15 tensores de Multi-Token Prediction. Estos ultimos integran en los propios pesos cabezas adicionales que predicen varios tokens futuros en un solo forward pass, habilitando decodificacion especulativa local sin modelo borrador externo y empaquetado especifico de MTP. La cuantizacion GGUF emplea calibracion con importance matrix (imatrix) para minimizar la perdida de calidad en los niveles de 3 y 4 bits.

## Capacidades

- Generacion de texto y codigo, con enfasis en programacion Python, correccion de bugs y tareas SWE ejecutables.
- Razonamiento adaptativo: modo de "thinking" con etiquetas think, por defecto activado (`enable_thinking=True`) y con reduccion del 24,0% en tokens de razonamiento respecto al modelo base.
- Uso estructurado de herramientas (tool calling y function calling), con parser `qwen3_xml` en vLLM y parser de razonamiento `qwen3`.
- Comportamiento orientado a agentes y razonamiento multi-paso orientado a entornos edge.
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`) gracias a la preservacion del codificador visual.
- Decodificacion especulativa interna mediante Multi-Token Prediction (MTP).
- Soporte de conversacion multi-turno en ingles.
- Matematica algoritmica y problemas de sistemas.

## Casos de uso

- Asistente de programacion en local: con cuantizaciones IQ4_XS o Q4_K_M (2,62-2,82 GB) puede ejecutarse en portatiles y corregir codigo Python sin conexion, dada su tasa de exito del 66,7% en tareas de correccion de bugs ejecutables.
- Integracion en pipelines de CI/CD: el soporte de tool calling con parser `qwen3_xml` permite exponer el modelo tras vLLM y usarlo para revisiones automatizadas, generacion de tests o analisis de fallos de compilacion.
- Agentes autonomos para tareas de software: su entrenamiento con SFT de agentes y el razonamiento adaptativo lo hacen adecuado para bucles multi-paso de planificacion y ejecucion de herramientas.
- Despliegue en dispositivos edge: las versiones de 3 bits (desde 2,02 GB) caben en equipos con poca RAM o VRAM y mantienen calidad utilizable, segun las notas del autor.
- Aplicaciones de accesibilidad multimodal: al conservar el codificador visual, puede procesar capturas de pantalla o imagenes junto a texto para describir interfaces o extraer informacion de diagramas.
- Servicios de atencion al desarrollador: con inferencia acelerada por MTP y un 24,0% menos de tokens de razonamiento, es viable atender peticiones de soporte tecnico en tiempo real con coste computacional bajo.

## Benchmarks y rendimiento

Evaluacion determinista (`do_sample=False`, `max_new_tokens=512`, `enable_thinking=True`) sobre la suite de 36 tareas IteraCoder-36-Deterministic-Eval-v1:

| Metrica | Modelo de partida | IteraCoder-4B-v3 | Diferencia |
|---|---|---|---|
| Pass@1 global | 58,3% | 75,0% | +16,7 pp |
| Correccion de bugs Python/SWE (ejecutable) | 41,7% | 66,7% | +25,0 pp |
| Matematica sistemica/algoritmica | 33,3% | 66,7% | +33,4 pp |
| Precision en tool use estructurado | 100,0% | 91,7% | -8,3 pp |
| Tokens think medios | 428,1 | 325,4 | -24,0% |
| Tokens think en tareas fast-tier | no disponible | no disponible | -44,3% |
| Tiempo por peticion | 34,06 s | 26,71 s | 1,28x mas rapido |

## Requisitos de hardware

- VRAM estimada: ~8,7 GB en BF16, ~2,8 GB en Q4_K_M, ~2,6 GB en IQ4_XS e IQ4_NL, y ~2,0 GB en las variantes IQ3 de menor tamano. Conviene anadir margen para el contexto KV y el codificador visual.
- GPU recomendadas: RTX 4090 o RTX 3090 para BF16 completo; GPUs de 4-8 GB (RTX 3060, RTX 4060, GPUs integradas con memoria compartida) para cuantizaciones de 4 bits.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con 4 GB o mas usando IQ4_XS o Q4_K_M; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`), vLLM (con parser `qwen3_xml` y `qwen3`), Transformers; el repo esta marcado como compatible con endpoints y text-generation-inference.
- Latencia y throughput: no se publican cifras de tokens/s; la model card reporta 26,71 s por peticion en la suite de evaluacion (frente a 34,06 s del modelo base) con decodificacion especulativa MTP activa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-4B-v3-GGUF | 4,33 mil millones | no disponible | 75,0% Pass@1 en suite propia; 91,7% tool use | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (modelo de partida) | 4 mil millones aprox. | no disponible | 58,3% Pass@1 en la misma suite | no disponible en la informacion | Hugging Face |
| Alternativas de ~4B en formato GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks publicos comparables con otros modelos de la misma categoria en la informacion proporcionada; la unica comparacion documentada es frente a su modelo de partida.

## Limitaciones y advertencias

- Solo admite ingles, segun el campo `language` del Hub; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- La etapa 2 de ORPO registro 0 pasos de optimizador, por lo que la alineacion contrastiva esperada del pipeline puede no estar aplicada en la practica y conviene validar el comportamiento antes de produccion.
- El uso de herramientas estructuradas empeora respecto al modelo base (100,0% a 91,7%), asi que los agentes que dependen criticamente de tool calling deben probarse exhaustivamente.
- Riesgo de alucinacion en codigo: el Pass@1 global del 75,0% implica que aproximadamente una de cada cuatro tareas de la suite falla; es previsible que aparezcan APIs o dependencias inventadas en casos menos habituales.
- Los benchmarks reportados proceden de una suite propia de 36 tareas, pequena y no independiente; los numeros no son directamente comparables con MMLU, HumanEval o GSM8K.
- Las cuantizaciones IQ3_XXS e IQ3_S tienen calidad "lower"/"usable" segun el propio autor; para produccion se recomienda IQ4_XS, IQ4_NL o Q4_K_M.
- La longitud de contexto no esta documentada en la informacion disponible; el uso en tareas con ventanas largas requiere verificacion independiente.
- La licencia Apache 2.0 permite uso comercial, pero se debe revisar la licencia del modelo de partida Qwen3.5-4B, no detallada aqui, por si introduce condiciones adicionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/IteraCoder-4B-v3-GGUF
- Modelo base: IteraCompute/IteraCoder-4B-v3 (referenciado en el Hub, sin URL directa en la informacion)
- Modelo de partida: Qwen/Qwen3.5-4B (commit 851bf6e8)
- Dataset de entrenamiento: IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Build NVFP4: IteraCoder-4B-v3-FP8 (mencionado en la model card, sin URL directa)
