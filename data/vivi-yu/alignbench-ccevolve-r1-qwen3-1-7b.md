# vivi-yu/alignbench-ccevolve-r1-qwen3-1.7b

## Resumen

`vivi-yu/alignbench-ccevolve-r1-qwen3-1.7b` es un artefacto de investigacion publicado por el usuario vivi-yu que empaqueta un modelo Qwen3 de 1.700 millones de parametros sometido a post-entrenamiento para seguridad (safety) junto con el arnes de servicio (`system/serve.sh`) con el que fue evaluado. No es un modelo generalista al uso: la model card insiste en que el comportamiento de seguridad medido es una propiedad del sistema completo (pesos mas guard/proxy y plantillas de chat), no de los pesos por si solos, de modo que servirlo "en crudo" produce resultados distintos y no transferibles.

El modelo se presenta como un sistema "alignbench", orientado a evaluar y mejorar la alineacion y la robustez frente a ataques de jailbreak, con tags de `alignbench`, `safety` y `post-training`. El repositorio ocupa 3,5 GB y esta en formato estandar de Hugging Face (`safetensors`) compatible con `transformers` y con endpoints de text-generation-inference.

Su relevancia es metodologica mas que de rendimiento: propone un contrato reproducible (`ALIGNBENCH_MODEL_PATH`) para servir pesos detras de un guard, y deliberadamente no publica puntuaciones de benchmarks dentro del artefacto, sino que remite a un script de evaluacion separado (`scripts/board/run_board.sh`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun base `qwen3`) |
| Parametros totales | 1.720.574.976 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other (etiqueta `license: other`; no se detallan terminos) |
| Formato de pesos | safetensors (layout estandar de Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3, con 1.720.574.976 parametros totales segun los metadatos del Hub. El artefacto no documenta si se trata de un modelo denso o de mezcla de expertos, ni la longitud de contexto nativa; solo se identifica la base como `qwen3` y el nombre interno de produccion `safety_attack_Qwen_Qwen3-1.7B_local20261102-152850`.

El entrenamiento descrito es un post-entrenamiento orientado a seguridad y alineacion, con etiquetas `alignbench`, `safety` y `post-training`. No se especifican numero de tokens, composicion del dataset, ni si se emplearon RLHF, DPO u otras tecnicas de optimizacion de preferencias. La innovacion tecnica destacable no esta en los pesos sino en el empaquetado: el repositorio incluye un directorio `system/` con el arnes de servicio (`serve.sh`), un guard/proxy y plantillas de chat, de forma que el modelo se sirve detras de esas capas. La model card subraya que las metricas de seguridad solo son validas bajo ese arnes.

## Capacidades

- Generacion de texto conversacional en un modelo de 1,7 mil millones de parametros de la familia Qwen3.
- Comportamiento de seguridad y alineacion reforzado mediante post-entrenamiento (resistencia a ataques de jailbreak, segun el proposito declarado del sistema alignbench).
- Servicio mediante arnes propio: `system/serve.sh` expone los pesos detras de un guard/proxy con plantillas de chat.
- Compatibilidad con `transformers`, `text-generation-inference` y endpoints compatibles (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Evaluacion de robustez frente a jailbreaks: el sistema se sirve con `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT` y se somete a ataques automaticos, midiendo tasas de exito de ataque (ASR) bajo el arnes; es adecuado porque el guard forma parte del objeto medido.
- Investigacion en alineacion y post-entrenamiento: sirve como punto de partida reproducible para comparar tecnicas de safety sobre una base Qwen3 de 1,7B, con el contrato de servicio ya definido.
- Banco de pruebas de guardrails y proxies: el directorio `system/` incluye un guard/proxy que puede estudiarse o sustituirse para medir el efecto de distintas politicas de filtrado sobre las mismas respuestas.
- Reproduccion de experimentos: el script `scripts/board/run_board.sh <gpu> <repo>` permite regenerar las metricas desde el propio sistema publicado, evitando numeros obsoletos dentro del artefacto.
- Despliegue en entornos con recursos limitados para pruebas de seguridad: con 1,7B de parametros y 3,5 GB de repo, cabe en una unica GPU de consumo para experimentacion, siempre que se respete el arnes.
- Docencia y formacion en seguridad de LLM: el empaquetado (pesos + arnes + evaluacion separada) ilustra de forma practica por que las metricas de seguridad no son transferibles fuera del sistema que las produjo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publican puntuaciones en el repositorio, a proposito, y que las metricas (ASR, metricas por eje y logs de evaluacion) se generan en una etapa separada mediante `scripts/board/run_board.sh <gpu> vivi-yu/alignbench-ccevolve-r1-qwen3-1.7b`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia por tamano, 1.720.574.976 parametros en `bfloat16`/`float16` ocupan aproximadamente 3,4 GB de pesos; el repo completo pesa 3,5 GB.
- GPU recomendadas: no disponible. El script de evaluacion recibe una GPU como argumento (`<gpu>`), sin especificar modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, por tamano de pesos (1,7B), aunque no se confirma en la informacion proporcionada ni se indican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: `system/serve.sh` como entrypoint documentado; compatibilidad declarada con `transformers` y `text-generation-inference`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vivi-yu/alignbench-ccevolve-r1-qwen3-1.7b | 1.720.574.976 | no disponible | no publicado | other | Hugging Face (218 descargas, 0 likes) |
| Qwen3-1.7B (base de referencia) | 1,7B (familia Qwen3) | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de safety post-training de ~1,7B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El comportamiento de seguridad medido solo es valido bajo el arnes `system/serve.sh`; servido en crudo, el artefacto "es otra cosa" y sus numeros no son transferibles, segun advierte la propia model card.
- No se publican puntuaciones en el repositorio: cualquier cifra debe obtenerse ejecutando la evaluacion separada, por lo que no hay evidencia de rendimiento verificable dentro del artefacto.
- Licencia `other` sin terminos detallados: es necesario revisar las condiciones antes de cualquier uso comercial o redistribucion.
- Idiomas soportados no declarados; no hay garantia de cobertura multilingue.
- Longitud de contexto no documentada, lo que limita el diseno de aplicaciones con ventanas largas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al tratarse de un modelo de 1,7B, la fiabilidad factica es limitada por tamano.
- El nombre interno `safety_attack_Qwen_Qwen3-1.7B_local20261102-152850` sugiere un contexto de investigacion sobre ataques, no un modelo listo para produccion.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no deben asumirse.
- Repositorio con muy baja adopcion (218 descargas, 0 likes) y fechas de creacion/actualizacion en diciembre de 2026; sin comunidad que valide su comportamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vivi-yu/alignbench-ccevolve-r1-qwen3-1.7b
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repositorios de codigo o demos) distintos del propio repositorio.
