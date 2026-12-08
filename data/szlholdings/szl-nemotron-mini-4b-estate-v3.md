# SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v3

## Resumen

SZL-Nemotron-Mini-4B-Estate-v3 es un adaptador (fine-tune) publicado por SZLHOLDINGS sobre el modelo base Nemotron-3-Nano-4B en precisión BF16. Según la model card, se trata de un ajuste de tipo SFT más DPO con un entrenamiento de 500 pasos ejecutado en una sola tirada el 2026-12-08, con código de salida 0 y una banda de pérdida de aproximadamente 20-21 sin valores NaN ni Inf. El autor lo presenta como el tercer escalón ("RUNG3") de una línea de evolución interna denominada Estate.

La información pública es muy limitada: el repositorio no incluye pipeline declarado, licencia, idiomas ni pesos visibles. La model card indica explícitamente que los binarios del adaptador residen en una máquina Blackwell privada del autor y no se distribuyen en Hugging Face por una política interna de coste cero ("zero-spend doctrine"), de modo que el artefacto publicado actúa más como registro de linaje y de recibos de entrenamiento que como modelo descargable.

Por tanto, esta ficha describe lo que el autor declara sobre el proceso de entrenamiento y el linaje, pero no puede verificar capacidades, calidad ni rendimiento del adaptador resultante, ya que no se han publicado evaluaciones ni los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda del modelo base Nemotron-3-Nano-4B, no detallada en la informacion) |
| Parametros totales | no disponible (el nombre sugiere ~4B en el modelo base; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | adaptador de fine-tune; sha256 del adaptador evolucionado b7e567a31146de8d34b067245bffe698f9e5b541084a2189ec679d681f7f7dcf (binarios no publicados en el repositorio) |

## Arquitectura y entrenamiento

El modelo se construye como un adaptador sobre el modelo base Nemotron-3-Nano-4B-BF16, con procedencia verificada según el autor (referencia interna LAP137). El entrenamiento combina una pila de SFT y DPO ("Estate SFT + DPO stack") con una precisión de recompensa declarada de 1.0. La ejecución se realizó con el script train_nemotron.py en una única pasada de 500 pasos, iniciada a las 12:01:31Z y completada a las 12:09:58Z del 2026-12-08, con un tiempo total de aproximadamente 8,5 minutos, pérdida en la banda 20-21 y sin NaN ni Inf.

El proceso se ejecutó bajo un esquema de control denominado "evolve schema v2.1" con disciplina FIRE_LOCK y una prueba previa de humo de 20 pasos en la que la pérdida pasó de 25,66 a 22,39. Los recibos de ejecución se almacenan en el dataset SZLHOLDINGS/wave-logs (rutas mesh/2026-12-08/ouroboros/*) y en ficheros JSON de recibo en la máquina del autor. No se detallan la composición del dataset de entrenamiento, el número de tokens, ni innovaciones arquitectónicas propias; todo lo relativo a atención, decodificación o técnicas de optimización depende del modelo base, que no se describe en la información disponible.

## Capacidades

- No se han documentado capacidades específicas del adaptador en la model card.
- El modelo base Nemotron-3-Nano-4B sugiere generación de texto y razonamiento general, pero no se confirma en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Reproducción de linaje de fine-tune: el repositorio sirve para auditar la cadena de entrenamiento (base, adaptador, hashes y recibos) en un entorno de investigación interno, ya que documenta pasos, tiempos y sha256 verificables.
- Evaluación comparativa de adaptadores SFT+DPO: un equipo puede usar la receta declarada (500 pasos, banda de pérdida 20-21) como referencia para diseñar sus propios experimentos de ajuste sobre Nemotron-3-Nano-4B.
- Trazabilidad de artefactos en MLOps: los recibos sha256 y los ficheros JSON de ejecución pueden integrarse en un pipeline de auditoría que verifique que un adaptador desplegado coincide con el entrenado.
- Investigación sobre políticas de distribución restringida: el caso ilustra un modelo con pesos retenidos por política de coste cero, útil para estudiar licenciamiento y gobernanza de artefactos.
- Formación y docencia: como ejemplo de model card centrada en recibos de ejecución más que en métricas de calidad, sirve para enseñar qué información falta en una ficha de modelo.
- No se recomienda su uso en producción para tareas de NLP, ya que no hay pesos descargables ni evaluaciones publicadas que permitan validar su comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: pérdida en banda 20-21 durante 500 pasos, prueba de humo de 20 pasos con pérdida 25,66 a 22,39, y reward_acc 1.0 en la pila DPO. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; dependería del modelo base Nemotron-3-Nano-4B y del formato de cuantización, que no se especifican.
- GPU recomendadas: no disponible. El autor menciona una "Blackwell box" como máquina de entrenamiento, pero no detalla el modelo concreto ni la configuración.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; los binarios del adaptador no se distribuyen en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos | Notas |
|---|---|---|---|---|---|
| SZL-Nemotron-Mini-4B-Estate-v3 | no disponible (~4B por el nombre del base) | no disponible | no disponible | No (binarios retenidos por el autor) | Adaptador SFT+DPO sobre Nemotron-3-Nano-4B |
| Nemotron-3-Nano-4B (base) | ~4B (segun nombre) | no disponible en esta ficha | no disponible | Depende del repositorio oficial de NVIDIA | Modelo base del que parte el adaptador |
| Alternativas de ~4B open source (p. ej. familias Llama, Qwen, Phi) | ~3-4B | variable | variable | Sí, habitualmente en Hugging Face | No se dispone de comparación de rendimiento con este adaptador |

No se dispone de datos de rendimiento del adaptador que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los pesos del adaptador no están publicados en Hugging Face; la model card indica que los binarios residen en una máquina privada del autor, por lo que el modelo no es utilizable por terceros tal como se distribuye.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido.
- No se especifican idiomas soportados ni longitud de contexto.
- No hay evaluaciones de calidad, sesgos ni tasas de alucinación publicadas; las únicas métricas son de entrenamiento (pérdida y reward_acc).
- La información procede de una model card con terminología interna (RUNG3, FIRE_LOCK, zero-spend doctrine, LAP137) que no es verificable de forma independiente.
- El entrenamiento de 500 pasos con pérdida en banda 20-21 no permite inferir convergencia ni calidad final del adaptador.
- Cualquier uso en producción requeriría obtener los pesos, verificar el sha256 declarado y realizar una evaluación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v3
- Dataset de recibos citado en la model card: SZLHOLDINGS/wave-logs (ruta mesh/2026-12-08/ouroboros/*), sin URL directa proporcionada en la información disponible.
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
