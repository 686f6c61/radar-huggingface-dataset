# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ6e

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ6e es una cuantizacion en formato MLX de precision mixta (oQ6e) del modelo Qwen3.8-27B Cold Fusion, desarrollado originalmente por DavidAU y empaquetado para Apple Silicon por Solstice-AI. El modelo base es un merge de pesos sobre la familia Qwen 3.8 de 27.781 millones de parametros, publicado como checkpoint "uncensored" (alineamiento ablacionado mediante Project Heretic) y orientado a razonamiento, generacion de codigo y flujos agénticos.

La relevancia de esta release concreta es de infraestructura: adapta el modelo original al runtime MLX de Apple con cuantizacion mixta calibrada por matriz de importancia, de modo que el checkpoint completo ocupa 23,7 GB y puede servirse en MacBooks con 32-48 GB de memoria unificada. La model card declara contexto nativo de 262.144 tokens, atencion lineal hibrida en el 75% de las capas y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa.

Conviene tratar con cautela las afirmaciones de la model card: el autor declara una victoria "9 de 9" frente a Claude Opus 4.6 Max en un arnes propio, y las cifras de ARC-C (735) y ARC-E (882) no son verificables de forma independiente. La ficha recoge esos datos como declaraciones del autor, no como resultados auditados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen 3.8: 75% capas de atencion lineal GDN (Gated Delta Recurrent Network) y 25% GQA global; cabeza MTP de decodificacion especulativa |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens (262K), declarado como nativo |
| Tipos de cuantizacion | MLX oQ6e (precision mixta ~6 bits calibrada por matriz de importancia); la model card menciona tambien una variante 4-bit para ARC-C |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); repo de 23,7 GB |
| Modalidad | image-text-to-text (segun pipeline_tag de Hugging Face) |
| Modelo base | DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU |
| Fecha de creacion / actualizacion | 2026-09-08 / 2026-12-06 |
| Descargas / likes | 125 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de la familia Qwen 3.8. Segun la model card, el 75% de las capas emplean atencion lineal GDN con complejidad de memoria O(1) y el 25% restante usa atencion global con Grouped-Query Attention, lo que permite sostener ventanas de 262K tokens sin el coste cuadratico de un transformer denso convencional. Sobre esa base, DavidAU aplica un merge de pesos denominado GAIN (Guided Activation Interleaved Normalization), que combina los pesos de mayor rendimiento en razonamiento sin degradacion declarada, y una ablacion de alineamiento (Project Heretic) que elimina los vectores de rechazo corporativos del modelo ajustado.

No se dispone de informacion sobre el volumen de tokens de preentrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo original. La model card tampoco detalla el proceso de destilacion o merge mas alla de la nomenclatura GAIN. La innovacion tecnica documentada de esta release es doble: por un lado, la cuantizacion oQ6e guiada por un informe de matriz de importancia (`oq_imatrix_report.json`) que asigna profundidad de bits por capa y preserva, segun el autor, el 99,4% de la fidelidad FP16; por otro, la cabeza MTP de doble flujo que genera dos tokens por pasada y que el autor cifra en una aceleracion de 1,72x a 2,20x en Apple Silicon.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de cadena de pensamiento (etiquetas think).
- Generacion y depuracion de codigo, con enfasis declarado en tareas de SWE-bench y SWE-bench Pro.
- Razonamiento cientifico abstracto (ARC-Challenge) y sentido comun (ARC-Easy), segun metricas del autor.
- Control de ordenador y autonomia en entornos de escritorio y moviles (OSWorld, AndroidWorld), segun la model card.
- Seguimiento de restricciones complejas (IFBench) y flujos de trabajo multiarchivo de largo horizonte (CoWorkBench).
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la model card no detalla la torre visual.
- Soporte de tool calling y function calling: no documentado explicitamente en la informacion disponible.
- Capacidades agénticas: declaradas a traves de los benchmarks de SWE y OSWorld, sin detalle de protocolo.
- Multilingue limitado a ingles y chino.
- Modo "uncensored": ausencia deliberada de rechazos ante peticiones sensibles.

## Casos de uso

