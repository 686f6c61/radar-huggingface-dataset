# yyuanuw/PEAR9B-LIBERO-RS-epoch1

## Resumen

PEAR9B-LIBERO-RS-epoch1 es un checkpoint de investigación publicado en Hugging Face por el usuario yyuanuw, correspondiente al run `small9b/s9_rs` en su época 1. Se trata de una política PEAR (policy fine-tuning) ajustada sobre el benchmark LIBERO con pérdidas de predicción de observación y rejection sampling, orientada a la evaluación en entornos robóticos simulados (LIBERO-Plus/PRO, ext3500_p3k) mediante el harness PEAR a bajo esfuerzo de razonamiento.

El repositorio contiene únicamente los pesos (sin estado del optimizador), en formato safetensors, con un total de 9.409.813.744 parámetros y un tamaño aproximado de 18,8 GB. La etiqueta de arquitectura del Hub es `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5 de ~9B, aunque la model card no detalla la arquitectura interna ni el proceso de entrenamiento.

Es relevante por su carácter de checkpoint de investigación reproducible para la comunidad de robótica y agentes: permite evaluar políticas de LIBERO bajo un harness concreto, pero no está pensado como modelo de propósito general ni como producto listo para producción, ya que carece de licencia declarada, idiomas declarados, pipeline y documentación exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta del Hub: qwen3_5; familia transformer presumida, sin confirmar en model card) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | no disponible |
| Tamano del repo | 18,8 GB |
| Estado | checkpoint de investigacion (epoch1), solo pesos, sin estado del optimizador |

## Arquitectura y entrenamiento

La model card identifica el modelo como un checkpoint de investigación del run `small9b/s9_rs`, época 1, descrito como una política PEAR LIBERO ajustada con pérdidas de predicción de observación (observation-prediction losses) y rejection sampling. La etiqueta del Hub (`qwen3_5`) apunta a una base Qwen 3.5, mientras que los 9.409.813.744 parámetros son consistentes con una backbone de escala ~9B; no obstante, no se detalla la arquitectura (configuracion de capas, atencion, posible MoE, etc.) en la información proporcionada.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO. Sí se indica que la evaluación debe realizarse con el harness PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (ext3500_p3k), lo que sugiere un entrenamiento orientado a tareas de manipulación robótica en simulación mediante policy fine-tuning, no a generación abierta de texto. No consta información sobre decodificación especulativa, atención lineal ni otras innovaciones técnicas.

## Capacidades

- No se documentan explícitamente las capacidades de generación de texto, razonamiento o código; al derivar presumiblemente de Qwen 3.5, podría conservar capacidades generales, pero no hay confirmación en la información disponible.
- El propósito declarado es actuar como política PEAR para LIBERO, es decir, toma de decisiones en tareas robóticas simuladas.
- Entrenamiento con pérdidas de predicción de observación y rejection sampling, orientado a mejorar la calidad de las trayectorias/políticas generadas.
- Evaluación prevista con el harness PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (ext3500_p3k).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada, más allá de la política en LIBERO.
- Multilingüismo: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Evaluación comparativa en LIBERO: cargar el checkpoint en el harness PEAR y compararlo con otros checkpoints (epoch0, otras configuraciones) en LIBERO-Plus/PRO (ext3500_p3k) para medir el efecto de la época de entrenamiento.
- Investigación en políticas robóticas: usar el checkpoint como punto de partida o referencia para estudiar el impacto de las pérdidas de predicción de observación y del rejection sampling en tareas de manipulación.
- Reproducción de experimentos: al tratarse de un export HF de un run concreto (`small9b/s9_rs`, época 1), permite reproducir resultados de una configuración específica en entornos controlados.
- Ablaciones de bajo esfuerzo de razonamiento: al recomendarse evaluación a low reasoning effort, sirve para estudiar el rendimiento de la política cuando se limita el cómputo de razonamiento.
- Base para fine-tuning posterior: los pesos en safetensors pueden reutilizarse como inicialización para ajustes adicionales sobre LIBERO u otros benchmarks de robótica.
- Estudio de fallos y análisis de comportamiento: inspeccionar las trayectorias generadas para identificar modos de fallo en tareas de LIBERO-Plus/PRO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 9.409.813.744 parámetros y un repo de 18,8 GB en safetensors, la inferencia en precisión de peso original requiere del orden de 18–20 GB de VRAM como mínimo orientativo; no se confirma el tipo de precisión de los pesos.
- GPU recomendadas: no disponibles. Por tamaño de pesos, serían razonables GPUs con 24 GB o más (A10, L4 con cuantización, RTX 4090, A100 40/80 GB, H100), pero no consta en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado; con ~9,4B parámetros y 18,8 GB de pesos, una RTX 4090 de 24 GB podría alojar los pesos, pero no se especifica el soporte ni el tipo de cuantización.
- Opciones de despliegue: no disponibles (no se listan integraciones con vLLM, llama.cpp, Ollama o TGI; el formato safetensors sugiere carga con PyTorch/Transformers).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada (mismo tamaño, tarea LIBERO/PEAR o familia Qwen 3.5). No disponible.

## Limitaciones y advertencias

- Checkpoint de investigación (epoch 1): no es un modelo final ni una release estable; probablemente requiera evaluación adicional antes de cualquier uso serio.
- Licencia no disponible: no se puede asumir uso comercial; procede consultar al autor antes de reutilizarlo.
- Idiomas no declarados y pipeline no definido: no se garantiza un comportamiento correcto fuera del contexto de inferencia previsto (PEAR harness, LIBERO).
- La model card solo recomienda evaluación con el harness PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (ext3500_p3k); usarlo fuera de ese ámbito no está respaldado.
- No se incluye estado del optimizador, por lo que no es trivial reanudar exactamente el entrenamiento.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Sin datos de benchmarks ni de requisitos de hardware: cualquier despliegue en producción requeriría una validación propia de rendimiento y calidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe evidencia pública de uso o validación por terceros.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/yyuanuw/PEAR9B-LIBERO-RS-epoch1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
