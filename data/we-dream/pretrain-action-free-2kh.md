# we-dream/pretrain-action-free-2kh

## Resumen

`we-dream/pretrain-action-free-2kh` es un modelo de investigación publicado por la organización we-dream en Hugging Face, etiquetado como VLA (vision-language-action) y como world-action-model para robótica. Se trata de un checkpoint de preentrenamiento "action-free", es decir, entrenado sobre observaciones sin pares de acciones etiquetadas, lo que lo sitúa en la línea de trabajo que usa grandes volúmenes de vídeo y datos de percepción para aprender representaciones del mundo físico antes de especializar el control motor. El repositorio contiene 22.924.107.603 parámetros en formato safetensors, con un tamaño total de 91,7 GB, lo que apunta a pesos en precisión alta (bf16/fp32) y no a una distribución cuantizada.

El modelo resuelve el problema de disponer de una base preentrenada para tareas robóticas cuando no se cuenta con datasets de acciones a gran escala: en lugar de aprender directamente políticas de control, aprende dinámicas y representaciones a partir de observaciones, de modo que un posterior ajuste fino con pocas trayectorias etiquetadas pueda adaptarlo a manipulación o navegación. Es relevante ahora porque la comunidad de robótica está migrando hacia modelos fundacionales de acción y modelos de mundo, y los checkpoints intermedios de preentrenamiento son escasos y valiosos para reproducir resultados y para inicializar políticas downstream.

La información pública disponible es muy limitada: la model card no aporta detalles sobre arquitectura interna, composición del dataset, número de tokens de entrenamiento ni resultados de benchmarks. El acceso está restringido (gated), requiere aceptar condiciones en Hugging Face y el idioma declarado es únicamente inglés. Todo lo que sigue distingue explícitamente entre datos confirmados por metadatos y datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como VLA / world-action-model; sin detalle de backbone en la model card) |
| Parametros totales | 22.924.107.603 (22,9 B) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline declarado | robotics |
| Tamano del repositorio | 91,7 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Fecha de creacion | 2026-11-08 |
| Ultima actualizacion | 2026-12-01 |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura concreta del modelo. Las etiquetas del repositorio indican que pertenece a la familia de modelos VLA (vision-language-action) y que se enmarca en la categoría de world-action-model, lo que sugiere un transformer multimodal que procesa observaciones visuales y lenguaje y produce representaciones o acciones. El sufijo "2kh" del identificador podría referirse a la escala del preentrenamiento (por ejemplo, horas de vídeo o número de episodios), pero no hay confirmación documental de ello, por lo que no debe interpretarse como un dato verificado.

El calificativo "action-free" en el nombre indica que el preentrenamiento no utiliza etiquetas de acción: el modelo se entrena sobre observaciones (probablemente vídeo y texto) sin supervisión directa de comandos motores. Este enfoque busca aprender dinámicas físicas y affordances antes de cualquier ajuste con datos de control. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se documenta si el checkpoint es el resultado de un preentrenamiento puro o de una fase intermedia con algún tipo de alineamiento.

## Capacidades

- Procesamiento multimodal de visión y lenguaje, orientado a la interpretación de escenas y a la representación de dinámicas físicas.
- Preentrenamiento action-free: genera representaciones del mundo útiles para inicializar políticas de control, no una política de acción lista para usar.
- Base para ajuste fino en tareas de robótica (manipulación, navegación, imitación) con datos de acciones posteriores.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el pipeline es robotics, no text-generation.
- Capacidades multilingües: limitadas al inglés según los metadatos del repositorio.
- Modo thinking, visión adicional, audio: no disponible; solo se confirma el carácter multimodal implícito en la etiqueta VLA.

## Casos de uso

