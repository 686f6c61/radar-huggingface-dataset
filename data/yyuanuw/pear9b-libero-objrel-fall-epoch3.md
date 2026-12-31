# yyuanuw/PEAR9B-LIBERO-objrel-Fall-epoch3

## Resumen

PEAR9B-LIBERO-objrel-Fall-epoch3 es un checkpoint de investigación exportado a Hugging Face del run `small9b/s9_objrel_fail`, en su epoch 3. Se trata de una política PEAR LIBERO ajustada con pérdidas de predicción de observaciones y rejection sampling, orientada a tareas de manipulación robótica del benchmark LIBERO. El autor indica que debe evaluarse con el harness de PEAR, a bajo esfuerzo de razonamiento, sobre LIBERO-Plus/PRO (ext3500_p3k).

El modelo se distribuye únicamente como pesos (sin estado del optimizador), en formato safetensors, con 9.409.813.744 parámetros según los metadatos del Hub y un repositorio de 18,8 GB. La etiqueta de arquitectura en el Hub es `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5, aunque la model card no detalla la arquitectura interna ni la composición de los datos de entrenamiento.

Es relevante ahora porque los checkpoints intermedios de políticas robóticas de código abierto permiten reproducir evaluaciones en LIBERO-Plus/PRO y comparar configuraciones experimentales (`objrel_fail`, epoch 3) sin necesidad de reentrenar. No obstante, la información pública es mínima: no consta licencia, idiomas soportados, pipeline declarado ni resultados de benchmarks, por lo que su uso en producción no está respaldado por la documentación disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta del Hub: `qwen3_5`) |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

Metadatos adicionales del Hub: ID `yyuanuw/PEAR9B-LIBERO-objrel-Fall-epoch3`, autor `yyuanuw`, 0 descargas, 0 likes, creado el 2026-12-31T03:35:25Z y actualizado el 2026-12-31T03:36:30Z, tamaño del repositorio 18,8 GB, región `us`.

## Arquitectura y entrenamiento

La model card describe el artefacto como un checkpoint de investigación (exportación a HF) del run `small9b/s9_objrel_fail`, en el epoch 3. Se indica que es una política PEAR LIBERO ajustada con pérdidas de predicción de observaciones (*observation-prediction losses*) y *rejection sampling*. No se especifican el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni detalles de la arquitectura interna más allá de la etiqueta `qwen3_5` asociada al repositorio.

La evaluación prevista por el autor es mediante el harness de PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (ext3500_p3k). El repositorio contiene solo pesos, sin estado del optimizador, lo que confirma su carácter de checkpoint intermedio para investigación y evaluación, no de modelo final listo para despliegue.

## Capacidades

- Política de manipulación robótica: el checkpoint está entrenado como política para tareas LIBERO (entorno de manipulación robótica), presumiblemente con salidas de acción o predicción de observaciones.
- Predicción de observaciones: el ajuste incluye pérdidas de *observation prediction*, según la model card.
- Rejection sampling: el entrenamiento incorpora *rejection sampling* como componente del pipeline de ajuste.
- Razonamiento en modo de bajo esfuerzo: la evaluación recomendada se realiza a *low reasoning effort*, lo que implica soporte de razonamiento configurable si la base es un modelo de la familia Qwen 3.5 (no confirmado en la documentación).
- Capacidades de lenguaje general, tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reproducción de evaluación en LIBERO-Plus/PRO: cargar el checkpoint con el harness de PEAR y ejecutar la configuración `ext3500_p3k` a bajo esfuerzo de razonamiento para verificar los resultados del run `small9b/s9_objrel_fail` en epoch 3.
- Estudio de ablaciones de entrenamiento: comparar esta variante (`objrel_fail`, con pérdidas de predicción de observaciones y rejection sampling) frente a otros checkpoints del mismo run o de runs relacionados para aislar el efecto de cada componente.
- Análisis de checkpoints intermedios: al ser el epoch 3 de un run, sirve para trazar la curva de aprendizaje y estudiar si el ajuste con `objrel` mejora o degrada el rendimiento respecto a épocas posteriores.
- Investigación en políticas robóticas basadas en modelos de lenguaje: usar los pesos como punto de partida para *fine-tuning* adicional en entornos LIBERO o tareas de manipulación relacionadas.
- Evaluación de robustez de *rejection sampling*: diseñar experimentos que midan la varianza de la política muestreando múltiples trayectorias en LIBERO y comparando con el resto de checkpoints.
- Desarrollo y depuración de harness de evaluación: integrar este checkpoint como caso de prueba en pipelines propios de PEAR para validar la carga de safetensors, la tokenización y la interfaz de acciones.
- Benchmarking de inferencia en hardware local: al requerir 9,4 mil millones de parámetros y 18,8 GB de repo, puede emplearse para medir latencia y throughput de políticas robóticas en GPUs propias (esto es una aplicación metodológica, no un caso de producción).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial. Como referencia orientativa, 9,4 mil millones de parámetros en FP16/BF16 requieren aproximadamente 18,8 GB solo para los pesos, más memoria para activaciones y KV cache; en cuantización de 8 bits, en torno a 9,5-10 GB; en 4 bits, en torno a 5-6 GB.
- GPU recomendadas: no disponible. Por tamaño, un modelo de 9,4 B en BF16 encaja en A100 40 GB, H100 80 GB y RTX 4090 24 GB; en 8 bits o 4 bits cabría en GPUs consumer de 12-16 GB.
- ¿Cabe en GPU consumer?: presumiblemente sí en RTX 4090 (24 GB) en BF16 ajustado, y en GPUs de 12-16 GB con cuantización (deducción del tamaño de parámetros; no indicado por el autor).
- Opciones de despliegue: no indicadas en la model card. La evaluación recomendada es mediante el harness de PEAR. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser una política robótica con pérdidas de predicción de observaciones, el formato de salida puede no ser compatible con servidores de texto estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PEAR9B-LIBERO-objrel-Fall-epoch3 | 9.409.813.744 | No disponible | No disponible | Hugging Face (0 descargas) | Checkpoint de investigación epoch 3, run `small9b/s9_objrel_fail` |
| Otros checkpoints PEAR LIBERO | No disponible | No disponible | No disponible | No disponibles en esta ficha | Solo se menciona el run `small9b/s9_objrel_fail` |
| Alternativas de misma categoría | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables en la información proporcionada |

No se dispone de comparaciones directas contra políticas robóticas o modelos de ~9 B con datos verificados en esta ficha.

## Limitaciones y advertencias

- Es un checkpoint de investigación intermedio (epoch 3) y el nombre del run incluye `fail`, lo que sugiere un experimento fallido o una rama de ablación; no debe asumirse rendimiento competitivo.
- No se ha declarado licencia, por lo que no se puede determinar si su uso comercial está permitido.
- No se proporcionan idiomas soportados, longitud de contexto ni tipo de arquitectura más allá de la etiqueta `qwen3_5`.
- Solo contiene pesos (sin estado del optimizador); no es un modelo listo para servir como API de texto estándar.
- La evaluación requiere el harness de PEAR y la configuración específica (`ext3500_p3k`, bajo esfuerzo de razonamiento); usarlo fuera de ese marco invalida la comparación.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible, al ser un artefacto orientado a acciones robóticas.
- El repositorio ocupa 18,8 GB, lo que implica costes de descarga y almacenamiento significativos.
- No hay resultados de benchmarks públicos ni descargas/likes, por lo que la validación externa es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR9B-LIBERO-objrel-Fall-epoch3
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
