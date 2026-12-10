# OzzyGT/YuE2-Modular

## Resumen

YuE2-Modular es un conjunto de bloques de pipeline para la librería diffusers que permite generar canciones completas a partir de una descripción de estilo y una letra, planificando primero una partitura en formato ABC y produciendo después audio estéreo a 48 kHz. Lo publica el usuario OzzyGT como adaptación modular del modelo m-a-p/YuE2-3B, desarrollado por el grupo multimodal-art-projection (M-A-P), y reutiliza también el VAE m-a-p/YuE2-Vae. El repositorio contiene el código de orquestación de los bloques; los pesos del modelo propiamente dichos residen en el repositorio asociado OzzyGT/YuE2-3B-Diffusers.

El interés de esta ficha radica en que traslada un sistema de generación musical de dos etapas (planificación simbólica y síntesis de audio) al ecosistema diffusers mediante su API de bloques modulares, lo que facilita integrarlo en pipelines existentes. El modelo base es un transformer de 3.000 millones de parámetros con un VAE de audio, entrenado para texto-a-audio con soporte de inglés y chino. La muestra incluida en la model card es una canción de 69 segundos generada con semilla 831001.

Es relevante ahora porque la generación musical open source está convergiendo hacia arquitecturas de planificación simbólica más síntesis, y porque la licencia de los pesos (CC BY-NC 4.0) impone restricciones claras que conviene conocer antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para generacion de audio (modelo base YuE2-3B) con VAE de audio (YuE2-Vae); empaquetado como bloques modulares de diffusers |
| Parametros totales | 3.000 millones (modelo base YuE2-3B); el VAE se distribuye por separado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; la model card usa bfloat16 para el transformer y float32 para el VAE |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | codigo Apache-2.0; pesos CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors via diffusers (repositorio OzzyGT/YuE2-3B-Diffusers); no se indica GGUF |

## Arquitectura y entrenamiento

El sistema se organiza en dos etapas. Primero, un modelo de lenguaje/transformer planifica la estructura de la canción como una partitura en notación ABC a partir del estilo y la letra proporcionados. Después, un modelo de difusión condicionado por esa planificación genera el audio final, que el VAE decodifica a estéreo a 48 kHz. El repositorio YuE2-Modular no entrena nada nuevo: expone esta cadena como bloques de `ModularPipelineBlocks` de diffusers, con carga diferida de componentes desde el repositorio de pesos y soporte de `use_cuda_graph` para acelerar la inferencia.

El modelo base YuE2-3B deriva del linaje YuE de M-A-P, orientado a generación de canciones con letra y voz. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La innovación destacable de este empaquetado es la separación explícita entre planificación simbólica (ABC) y síntesis, que hace el proceso inspeccionable y permite reutilizar o editar la partitura intermedia.

## Capacidades

- Generación de canciones completas a partir de una descripción de estilo en lenguaje natural y una letra estructurada por secciones (verso, estribillo).
- Planificación simbólica intermedia en notación ABC antes de la síntesis de audio.
- Salida de audio estéreo a 48 kHz, exportable a FLAC de 24 bits.
- Control de reproducibilidad mediante semilla (`seed`), como en el ejemplo con 831001.
- Condicionamiento por atributos musicales explícitos en el prompt de estilo: idioma del vocalista, instrumentación, tempo en BPM, tipo de voz y carácter melódico.
- Soporte bilingüe de generación vocal en inglés y chino.
- Integración nativa con diffusers mediante bloques modulares y carga de componentes remotos con `trust_remote_code`.
- Aceleración opcional con CUDA graphs (`use_cuda_graph=True`).

## Casos de uso

