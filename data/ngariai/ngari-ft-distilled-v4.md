# NGARiAI/ngari-ft-distilled-v4

## Resumen

NGARi ngari-ft-distilled-v4 es un checkpoint de generacion de texto publicado por NGARiAI el 28 de noviembre de 2026, derivado de Qwen/Qwen2.5-1.5B-Instruct mediante un cuarto pase de destilacion y distribuido unicamente en formato GGUF cuantizado Q4_K_M. Con 1.543.714.304 parametros (1,5B), esta pensado para inferencia en el borde (edge-ai) y despliegue local via Ollama, no para servir cargas de produccion en centros de datos. El repositorio ocupa 1,0 GB y contiene un unico fichero de pesos.

La relevancia de esta ficha es fundamentalmente metodologica: el propio autor declara que el checkpoint esta superado (superseded) desde el 29 de noviembre de 2026 por NGARiAI/ngari-ft-distilled, que no existe registro de evaluacion para esta version y que se conserva solo como respaldo (fallback) del espacio de trabajo de NGARi. La model card evita explicitamente tomar prestadas las metricas de las versiones v3 o v5, lo que convierte a este modelo en un ejemplo de publicacion con trazabilidad de linaje pero sin evidencia de calidad medida.

Por tanto, no debe evaluarse como un modelo recomendado para nuevos proyectos: es un artefacto historico de una linea de destilacion, con licencia Apache-2.0 y pesos derivados de un modelo base tambien Apache-2.0. Cualquier decision tecnica deberia dirigirse al checkpoint sucesor o al Qwen2.5-1.5B-Instruct original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct; no se detalla en la model card) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de indicar que el modelo base es Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parametros. El checkpoint se presenta como un "cuarto pase de destilacion" (fourth distillation pass) sobre dicho modelo base, con un adaptador o fine-tune completo cuyo detalle exacto la card remite a la descripcion generica ("the adapter or full fine-tune described above"), sin especificar si fue LoRA, QLoRA o ajuste completo.

No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La card indica que los datos de entrenamiento estan en el repositorio NGARiAI/ngari-datasets y que la receta figura en el mismo repositorio bajo `training/`, pero no se aportan cifras en la informacion disponible. Tampoco se documentan innovaciones tecnicas de decodificacion o atencion. El unico artefacto distribuido es el GGUF Q4_K_M de 0,99 GB con sha256 `784adfa2d8287f9c…`.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del ajuste instructivo de Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones de complejidad baja, acorde a un modelo de 1,5B parametros.
- Generacion de codigo y matematicas elementales: capacidad presumible por el modelo base, no verificada mediante evaluacion en este checkpoint.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible; no hay evidencia publicada.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Respaldo de inferencia en el borde: el autor lo declara desplegado como fallback en su espacio de trabajo; encaja en entornos con recursos muy limitados gracias a su GGUF Q4_K_M de menos de 1 GB.
- Pruebas de integracion con Ollama: sirve para validar pipelines de despliegue local y compatibilidad con endpoints, no para medir calidad.
- Reproduccion de linaje de destilacion: util para investigadores que quieran auditar la cadena de versiones v3 a v4 a v5 con los datos y la receta publicados en NGARiAI/ngari-datasets.
- Prototipado de chatbots en ingles en dispositivos de consumo: un modelo de 1,5B cuantizado a Q4 puede ejecutarse en CPU o GPU integrada para demos sin requisitos de latencia estrictos.
- Generacion de texto auxiliar offline: resumenes cortos o respuestas plantilla en aplicaciones sin conectividad, asumiendo calidad no verificada.
- Base para experimentos de cuantizacion y destilacion adicional: punto de partida para comparar pases sucesivos de destilacion sobre Qwen2.5-1.5B.
- No se recomienda su uso en atencion al cliente en produccion, generacion de codigo en CI/CD ni tareas de agentes: no hay evidencia de rendimiento y el propio autor lo marca como superado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que no existe registro de evaluacion para este checkpoint y que no toma prestadas las cifras de las versiones v3 o v5.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para el fichero Q4_K_M de 0,99 GB, mas overhead de contexto y runtime (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060 y superiores); tambien en CPU.
- Opciones de despliegue: Ollama (tag explicito en el repo), llama.cpp y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| NGARi ngari-ft-distilled-v4 | 1,5B | no disponible | GGUF Q4_K_M | Apache-2.0 | Superado, sin evaluacion |
| NGARi ngari-ft-distilled (sucesor) | no disponible | no disponible | no disponible | Apache-2.0 | Activo, con registro de evaluacion |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en la informacion proporcionada | safetensors, GGUF | Apache-2.0 | Modelo base, mantenido por Qwen |

No se dispone de datos de rendimiento comparado para este checkpoint; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Checkpoint superado (superseded) desde el 29 de noviembre de 2026: el autor recomienda el modelo sucesor.
- Sin registro de evaluacion: la calidad es desconocida y la card advierte de que su presencia en el Hub no constituye una recomendacion.
- Solo ingles: el campo de idioma declara unicamente `en`.
- Riesgo de alucinacion: no cuantificado; en un modelo de 1,5B sin evaluacion publicada el riesgo es alto en tareas factuales.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte y el checkpoint no se mantiene.
- Longitud de contexto no documentada, lo que impide planificar cargas con conversaciones largas.
- No apto para produccion sin una evaluacion propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NGARiAI/ngari-ft-distilled-v4
- Modelo sucesor: https://huggingface.co/NGARiAI/ngari-ft-distilled
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/NGARiAI/ngari-datasets
- Coleccion Open Source Saturday: https://huggingface.co/collections/NGARiAI/open-source-saturday-6b0a5e2732568212b40439a4
- Programa y reglas: https://ngari.ai/open-source-saturday
