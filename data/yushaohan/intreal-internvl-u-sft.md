# yushaohan/IntReal-InternVL-U-SFT

## Resumen
IntReal-InternVL-U-SFT es un checkpoint de InternVL-U afinado mediante supervisión (SFT) sobre el conjunto de datos IntReal-100K, desarrollado por yushaohan dentro del proyecto IntReal. Está pensado para generación multimodal intercalada: texto e imágenes producidos de forma alternada en una misma respuesta, un escenario que queda fuera del alcance de los modelos de visión-lenguaje puramente descriptivos. Parte de la arquitectura InternVL-U de InternVL-U/InternVL-U y se publica bajo licencia MIT con pesos en safetensors y soporte en la librería diffusers (pipeline `InternVLUPipeline`).

El repositorio ocupa 16,3 GB y el pipeline declarado en Hugging Face es `any-to-any`. El modelo se distribuye con scripts de inferencia y una suite de evaluación propios del proyecto IntReal, junto con un benchmark y una tabla de clasificación asociados. A fecha de creación de esta ficha el repositorio registra 0 descargas y 0 me gusta, por lo que se trata de una publicación muy reciente (creada el 29 de diciembre de 2026) y sin validación comunitaria acumulada.

La relevancia de esta ficha radica en que documenta un checkpoint específico de una línea de trabajo emergente (generación intercalada de imagen y texto) con licencia permisiva y artefactos de evaluación abiertos, lo que facilita su reproducción. No obstante, los datos técnicos publicados en la información disponible son escasos: no se detallan parámetros, longitud de contexto, idiomas ni resultados numéricos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InternVL-U (arquitectura multimodal no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin variantes GGUF ni cuantizadas listadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, con integración en diffusers (`InternVLUPipeline`) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino supervisado (SFT) del checkpoint base InternVL-U/InternVL-U, con la relación de modelo base marcada como `finetune`. La model card no describe la arquitectura interna, el número de parámetros, la configuración del codificador visual ni la del modelo de lenguaje subyacente; únicamente se indica que la familia se integra en diffusers mediante el pipeline `InternVLUPipeline`, lo que sugiere un pipeline de generación multimodal con componentes de difusión para la parte de imagen.

El entrenamiento se realizó sobre IntReal-100K, un conjunto de datos publicado por el mismo equipo orientado a generación multimodal intercalada. No se especifican en la información disponible el número de tokens, la composición del dataset, la existencia de etapas de RLHF o DPO, ni innovaciones técnicas concretas como decodificación especulativa. El artículo asociado (arXiv:2610.38425) y el repositorio de código del proyecto son las fuentes donde deberían figurar estos detalles.

## Capacidades
- Generación multimodal intercalada (etiqueta `interleaved-generation`): producción de respuestas que alternan texto e imágenes en una misma secuencia, en lugar de limitarse a describir una imagen de entrada.
- Entrada y salida multimodales: el pipeline declarado es `any-to-any`, lo que implica soporte de distintos tipos de entrada y salida dentro de la misma interfaz.
- Generación de texto e imagen mediante el pipeline de diffusers `InternVLUPipeline`.
- Ajuste especializado en SFT sobre un corpus de generación intercalada, orientado a seguir instrucciones de ese formato.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas del repositorio está vacío).
- Capacidades de pensamiento extendido, visión de vídeo o audio: no disponibles en la información proporcionada.