- Desarrollo de software agéntico: el modelo esta optimizado para tareas de reparacion de repositorios y resolucion de issues; su contexto de 262K permite cargar arboles de proyecto completos y mantener el estado de una sesion de depuracion larga sin truncar.
- Asistente de codigo en local para equipos con Mac: al ocupar 23,7 GB en formato oQ6e, puede ejecutarse en un MacBook de 32-48 GB sin GPU dedicada, lo que facilita entornos de desarrollo con datos que no salen del portatil.
- Automatizacion de control de escritorio y movil: los resultados declarados en OSWorld y AndroidWorld lo situan como candidato para agentes que operan interfaces graficas, por ejemplo en pruebas de regresion de aplicaciones.
- Analisis de repositorios grandes: la ventana de 262K tokens permite resumir, auditar o refactorizar codebases de decenas de miles de lineas en una sola pasada, util en revisiones de seguridad internas.
- Generacion de codigo en pipelines de CI: con la cabeza MTP y el runtime Anvil o MLX-LM, se puede exponer como servicio HTTP local para sugerencias, generacion de tests o correccion automatica de parches.
- Investigacion en alineamiento y seguridad: la ablacion de rechazos lo hace util para estudiar comportamiento de modelos sin filtros, red teaming y evaluacion de riesgos en entornos controlados.
- Prototipado de agentes multi-paso en chino e ingles: sirve para flujos conversacionales bilingues con contexto largo, como atencion tecnica interna o extraccion de requisitos de documentacion extensa.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, obtenidos con el arnes de evaluacion de Claude Code a 256K de contexto (temperature=1.0, top_p=0.95). No son resultados verificados de forma independiente.

| Suite | Enfoque | Modelo | Claude Opus 4.6 Max | Margen declarado |
|---|---|---|---|---|
| SWE-bench Pro | Ingenieria de software agéntica | 61,7% | 53,4% | +8,3 |
| LiveCodeBench v6 | Resolucion de problemas en tiempo real | 90,3% | 88,8% | +1,5 |
| QwenSWEBench | Depuracion de repositorios completos | 79,0% | 63,8% | +15,2 |
| OSWorld-Verified | Control de ordenador | 84,3% | 72,7% | +11,6 |
| AndroidWorld | Autonomia en SO movil | 81,9% | 62,0% | +19,9 |
| IFBench | Seguimiento de restricciones | 79,5% | 62,5% | +17,0 |
| CoWorkBench | Flujos multiarchivo de largo horizonte | 70,7% | 68,2% | +2,5 |
| ARC-C | Abstraccion cientifica | 735 (8-bit) / 719 (4-bit) | ~710-720 | Tier frontier |
| ARC-E | Sentido comun basico | 882 | ~870 | Por encima del frontier cerrado |

No se han publicado resultados independientes de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 23,7 GB para el checkpoint oQ6e completo; la model card lo situa en MacBooks de 32-48 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con Metal, requisito del runtime MLX; no se documenta soporte CUDA en esta release.
- GPU de consumo: cabe en Mac con 32 GB o mas de memoria unificada; en el ecosistema NVIDIA no hay confirmacion de que el formato MLX sea utilizable.
- Despliegue: Anvil Runtime (Metal) como opcion recomendada por el autor y MLX-LM como alternativa; vLLM, llama.cpp, Ollama y TGI no estan soportados para este formato.
- Latencia y throughput: el autor declara una aceleracion de 1,72x a 2,20x por la cabeza MTP en Apple Silicon; no se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Este modelo (Solstice-AI oQ6e) | 27,78B | 262K | Apache 2.0 | MLX, Apple Silicon | Cuantizacion mixta ~6 bits, sin censura |
| Modelo base DavidAU Cold Fusion | 27,78B | 262K (declarado) | Apache 2.0 | safetensors | Sin cuantizar; origen del merge GAIN |
| Qwen 3.8 27B (familia original) | 27B aprox. | no disponible | Apache 2.0 | safetensors | Referencia de arquitectura; sin ablacion |
| Claude Opus 4.6 Max | no disponible | no disponible | Propietaria | API | Comparativa declarada por el autor, no reproducible |

No se dispone de datos suficientes para comparar con otras alternativas abiertas de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de benchmarks proceden exclusivamente del autor y de un arnes propio; no hay evaluacion independiente que las respalde.
- La ablacion de rechazos (Project Heretic) elimina filtros de seguridad: el modelo puede producir contenido danino, ilegal o inseguro sin advertencia. No es apto para exposicion directa a usuarios finales sin capas de moderacion.
- Riesgo de alucinacion no cuantificado; la model card no reporta tasas de factualidad ni pruebas de calibracion.
- Soporte idiomatico limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- El formato MLX restringe el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estandar en este repo.
- El modelo base es un merge no oficial sobre Qwen 3.8; la trazabilidad de los pesos y la reproducibilidad del merge dependen de la documentacion en `reproduce/`.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento legal del contenido generado sin filtros.
- Con 125 descargas y 0 likes, la validacion comunitaria es practicamente inexistente; tratar como experimental.
- El pipeline declarado es image-text-to-text, pero no se documenta la torre de vision ni sus limites.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ6e
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Notas de reproduccion: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ6e/tree/main/reproduce
- Runtime Anvil: https://github.com/Solstice-Labs/anvil
- Perfil del autor del modelo base: https://huggingface.co/DavidAU
- Perfil del empaquetador: https://huggingface.co/Solstice-AI
