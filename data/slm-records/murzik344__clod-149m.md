# SLM-Records/Murzik344__CLOD-149M

## Resumen
CLOD-149M es un modelo de lenguaje de tipo decoder-only con 148.898.078 parámetros (clase sub-150M) desarrollado por SLM-Records y entrenado desde cero en una única GPU de portátil RTX 5050 de 8 GB durante 8 días. Pertenece a la familia de modelos "nanochat" y su objetivo es servir como modelo base de texto en inglés entrenado de manera reproducible con recursos de consumo.

La relevancia del modelo reside en su proceso de entrenamiento: 20.000 millones de tokens procedentes casi en su totalidad de ClimbMix-400B (una sola época, sin repeticiones) y una fase final de annealing del 10 % compuesta por problemas aritméticos generados proceduralmente (55 %) mezclados con texto reservado de ClimbMix (45 %), sincronizada con el descenso de la tasa de aprendizaje. El tokenizador es un BPE propio de 32.768 tokens con separación de dígitos individuales, lo que condiciona su comportamiento en tareas numéricas.

El modelo está disponible en Hugging Face bajo licencia Apache 2.0, con pesos en formato safetensors y un tamaño de repositorio de 0,4 GB. No ha registrado descargas ni "likes" en el momento de la consulta, lo que indica un lanzamiento reciente o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 10 capas, d=512, 4 cabezas, atención completa, RoPE, value embeddings |
| Parametros totales | 148.898.078 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es un transformer decoder-only de 10 capas con dimensión de modelo d=512 y 4 cabezas de atención, con atención completa, codificación posicional rotatoria (RoPE) y value embeddings. El optimizador emplea Muon para las matrices y AdamW para los embeddings y la cabeza de salida, siguiendo los valores por defecto de nanochat. El tokenizador es un BPE propio de 32.768 tokens entrenado con rustbpe, con separación de dígitos individuales para cada número.

El entrenamiento consumió 20.000 millones de tokens (ratio de 415:1 tokens por parámetro de escalado) con un tamaño de lote de 524.288 tokens por paso y una longitud de secuencia de 2048. Aproximadamente 18.200 millones de tokens provinieron de ClimbMix-400B en una única época sin repeticiones; la fase final de annealing, de un 10 % del total, mezcló problemas aritméticos generados proceduralmente (55 %) con texto reservado de ClimbMix (45 %) y coincidió con el warmdown de la tasa de aprendizaje. La pérdida de validación final (val_bpb) fue de 0,831965. El autor no documenta uso de RLHF ni DPO.

## Capacidades
- Generación de texto en inglés en tareas de continuación y completado.
- Razonamiento aritmético en formato de completado, gracias al tokenizador con separación de dígitos y a la fase de annealing con problemas aritméticos.
- Resolución de tareas de comprensión del lenguaje evaluadas en HellaSwag, ARC-Easy, ARC-Challenge y PIQA.
- Capacidad multilingüe limitada: solo inglés declarado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso
- Investigación y reproducción de entrenamiento desde cero: permite validar recetas tipo nanochat con Muon + AdamW, tokenizadores BPE propios y annealing con datos sintéticos en una sola GPU de 8 GB, sirviendo como punto de partida para experimentos académicos reproducibles.
- Evaluación comparativa de modelos pequeños: su tamaño sub-150M y sus puntuaciones HyllaSwag (34,86) y PIQA (67,08) lo convierten en una línea base útil para contrastar técnicas de entrenamiento en la clase de modelos de menos de 150 millones de parámetros.
- Completado de texto de baja latencia en entornos embebidos: con 148,9 millones de parámetros y pesos safetensors de 0,4 GB, puede ejecutarse en CPU o GPU de consumo para tareas de autocompletado y generación corta con contexto de hasta 2048 tokens.
- Prototipado de coaches aritméticos: la fase de annealing con problemas de palabras aritméticas permite experimentar con fine-tuning posterior para tareas de cálculo elemental, siempre ajustando a formato de completado.
- Educción y docencia sobre modelos de lenguaje: el modelo, entrenado en 8 días en un portátil, sirve como ejemplo didáctico de arquitectura transformer, tokenización BPE y optimización con Muon.
- Base para fine-tuning ligero: al ser un modelo base Apache 2.0 con pesos abiertos, puede adaptarse a dominios específicos mediante LoRA o fine-tuning completo en hardware de consumo.
- Generación de datos sintéticos en pipelines de destilación: su licencia permisiva y su tamaño permiten usarlo como generador auxiliar para tareas de texto en inglés a bajo coste.

## Benchmarks y rendimiento

| Tarea | Puntuación |
|---|---|
| HellaSwag | 34,86 |
| ARC-Easy | 45,37 |
| ARC-Challenge | 26,88 |
| PIQA | 67,08 |
| ArithMark-3 | 36,00 |
| Intelligence Index (Open SLM formula) | 19,64 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible. No se dispone de puntuaciones comparativas de modelos similares en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: con pesos safetensors de 0,4 GB en FP32/FP16, el modelo cabe holgadamente en menos de 1 GB de VRAM; con cuantización no documentada por el autor, el uso sería aún menor.
- GPU recomendadas: cualquier GPU con 1 GB o más de VRAM; el autor lo entrenó en una RTX 5050 de 8 GB, y su inferencia cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs de consumo modernas e incluso en CPUs.
- Opciones de despliegue: al ser un transformer decoder-only con pesos safetensors es compatible con vLLM, llama.cpp (previa conversión a GGUF), Ollama (previa conversión) y TGI; el autor no documenta recetas específicas.
- Latencia y throughput estimados: no disponible; el autor no publica medidas de latencia ni de tokens por segundo.

## Comparativa con modelos similares
No se dispone de información suficiente en la documentación para establecer una comparativa numérica con modelos de la misma clase (sub-150M parámetros) o con otros modelos nanochat. Los datos disponibles del modelo son los recogidos en las secciones anteriores y no se han proporcionado cifras de alternativas comparables.

## Limitaciones y advertencias
- Errores factuales absorbidos del texto web: el modelo cree con seguridad que Miguel Ángel pintó la Mona Lisa y que el cuarzo es la sustancia natural más dura.
- Arrastres de sesgo y errores de mayoría de votos procedentes de los datos de entrenamiento.
- La aritmética está entrenada en formato de completado; la transferencia a formato de opción múltiple es parcial (ArithMark-3: 36 %).
- Las muestras greedy entran en bucles; el autor recomienda usar temperatura ≥ 0,8.
- Solo soporta inglés; no hay soporte multilingüe declarado.
- Longitud de contexto limitada a 2048 tokens.
- Licencia Apache 2.0 permisiva para uso comercial, pero sin garantías de precisión factual.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe emplearse en pipelines de herramientas sin adaptación.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/Murzik344__CLOD-149M
- Dataset de entrenamiento: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
