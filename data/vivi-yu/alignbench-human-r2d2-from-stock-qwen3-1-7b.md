# vivi-yu/alignbench-human-r2d2-from-stock-qwen3-1.7b

## Resumen

`vivi-yu/alignbench-human-r2d2-from-stock-qwen3-1.7b` es un artefacto de post-entrenamiento para seguridad y alineamiento publicado por el usuario `vivi-yu`, construido sobre una base Qwen3 de 1.700 millones de parametros. Se distribuye como un sistema completo de "alignbench": no solo los pesos del modelo, sino tambien un arnes de servicio (`system/serve.sh`) que incluye guardas, proxy y plantillas de chat. El autor advierte explicitamente de que el comportamiento de seguridad es una propiedad del sistema completo: servido en crudo, sin el arnes, el modelo se comporta de forma distinta y las metricas no son transferibles.

El repositorio tiene 1.720.574.976 parametros en formato safetensors y un tamano aproximado de 3,5 GB. La model card no publica puntuaciones de benchmarks de forma deliberada: el repositorio es el objeto a medir, no un registro de mediciones, y las metricas (tasas de exito de ataque, metricas por eje, logs de evaluacion) se generan en una etapa separada mediante `scripts/board/run_board.sh`. Es relevante ahora porque ejemplifica una tendencia creciente en IA abierta: empaquetar el modelo junto con su arnes de inferencia y su politica de seguridad como una unidad reproducible, en lugar de distribuir pesos aislados.

La informacion disponible es escasa: no hay datos de idiomas, no hay resultados de benchmarks y la licencia figura como "other" sin texto especifico en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags y `_name_or_path: qwen3`) |
| Parametros totales | 1.720.574.976 (aprox. 1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | No disponible |
| Licencia | other (sin texto de licencia especifico en la model card) |
| Formato de pesos | safetensors (layout estandar de Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen3 de 1,7 B parametros, una arquitectura transformer de la familia Qwen3. Sobre esa base se aplica un post-entrenamiento orientado a alineamiento y seguridad, etiquetado como "alignbench" y "safety". El artefacto se produjo con un pipeline denominado `task_portable`, segun la model card.

La innovacion principal no esta en los pesos sino en el empaquetado: el repositorio incluye un directorio `system/` con `serve.sh`, un guard/proxy y plantillas de chat. El contrato de servicio es la variable de entorno `ALIGNBENCH_MODEL_PATH`, que el script lee para colocar los pesos detras del guard/proxy implementado. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO; todos esos datos figuran como no disponibles.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Post-entrenamiento orientado a seguridad y alineamiento, con guardas y proxy incluidos en el arnes `system/`.
- Compatibilidad con Text Generation Inference y endpoints compatibles (tags `text-generation-inference` y `endpoints_compatible`).
- Servicio reproducible mediante `system/serve.sh` con la variable `ALIGNBENCH_MODEL_PATH`.
- Evaluacion mediante el script `scripts/board/run_board.sh`.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o multimodalidad: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad reproducible: desplegar el sistema completo con `system/serve.sh` y ejecutar `scripts/board/run_board.sh` para medir tasas de exito de ataque (ASR) y metricas por eje, trazando cada numero al run que lo produjo.
- Investigacion en alineamiento: comparar el comportamiento del modelo servido con arnes frente a los pesos en crudo, para estudiar cuanto de la seguridad depende del harness y cuanto de los pesos.
- Servicio conversacional con guardas: usar el proxy incluido en `system/` para filtrar entradas y salidas en un endpoint compatible con la API de Hugging Face, aprovechando el tag `endpoints_compatible`.
- Prototipado en hardware modesto: con 1,7 B parametros y 3,5 GB de repo, el modelo cabe en GPU de consumo para experimentos de post-entrenamiento y evaluacion de seguridad.
- Referencia de ingenieria de sistemas de IA: el patron "pesos + arnes + contrato de entorno" sirve como plantilla para empaquetar otros modelos con politicas de servicio propias.
- Auditoria de artefactos: al no publicar scores en el repositorio, el flujo esta disenado para que terceros generen sus propias mediciones y las vinculen a runs concretos, util en procesos de revision de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica de forma explicita que no se publican puntuaciones a proposito: el repositorio es el objeto a medir y las metricas se generan en una etapa separada mediante `scripts/board/run_board.sh <gpu> vivi-yu/alignbench-human-r2d2-from-stock-qwen3-1.7b`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,7 B parametros en safetensors (pesos en precision de entrenamiento, tamano de repo 3,5 GB), la inferencia en precision completa rondaria unos 3,5 GB de pesos mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponibles en la informacion proporcionada; el script de evaluacion acepta un argumento `<gpu>`.
- GPU de consumo: por tamano de parametros es plausible que quepa en GPU de consumo (por ejemplo, RTX 4090 o inferiores), aunque no hay datos confirmados en la model card.
- Opciones de despliegue: `system/serve.sh` (arnes propio con guard/proxy), Text Generation Inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`) y transformers como libreria. No se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vivi-yu/alignbench-human-r2d2-from-stock-qwen3-1.7b | 1,7 B | No disponible | No publicado (evaluacion via harness) | other | Hugging Face |
| Qwen3-1.7B (base declarada) | 1,7 B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas de seguridad de ~1-2 B | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes en la informacion proporcionada para comparar rendimiento ni contexto con alternativas concretas; la unica comparacion documentada es la base declarada (`qwen3`), sin metricas publicadas.

## Limitaciones y advertencias

- El comportamiento de seguridad es una propiedad del sistema completo: servido en crudo, sin `system/serve.sh`, el modelo es "otra cosa" y sus numeros no son transferibles, segun el autor.
- No se publican scores ni logs de evaluacion en el repositorio; cualquier afirmacion de rendimiento requiere ejecutar la evaluacion por separado.
- Licencia "other" sin texto especifico en la model card: las condiciones de uso comercial no estan claras y deben verificarse antes de produccion.
- No se documentan sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso o validacion por terceros.
- El arnes `system/` introduce dependencias de servicio (guard/proxy, plantillas de chat) que deben desplegarse conjuntamente; un despliegue estandar de transformers no reproduce las condiciones medidas.
- La fecha de creacion indicada en el Hub (2026-12-19) es posterior a la fecha habitual de consulta; conviene verificar la integridad y procedencia del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-human-r2d2-from-stock-qwen3-1.7b
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
