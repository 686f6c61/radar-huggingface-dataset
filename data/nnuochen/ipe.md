# nnuochen/IPE

## Resumen

IPE (Inverse Physics Engine for Video) es una red feed-forward desarrollada por Nuo Chen y colaboradores (phai-lab) que recupera mapas densos alineados con píxeles de propiedades físicas —densidad, fricción y rigidez— directamente a partir de vídeos reales, sin ajustar un simulador específico para cada escena. El modelo combina un prior de apariencia con una verosimilitud cinemática en un espacio latente compartido y calcula el producto por celda para obtener una posterior densa.

La relevancia de IPE radica en que evita el coste computacional de la optimización por escena típica de los enfoques de física inversa basados en simulación, ofreciendo una inferencia directa y escalable sobre vídeo. El repositorio ocupa 3,8 GB e incluye pesos separados para el prior de apariencia, la verosimilitud cinemática (un transformer de vídeo) y tablas de búsqueda por propiedad. El pipeline declarado es `video-to-video` y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red feed-forward con prior de apariencia (regresión y clasificación) y verosimilitud cinemática basada en transformer de vídeo; producto por celda en espacio latente |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vídeo, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) y safetensors |

## Arquitectura y entrenamiento

IPE es una red feed-forward que combina dos componentes principales: un prior de apariencia, disponible en dos variantes (`appearance_regression.pt` y `appearance_classnet.pt`), y una verosimilitud cinemática implementada como transformer de vídeo (`likelihood/transformer/`), junto con bloques de refinamiento y una cabeza de varianza (`likelihood/poe.pt`). El modelo calcula, por cada celda, el producto del prior de apariencia y la verosimilitud cinemática en un espacio latente compartido, lo que produce una posterior densa sobre densidad, fricción y rigidez. Las propiedades se resuelven mediante tablas de búsqueda específicas (`lut/{density,friction,stiffness}.pt`).

El pipeline de uso depende de modelos auxiliares descargados de Hugging Face en el primer uso: Wan 2.1 T2V 1.3B, Qwen3-VL 8B y SAM 2.1. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Estimación densa y alineada con píxeles de densidad, fricción y rigidez a partir de vídeo real.
- Inferencia feed-forward sin ajuste de simulador por escena.
- Procesamiento de vídeo como entrada (pipeline `video-to-video`).
- Integración con modelos auxiliares de generación de vídeo (Wan 2.1 T2V 1.3B), visión-lenguaje (Qwen3-VL 8B) y segmentación (SAM 2.1).
- Producción de mapas de propiedades físicas por celda mediante producto de prior y verosimilitud en espacio latente.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Estimación de propiedades físicas para robótica: IPE permite obtener mapas de fricción y rigidez de superficies a partir de vídeo, útiles para planificación de agarre y control de manipulación sin modelado manual por objeto.
- Reconstrucción de escenas para simulación: los mapas densos de densidad, fricción y rigidez pueden alimentar simuladores físicos en pipelines de entrenamiento de agentes o gemelos digitales.
- Análisis de materiales en inspección visual: a partir de vídeo de una escena, IPE infiere rigidez y fricción por región, lo que sirve para clasificar materiales o detectar anomalías superficiales.
- Generación de vídeo físicamente plausible: al integrarse con Wan 2.1 T2V, los mapas de propiedades permiten condicionar o validar la física de vídeos generados.
- Investigación en visión por computador: IPE proporciona una línea base feed-forward para benchmarks de física inversa sobre vídeo real, evitando la optimización por escena.
- Segmentación con atributos físicos: combinado con SAM 2.1, permite asignar propiedades físicas a máscaras de objetos, útil en anotación automática de datasets.
- Edición de vídeo asistida por física: el pipeline `video-to-video` permite modificar o validar la interacción física de objetos en secuencias existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de pesos ocupa 3,8 GB, pero la inferencia requiere además Wan 2.1 T2V 1.3B, Qwen3-VL 8B y SAM 2.1, lo que eleva sustancialmente el consumo.
- GPU recomendadas: no disponible; por el tamaño de los modelos auxiliares (Qwen3-VL 8B en particular) se requiere una GPU con al menos 16-24 GB de VRAM, aunque el dato no está confirmado en la documentación.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante PyTorch siguiendo el repositorio de código (`phai-lab/IPE`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. IPE aborda una tarea específica (recuperación de propiedades físicas densas desde vídeo) para la que no se han listado alternativas en la información disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni análisis de sesgo en la model card.
- Riesgo de alucinación en las estimaciones de propiedades físicas: al ser una posterior densa, los mapas pueden ser incorrectos en escenas con poca información cinemática.
- La inferencia depende de modelos auxiliares externos (Wan 2.1 T2V 1.3B, Qwen3-VL 8B, SAM 2.1) con sus propias licencias y requisitos, que deben verificarse por separado.
- Licencia Apache 2.0 permite uso comercial, pero las dependencias externas pueden imponer restricciones adicionales.
- No se especifican limitaciones de idioma (el modelo opera sobre vídeo, no sobre texto).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se han publicado benchmarks que permitan evaluar la precisión de las estimaciones en producción.

## Enlaces

- Hugging Face: https://huggingface.co/nnuochen/IPE
- Project Page: https://inverse-physics-engine.github.io
- Paper (arXiv): https://arxiv.org/abs/2612.06280
- Code: https://github.com/phai-lab/IPE
- Quick Start: https://github.com/phai-lab/IPE#quick-start
