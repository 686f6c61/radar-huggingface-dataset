# nur-dev/pns-bind-25m

## Resumen

pns-bind-25m es un modelo de investigación publicado por nur-dev como material reproducible del artículo "Learning Persistent Referential Identity for Two-Hop Retrieval in Event-Stream Models". No es un modelo de lenguaje conversacional al uso: se trata de un conjunto de pesos y artefactos (código fuente, configuraciones, checkpoints, resultados y scripts de reproducción) orientados a estudiar cómo un modelo de eventos mantiene identidad referencial persistente entre eventos a lo largo del tiempo y resuelve consultas de recuperación de dos saltos.

El repositorio, de 4,1 GB, está etiquetado como question-answering y usa PyTorch con pesos en safetensors. La model card documenta varios experimentos (E1, E3, E8-FULL y una campaña de tests solicitada por revisores, rr2) con checkpoints, evaluaciones congeladas y procedimientos de verificación deterministas. Incluye además controles de tipo "ordinary" y un baseline recurrente tipo GRU para aislar el efecto de la memoria persistente frente a la semántica pura.

Su relevancia es metodológica: ofrece un entorno reproducible con semillas fijas (821, 822, 823), hashes de datos congelados y comparación de predicciones contra arrays publicados, lo que permite auditar los resultados del artículo. No hay información sobre arquitectura de lenguaje general, idiomas o rendimiento en benchmarks estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de estado de eventos con memoria persistente e identidad referencial (detalles no disponibles) |
| Parámetros totales | 25M (según el identificador del modelo; no confirmado en la model card) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de su propósito: modelos de estado de eventos ("event-stream models") que aprenden identidad referencial persistente para recuperación de dos saltos. El repositorio distingue varios brazos experimentales: "future" y "ordinary" en la campaña rr2, y "grounded_future", "numeric_future" y "grounded_cut" en E8-FULL, además de un baseline recurrente semántico ("gru") con actualización en el paso 12000. Esta estructura sugiere una comparación controlada entre variantes con memoria persistente y variantes sin ella.

El entrenamiento se realiza con Python 3.13 sobre GPU CUDA, con regeneración determinista de los corpus de entrenamiento verificada contra hashes congelados. Los checkpoints exportados contienen tensores de modelo idénticos con el estado del optimizador omitido, y sus hashes se documentan en `rr2/INFERENCE_EXPORT.json`. No se especifican en la información disponible el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Recuperación de dos saltos sobre flujos de eventos con identidad referencial persistente.
- Mantenimiento de estado entre eventos para resolver referencias que dependen de información vista anteriormente.
- Evaluación en suites "compose", "original" y "gru", con brazos de tratamiento ("future", "ordinary") y splits "confirmation" y "known_development".
- Reproducción determinista de entrenamiento y evaluación con semillas fijas y verificación por hash.
- Comparación de predicciones crudas contra arrays publicados.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Reproducción de resultados académicos: ejecutar `rr2/reproduce.py verify` y `evaluate` con las semillas 821, 822 y 823 para contrastar las predicciones del modelo con los arrays publicados en el artículo.
- Auditoría de revisores: usar la campaña rr2 con los brazos "future" y "ordinary" para comprobar si la memoria persistente aporta ventaja frente al control sin ella en el split de confirmación.
- Estudio de ablaciones: comparar E8-FULL con los brazos "grounded_future", "numeric_future" y "grounded_cut" para aislar el efecto del anclaje de identidad referencial.
- Baseline recurrente: entrenar el brazo "gru" con `--update 12000` como referencia semántica sin memoria persistente en experimentos propios de recuperación de dos saltos.
- Investigación en memorias persistentes para agentes: reutilizar el diseño de estado de eventos como inspiración para sistemas que necesitan recordar entidades entre interacciones.
- Docencia y formación: emplear los scripts de reproducción y los resultados congelados como ejemplo práctico de metodología reproducible en aprendizaje automático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `rr2/GPU_RESULTS.json` para los resultados de criterios primarios y secundarios y a los directorios `results/` y `e8_full/results/`, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- GPU CUDA para evaluación y entrenamiento, según indica la model card.
- VRAM estimada: no disponible; con 25M de parámetros y pesos safetensors, la inferencia en precisión completa sería del orden de decenas o pocos cientos de MB, pero no se confirma el tamaño real ni el formato de precisión.
- GPU recomendadas: no especificadas; cualquier GPU CUDA compatible con PyTorch debería bastar para la inferencia.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del identificador, aunque no está confirmado.
- Despliegue: scripts propios (`rr2/reproduce.py`, `e8_full/reproduce.py`, `reproduce/reproduce_headline.sh`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoría (memoria persistente en flujos de eventos para recuperación de dos saltos) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado como modelo de lenguaje conversacional ni como servicio de propósito general.
- Sin información sobre idiomas, sesgos o tasas de alucinación; no debe asumirse un comportamiento seguro en producción.
- La model card no detalla arquitectura, contexto ni datos de entrenamiento, lo que limita la evaluación independiente.
- Requiere Python 3.13 y GPU CUDA; el flujo de reproducción depende de descargar el dataset `nur-dev/pns-world` en la revisión `paper-v2.1`.
- Los checkpoints omiten el estado del optimizador, por lo que no sirven para reanudar entrenamiento tal cual.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está validado para aplicaciones reales.
- Cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nur-dev/pns-bind-25m
- Dataset: https://huggingface.co/datasets/nur-dev/pns-world
- Repositorio de datos (revisión paper-v2.1): https://huggingface.co/datasets/nur-dev/pns-world/tree/paper-v2.1
- No se han encontrado enlaces a papers, blogs, repositorios de código o demos en la información disponible.