## Casos de uso
- Tutoriales paso a paso con ilustraciones: el modelo puede generar una secuencia que mezcle explicaciones textuales con imágenes generadas en el punto exacto de la explicación, aprovechando su entrenamiento específico en generación intercalada.
- Creación de material educativo: generación de fichas o lecciones con diagramas intercalados sin necesidad de orquestar dos modelos separados (un LLM y un modelo de difusión) con lógica de concatenación propia.
- Composición de publicaciones para redes o blogs: producción de contenido editorial donde cada bloque de texto se acompaña de una imagen coherente generada en el mismo flujo.
- Prototipado de interfaces conversacionales any-to-any: integrar el pipeline `InternVLUPipeline` en una aplicación de chat que responda con texto e imagen, útil para pruebas de concepto de asistentes multimodales.
- Investigación en generación intercalada: uso como línea base afinada sobre IntReal-100K para comparar métodos dentro de la suite de evaluación y la tabla de clasificación del proyecto IntReal.
- Generación de guiones visuales o storyboards: producción de secuencias narrativas con texto e imágenes alternados que describan escenas de forma literal y visual.
- Reproducción de experimentos: al publicarse pesos, código de inferencia, dataset y suite de evaluación bajo licencia MIT, el checkpoint sirve para reproducir resultados y como punto de partida para ajustes adicionales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card remite a la suite de evaluación del proyecto IntReal y a su tabla de clasificación, pero no incluye puntuaciones concretas (MMLU, HumanEval, GSM8K ni métricas específicas de generación intercalada) en los datos proporcionados.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 16,3 GB en safetensors, lo que da una cota inferior aproximada del espacio necesario en disco y sugiere que la inferencia en precisión completa requiere memoria adicional para activaciones y componentes del pipeline de difusión; no se especifica si el repositorio incluye pesos en fp16, bf16 u otra precisión.
- GPU recomendadas: no disponible (no se indica ninguna GPU en la información proporcionada).
- Compatibilidad con GPU de consumo: no disponible; con 16,3 GB de pesos, las tarjetas de consumo con 24 GB de VRAM son el límite razonable, pero el modelo no documenta requisitos ni configuraciones de cuantización.
- Opciones de despliegue: diffusers mediante `InternVLUPipeline`, con el script de inferencia `internvl_u.py` del repositorio de IntReal. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IntReal-InternVL-U-SFT | no disponible | no disponible | Generación multimodal intercalada (SFT sobre IntReal-100K) | MIT | Hugging Face, diffusers, código y dataset abiertos |
| InternVL-U/InternVL-U (modelo base) | no disponible | no disponible | Generación multimodal base | no disponible | Hugging Face |
| Otros modelos de generación intercalada | no disponible | no disponible | Generación intercalada texto-imagen | no disponible | no disponible |

La información disponible no permite comparar con alternativas concretas de la misma categoría: no se aportan parámetros, contexto ni resultados de benchmarks de este modelo ni de sus competidores. El único punto de comparación documentado es su modelo base, InternVL-U/InternVL-U, del que este checkpoint es un ajuste fino especializado en el dominio de IntReal-100K.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; la model card no documenta sesgos del modelo ni del dataset IntReal-100K.
- Riesgo de alucinación: no cuantificado. En generación intercalada, el riesgo abarca tanto el texto como las imágenes generadas, que pueden no corresponder a lo descrito en el texto; no hay evaluación publicada al respecto en la información disponible.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto ni los idiomas soportados. El campo de idiomas del repositorio está vacío, por lo que no hay garantía documentada de rendimiento en castellano.
- Licencia: MIT, permisiva y compatible con uso comercial, siempre que se conserve el aviso de copyright y la licencia. Debe verificarse además la licencia del modelo base InternVL-U/InternVL-U y de los datos de entrenamiento IntReal-100K, no indicadas en la información proporcionada.
- Estado de validación: repositorio creado el 29 de diciembre de 2026, con 0 descargas y 0 me gusta; no existe validación comunitaria ni resultados independientes publicados.
- Especificaciones incompletas: no se documentan parámetros, contexto, cuantizaciones ni requisitos de hardware, lo que dificulta el dimensionamiento antes de desplegar.
- Naturaleza experimental: es un checkpoint de investigación (SFT) orientado a una tarea concreta, no un modelo de propósito general validado en producción.

## Enlaces
- Hugging Face: https://huggingface.co/yushaohan/IntReal-InternVL-U-SFT
- Modelo base: https://huggingface.co/InternVL-U/InternVL-U
- Artículo (arXiv): https://arxiv.org/abs/2610.38425
- Página del proyecto: https://yushaohan.github.io/IntReal/
- Colección de modelos IntReal: https://huggingface.co/collections/yushaohan/intreal
- Dataset IntReal-100K: https://huggingface.co/datasets/yushaohan/IntReal-100K
- Tabla de clasificación (leaderboard): https://huggingface.co/spaces/yushaohan/IntReal-Leaderboard
- Código: https://github.com/yushaohan/IntReal
- Script de inferencia para InternVL-U: https://github.com/yushaohan/IntReal/blob/main/inference/internvl_u.py
- Guía de inferencia: https://github.com/yushaohan/IntReal/blob/main/inference/README.md
- Suite de evaluación: https://github.com/yushaohan/IntReal#-evaluation
- Vídeo de presentación: https://youtu.be/ZYkxaL8wa9Q
