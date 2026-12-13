# RobWonn/StreamingPCC-Backbones

## Resumen

CommitStream backbones es una colección de 11 modelos de completado de nubes de puntos (point cloud completion) en 3D, publicada por el usuario RobWonn bajo el identificador RobWonn/StreamingPCC-Backbones. No se trata de un modelo de lenguaje, sino de un conjunto de checkpoints de investigación en PyTorch que implementan distintas arquitecturas de completado de geometría 3D, afinadas sobre el dataset OrbitScan. El objetivo es evaluar y comparar el rendimiento de estas arquitecturas en un escenario de streaming, donde las predicciones se mantienen estables a lo largo de secuencias de frames.

La contribución principal es el método CommitStream, una técnica que conserva las predicciones fiables en su sitio sin aprender parámetros adicionales, aplicada sobre los backbones existentes. El repositorio incluye 11 checkpoints con un tamaño total de aproximadamente 1,09 GiB (el repositorio completo ocupa 1,2 GB), cada uno en formato de diccionario de estado de PyTorch (.pth). Los modelos abarcan arquitecturas conocidas como AdaPoinTr, PoinTr, SnowflakeNet, SeedFormer, PCN, PointAttN, GeoFormer, SVDFormer, CRA-PCN, ODGNet y SymmCompletion.

