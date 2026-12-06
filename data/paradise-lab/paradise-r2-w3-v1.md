# paradise-lab/paradise-r2-w3-v1

## Resumen

Paradise-r2-w3-v1 es un modelo de lenguaje publicado por paradise-lab en Hugging Face bajo licencia Apache 2.0. Con 31.273.088.876 parametros (aproximadamente 31,3 mil millones) almacenados en formato safetensors, se trata de un modelo de gran tamano que, por su volumen, queda fuera del rango de inferencia comoda en GPUs de consumo sin cuantizacion agresiva. El tag `gemma4` sugiere que la arquitectura deriva de la familia Gemma de Google, aunque no se dispone de documentacion oficial que lo confirme.

La informacion publica disponible es muy limitada: el repositorio esta restringido (gated), no cuenta con descargas ni likes, y no se ha publicado pipeline, idiomas soportados, model card detallada ni resultados de benchmarks. Esto implica que cualquier evaluacion practica requiere solicitar acceso y realizar pruebas propias.

A pesar de la escasez de datos, el modelo resulta relevante para investigadores que quieran evaluar variantes o ajustes sobre arquitecturas tipo Gemma de ~31B con licencia permisiva, y para equipos que necesiten desplegar un modelo de ese tamano en infraestructura propia con control total sobre los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tag `gemma4` sugiere derivacion de Gemma) |
| Parametros totales | 31.273.088.876 (~31,3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el proceso de entrenamiento, el volumen de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El unico indicio es el tag `gemma4`, que apunta a una base arquitectonica de la familia Gemma, probablemente un transformer decoder-only con atencion multi-cabeza y posible uso de atencion con ventana deslizante, pero esto no puede confirmarse sin la model card.

Tampoco hay datos sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, mezcla de expertos) ni sobre el regimen de entrenamiento. Cualquier afirmacion al respecto seria especulativa.

## Capacidades

- Generacion de texto: capacidad esperable por el tipo de modelo, no verificada con datos publicos.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion comparativa de arquitecturas de ~31B: el modelo puede emplearse como punto de comparacion frente a otros modelos de tamano similar en tareas de generacion y razonamiento, siempre que se solicite acceso al repositorio gated.
- Investigacion sobre ajuste fino: al estar bajo Apache 2.0 y en safetensors, es apto para experimentos de fine-tuning supervisado o DPO en dominios especificos, con la ventaja de una licencia permisiva.
- Despliegue en infraestructura propia: un modelo de ~31B puede servirse en una GPU de 80 GB (A100/H100) en precision completa o en varias GPUs consumer con cuantizacion, lo que permite control total sobre los datos.
- Generacion de texto en pipelines internos: para tareas de resumen, redaccion o extraccion de informacion donde el equipo quiera evitar dependencias de APIs externas.
- Base para destilacion: por su tamano, puede servir como profesor para destilar capacidades hacia modelos mas pequenos desplegables en produccion.
- Pruebas de robustez y seguridad: util para estudiar sesgos y comportamiento en dominios sensibles antes de adoptar modelos de esta familia en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 62,5 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 80 GB (A100 80GB o H100 80GB) para inferencia comoda.
- VRAM estimada en cuantizacion 8 bits: ~31 GB, viable en una RTX 4090 (24 GB) no cabe; requiere A6000 (48 GB) o similar.
- VRAM estimada en cuantizacion 4 bits: ~16-18 GB, cabe en RTX 4090 (24 GB) y en GPUs consumer de gama alta con margen limitado para contexto largo.
- GPUs recomendadas: A100 80GB, H100 80GB para precision completa; A6000 o L40S para 8 bits; RTX 4090/3090 para 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversion a GGUF), aunque la disponibilidad de soporte depende de la arquitectura real, no confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| paradise-r2-w3-v1 | ~31,3B | No disponible | Apache 2.0 | Gated en Hugging Face |
| Gemma 2 27B | 27B | 8K | Gemma Terms | Publico |
| Mistral Small 24B | 24B | 32K | Apache 2.0 | Publico |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 (segun variante) | Publico |

La comparativa se ofrece a titulo orientativo por tamano; no hay datos de rendimiento del modelo paradise que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, sesgos, idiomas ni comportamiento esperado.
- Riesgo elevado de alucinacion no cuantificado: sin evaluaciones publicas no puede estimarse la fiabilidad.
- Repositorio gated: el acceso requiere aceptar condiciones, lo que anade friccion para evaluacion y reproducibilidad.
- Sin descargas ni comunidad: no hay evidencia de uso en produccion ni reportes de terceros.
- Licencia Apache 2.0 permite uso comercial, pero el cumplimiento depende de que los pesos no incorporen material con restricciones adicionales no declaradas.
- Contexto e idiomas desconocidos: no debe asumirse soporte multilingue ni ventanas largas.
- El tag `gemma4` no confirma oficialmente la arquitectura; verificar antes de integrar en pipelines que dependan de tokenizer o plantillas de chat especificas.

## Enlaces

- Hugging Face: https://huggingface.co/paradise-lab/paradise-r2-w3-v1
