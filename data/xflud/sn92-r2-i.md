# xflud/sn92-r2-i

## Resumen

xflud/sn92-r2-i es un modelo de lenguaje de 31.273.088.876 parámetros (aproximadamente 31B) publicado en Hugging Face por el usuario xflud. Se trata de un fine-tune del modelo MachinePulseAI/karpo-decision-31B, según indican las etiquetas del repositorio, y está asociado a la subred 92 (sn92) de la red Bittensor, además de llevar la etiqueta "reax" y "gemma4", lo que sugiere una base arquitectónica de la familia Gemma. El repositorio tiene un tamaño de 62,6 GB y los pesos están en formato safetensors.

El modelo se distribuye bajo licencia Apache 2.0, pero el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargarlo. En el momento de redactar esta ficha, el repositorio acumula 8 descargas y 0 likes, lo que indica una publicación muy reciente (creada y actualizada el 29 de noviembre de 2026) y con escasa tracción comunitaria.

La información pública disponible es muy limitada: no se especifican idiomas soportados, pipeline de tarea, datos de entrenamiento ni resultados de benchmarks. Por tanto, esta ficha recoge los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que no se puede confirmar, evitando cualquier inferencia no respaldada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "gemma4" sugiere base de la familia Gemma; sin confirmar) |
| Parámetros totales | 31.273.088.876 (~31B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo más allá de las etiquetas del repositorio. La etiqueta "gemma4" apunta a que el modelo base MachinePulseAI/karpo-decision-31B podría derivar de la familia Gemma de Google, y la etiqueta "reax" podría referirse a un método o framework de ajuste, pero ninguno de estos extremos está documentado en la información disponible. El tamaño del repositorio (62,6 GB) es coherente con pesos en precisión de 16 bits para un modelo de ~31B parámetros.

Tampoco se dispone de datos sobre el corpus de entrenamiento, el número de tokens utilizados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La asociación con la subred 92 de Bittensor sugiere que el modelo forma parte de un esquema de entrenamiento o evaluación descentralizada dentro de esa red, pero no se detalla el proceso. Cualquier afirmación sobre innovaciones técnicas (atención lineal, decodificación especulativa, mezcla de expertos) sería especulativa y no se incluye.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de ~31B, aunque no documentada explícitamente.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación comparativa de fine-tunes en Bittensor: el modelo puede utilizarse como candidato en la subred 92 para medir su rendimiento frente a otros ajustes sobre la misma base, dado su origen declarado en esa red.
- Investigación sobre fine-tuning de modelos de ~31B: sirve como punto de partida para estudiar cómo un ajuste sobre karpo-decision-31B altera el comportamiento respecto al modelo base, siempre que se acepten las condiciones de acceso.
- Experimentación en entornos de investigación con licencia permisiva: la licencia Apache 2.0 facilita su uso en proyectos académicos y prototipos internos, sujeto a la aprobación del acceso restringido.
- Reproducción de pipelines de entrenamiento descentralizado: útil para quienes investigan flujos de trabajo de la red Bittensor y quieren inspeccionar los artefactos publicados.
- Base para cuantización y despliegue local: al estar en safetensors y con ~31B parámetros, puede cuantizarse a 4-8 bits para inferencia en GPUs de gama alta, aunque las cuantizaciones no vienen incluidas en el repo.
- Benchmarking de robustez y sesgos: permite analizar el comportamiento de un fine-tune reciente con escasa documentación, como parte de estudios de auditoría de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, los pesos de ~31B ocupan aproximadamente 62 GB, por lo que se necesitan al menos 2 GPUs de 40 GB o una de 80 GB. En cuantización de 8 bits, en torno a 31-35 GB (cabe en una A100 40 GB o una RTX 6000 Ada). En 4 bits, aproximadamente 16-20 GB, lo que permite ejecución en una RTX 4090 (24 GB) con margen limitado para el contexto.
- GPUs recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con A100 40 GB. Para cuantización 4 bits, RTX 4090, RTX 3090 o L40S.
- ¿Cabe en GPU de consumo? Sí, en cuantización de 4 bits en una RTX 4090 o RTX 3090; en 8 bits no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: vLLM, TGI o llama.cpp (previa conversión a GGUF), así como transformers con accelerate para sharding multi-GPU. No se incluyen cuantizaciones precalculadas en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| xflud/sn92-r2-i | ~31B | no disponible | Apache 2.0 | Restringido (gated) | Fine-tune de karpo-decision-31B, asociado a Bittensor sn92 |
| MachinePulseAI/karpo-decision-31B | ~31B (según base declarada) | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Gemma 2 27B (referencia de familia) | 27B | 8K | Gemma license | Abierto | Alternativa de tamaño similar si la base es efectivamente Gemma; datos de contexto y licencia no aplican directamente a este fine-tune |

La comparación con alternativas concretas es limitada porque no se dispone de especificaciones del modelo base ni de resultados de evaluación de este fine-tune.

## Limitaciones y advertencias

- Documentación mínima: no hay model card con detalles de entrenamiento, datos, idiomas ni evaluación, lo que dificulta valorar su calidad y adecuación.
- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es descargable de forma anónima.
- Riesgo de alucinación: sin datos de alineación ni benchmarks, no se puede estimar la fiabilidad factual del modelo.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no es posible identificar sesgos de género, idioma o dominio.
- Idiomas no declarados: no se garantiza un rendimiento multilingüe ni siquiera en castellano.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base karpo-decision-31B no imponga restricciones adicionales que pudieran propagarse al fine-tune.
- Escasa tracción: 8 descargas y 0 likes indican poca validación por parte de la comunidad; no se recomienda para producción sin una evaluación propia exhaustiva.
- Fecha de creación futura (2026): conviene verificar la integridad y procedencia del repositorio antes de su uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xflud/sn92-r2-i
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Bittensor (red asociada): https://bittensor.com
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
