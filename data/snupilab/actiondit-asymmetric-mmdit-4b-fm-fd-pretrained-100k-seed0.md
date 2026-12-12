# snupilab/ActionDiT-Asymmetric-MMDiT-4B-FM-FD-Pretrained-100k-seed0

## Resumen

ActionDiT-Asymmetric-MMDiT-4B-FM-FD-Pretrained-100k-seed0 es un modelo de política para robótica (pipeline `robotics`) publicado por el laboratorio snupilab bajo los tags `actiondit`, `rep4act` y `pretraining`. El nombre indica una arquitectura de tipo Diffusion Transformer para acciones (ActionDiT) con un backbone multimodal asimétrico (MMDiT) de aproximadamente 4B de parámetros nominales, preentrenado sobre 100.000 muestras o pasos y con una semilla fija (`seed0`). Los sufijos `FM` y `FD` sugieren variantes de flujo (flow matching) o de fusión de características, aunque la model card no detalla su significado exacto.

El dato verificable de parámetros es 5.840.181.793 (5,84B) según los pesos en safetensors, superior al "4B" que figura en el identificador, probablemente porque el nombre se refiere al backbone y no al total incluyendo cabezas de acción y codificadores. El repositorio ocupa 19,7 GB y el acceso está restringido: es necesario aceptar condiciones en Hugging Face antes de descargarlo.

La relevancia del modelo es acotada y experimental: se trata de un checkpoint de preentrenamiento para investigación en manipulación robótica con políticas generativas basadas en difusión, no de un modelo de lenguaje conversacional. No hay información pública sobre licencia, idiomas, benchmarks ni datos de entrenamiento más allá de lo que indica el nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer para acciones (ActionDiT) con backbone multimodal asimétrico MMDiT |
| Parametros totales | 5.840.181.793 (5,84B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible apunta a una arquitectura de difusión para generación de acciones (ActionDiT) integrada en un transformer multimodal asimétrico estilo MMDiT, el mismo tipo de bloque usado en modelos de difusión texto-imagen donde las modalidades se procesan con ramas de distinto ancho y se combinan mediante atención conjunta. El término "asymmetric" sugiere que la rama de observación (visión y/o estado del robot) y la rama de acción o condición tienen capacidades distintas. Los sufijos `FM` y `FD` probablemente distinguen objetivos de entrenamiento (flow matching frente a difusión clásica) o estrategias de fusión, pero no se detallan en la información proporcionada.

El entrenamiento se etiqueta como `Pretrained-100k-seed0`, lo que indica un régimen de preentrenamiento sobre 100.000 muestras o pasos con semilla 0. No se especifican el número de tokens, la composición del dataset, si hubo RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco se detalla el conjunto de datos robótico utilizado ni el número de tareas o entornos.

## Capacidades

- Generación de acciones motoras para control robótico mediante difusión, orientada a políticas de manipulación o navegación.
- Procesamiento multimodal asimétrico: combinación de observaciones visuales y estado proprioceptivo con la trayectoria de acción.
- Preentrenamiento genérico (`pretraining`) pensado como base para ajuste fino posterior en tareas concretas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No se documentan capacidades multilingües, de visión general, audio ni modo de razonamiento explícito (etiquetas think).
- No se confirma soporte de texto generativo; el pipeline declarado es exclusivamente `robotics`.

## Casos de uso

- Investigación en políticas de imitación: usar el checkpoint como inicialización para ajuste fino supervisado en datasets de demostraciones robóticas, aprovechando el preentrenamiento sobre 100k muestras para reducir el coste de entrenamiento desde cero.
- Manipulación robótica en laboratorio: integrar el modelo como política de acción en un bucle de control (observación → difusión de acción → ejecución) sobre un brazo robótico o plataforma móvil, evaluando la generalización del preentrenamiento.
- Base para comparativas académicas: servir como referencia de arquitectura ActionDiT/MMDiT en estudios que comparen políticas de difusión frente a políticas autorregresivas o basadas en flow matching.
- Ajuste fino con refuerzo o IL: partir del checkpoint preentrenado para aplicar aprendizaje por imitación o RL en entornos simulados (por ejemplo, robótica de mesa) antes de transferir a hardware real.
- Exploración de arquitecturas multimodales asimétricas: reutilizar los bloques MMDiT para experimentos de fusión visión-lenguaje-acción en investigación de modelos fundacionales para robótica.
- Prototipado de sistemas de control generativo: emplear el modelo en pipelines de investigación para evaluar latencia y estabilidad de políticas de difusión antes de invertir en entrenamiento a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 12 GB solo para pesos (5,84B × 2 bytes), más memoria para activaciones y búferes de difusión; en la práctica se recomienda al menos 16-24 GB.
- En cuantización de 8 bits: en torno a 6-7 GB de pesos; en 4 bits, en torno a 3-4 GB, aunque no se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y ajuste fino; RTX 4090 (24 GB) viable para inferencia y ajuste fino ligero con precisión reducida.
- Cabe en GPU de consumo de gama alta (RTX 4090, RTX 3090 de 24 GB) para inferencia; en tarjetas de 12-16 GB requeriría cuantización.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de robótica, el despliegue típico sería mediante PyTorch y un bucle de control propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ActionDiT-Asymmetric-MMDiT-4B-FM-FD (este) | 5,84B | no disponible | Difusión de acciones, MMDiT asimétrico | no disponible | Gated en Hugging Face |
| Diffusion Policy (referencia académica) | típicamente < 1B | no aplica | Difusión para acciones | MIT (código) | Pública |
| Octo | ~93M | no aplica | Transformer de políticas generalistas | Apache 2.0 | Pública |
| OpenVLA | ~7B | no aplica | VLA autorregresivo | no uniforme | Pública |

La comparación es cualitativa: no hay benchmarks publicados para este checkpoint que permitan contrastar rendimiento con las alternativas citadas.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no se puede descargar ni usar sin aprobación.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; tratar como no apto para producción hasta verificar.
- Checkpoint de preentrenamiento: no está ajustado a tareas concretas, por lo que su rendimiento directo en un robot real será limitado sin ajuste fino.
- Sin benchmarks ni métricas publicadas: no hay evidencia cuantitativa de éxito en tareas de manipulación.
- Sin documentación sobre sesgos, alucinación o seguridad física: en robótica, una política defectuosa puede causar daños materiales o personales; se requiere validación en simulación y protocolos de parada de emergencia.
- Idiomas y contexto no documentados: no es un modelo de lenguaje, por lo que no aplican evaluaciones lingüísticas.
- Fecha de creación futura en los metadatos (2026): indica un repositorio reciente o mal etiquetado; la madurez del ecosistema alrededor del modelo es incierta.
- Sin garantías de mantenimiento: 0 descargas y 0 likes en el momento de la consulta; soporte comunitario inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/snupilab/ActionDiT-Asymmetric-MMDiT-4B-FM-FD-Pretrained-100k-seed0
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
