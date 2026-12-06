# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ6e-1M

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER es un checkpoint derivado del modelo base de DavidAU `Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU`, publicado por Solstice-AI. Se trata de una cuantizacion mixta en formato Apple MLX (denominada oQ6e, ~6 bits calibrada por matriz de importancia) con escalado YaRN que extiende la ventana de contexto hasta 1.048.576 tokens (1M). El modelo esta pensado para ejecutarse en Apple Silicon mediante MLX-LM y el runtime Anvil, ocupando unos 23,7 GB de memoria unificada.

El modelo parte de una arquitectura Qwen 3.8 de 27.781.427.952 parametros (~27,8B) con atencion hibrida: una mayoria de capas usan atencion lineal Gated Delta Recurrent Network (GDN) de complejidad O(1) en memoria, combinadas con capas de Grouped-Query Attention (GQA) global. Incorpora una cabeza de Multi-Token Prediction (MTP) para decodificacion especulativa y ha sido sometido a un proceso de abliteration (Project Heretic) que elimina los vectores de rechazo del alineamiento original.

Su relevancia practica reside en dos ejes: por un lado, ofrecer contexto de un millon de tokens en hardware de consumo Apple (MacBooks de 32-48 GB), algo historicamente reservado a despliegues multi-GPU; por otro, las cifras de benchmark declaradas por el autor, que situan al modelo por delante de Claude Opus 4.6 Max en 9 de 9 disciplinas evaluadas. Conviene tratar estas cifras con cautela, ya que proceden de la model card del publicador y no de una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen 3.8: atencion lineal GDN (~75% de capas) + GQA global (~25%), con cabeza MTP |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) via YaRN, factor 4.0 sobre 262.144 originales |
| Tipos de cuantizacion | MLX oQ6e (mixta ~6 bits, calibrada por importance matrix); se menciona variante 4-bit en benchmarks ARC |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repositorio | 23,7 GB |
| Modalidad | image-text-to-text (pipeline declarado) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de la familia Qwen 3.8. Aproximadamente el 75% de las capas emplean Gated Delta Recurrent Network (GDN), un mecanismo de atencion lineal con complejidad de memoria O(1) respecto a la longitud de secuencia, mientras que el 25% restante usa Grouped-Query Attention global. Esta combinacion busca mantener calidad de atencion completa en un subconjunto de capas sin pagar el coste cuadratico en todas. El modelo integra ademas una cabeza de Multi-Token Prediction (MTP) de doble flujo que genera dos tokens por paso forward, con una aceleracion declarada de 1,72x a 2,20x en Apple Silicon.

Sobre el entrenamiento original no se aportan detalles en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). Lo que si se documenta es el post-procesado: el modelo base de DavidAU aplica una fusion de pesos GAIN (Guided Activation Interleaved Normalization) para combinar checkpoints de razonamiento, seguida de una abliteration via Project Heretic que elimina los vectores de rechazo. Solstice-AI anade la cuantizacion oQ6e calibrada con matriz de importancia (`oq_imatrix_report.json`), que asigna profundidad de bits por capa segun sensibilidad, y el escalado YaRN con factor 4.0 para alcanzar el millon de tokens. El autor declara una fidelidad del 99,4% respecto a FP16.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de cadena de pensamiento (etiquetas think).
- Generacion y depuracion de codigo, con enfasis declarado en tareas de ingenieria de software agentica (SWE-bench Pro, LiveCodeBench).
- Razonamiento abstracto y cientifico (ARC-Challenge, ARC-Easy).
- Seguimiento de instrucciones complejas y restricciones multiples (IFBench).
- Control de sistemas operativos y entornos de escritorio y moviles (OSWorld, AndroidWorld).
- Flujos de trabajo multi-archivo de largo horizonte (CoWorkBench).
- Procesamiento de imagen y texto segun el pipeline declarado (image-text-to-text), aunque no se detallan capacidades de vision en la model card.
- Capacidades multilingues limitadas a ingles y chino.
- Contexto largo de hasta 1M tokens para analisis de repositorios completos o documentos extensos.
- Sin mecanismos de rechazo (modelo uncensored), lo que permite respuestas sin filtros corporativos.
- Soporte de tool calling y function calling: no se documenta explicitamente en la informacion disponible.

## Casos de uso

- Refactorizacion de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un arbol de codigo extenso y proponer cambios coherentes entre modulos sin perder referencias cruzadas, algo inviable con ventanas de 32k o 128k.
- Agente de ingenieria de software en CI/CD: integrado en pipelines para resolver issues, generar parches y ejecutar pruebas, aprovechando las cifras declaradas en SWE-bench Pro y QwenSWEBench.
- Automatizacion de control de escritorio: el rendimiento declarado en OSWorld-Verified (84,3%) lo hace candidato para agentes que operan interfaces graficas, rellenan formularios o gestionan aplicaciones de escritorio.
- Asistencia en investigacion cientifica: con ARC-C en 735, puede emplearse para razonamiento abstracto, generacion de hipotesis y sintesis de literatura extensa dentro de una unica ventana de contexto.
- Desarrollo en local sobre Mac: el checkpoint cabe en 23,7 GB, por lo que un MacBook de 32 GB puede ejecutarlo con MLX-LM sin conexion a servicios en la nube, util para entornos con requisitos de confidencialidad.
- Analisis de documentacion legal o tecnica de gran volumen: contratos, especificaciones o manuales de cientos de miles de tokens pueden procesarse en una sola pasada para extraccion de clausulas o resumenes estructurados.
- Generacion de codigo sin restricciones de contenido: para desarrollo de herramientas de seguridad, pentesting o sistemas donde los filtros de rechazo resultan contraproducentes.
- Prototipado de agentes multi-paso en movilidad: el rendimiento declarado en AndroidWorld (81,9%) sugiere uso en automatizacion de flujos moviles, aunque la ejecucion del modelo en si requiere Apple Silicon.

