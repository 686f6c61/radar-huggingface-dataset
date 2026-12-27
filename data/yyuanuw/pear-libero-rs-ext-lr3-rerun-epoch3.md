# yyuanuw/PEAR-LIBERO-RS-ext-lr3-rerun-epoch3

## Resumen

PEAR-LIBERO-RS-ext-lr3-rerun-epoch3 es un checkpoint de investigación publicado por el usuario yyuanuw en Hugging Face, derivado mediante fine-tuning completo en bf16 del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. Se trata de un ajuste de tipo SFT offline orientado a robótica, concretamente a la tarea de aprendizaje de relaciones entre objetos (object-relation observation learning) con negativos off-policy sobre el benchmark LIBERO, dentro del marco PEAR. El checkpoint corresponde a la época 3 de 4 de una repetición (rerun) de un experimento anterior con comando y datos idénticos, y se publica como punto intermedio de una curva de aprendizaje.

El modelo tiene 27.356.728.560 parámetros (aproximadamente 27,36 mil millones) y un tamaño de repositorio de 54,7 GB en formato safetensors, coherente con pesos en bf16. La nomenclatura "RS" indica rejection sampling con filtrado de éxitos únicamente (imitate successes only), y el entrenamiento se realizó sobre 12.719 rollouts propios, de los cuales 2.815 fueron exitosos, con 87 pasos por época, learning rate 1,67e-6, batch 32 y semilla 1234. No se emplearon datos de LIBERO-Plus ni de PRO durante el entrenamiento.

