# yyuanuw/PEAR-LIBERO-RL-plain-step50

## Resumen

PEAR-LIBERO-RL-plain-step50 es un modelo de robótica derivado de mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, publicado por el usuario yyuanuw en Hugging Face. Se trata de un checkpoint intermedio (step 50) de un proceso de aprendizaje por refuerzo online en su variante "plain", orientado a tareas del benchmark LIBERO de manipulación robótica. El modelo conserva la arquitectura Qwen3.5 del modelo base, con 27.356.728.560 parámetros en pesos completos y un repositorio de 55,7 GB en formato bf16.

Su relevancia es acotada y experimental: forma parte de una comparativa de alcance de RL dentro de un plan de investigación en robótica, no es un modelo de propósito general ni una versión final. La model card es mínima (una sola frase) y no documenta licencia, idiomas, datos de entrenamiento ni resultados de evaluación, por lo que debe tratarse como un artefacto de investigación reproducible más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, segun el tag `qwen3_5` del Hub) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, etiquetado en el Hub como `qwen3_5`, con 27.356.728.560 parámetros. La model card no detalla si se trata de un transformer denso o de una variante MoE, ni describe innovaciones de atención o decodificación. El sufijo "27B" del nombre del modelo base concuerda con el recuento de parámetros de los pesos publicados.

El entrenamiento documentado consiste en un ajuste mediante RL online en variante "plain", ejecutado sobre el modelo base ya especializado en LIBERO ("PEAR-LIBERO_only"). El checkpoint corresponde al stage 2, step 50, y se enmarca en una comparativa de alcance de RL dentro de un plan de investigación en robótica. No se especifican el número de tokens, la composición del dataset, el algoritmo de RL concreto, ni si hubo fases previas de SFT, RLHF o DPO. Tampoco se indica el número total de pasos del stage 2, por lo que no es posible saber qué fracción del entrenamiento representa el step 50.

## Capacidades

- Especialización en robótica: el pipeline declarado es `robotics` y los tags incluyen `libero`, `pear` y `robotics`, lo que indica que el modelo está orientado a tareas de manipulación del benchmark LIBERO.
- Generación de texto y razonamiento: heredadas del backbone Qwen3.5 del modelo base, aunque no se documentan evaluaciones que lo confirmen en este checkpoint.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: el checkpoint sirve para reproducir y comparar la curva de aprendizaje del RL "plain" en el step 50 frente a otras variantes de alcance de RL dentro del mismo plan de investigación.
- Evaluación de políticas en LIBERO: puede cargarse para medir el rendimiento en las tareas de manipulación del benchmark LIBERO y contrastarlo con el modelo base PEAR-LIBERO_only sin RL.
- Análisis de checkpoints intermedios: al ser un step 50, permite estudiar la dinámica temprana del RL online (estabilidad, deriva de la política, olvido catastrófico) antes de llegar a checkpoints finales.
- Punto de partida para ajuste posterior: puede utilizarse como inicialización para continuar el entrenamiento RL o para experimentos de fine-tuning específicos de tarea.
- Reproducibilidad de experimentos: al publicarse en safetensors bf16 con el modelo base identificado, facilita la réplica exacta de la configuración de entrenamiento en entornos de investigación.
- Referencia en comparativas de métodos de RL: útil como baseline "plain" frente a variantes más sofisticadas de RL en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB solo para pesos (27,36 mil millones de parámetros a 2 bytes), más overhead de activaciones y KV cache; en la práctica se necesitan del orden de 60-70 GB para contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16 sin cuantizar; configuraciones multi-GPU (por ejemplo, 2x A100 40 GB con tensor parallelism) si no se dispone de una GPU de 80 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en bf16; requeriría cuantización a 8 bits o 4 bits (no publicada por el autor) para acercarse a esos límites.
- Opciones de despliegue: vLLM o TGI para servir el modelo en bf16; llama.cpp u Ollama solo si se generan cuantizaciones GGUF a partir de los safetensors, ya que el repositorio no las incluye.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yyuanuw/PEAR-LIBERO-RL-plain-step50 | 27,36 B | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (modelo base) | ~27 B (segun nombre) | no disponible | no disponible | no disponible | Hugging Face |
| Otros checkpoints PEAR-LIBERO con RL | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos publicados de alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el step 50 del stage 2 no representa necesariamente el mejor punto del entrenamiento; su rendimiento puede ser inferior al de checkpoints posteriores.
- Documentación mínima: la model card no aporta licencia, idiomas, datos de entrenamiento, hiperparámetros de RL ni resultados de evaluación.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse con el autor o el modelo base antes de cualquier despliegue productivo.
- Riesgo de alucinación: no evaluado en este checkpoint; al ser un modelo de robótica, no está pensado para generación de texto fiable en dominios generales.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no documentadas.
- Trazabilidad: el autor del repositorio (yyuanuw) no coincide con el del modelo base (mit-han-lab), por lo que conviene verificar la procedencia y el proceso de entrenamiento antes de reutilizarlo.
- Uso previsto: experimental y de investigación; no hay evidencia de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-RL-plain-step50
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
