# snupilab/ActionDiT-Asymmetric-MMDiT-4B-FM-ID-Pretrained-100k-seed0

## Resumen

ActionDiT-Asymmetric-MMDiT-4B-FM-ID-Pretrained-100k-seed0 es un modelo de investigación orientado a robótica, publicado por el laboratorio snupilab en Hugging Face bajo la librería safetensors. Por su nombre y etiquetas (`actiondit`, `rep4act`, `robotics`, `pretraining`), se trata de un modelo de difusión para acciones (Diffusion Transformer aplicado a políticas de acción) construido sobre una variante asimétrica de un Multimodal Diffusion Transformer (MMDiT), preentrenado sobre un conjunto de 100.000 muestras con la semilla 0. El pipeline declarado en el Hub es `robotics`, no generación de texto.

El dato objetivo disponible es el recuento de parámetros en safetensors: 5.840.181.793 (aproximadamente 5,84 mil millones), pese a que el nombre comercial del checkpoint indica "4B", lo que sugiere que el recuento incluye componentes auxiliares (codificadores, cabeceras de acción o módulos de condicionamiento) además del tronco principal. El repositorio ocupa 19,7 GB, coherente con pesos en precisión de 16 o 32 bits sin cuantizar.

La relevancia de este checkpoint es acotada: es un modelo de preentrenamiento para investigación en políticas robóticas (imitación, control visuomotor, acción condicionada por instrucciones), con acceso restringido (gated) y sin métricas, licencia ni idiomas declarados en la información disponible. No es un modelo de lenguaje generalista ni un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer para acciones (ActionDiT) con variante asimétrica de MMDiT; detalles exactos no disponibles |
| Parametros totales | 5.840.181.793 (recuento safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, 19,7 GB; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible solo permite inferir la familia arquitectónica a partir del nombre y las etiquetas: un Diffusion Transformer aplicado a la predicción de acciones ("ActionDiT"), con una variante "asimétrica" de MMDiT, es decir, un transformer multimodal de difusión en el que las ramas de condicionamiento (por ejemplo, imagen/instrucción) y la rama de acción no comparten necesariamente el mismo tamaño ni el mismo número de bloques. Este tipo de diseño es habitual en políticas de imitación que condicionan la generación de trayectorias de acción sobre observaciones visuales y, en su caso, instrucciones en lenguaje.

El checkpoint se presenta como "Pretrained" sobre 100k muestras y semilla 0, lo que apunta a un preentrenamiento a escala moderada más que a un ajuste fino final para una tarea concreta. No se dispone de información sobre el número de tokens o pasos de entrenamiento, la composición del dataset, el uso de RLHF/DPO (poco probable en un modelo de acción) ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Generación de acciones para control robótico (políticas de acción condicionadas), según la etiqueta `robotics` y el pipeline declarado.
- Modelado de difusión para secuencias de acción, propio de la familia ActionDiT.
- Condicionamiento multimodal probable (visión e instrucciones) por la base MMDiT, aunque no confirmado en la información disponible.
- Preentrenamiento reutilizable como base para ajuste fino en tareas de imitación o control.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso en lenguaje: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no confirmadas; la visión es plausible por la arquitectura, pero no está documentada.

## Casos de uso

- Investigación en políticas de imitación: usar el checkpoint como inicialización para ajuste fino supervisado en un dataset propio de demostraciones robóticas, aprovechando el preentrenamiento sobre 100k muestras para reducir el coste de entrenamiento desde cero.
- Control visuomotor en manipulación: integrar el modelo como política que mapea observaciones visuales a secuencias de acciones articulares en un bucle de control, dado su pipeline `robotics`.
- Ajuste fino con instrucciones: si el condicionamiento lingüístico está presente (no confirmado), adaptar el modelo a tareas guiadas por lenguaje en entornos simulados tipo robosuite o similares.
- Reproducción de experimentos: la semilla 0 y el tamaño fijo de 100k muestras permiten replicar el preentrenamiento y comparar variantes arquitectónicas dentro de la misma familia ActionDiT.
- Baseline en evaluación de políticas: usar el checkpoint como referencia preentrenada frente a políticas entrenadas desde cero en benchmarks de manipulación.
- Estudio de arquitecturas de difusión asimétricas: analizar el comportamiento de una MMDiT asimétrica en el dominio de acciones, comparando el reparto de parámetros entre ramas.
- Despliegue en simulación a gran escala: con 5,84 mil millones de parámetros y pesos en safetensors, es viable en GPUs de centro de datos para generar lotes de rollouts en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 11,7 GB solo para pesos (5,84 mil millones de parámetros), más activaciones y buffers de difusión; en la práctica, 16-24 GB como mínimo razonable.
- VRAM estimada en fp32: unos 23,4 GB solo para pesos, lo que exige GPUs de 40 GB o más para trabajar con margen.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para entrenamiento y ajuste fino; RTX 4090 (24 GB) viable para inferencia en fp16.
- GPU de consumo: cabe en RTX 4090 y potencialmente en RTX 3090 (24 GB) para inferencia; en tarjetas de 16 GB requeriría cuantización, no publicada.
- Opciones de despliegue: no hay integraciones documentadas con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de acción, el despliegue habitual sería mediante PyTorch y el código de entrenamiento del autor, no disponible en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ActionDiT-Asymmetric-MMDiT-4B-FM-ID-Pretrained-100k-seed0 | 5,84 mil millones (safetensors) | no disponible | Políticas de acción robótica | no disponible | Gated en Hugging Face |
| Diffusion Policy (referencia académica) | no disponible | no disponible | Políticas de acción por difusión | no disponible | Código abierto en repos académicos |
| Octo | no disponible en esta ficha | no disponible | Política robótica generalista | no disponible | Público en Hugging Face |
| OpenVLA | no disponible en esta ficha | no disponible | Política visuomotor con lenguaje | no disponible | Público en Hugging Face |

No se dispone de datos verificados de parámetros, contexto ni rendimiento de los modelos alternativos en la información proporcionada; la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier despliegue en producción.
- Sin documentación de idiomas ni de contexto: no apto para tareas de lenguaje generalista.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Modelo de preentrenamiento: no está ajustado para una tarea final; su uso directo en un robot real requeriría ajuste fino y validación de seguridad.
- Riesgo de sobreajuste al dataset de 100k muestras y a la semilla 0; la reproducibilidad depende de que el autor publique la configuración completa.
- Sin variantes cuantizadas publicadas: el despliegue en hardware limitado no está resuelto.
- Al ser un modelo de acción, los riesgos de alucinación en lenguaje no aplican de forma directa, pero sí el riesgo de acciones fuera de distribución en entornos no vistos.

## Enlaces

- Hugging Face: https://huggingface.co/snupilab/ActionDiT-Asymmetric-MMDiT-4B-FM-ID-Pretrained-100k-seed0
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