- Prototipado rápido de canciones: un equipo de producción puede generar maquetas de 60-90 segundos con letra y estilo definidos para evaluar arreglos antes de entrar a estudio, gracias a la planificación ABC intermedia que permite revisar la estructura.
- Bandas sonoras para vídeo y juegos: generar temas con tempo e instrumentación fijados en el prompt (por ejemplo, "88 BPM, piano acústico, bajo redondeado") para sincronizar con escenas concretas.
- Generación de jingles y música publicitaria: iterar sobre variantes de estilo manteniendo la misma letra y semilla para comparar versiones de forma controlada.
- Investigación en generación musical: el pipeline modular expone cada etapa, lo que permite sustituir o analizar la planificación ABC y la síntesis por separado en experimentos académicos.
- Localización de contenido musical: producir versiones en inglés y chino de una misma pieza aprovechando el soporte bilingüe del modelo base.
- Educación musical y demostraciones: mostrar cómo una letra se traduce en estructura armónica y arreglo, usando la partitura ABC como material didáctico intermedio.
- Creación de datasets sintéticos de audio: generar lotes de canciones con parámetros controlados para entrenar o evaluar otros sistemas, siempre dentro de los límites de la licencia no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia de orden de magnitud, un transformer de 3.000 millones de parámetros en bfloat16 ocupa aproximadamente 6 GB solo en pesos, a lo que hay que sumar el VAE en float32 y las activaciones de difusión; se recomienda un mínimo prudente de 16 GB de VRAM.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en A100, H100, L40S y RTX 4090; en GPUs de 12-16 GB requeriría optimizaciones de memoria no documentadas.
- GPU de consumo: plausible en RTX 4090 (24 GB) y potencialmente en RTX 4080 o 3090 (16-24 GB), aunque sin cifras verificadas.
- Despliegue: el camino soportado es diffusers con `ModularPipelineBlocks` y `trust_remote_code`; requiere `tiktoken` y `soundfile`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un pipeline de difusión de audio.
- Latencia y throughput: no disponibles. La opción `use_cuda_graph=True` sugiere que el autor optimiza el grafo de inferencia, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuE2-Modular (este) | 3.000 M (base) | no disponible | Audio 48 kHz estereo con letra | Codigo Apache-2.0, pesos CC BY-NC 4.0 | Hugging Face, diffusers |
| m-a-p/YuE2-3B | 3.000 M | no disponible | Audio con letra | no disponible en esta ficha | Hugging Face |
| Modelos de generacion musical propietarios (Suno, Udio) | no disponible | no disponible | Audio con letra | propietaria, uso via API | Servicio en la nube |

La comparación con alternativas open source de la misma categoría no está disponible en la información proporcionada; los datos de la fila de YuE2-3B se limitan a lo indicado en la model card.

## Limitaciones y advertencias

- Licencia de pesos CC BY-NC 4.0: prohíbe el uso comercial del modelo y de sus salidas según los términos de esa licencia; el Apache-2.0 solo cubre el código de los bloques. Verificar la licencia del modelo base antes de cualquier despliegue.
- Solo inglés y chino: no hay soporte declarado para castellano ni otros idiomas, lo que limita la generación de letras en español.
- Riesgo de alucinación y artefactos: como sistema generativo de audio, puede producir letras mal pronunciadas, desajustes entre la letra y la métrica o artefactos en la síntesis; la muestra única de la model card no constituye una evaluación sistemática.
- Sin benchmarks publicados: no hay métricas objetivas de calidad musical, inteligibilidad vocal ni fidelidad al estilo.
- Dependencia de `trust_remote_code=True`: la carga de bloques y componentes ejecuta código remoto, lo que exige revisión de seguridad en entornos de producción.
- Madurez y adopción muy bajas: 9 descargas y 3 likes en el momento de la consulta, con creación en septiembre de 2026; no es un artefacto con validación comunitaria amplia.
- Dependencias adicionales (`tiktoken`, `soundfile`) y posible fragilidad ante cambios en la API de bloques modulares de diffusers.
- Sin información sobre sesgos de género, cultura musical o representación de estilos regionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OzzyGT/YuE2-Modular
- Pesos y código del modelo: https://huggingface.co/OzzyGT/YuE2-3B-Diffusers
- Modelo base: https://huggingface.co/m-a-p/YuE2-3B
- VAE base: https://huggingface.co/m-a-p/YuE2-Vae
- Repositorio original YuE: https://github.com/multimodal-art-projection/YuE
- Ejemplos de audio: https://huggingface.co/datasets/OzzyGT/diffusers-examples
