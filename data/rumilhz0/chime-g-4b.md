# Rumilhz0/Chime-G-4B

## Resumen

Chime-G-4B es un modelo de tipo gate de memoria y reranker especializado, desarrollado por Rumilhz0 como parte de la serie Chime (Chime-G y Chime-S) para el ecosistema Chimera Memory. Se trata de un fine-tuning de Qwen/Qwen3-Reranker-4B orientado a la gestión de memoria de agentes (agent memory) y al enrutamiento tipo spinal, con arquitectura unificada Qwen3 y una cabeza adicional LBNL-v2 Set-Transformer.

El modelo resuelve el problema de seleccionar y priorizar información relevante dentro de sistemas de memoria de agentes, actuando como compuerta de memoria local con licencia Apache 2.0. Su relevancia actual radica en que ofrece una alternativa ligera y ejecutable en local (entre 2 GB y 8,5 GB de huella según cuantización) para tareas de ranking de texto en pipelines de agentes, evitando depender de APIs en la nube.

Según los datos disponibles, el modelo ocupa 364 MB en formato `.safetensors` (QLoRA BF16 con la cabeza LBNL-v2), tiene 4.000 millones de parámetros heredados de su base, y soporta chino e inglés como idiomas principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 unificado con cabeza LBNL-v2 Set-Transformer |
| Parametros totales | Aproximadamente 4.000 millones (heredados de Qwen3-Reranker-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y NF4 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (364 MB, lm_head eliminado) |

## Arquitectura y entrenamiento

Chime-G-4B parte de Qwen/Qwen3-Reranker-4B, un transformer de la familia Qwen3 con aproximadamente 4.000 millones de parámetros. Sobre esa base se ha aplicado un ajuste QLoRA en BF16 junto con una cabeza adicional denominada LBNL-v2, basada en un Set-Transformer, que permite procesar conjuntos de segmentos en tareas de ranking y selección. La `lm_head` original se ha eliminado para especializar el modelo en la tarea de scoring y reranking.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El autor declara que los pesos se distribuyen como `.safetensors` limpios, sin logs privados ni datasets propietarios. El modelo está integrado en el proyecto Chimera Memory como compuerta de memoria L2 y parte del enrutamiento spinal dentro del ecosistema Chime.

## Capacidades

- Ranking de texto (pipeline `text-ranking`): puntuación de relevancia entre consultas y segmentos de memoria.
- Compuerta de memoria L2 (memory gate) para sistemas de agentes.
- Enrutamiento spinal dentro del ecosistema Chimera Memory.
- Procesamiento de conjuntos de segmentos mediante la cabeza Set-Transformer LBNL-v2.
- Capacidades multilingües limitadas a chino e inglés.
- Ejecución local con cuantización NF4 y opción de mantener el módulo de embeddings en CPU.
- Integración mediante servidor `chime-server` del repositorio chime-models.

## Casos de uso

- Memoria de agentes conversacionales: el modelo actúa como compuerta que decide qué recuerdos recuperar de la memoria persistente antes de alimentar al LLM principal, reduciendo el contexto irrelevante.
- Reranking en pipelines RAG: reordena candidatos recuperados por un retriever previo, mejorando la precisión de los documentos que se envían al modelo generador.
- Enrutamiento entre fuentes de información: dentro de Chimera Memory, el modelo sirve como compuerta de memoria L2 para seleccionar qué segmentos de memoria pasar a las siguientes capas.
- Sistemas de recomendación de contenido textual: puntuación de relevancia sobre corpus chino e inglés con latencia inferior a 500 ms en GPUs de 16 GB o más.
- Búsqueda empresarial sobre bases documentales internas: deploy en local con cuantización NF4 en GPUs de 6-8 GB, manteniendo los datos fuera de servicios en la nube.
- Filtrado de resultados en motores de búsqueda vertical: procesa lotes de candidatos y devuelve scores para ordenar por relevancia con NDCG@4 de 0,909 según el benchmark del autor.
- Integración en flujos CI/CD de evaluación de agentes: permite verificar que el agente selecciona los fragmentos de memoria correctos frente a conjuntos de prueba etiquetados.

## Benchmarks y rendimiento

Datos publicados por el autor del modelo en la model card:

| Metrica | Valor |
|---|---|
| Blind ROC-AUC | 0,9252 |
| Blind ROC-AUC (1P) | 0,9215 |
| NDCG@4 | 0,9090 |
| Peak F1 | 0,7040 |
| Hard-split @Rec80% FP | 104 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,5 GB en BF16; 2,00 GB en NF4 con la opción `--embed-on-cpu`.
- GPU recomendadas: 16 GB o más para BF16 (latencia inferior a 500 ms); 8-12 GB para NF4; 6 GB como mínimo en portátiles con NF4 y `--embed-on-cpu` (latencia medida de 3,24 s).
- No está pensado para ejecución exclusiva en CPU; el autor indica que se requiere GPU dedicada.
- Opciones de despliegue: servidor propio `chime-server` del repositorio chime-models; la cuantización NF4 requiere `bitsandbytes>=0.45.0`.
- Latencia medida: menos de 500 ms en GPUs de 16 GB o más; 3,24 s en un portátil de 6 GB con NF4.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chime-G-4B | Aprox. 4.000 millones | No disponible | ROC-AUC 0,9252; NDCG@4 0,9090 (benchmark del autor) | Apache 2.0 | Hugging Face, GitHub |
| Qwen/Qwen3-Reranker-4B (base) | Aprox. 4.000 millones | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Chime-S | No disponible | No disponible | No disponible | Apache 2.0 | Colección Chime Series en Hugging Face |

El modelo base Qwen3-Reranker-4B se ofrece como referencia directa de partida. El resto de alternativas de reranking comparables no se han detallado en la información disponible.

## Limitaciones y advertencias

- Solo soporta chino e inglés según la model card; no se garantiza rendimiento en castellano u otros idiomas.
- La longitud de contexto no está documentada, lo que limita su uso en memorias de muy largo alcance.
- Requiere GPU dedicada: no es viable en CPU pura según las indicaciones del autor.
- Al ser un fine-tuning comunitario, no está afiliado ni respaldado oficialmente por Qwen Team o Alibaba Cloud.
- Los benchmarks publicados provienen exclusivamente del autor; no se dispone de validación independiente.
- El modelo tiene 0 descargas y 1 like en el momento de redactar la ficha, con lo que su adopción y mantenimiento futuro son inciertos.
- Riesgo de alucinación en scoring: aunque es un reranker y no un generador, la cabeza de ranking puede sobrevalorar segmentos con solapamiento léxico superficial con la consulta.
- Las cifras de VRAM y latencia dependen de la GPU concreta y de la cuantización; en GPUs de 6 GB la latencia puede superar los 3 segundos por petición.
- Al eliminar `lm_head`, no puede usarse como modelo generativo; solo como scorer o gate.

## Enlaces

- Hugging Face: https://huggingface.co/Rumilhz0/Chime-G-4B
- Repositorio GitHub Chime Models: https://github.com/rumilhz/chime-models
- Repositorio GitHub Chimera Memory: https://github.com/rumilhz/chimera-memory
- Colección Chime Series: https://huggingface.co/collections/Rumilhz0/chime-series-chime-g-and-chime-s-6b3726754f7d48cd927f26da
- Modelo base Qwen/Qwen3-Reranker-4B: https://huggingface.co/Qwen/Qwen3-Reranker-4B