La relevancia actual reside en que proporciona una base reproducible para investigar la estabilidad temporal en tareas de completado de nubes de puntos, un problema poco explorado en comparación con el completado estático. El modelo no está pensado para inferencia de texto ni para uso conversacional; su ámbito es la visión 3D y el procesamiento geométrico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Múltiples backbones de point cloud completion (AdaPoinTr, CRA-PCN, GeoFormer, ODGNet, PCN, PointAttN, PoinTr, SeedFormer, SnowflakeNet, SVDFormer, SymmCompletion) |
| Parametros totales | No disponible (varía por backbone; los tamaños de checkpoint oscilan entre 12,8 MiB y 222,3 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; procesa secuencias de frames de nubes de puntos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | PyTorch state dictionary (.pth) |

## Arquitectura y entrenamiento

El repositorio agrupa 11 arquitecturas distintas de completado de nubes de puntos, todas ellas basadas en redes neuronales profundas para geometría 3D. Cada backbone conserva su propia arquitectura original (transformers de puntos, redes convolucionales, etc.) y sus propios términos de pérdida. Los modelos fueron afinados sobre el dataset OrbitScan, un conjunto de escaneos de nubes de puntos orientado a evaluación en streaming. Los checkpoints se entrenaron hasta la época 3 o 4 según el caso: SnowflakeNet, CRA-PCN y ODGNet usan la época 3 porque su pérdida de entrenamiento se volvió no finita en la época 4, mientras que los otros ocho usan la época 4.

La innovación técnica destacable es CommitStream, un método que mantiene las predicciones fiables en su lugar sin aprender parámetros adicionales. Según los resultados reportados, aplicado sobre AdaPoinTr mejora la métrica Held del 5,82% al 42,56% y reduce Take-back del 1,73% al 0,11%, con una ligera mejora en Chamfer distance (de 7,27 a 7,16). El repositorio incluye un manifiesto que registra los digests originales y exportados, y se verificó que las claves, dtypes, formas y valores de los tensores coinciden con los originales tras eliminar el wrapper de entrenamiento.

## Capacidades

- Completado de nubes de puntos 3D: reconstrucción de geometría incompleta a partir de escaneos parciales.
- Procesamiento en streaming: mantiene predicciones estables a lo largo de secuencias de frames (evaluado sobre 40 frames en los ejemplos).
- Evaluación comparativa de 11 backbones distintos bajo un mismo protocolo.
- Métricas específicas de estabilidad temporal: Held (geometría correcta retenida durante cinco frames) y Take-back (pérdida de puntos soportados entre frames).
- Inferencia sobre 4.663 escaneos de test limpios según el protocolo del autor.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo thinking, visión 2D, audio ni generación de texto.

## Casos de uso

- Investigación en completado de nubes de puntos: servir como base reproducible para comparar arquitecturas de completado 3D bajo un protocolo común, usando los 11 checkpoints y el evaluador incluido.
- Evaluación de estabilidad temporal: medir cómo evolucionan las predicciones a lo largo de secuencias de frames en escenarios de escaneo continuo, gracias a las métricas Held y Take-back.
- Reconstrucción 3D en robótica de percepción: completar geometría parcial de objetos captados por sensores depth o LiDAR en movimiento, manteniendo coherencia entre frames.
- Digitalización de objetos: reconstruir mallas o nubes de puntos completas a partir de escaneos parciales de un solo punto de vista, usando AdaPoinTr o PoinTr como backbone.
- Benchmarking de nuevos métodos: emplear los checkpoints afinados como línea base para comparar propuestas de completado o de estabilización temporal.
- Docencia y divulgación en visión 3D: demostrar el efecto de técnicas de estabilización (CommitStream) sobre predicciones geométricas con ejemplos visuales incluidos en el repositorio.
- Reproducibilidad de experimentos: verificar los checkpoints mediante SHA256SUMS y el manifiesto para garantizar que los resultados publicados son reproducibles.

## Benchmarks y rendimiento

Los resultados publicados comparan AdaPoinTr nativo frente a AdaPoinTr + CommitStream sobre 4.663 escaneos de test limpios:

| AdaPoinTr | Held ↑ | Take-back ↓ | CD ↓ |
| :--- | ---: | ---: | ---: |
| Nativo | 5,82% | 1,73% | 7,27 |
| + CommitStream | 42,56% | 0,11% | 7,16 |

Held mide la geometría correcta retenida durante cinco frames; Take-back mide la pérdida de puntos soportados entre frames; CD es la distancia de Chamfer final multiplicada por 1.000. El autor indica que hay resultados para los 13 backbones en la página del proyecto, pero no se proporcionan en la información disponible. No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del backbone. Los checkpoints van de 12,8 MiB (SeedFormer) a 222,3 MiB (GeoFormer), lo que sugiere requisitos moderados, pero el consumo real depende de la resolución de la nube de puntos y del tamaño de batch.
- GPU recomendadas: no disponible en la información proporcionada. El repositorio menciona requisitos de CUDA en la guía de setup de backbones, sin especificar modelos de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por el tamaño de los checkpoints es plausible, pero no se aporta dato verificable.
- Opciones de despliegue: el repositorio proporciona un script `run_all.py` para evaluación por lotes y un evaluador específico; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoría | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CommitStream backbones (AdaPoinTr + CommitStream) | Completado de nubes de puntos 3D | No disponible | No aplica | Held 42,56%, CD 7,16 | No disponible | Hugging Face |
| AdaPoinTr nativo | Completado de nubes de puntos 3D | No disponible | No aplica | Held 5,82%, CD 7,27 | No disponible | Incluido en el repo |
| P2C (zero-shot baseline) | Completado de nubes de puntos 3D | No disponible | No aplica | No disponible | No disponible | Pesos oficiales referenciados |
| Simba (zero-shot baseline) | Completado de nubes de puntos 3D | No disponible | No aplica | No disponible | No disponible | Pesos oficiales referenciados |

La comparación se limita a los backbones incluidos y a los dos baselines zero-shot mencionados (P2C y Simba). No se dispone de datos de rendimiento de P2C ni de Simba en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso conversacional es inadecuado.
- Licencia no especificada: no se indica licencia en la model card ni en los metadatos, por lo que el uso comercial queda sin garantías legales explícitas.
- Idiomas no aplicables: al no procesar texto, la ausencia de idiomas no es una limitación funcional, pero impide cualquier uso multilingüe.
- Riesgo de inestabilidad en el entrenamiento: tres backbones (SnowflakeNet, CRA-PCN, ODGNet) usaron la época 3 porque la pérdida se volvió no finita en la época 4, lo que puede afectar a su calidad frente a los demás.
- Dependencia de CUDA y del entorno de backbones: el repositorio requiere seguir una guía de setup específica; no se garantiza funcionamiento fuera de ese entorno.
- Sesgos y alucinación: no aplican en el sentido habitual, pero el completado de geometría puede generar geometría plausible no observada, lo que en aplicaciones críticas debe validarse.
- Ámbito restringido a nubes de puntos: no cubre imágenes 2D, vídeo, audio ni otras modalidades.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- Fecha de creación futura (2026-12-12): metadato anómalo que conviene verificar antes de confiar en la trazabilidad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/RobWonn/StreamingPCC-Backbones
- Dataset OrbitScan: https://huggingface.co/datasets/RobWonn/StreamingPCC-OrbitScan
- Página del proyecto: https://robwonn.github.io/StreamingPCC/
- Resultados: https://robwonn.github.io/StreamingPCC/#results
- Ejemplos: https://robwonn.github.io/StreamingPCC/#examples
- Código: https://github.com/RobWonn/StreamingPCC
- Guía de backbones: https://github.com/RobWonn/StreamingPCC/blob/main/BACKBONES.md
- Protocolo de evaluación: https://github.com/RobWonn/StreamingPCC#protocol
- Mediciones archivadas: https://github.com/RobWonn/StreamingPCC/releases/tag/tables-v1
- Manifiesto de checkpoints: https://huggingface.co/RobWonn/StreamingPCC-Backbones/blob/main/manifest.json
