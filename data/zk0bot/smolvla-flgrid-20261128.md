# zk0bot/smolvla-flgrid-20261128

## Resumen

`zk0bot/smolvla-flgrid-20261128` es un repositorio de Hugging Face que contiene los checkpoints intermedios y los registros de ejecución de un estudio de aprendizaje federado (federated learning) sobre SmolVLA, denominado FL-GRID-20261128. Lo publica el usuario `zk0bot` y abarca el periodo del 28 de noviembre al 3 de diciembre de 2026. El repositorio funcionó como carpeta de sincronización en vivo durante la ejecución del estudio, subiendo checkpoints ronda a ronda para evitar pérdida de trabajo ante fallos.

Se trata, por tanto, de un artefacto de investigación en curso y no de un modelo final listo para producción. La model card indica explícitamente que el estudio ya ha concluido y que los checkpoints finales y los registros de puntuación residen en el dataset `zk0bot/fl-grid-20261128-artifacts`; este repositorio debe considerarse el taller de la ejecución, no sus resultados. La celda documentada, `S1-K100-INC` (receta incumbente, K=100, cosine), se encontraba en la ronda 21 de 30 en el momento de la sincronización.

El interés actual del repositorio es de trazabilidad y reproducibilidad: permite reproducir y reanudar el estudio desde activos públicos, con registros de pre-registro, runbook, decisiones, informes de gate, manifiestos, configuraciones de celda y una instantánea del código de ejecución. El tamaño del repositorio es de 2,4 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (no se detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (etiqueta del repo); checkpoints por celda y ronda con model + processors + tokenizer + metrics |

## Arquitectura y entrenamiento

El repositorio alberga checkpoints de un estudio de aprendizaje federado sobre SmolVLA, organizados en una carpeta por celda de la grid (por ejemplo, `S1-K100-INC/`), cada una con los checkpoints de cada ronda. La celda documentada emplea la receta incumbente con K=100 y programación cosine, y en el momento de la sincronización había completado la ronda 21 de 30. Los checkpoints se etiquetan por celda y ronda y se publican para permitir la reproducción y la reanudación desde activos públicos.

Los registros incluidos en `records/` cubren pre-registro, runbook, decisiones, informes de gate, manifiestos, manifiesto de smoke, registros de agregación, configuraciones de celda y una instantánea del código de ejecución. Las rutas que apuntaban a la máquina de ejecución se sustituyeron por los marcadores `$FLGRID_RUN_HOME` y `$DGX_HOME`; el resto del contenido es idéntico a los registros de la ejecución. Los estados del optimizador de cliente no están incluidos en el repositorio: son ficheros vivos que se reescriben a medida que avanza el entrenamiento, por lo que una copia a mitad de ejecución no puede sellarse por hash como el estado emparejado con `checkpoint_round_21`. Hasta que se publiquen desde una instantánea en frontera de ronda, la reanudación desde el checkpoint de ronda es solo de modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas más allá del propio esquema de agregación federada.

## Capacidades

- El repositorio contiene checkpoints de SmolVLA, un modelo de la familia de visión-lenguaje-acción orientado a robótica y control, aunque la model card no detalla las capacidades concretas del checkpoint.
- No se documentan capacidades de generación de texto, razonamiento, código o matemáticas en la información disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües; el campo de idiomas figura como no disponible.
- No se documentan capacidades especiales como modo de pensamiento, visión o audio más allá de lo implícito en la denominación SmolVLA.

## Casos de uso

- Reproducción del estudio federado: el repositorio permite reanudar la ejecución desde `checkpoint_round_21` de la celda `S1-K100-INC` y comparar los resultados con los registros de agregación y los informes de gate incluidos en `records/`.
- Auditoría de trazabilidad: los registros de pre-registro, runbook y decisiones permiten verificar que el protocolo experimental se fijó antes de la ejecución y que las decisiones posteriores quedaron documentadas.
- Análisis de la dinámica de agregación federada: los checkpoints por ronda y celda permiten estudiar la evolución del modelo a lo largo de las rondas y evaluar el efecto de la programación cosine con K=100.
- Referencia para diseño de experimentos federados: la estructura de carpetas por celda y ronda, junto con las configuraciones de celda, sirve como plantilla para organizar estudios similares con sincronización en vivo.
- Validación de pipelines de checkpointing: el repositorio documenta explícitamente qué se puede reanudar (modelo) y qué no (estados del optimizador), lo que resulta útil para diseñar estrategias de recuperación ante fallos en entrenamiento distribuido.
- Punto de partida para evaluación post-hoc: los checkpoints intermedios pueden cargarse para comparar su comportamiento frente a los checkpoints finales publicados en el dataset de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 2,4 GB, pero no se especifica el tamaño del checkpoint individual ni el número de parámetros.
- GPU recomendadas: no disponible. Los registros de ejecución referencian `$DGX_HOME`, lo que sugiere ejecución en hardware DGX, pero no se detalla el modelo concreto.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio contiene checkpoints intermedios de un estudio en curso en el momento de la sincronización; no es un modelo final ni debe usarse como resultado definitivo.
- La model card advierte de que el estudio ya ha concluido y que los resultados finales residen en el dataset `zk0bot/fl-grid-20261128-artifacts`; este repositorio queda superseded como hogar de resultados.
- Los estados del optimizador de cliente no están incluidos, por lo que la reanudación desde `checkpoint_round_21` es solo de modelo y no permite continuar el entrenamiento exactamente donde se dejó.
- Las rutas originales de la máquina de ejecución se sustituyeron por marcadores (`$FLGRID_RUN_HOME`, `$DGX_HOME`), lo que puede requerir ajustes para reproducir la ejecución.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma.
- La licencia Apache 2.0 permite uso comercial, pero el estado de artefacto de investigación intermedio desaconseja su uso en producción sin validación adicional.
- No se dispone de información sobre el pipeline, los idiomas soportados ni las capacidades concretas del checkpoint, lo que limita su evaluación directa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zk0bot/smolvla-flgrid-20261128
- Dataset de artefactos finales citado en la model card: `zk0bot/fl-grid-20261128-artifacts` (no se proporciona URL directa en la información disponible)
