# SJMLabs/SJM-1-Base-GGUF

## Resumen

SJM-1-Base es un modelo de lenguaje base de 506 millones de parámetros desarrollado por SJMLabs, con arquitectura de tipo Llama y entrenado para ser bilingüe árabe-inglés. Se distribuye en formato GGUF con cuantización Q4_K_M, lo que lo hace adecuado para ejecución local en hardware modesto mediante llama.cpp y runtimes compatibles.

El modelo está orientado a generación de texto (text completion) y no ha recibido ajuste por instrucciones, por lo que no está pensado para seguir órdenes de forma fiable. Su relevancia radica en ser una opción ligera y de licencia Apache 2.0 para tareas de completado de texto en árabe e inglés, con un tamaño de repositorio de 0,3 GB que facilita su despliegue en entornos con recursos limitados.

La información pública disponible es escasa: no se detallan la longitud de contexto máxima, la composición del dataset de entrenamiento ni resultados de benchmarks estándar. El autor reporta una entropía cruzada en validación de 3,5683 y una pérdida más amplia de 3,4752 antes de la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama-style (transformer decoder-only) |
| Parámetros totales | 506.000.640 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (llama.cpp) |
| Idiomas soportados | árabe (ar), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo Llama (transformer decoder-only) con 506 millones de parámetros totales. Se distribuye exclusivamente como checkpoint cuantizado en GGUF con el esquema Q4_K_M generado por llama.cpp, lo que reduce el tamaño del repositorio a 0,3 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El autor indica que el checkpoint original registró una entropía cruzada en validación de 3,5683 y una pérdida más amplia de 3,4752 antes de la cuantización, y advierte de que la calidad tras la cuantización puede variar. Los créditos de datos se documentan en los archivos NOTICE y source_attributions.jsonl del repositorio.

## Capacidades

- Generación de texto y completado de texto (text completion) en árabe e inglés.
- Modelo base sin ajuste por instrucciones: no está entrenado para seguir órdenes ni para diálogo estructurado.
- Capacidad bilingüe árabe-inglés según la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking), visión ni audio.
- Compatible con runtimes llama.cpp (por ejemplo, Atomic Chat u otros).

## Casos de uso

- Completado de texto local en árabe e inglés: el modelo puede integrarse en editores o herramientas de escritura para sugerir continuaciones de texto, aprovechando su tamaño reducido (0,3 GB en Q4_K_M) para ejecutarse en portátiles sin GPU dedicada.
- Prototipado de aplicaciones bilingües: sirve como base para experimentar con generación de texto en árabe e inglés en entornos de desarrollo con recursos limitados, antes de escalar a modelos mayores.
- Investigación sobre modelos pequeños bilingües: su tamaño de 506M parámetros y licencia Apache 2.0 lo hacen útil como punto de partida para estudios de fine-tuning o de evaluación de cuantización.
- Generación de texto en dispositivos edge: al caber en memoria de sistemas embebidos o mini-PC, puede desplegarse con llama.cpp para tareas de completado sin conexión.
- Evaluación de pipelines de cuantización: permite comparar el impacto de Q4_K_M frente al checkpoint original usando las métricas de pérdida reportadas por el autor.
- Base para fine-tuning supervisado: al ser un modelo base, puede adaptarse con datos propios para tareas específicas de completado en dominios concretos, siempre que se disponga de recursos de entrenamiento suficientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de pérdida del checkpoint original antes de la cuantización:

| Métrica | Valor |
|---|---|
| Entropía cruzada en validación (held-out) | 3,5683 |
| Pérdida amplia en validación (wider held-out loss) | 3,4752 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en Q4_K_M (el repositorio ocupa 0,3 GB), más el overhead del runtime y la caché KV según el contexto utilizado.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual (por ejemplo, GTX 1050, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF (el autor menciona Atomic Chat); no se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa rigurosa con modelos de la misma categoría. Como referencia estructural, el modelo comparte tamaño (506M parámetros) y formato GGUF con otros modelos pequeños de tipo Llama, pero no hay benchmarks publicados que permitan comparar rendimiento, contexto o calidad frente a alternativas concretas.

| Modelo | Parámetros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| SJM-1-Base-GGUF | 506M | no disponible | Apache 2.0 | GGUF | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no ha recibido ajuste por instrucciones; puede producir texto inexacto o sesgado y no es fiable para seguir órdenes.
- Riesgo de alucinación: al ser un modelo base pequeño, la generación puede contener afirmaciones incorrectas sin señalización.
- La cuantización Q4_K_M puede degradar la calidad respecto al checkpoint original; el autor advierte de que la calidad cuantizada puede variar.
- Longitud de contexto no documentada: se recomienda empezar con contextos cortos, según indica el autor.
- Cobertura lingüística limitada a árabe e inglés; no se documenta soporte de otros idiomas.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia.
- El repositorio no presenta descargas ni likes en el momento de la consulta, lo que sugiere poca validación comunitaria.
- No se documentan procesos de alineación de seguridad ni filtros de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/SJMLabs/SJM-1-Base-GGUF
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