## Benchmarks y rendimiento

Cifras declaradas por el publicador en la model card, evaluadas bajo el harness de Claude Code (temperature=1.0, top_p=0.95). No proceden de una evaluacion independiente.

| Suite | Enfoque | Qwen3.8-27B TURBO | Claude Opus 4.6 Max | Diferencia |
|---|---|---|---|---|
| SWE-bench Pro | Ingenieria de software agentica | 61,7% | 53,4% | +8,3% |
| LiveCodeBench v6 | Resolucion de problemas en tiempo real | 90,3% | 88,8% | +1,5% |
| QwenSWEBench | Depuracion de repositorio completo | 79,0% | 63,8% | +15,2% |
| OSWorld-Verified | Control de SO | 84,3% | 72,7% | +11,6% |
| AndroidWorld | Autonomia en SO movil | 81,9% | 62,0% | +19,9% |
| IFBench | Seguimiento de restricciones | 79,5% | 62,5% | +17,0% |
| CoWorkBench | Flujos multi-archivo de largo horizonte | 70,7% | 68,2% | +2,5% |
| ARC-C | Abstraccion cientifica | 735 (8-bit) / 719 (4-bit) | ~710-720 | Tier frontera |
| ARC-E | Sentido comun basico | 882 | ~870 | Por encima del frontera cerrado |

## Requisitos de hardware

- VRAM/memoria unificada: ~23,7 GB para el checkpoint oQ6e completo. En Macs con memoria unificada, esto deja margen en equipos de 32 GB y resulta holgado en 48 GB.
- GPU recomendadas: Apple Silicon exclusivamente (M1 Pro/Max/Ultra en adelante). El formato MLX no es compatible con CUDA ni ROCm.
- Cabe en GPU de consumo: si, en MacBook Pro y Mac Studio con 32 GB o mas de memoria unificada. No es ejecutable en GPUs NVIDIA o AMD de consumo por el formato.
- Opciones de despliegue: MLX-LM y el runtime Anvil (Metal) de Solstice-Labs. No hay versiones GGUF, vLLM ni TGI en este repositorio.
- Latencia y throughput: el autor declara una aceleracion de 1,72x a 2,20x por la cabeza MTP en Apple Silicon, pero no se publican cifras absolutas de tokens por segundo.
- Nota sobre contexto: alcanzar los 1M tokens reales requiere memoria adicional para la cache KV, que no esta cuantificada en la informacion disponible y puede exceder la capacidad de equipos de 32 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Solstice-AI Qwen3.8-27B TURBO oQ6e (este) | ~27,8B | 1M (YaRN) | MLX oQ6e | Apache 2.0 | Solo Apple Silicon; abliterated |
| DavidAU Qwen3.8-27B Cold Fusion (base) | ~27,8B | 262k original | safetensors | Apache 2.0 | Modelo origen sin cuantizar ni escalado YaRN |
| Qwen 3.8 27B (upstream, referencia) | ~27,8B | no disponible | safetensors | Apache 2.0 | Sin abliteration ni fusion GAIN |

La comparacion con alternativas de otros fabricantes (Llama, Mistral, DeepSeek) no esta disponible en la informacion proporcionada, ya que no se aportan especificaciones de esos modelos.

## Limitaciones y advertencias

- Las cifras de benchmark proceden exclusivamente del publicador, bajo un harness propio (Claude Code) y sin replicacion independiente. La afirmacion de superar a Claude Opus 4.6 Max en 9 de 9 disciplinas debe considerarse no verificada.
- Modelo abliterated: la eliminacion de vectores de rechazo implica ausencia de filtros de seguridad. Puede generar contenido danino, ilegal o eticamente problematico sin advertencia. No apto para aplicaciones orientadas a usuario final sin capas de moderacion externas.
- Riesgo de alucinacion inherente a modelos de esta escala, agravado por el contexto de 1M tokens: la atencion sobre ventanas muy largas puede degradar la fidelidad en el centro de la secuencia.
- Idiomas limitados a ingles y chino. El rendimiento en castellano no esta documentado y probablemente sea inferior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base incorpora pesos derivados de Qwen; conviene revisar los terminos del modelo upstream y del checkpoint de DavidAU antes de un despliegue comercial.
- Dependencia de hardware: el formato MLX restringe la ejecucion a Apple Silicon. No hay versiones para CUDA, lo que limita su uso en infraestructura de servidores convencional.
- El contexto de 1M depende de escalado YaRN con factor 4.0; la calidad en los extremos de la ventana puede diferir de la observada en longitudes nativas de 262k.
- El pipeline declarado es image-text-to-text, pero no se documentan capacidades de vision ni evaluaciones multimodales, lo que genera incertidumbre sobre el soporte real de imagenes.
- Proyecto con 431 descargas y 1 like en el momento de la consulta: ecosistema pequeno, poca validacion comunitaria y riesgo de falta de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ6e-1M
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Notas de reproduccion: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ6e-1M/tree/main/reproduce
- Runtime Anvil: https://github.com/Solstice-Labs/anvil