Su relevancia es acotada: no es un modelo de propósito general listo para producción, sino un artefacto de investigación reproducible que documenta el efecto de un rerun y de una época concreta en el pipeline PEAR. Resulta útil para quienes estudian fine-tuning de modelos de lenguaje grandes aplicados a robótica y quieren comparar puntos de la curva de aprendizaje bajo condiciones controladas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tags del Hub); detalles internos no disponibles |
| Parámetros totales | 27.356.728.560 (≈27,36 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Modelo base | mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only |
| Tamaño del repositorio | 54,7 GB |
| Precisión de entrenamiento | bf16, fine-tuning completo |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags del Hub es qwen3_5, correspondiente a la familia Qwen3.8 del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. No se dispone de detalles sobre número de capas, dimensiones ocultas, mecanismo de atención ni si incorpora componentes MoE; los metadatos solo confirman el total de parámetros y el formato safetensors. El checkpoint se obtiene por fine-tuning completo (no LoRA ni adaptadores) en precisión bf16 sobre el modelo base.

El procedimiento de entrenamiento es SFT offline con rejection sampling restringido a éxitos (imitate successes only), ejecutado como rerun del experimento yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3 con el mismo comando y los mismos datos del 23 de diciembre. Se realizaron 87 pasos por época, con learning rate 1,67e-6, batch de 32 y semilla 1234, sobre 12.719 rollouts propios de los que 2.815 fueron exitosos. El autor advierte explícitamente de que los pesos no son bit-idénticos a los del run original debido a no determinismo en bf16, lo que constituye una innovación metodológica relevante en cuanto a reproducibilidad: documenta la variabilidad inherente al entrenamiento en bf16. No se emplearon datos de LIBERO-Plus ni de PRO en el entrenamiento.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.8-27B, aunque no se documentan evaluaciones específicas en esta ficha.
- Aplicación a robótica: el pipeline declarado es robotics y el entrenamiento se centra en tareas LIBERO con aprendizaje de relaciones entre objetos.
- Aprendizaje con negativos off-policy mediante observación de relaciones entre objetos (PEAR), según la descripción del autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; los idiomas no están declarados.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Reproducción de experimentos PEAR sobre LIBERO: el checkpoint permite verificar el efecto de la época 3 de 4 en una curva de aprendizaje bajo condiciones fijas (lr, batch, semilla, datos), útil para validar la estabilidad del pipeline de entrenamiento.
- Análisis de no determinismo en bf16: al ser un rerun del mismo comando y datos, sirve para cuantificar la variabilidad de pesos y métricas entre ejecuciones idénticas, un caso de uso directo en estudios de reproducibilidad.
- Investigación en aprendizaje de relaciones entre objetos: el modelo está entrenado específicamente en object-relation observation learning con negativos off-policy, por lo que puede emplearse como punto de partida para experimentos que estudien cómo los negativos afectan la política aprendida.
- Comparación de checkpoints intermedios: al publicarse como punto de la curva de aprendizaje (época 3 de 4), permite comparar frente a épocas anteriores o posteriores del mismo run para decidir en qué punto detener el entrenamiento.
- Base para fine-tuning posterior en robótica: al ser un fine-tuning completo en bf16 sobre un modelo de 27 B, puede servir como inicialización para nuevos ajustes en tareas LIBERO o dominios relacionados, siempre que se respete la licencia del modelo base (no disponible).
- Evaluación de pipelines de SFT offline con rejection sampling: el checkpoint documenta el número de rollouts (12.719) y éxitos (2.815), lo que permite estudiar la relación entre tasa de éxito del filtrado y calidad del modelo resultante.
- Docencia y divulgación técnica: como ejemplo documentado de fine-tuning completo de un modelo de 27 B en robótica, con hiperparámetros y datos explícitos, resulta adecuado para ilustrar flujos de trabajo de investigación reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de LIBERO, MMLU, HumanEval ni de ninguna otra evaluación; únicamente describe el procedimiento de entrenamiento y advierte de que los pesos no son bit-idénticos al run original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia basada en el tamaño de parámetros (27,36 B), en bf16 los pesos ocupan aproximadamente 54,7 GB, por lo que la inferencia en bf16 requiere del orden de 55-60 GB de VRAM sumando overhead de activaciones y caché KV.
- GPU recomendadas: para bf16 completo, GPU de 80 GB como A100 80GB o H100 80GB; en configuraciones multi-GPU, reparto por tensor parallelism.
- ¿Cabe en GPU de consumo? No en bf16 con una sola GPU de consumo. Con cuantización a 8 bits (≈27 GB) o 4 bits (≈14 GB) podría caber en RTX 4090 (24 GB) solo en 4 bits, aunque no se han publicado pesos cuantizados ni confirmación de que el modelo sea compatible con cuantización.
- Opciones de despliegue: no disponibles en la información proporcionada. Al ser un checkpoint de investigación con pipeline robotics, no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-RS-ext-lr3-rerun-epoch3 | 27,36 B | no disponible | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (modelo base) | ≈27 B (según nombre) | no disponible | no disponible | no disponible | Hugging Face |
| yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3 (run original) | ≈27 B (según nombre) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para ninguno de los tres modelos, por lo que la comparativa se limita a parámetros, procedencia y disponibilidad. No se identifican alternativas externas comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: el propio autor lo etiqueta como "research checkpoint", no como modelo listo para producción.
- Punto intermedio de la curva de aprendizaje: corresponde a la época 3 de 4, por lo que no es el resultado final del entrenamiento.
- No determinismo en bf16: los pesos no son bit-idénticos al run original, lo que limita la reproducibilidad exacta.
- Licencia no disponible: no se declara licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse el modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only antes de cualquier uso.
- Idiomas no declarados: no se especifican idiomas soportados, por lo que el comportamiento multilingüe es incierto.
- Contexto no disponible: se desconoce la longitud máxima de contexto, lo que dificulta planificar aplicaciones con entradas largas.
- Riesgo de alucinación: no evaluado en la información proporcionada; al ser un modelo de lenguaje grande, es esperable, pero no hay datos.
- Sesgos conocidos: no documentados.
- Restricciones de datos: el entrenamiento excluyó LIBERO-Plus y PRO, por lo que su generalización a esos conjuntos no está garantizada ni evaluada.
- Sin métricas publicadas: no hay benchmarks que respalden el rendimiento, por lo que cualquier uso debe ir precedido de evaluación propia.
- Disponibilidad mínima: 0 descargas y 0 likes en el Hub, sin señales de mantenimiento o soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-RS-ext-lr3-rerun-epoch3
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- Run original (referenciado en la model card): https://huggingface.co/yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3
