# paidvenk/muloco-data-heterogeneity

## Resumen

`paidvenk/muloco-data-heterogeneity` no es un modelo de lenguaje listo para uso, sino un repositorio de artefactos de investigación: registros de ejecución (*run logs*) y checkpoints finales de un proyecto de la asignatura EECS 182 de UC Berkeley. El objeto de estudio es MuLoCo, una variante de DiLoCo en la que se sustituye el optimizador interno por Muon, y la pregunta concreta es si esa ventaja se mantiene cuando los *workers* entrenan sobre dominios de texto distintos (datos no-IID), un escenario habitual en aprendizaje federado.

El repositorio contiene, por cada ejecución, un `config.json` con la configuración completa, un `metrics.jsonl` con la pérdida de entrenamiento, la pérdida de validación por dominio y diagnósticos, un `summary.json` con la evaluación final por dominio y, cuando la ejecución no es un ajuste corto, un `final.pt` con los pesos en bf16 de aproximadamente 51 millones de parámetros. El tamaño total del repo es de 5,6 GB y el código necesario para reconstruir el modelo (clase `GPT` en `src/model.py`) vive en el repositorio de GitHub asociado, no en Hugging Face.

Es relevante ahora porque aporta evidencia empírica reproducible sobre optimizadores de entrenamiento distribuido en condiciones de heterogeneidad de datos, un área con poca publicación de artefactos abiertos. No debe confundirse con un modelo publicado para inferencia: no hay pipeline, licencia ni idiomas declarados, y las descargas y *likes* son cero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (decoder-only), definido en `src/model.py` del repo de GitHub |
| Parámetros totales | ~51M (según la model card, para los pesos `final.pt`) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de `seq_len` en `config.json` de cada ejecución) |
| Tipos de cuantización | no disponible; pesos almacenados en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `final.pt` (state dict de PyTorch en bf16); configuración y métricas en JSON/JSONL |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estilo GPT parametrizado por `vocab_size`, `n_layer`, `n_embd`, `n_head` y `seq_len`, todos ellos leídos de `config.json`. El checkpoint final ronda los 51M de parámetros, lo que sitúa el experimento en la escala de un modelo pequeño, adecuada para estudiar dinámicas de optimización sin costes prohibitivos.

El núcleo del trabajo es el régimen de entrenamiento: MuLoCo combina Muon como optimizador interno de DiLoCo, un esquema de entrenamiento distribuido de baja comunicación en el que varios *workers* sincronizan periódicamente sus parámetros. El experimento introduce heterogeneidad de datos haciendo que cada *worker* entrene sobre un dominio de texto diferente (no-IID), y registra la pérdida de validación por dominio a lo largo del entrenamiento en `metrics.jsonl`. No se dispone de información sobre el número de tokens, la composición del corpus, ni sobre si hubo RLHF o DPO; tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- No es un modelo orientado a inferencia: el repositorio publica checkpoints de investigación, no un modelo instruido ni alineado.
- Generación de texto base: al ser un GPT decoder-only, puede producir continuaciones de texto, pero sin ajuste por instrucciones documentado.
- Reproducción de experimentos: permite reconstruir el modelo con la clase `GPT` del repo de GitHub y los parámetros de `config.json`.
- Análisis de dinámica de entrenamiento: `metrics.jsonl` y `summary.json` permiten estudiar la evolución de la pérdida por dominio bajo datos no-IID.
- Verificación de integridad: `CHECKPOINTS.sha256` permite validar cada checkpoint.
- Tool calling, agentes, multilingüismo, visión, audio y modo de razonamiento: no disponibles.

## Casos de uso

- Reproducción de resultados de optimización distribuida: cargar cada `runs/<run_id>/final.pt` con la configuración correspondiente y recalcular la pérdida por dominio para contrastar las conclusiones del proyecto.
- Estudio de heterogeneidad no-IID en aprendizaje federado: comparar las curvas de `metrics.jsonl` entre ejecuciones con distintos grados de divergencia entre dominios de los *workers*.
- Comparación de optimizadores (Muon frente a alternativas internas de DiLoCo): usar los checkpoints y las métricas como línea base en experimentos propios a escala de ~51M de parámetros.
- Docencia y formación: material de partida para cursos de sistemas de ML distribuido, dado que incluye configuración, métricas y pesos en un formato sencillo de cargar.
- Auditoría de integridad de artefactos: emplear `CHECKPOINTS.sha256` en pipelines de verificación de checkpoints antes de reutilizarlos.
- Investigación en eficiencia de comunicación: analizar cómo evoluciona la pérdida de validación por dominio entre rondas de sincronización externa en un esquema DiLoCo.
- Pruebas de infraestructura de entrenamiento: servir como carga de trabajo pequeña y reproducible para validar herramientas de orquestación de *workers*.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye pérdidas de validación por dominio en `metrics.jsonl` y `summary.json`, pero no tablas comparativas con MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~51M de parámetros en bf16 ocupa del orden de 0,1 GB en pesos; con estados de activación y overhead de PyTorch, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; no se requiere A100 ni H100 para cargar el checkpoint.
- GPU consumer: sí, cabe en tarjetas de gama media y baja (por ejemplo, series RTX xx60 o superiores) e incluso en CPU para evaluación.
- Opciones de despliegue: carga directa con PyTorch mediante la clase `GPT` del repositorio de GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `paidvenk/muloco-data-heterogeneity` | ~51M | no disponible | métricas de pérdida por dominio, sin benchmarks estándar | no disponible | Hugging Face + GitHub |
| GPT-2 small (referencia de escala) | 124M | 1024 | benchmarks públicos amplios | MIT | Hugging Face |
| Modelos de investigación DiLoCo publicados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con GPT-2 small es solo orientativa por escala; este repositorio no persigue objetivos de calidad de modelo, sino de metodología de entrenamiento. No se dispone de alternativas directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo para producción: carece de ajuste por instrucciones, alineación y evaluación de calidad.
- Licencia no declarada: no hay autorización explícita para uso comercial; conviene contactar con el autor antes de cualquier uso más allá de la investigación.
- Sesgos conocidos: no documentados; al entrenarse sobre dominios de texto no especificados, pueden heredarse sesgos del corpus, pero no hay información para evaluarlo.
- Riesgo de alucinación: no evaluado; el modelo no está diseñado ni validado para generación fiable.
- Limitaciones de contexto e idioma: no disponibles; dependen de `seq_len` y del corpus, no documentados en la model card.
- Artefactos incompletos por diseño: las ejecuciones cortas de ajuste no incluyen `final.pt`, solo configuración y métricas.
- Dependencia externa: la carga del checkpoint requiere el código del repositorio de GitHub, no incluido en Hugging Face.
- Resultados de búsqueda web no pertinentes: la búsqueda devolvió una página de rendimientos de stablecoins (DefiLlama), sin relación con el modelo; se descarta como fuente.

## Enlaces

- Hugging Face: https://huggingface.co/paidvenk/muloco-data-heterogeneity
- Repositorio de código, diseño experimental y resultados: https://github.com/abhay1105/muloco-data-heterogeneity
- Referencia descartada (sin relación con el modelo): https://defillama.com/yields/stablecoins
