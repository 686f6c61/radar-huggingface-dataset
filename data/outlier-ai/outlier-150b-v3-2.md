# Outlier-Ai/Outlier-150B-V3.2

## Resumen

Outlier-150B-V3.2 es un checkpoint de investigación publicado por Outlier-Ai (autor de la app Outlier para ejecutar modelos en local en Mac y Windows). Se presenta como un modelo de mezcla de expertos (MoE) de 150.000 millones de parámetros, construido como adaptador sobre Qwen/Qwen2.5-72B-Instruct y con pesos cuantizados en ternario, orientado a inferencia en dispositivo y ahorro energético.

El propio autor indica en la model card que el repositorio está superado ("superseded"): es un artefacto histórico de una línea anterior, no recomendado para producción, y que las cifras que aparecían en revisiones previas de la ficha deben considerarse provisionales. Los modelos que la app distribuye actualmente son Outlier Nano 4B, Lite 9B, Quick 26B y Core 27B.

Por tanto, su relevancia hoy es fundamentalmente documental: sirve para reproducir experimentos y estudiar la técnica de adaptadores MoE ternarios sobre un modelo base denso, no como descarga operativa. El repo ocupa 127,9 GB y declara soporte para 15 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre Qwen2.5-72B-Instruct, con adaptador y pesos ternarios cuantizados (tag `outlier_150b_rexmoe`) |
| Parametros totales | 150B (según el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (tag `ternary`, `quantized`); no se especifican otros formatos |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de transformers (repo de 127,9 GB); no se indica GGUF ni MLX para este checkpoint |

## Arquitectura y entrenamiento

La arquitectura declarada es una mezcla de expertos con pesos ternarios, implementada como adaptador sobre Qwen/Qwen2.5-72B-Instruct (`base_model_relation: adapter`). El identificador de arquitectura personalizada es `outlier_150b_rexmoe`, lo que implica código propio (`custom_code`) para cargar el modelo en transformers. Los tags mencionan overlays, dispersión (sparse) y eficiencia energética, pero la model card no publica detalles sobre número de expertos, top-k de enrutamiento, ni cómo se combinan los pesos ternarios con el modelo base.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset (el campo `datasets` está vacío), ni sobre si se aplicó RLHF, DPO u otro ajuste posterior. Tampoco se documentan innovaciones concretas como decodificación especulativa o atención lineal. El autor advierte explícitamente que el checkpoint puede contener adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto final.

## Capacidades

- Generación de texto en 15 idiomas (inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco).
- Razonamiento y resolución de problemas matemáticos y lógicos, según los ejemplos del widget de la model card (problemas de palabras, cuadrículas lógicas, cálculo de encuentros entre trenes).
- Hereda las capacidades del modelo base Qwen2.5-72B-Instruct, aunque la model card no las enumera de forma explícita.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite replicar los resultados internos de Outlier-Ai sobre adaptadores MoE ternarios aplicados a un modelo denso de 72B, útil para estudiar técnicas de cuantización extrema.
- Estudio de cuantización ternaria en MoE: investigadores interesados en cómo pesos de tres valores afectan al rendimiento de un modelo de 150B pueden usar este repo como referencia histórica.
- Evaluación comparativa de adaptadores sobre Qwen2.5-72B: sirve para contrastar el impacto de un adaptador MoE frente al modelo base en tareas de razonamiento matemático y lógico.
- Pruebas de despliegue en Apple Silicon: los tags `apple-silicon`, `mac` y `on-device` sugieren que el modelo se diseñó para ejecutarse en hardware de consumo de Apple, aunque no se documenta el procedimiento.
- Desarrollo de pipelines de inferencia local: como artefacto de referencia para validar cargadores personalizados (`custom_code`) en transformers con arquitecturas MoE no estándar.
- Docencia y formación: ejemplo práctico de cómo se estructura un repo de modelo con adaptador, cuantización ternaria y metadatos de licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las cifras de revisiones anteriores eran de experimentos internos y no de pruebas de release, y no incluye tablas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 127,9 GB en disco, lo que da una cota inferior aproximada para cargar los pesos completos, pero no se especifica el consumo en memoria durante la inferencia.
- GPU recomendadas: no disponible. Los tags apuntan a Apple Silicon y Mac (`apple-silicon`, `mac`, `on-device`), pero no se indican modelos concretos.
- ¿Cabe en GPU de consumo? No hay datos. Un modelo de 150B, incluso con pesos ternarios, es improbable que quepa en una GPU de consumo estándar de 24 GB sin técnicas adicionales no documentadas.
- Opciones de despliegue: transformers con `custom_code` (según la librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a características estructurales.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Outlier-150B-V3.2 | 150B (MoE, ternario) | no disponible | Apache 2.0 | Checkpoint de investigación, superado |
| Qwen/Qwen2.5-72B-Instruct (base) | 72B denso | 131.072 tokens (según documentación pública de Qwen2.5) | Apache 2.0 | Modelo base, en producción |
| Outlier Core 27B (sucesor) | 27B | no disponible | no disponible | Modelo actual de la app Outlier |

La comparativa con otros MoE de tamaño similar (por ejemplo, Mixtral 8x22B o Qwen2.5-MoE) no está disponible porque no se han publicado métricas de este checkpoint.

## Limitaciones y advertencias

- Checkpoint superado: el autor indica que no es la descarga recomendada y que se conserva solo por reproducibilidad e interés histórico.
- Cifras provisionales: la model card advierte que cualquier afirmación técnica de revisiones anteriores debe tratarse como provisional y que los números provienen de experimentos internos, no de pruebas de release.
- Posibles componentes experimentales: puede contener adaptadores, overlays o variantes de cuantización que no llegaron al producto final.
- Sin datos de entrenamiento: no se documenta el dataset, el número de tokens ni el proceso de alineación, lo que dificulta evaluar sesgos.
- Riesgo de alucinación: no evaluado; al ser un modelo de razonamiento matemático y lógico, cabe esperar errores en problemas complejos, pero no hay mediciones.
- Contexto e idiomas: la longitud de contexto no está documentada; el soporte multilingüe se declara en 15 idiomas, pero sin evaluación por idioma.
- Licencia Apache 2.0: permite uso comercial, pero el estado de "research checkpoint" y la falta de pruebas de release desaconsejan su uso en producción.
- Carga compleja: requiere `custom_code` y una arquitectura MoE personalizada (`outlier_150b_rexmoe`), lo que puede complicar la integración en frameworks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-150B-V3.2
- Outlier (app y modelos actuales): https://outlier.host/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
