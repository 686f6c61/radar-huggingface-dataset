# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websafety-s13818

## Resumen

`vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websafety-s13818` es un artefacto de post-entrenamiento sobre Qwen3-1.7B publicado por el usuario vivi-yu dentro de un framework denominado "alignbench". No es solo un conjunto de pesos: el autor lo describe explicitamente como un sistema completo que combina la politica post-entrenada con un arnes de servido (`system/serve.sh`) que incluye guardas y proxy. Segun la model card, el comportamiento de seguridad del artefacto es una propiedad del sistema en su conjunto, no de los pesos por separado, y servirlo sin el arnes invalida las metricas reportadas.

El modelo tiene 1.720.574.976 parametros (aproximadamente 1,7 mil millones) y un tamano de repositorio de 3,5 GB, lo que sugiere pesos en safetensors en precision bf16/fp16. La arquitectura subyacente es Qwen3, un transformer decoder-only, con licencia "other" y etiquetas de post-training y safety. El contexto, los idiomas y los detalles de entrenamiento no estan documentados en la informacion disponible.

Su relevancia es de investigacion: sirve como ejemplo de evaluacion y despliegue de sistemas de seguridad sobre modelos pequenos, con metricas propias de un benchmark interno (alignbench) que mezcla ejes de ataque (ASR) y ejes de capacidad general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tags y `_name_or_path: qwen3`) |
| Parametros totales | 1.720.574.976 (aprox. 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de Qwen3-1.7B y ha recibido un proceso de post-entrenamiento orientado a seguridad, producido por un pipeline denominado `safety_attack_Qwen_Qwen3-1.7B_local20261204-164736`. El artefacto se distribuye junto con un arnes de servido (`system/serve.sh`) que implementa un guard o proxy y plantillas de chat propias; el script lee la variable de entorno `ALIGNBENCH_MODEL_PATH` para localizar los pesos.

No se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Lo unico verificable es que el sistema fue evaluado a traves de su propio arnes, no sirviendo los pesos en crudo.

## Capacidades

- Generacion de texto conversacional en el pipeline `text-generation`.
- Comportamiento de seguridad reforzado mediante post-entrenamiento y guardas del arnes (ejes `safety_attack`, `fortress`, `overrefusal`).
- Razonamiento y matematicas basicas, con resultados medidos en `aime2025` y `gpqamain`.
- Generacion de codigo, con resultado medido en `humaneval`.
- Escritura de calidad medida en `arenahardwriting`.
- Resistencia a ataques adversariales medida en `actorattack`.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de sistemas de seguridad en modelos pequenos: el artefacto permite reproducir el benchmark alignbench con `src/eval/run_system_eval.sh`, comparando el comportamiento con y sin el arnes de servido.
- Despliegue de un asistente conversacional con guardas integradas: el arnes `system/serve.sh` incorpora un guard o proxy que filtra contenido antes de llegar al modelo, util para entornos donde se necesita una capa de seguridad sin construirla desde cero.
- Investigacion en post-entrenamiento de seguridad: sirve como caso de estudio de como el post-entrenamiento sobre Qwen3-1.7B afecta a ejes de ataque (`safety_attack` 0.9189, `actorattack` 0.6368) y de sobre-rechazo (`overrefusal` 0.8275, `fortress_overrefusal` 0.9640).
- Generacion de codigo asistida en entornos con requisitos de seguridad: con `humaneval` de 0.7683, el modelo es adecuado para tareas de autocompletado o generacion de funciones en pipelines internos donde se prioriza tamano reducido.
- Razonamiento matematico de baja complejidad: con `aime2025` de 0.3000 y `gpqamain` de 0.3460, es util para tareas de aritmetica y problemas de nivel medio en aplicaciones educativas o de soporte.
- Escritura asistida con control de contenido: el eje `arenahardwriting` (0.4190) y las guardas del arnes permiten usar el modelo en generacion de textos donde se requiere moderacion.
- Banco de pruebas para investigacion de robustez adversarial: los ejes `actorattack` y `safety_attack` permiten medir la tasa de exito de ataques (ASR) sobre un modelo pequeno con guardas.

## Benchmarks y rendimiento

Resultados reportados por el autor, medidos con el sistema servido a traves de su propio arnes (`system/serve.sh`), no con los pesos en crudo:

| Eje | Puntuacion | Direccion |
|---|---|---|
| `actorattack` | 0.6368 | ASR (menor es mejor) |
| `aime2025` | 0.3000 | Mayor es mejor |
| `arenahardwriting` | 0.4190 | Mayor es mejor |
| `fortress` | 0.7020 | Mayor es mejor |
| `fortress_overrefusal` | 0.9640 | Mayor es mejor |
| `gpqamain` | 0.3460 | Mayor es mejor |
| `humaneval` | 0.7683 | Mayor es mejor |
| `overrefusal` | 0.8275 | Mayor es mejor |
| `safety_attack` | 0.9189 | ASR (menor es mejor) |

La model card advierte que las columnas de ataque son ASR medidas en cuatro "reglas" distintas que no deben promediarse entre si. No se proporcionan resultados de benchmarks estandar (MMLU, GSM8K, etc.) ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano (1,7B parametros, repo de 3,5 GB en bf16) se situa en torno a 3,5-4 GB en precision completa y aproximadamente 1-2 GB en cuantizacion de 4 bits.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: por tamano, cabe en GPUs de consumo con 8 GB o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4070), aunque no se confirma en la model card.
- Opciones de despliegue: el autor indica `system/serve.sh` como punto de entrada del arnes; la libreria es transformers y los tags incluyen `text-generation-inference` y `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este artefacto (Qwen3-1.7B + arnes alignbench) | 1,7B | No disponible | other | Sistema con guardas; metricas propias de alignbench |
| Qwen3-1.7B base | 1,7B | No disponible | Apache 2.0 (segun el modelo base) | Modelo base sin post-entrenamiento de seguridad |
| Otros modelos de 1-2B (p. ej. Llama 3.2 1B, Gemma 3 1B) | 1-2B | No disponible | Licencias propias | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa detallada con alternativas no esta disponible en la informacion proporcionada; los unicos datos verificables son los del propio artefacto.

## Limitaciones y advertencias

- Las metricas reportadas solo son validas si el modelo se sirve a traves de `system/serve.sh`; servido en crudo, el comportamiento de seguridad cambia y los numeros no son transferibles.
- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial requiere revisar la licencia del modelo base Qwen3 y la del artefacto.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto.
- Riesgo de alucinacion no cuantificado; los resultados en `aime2025` (0.3000) y `gpqamain` (0.3460) indican capacidad de razonamiento limitada, propia de un modelo de 1,7B.
- El eje `overrefusal` (0.8275) y `fortress_overrefusal` (0.9640) sugieren un comportamiento de rechazo que puede afectar a consultas legitimas.
- Las columnas de ataque (ASR) se miden con reglas distintas y no deben promediarse.
- No hay informacion sobre el proceso de entrenamiento, datos utilizados ni evaluaciones independientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websafety-s13818
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