- Inicialización de políticas de manipulación robótica: el checkpoint sirve como punto de partida para ajuste fino supervisado con trayectorias de un brazo robótico, aprovechando que el preentrenamiento action-free ya ha capturado regularidades visuales y físicas del entorno.
- Investigación en modelos de mundo: usar el modelo para predecir representaciones futuras de una escena y evaluar hasta qué punto codifica dinámicas físicas, comparándolo con modelos de vídeo generativos.
- Aprendizaje por imitación con pocos datos: al partir de un modelo preentrenado sobre observaciones, el número de episodios etiquetados necesarios para una tarea concreta puede reducirse, lo que abarata la recogida de datos en laboratorio.
- Navegación en interiores: ajuste fino sobre secuencias de vídeo de un robot móvil para que el modelo asocie instrucciones en lenguaje con rutas y obstáculos, usando la base visual preentrenada.
- Evaluación de representaciones para robótica: extraer embeddings del modelo y entrenar cabezas ligeras para tareas auxiliares (detección de objetos manipulables, segmentación, estimación de pose) y medir su calidad frente a backbones genéricos.
- Reproducibilidad de pipelines de preentrenamiento: al ser un checkpoint intermedio con licencia MIT, permite a otros grupos reproducir experimentos de preentrenamiento action-free y comparar recetas sin partir de cero.
- Docencia y prototipado en robótica con modelos fundacionales: servir de base para prácticas y demostraciones en entornos simulados, dado que el acceso es gratuito previa aceptación de condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 22,9 B de parámetros, en bf16 se necesitan aproximadamente 46 GB solo para los pesos, más memoria para activaciones y buffers de visión; en fp32 ascendería a unos 92 GB. No se publican cuantizaciones oficiales, por lo que no hay cifras verificadas para 8 bits o 4 bits.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para inferencia en precisión nativa; en configuraciones multi-GPU, reparto por tensor parallelism con 2×A100 40 GB o 4×RTX 4090 (24 GB) mediante sharding.
- Cabe en GPU de consumo: no en una sola unidad. Con 24 GB (RTX 4090, RTX 3090) sería necesario cuantizar a 4 bits, algo no soportado oficialmente y que requeriría conversión manual.
- Opciones de despliegue: al ser un checkpoint de investigación para robótica, no hay integración documentada con vLLM, TGI u Ollama. El uso previsible es mediante PyTorch con `safetensors` y, en su caso, frameworks de robótica que consuman el modelo como backbone.
- Latencia y throughput: no disponibles. Al tratarse de un modelo multimodal de 22,9 B, la inferencia por paso será sensiblemente más costosa que la de un LLM del mismo tamaño, especialmente si procesa secuencias de vídeo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| we-dream/pretrain-action-free-2kh | 22,9 B | no disponible | VLA / world-action-model, preentrenamiento action-free | MIT | Hugging Face, gated |
| Alternativas VLA públicas (p. ej. familias OpenVLA, RT-2) | no disponible en esta busqueda | no disponible | VLA con datos de acción | variable | no disponible |
| Backbones visuales preentrenados (p. ej. DINOv2, SigLIP) | 0,3-1 B aprox. | no disponible | visión o visión-lenguaje, sin acción | variable | públicos |

No se dispone de datos verificados de benchmarks ni de especificaciones detalladas de las alternativas en la información proporcionada, por lo que la comparación cuantitativa no es posible. La diferencia principal frente a backbones visuales genéricos es el enfoque declarado hacia dinámicas de acción y robótica, y frente a VLA supervisados, la ausencia de etiquetas de acción en el preentrenamiento.

## Limitaciones y advertencias

- La model card no documenta sesgos; al entrenarse presumiblemente con datos visuales y de texto en inglés, es esperable un sesgo hacia entornos y vocabulario anglófonos.
- Riesgo de alucinación en la interpretación de escenas y en cualquier salida en lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- El modelo es un checkpoint de preentrenamiento action-free: no es una política de control lista para producción y requiere ajuste fino con datos de acción.
- Idioma limitado al inglés según los metadatos; el rendimiento en castellano no está evaluado.
- Aunque la licencia es MIT, el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene revisar los términos adicionales del repositorio antes de un uso comercial.
- El tamaño de 91,7 GB y los 22,9 B de parámetros implican costes de infraestructura elevados y excluyen el despliegue en hardware de consumo sin cuantización no oficial.
- No hay información sobre el dataset de entrenamiento, lo que impide evaluar la procedencia de los datos y posibles problemas de licencias de terceros en las observaciones.
- Ausencia total de benchmarks: cualquier afirmación sobre su calidad relativa frente a otros modelos carece de respaldo empírico publicado.

## Enlaces

- Hugging Face: https://huggingface.co/we-dream/pretrain-action-free-2kh
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo (papers, blogs, repos o demos) en la información proporcionada.
