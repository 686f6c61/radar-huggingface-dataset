# pritom-banik/vggt-1b-light-metric-head-lora

## Resumen

`pritom-banik/vggt-1b-light-metric-head-lora` es un adaptador LoRA junto con una cabeza ligera de profundidad métrica montada sobre el checkpoint base `facebook/VGGT-1B` de Meta. El modelo base es un transformer de visión que estima geometría y profundidad directamente a partir de una o varias imágenes, y este adaptador reentrena parte de sus representaciones para producir profundidad en unidades métricas (metros reales) en lugar de profundidad relativa.

El ajuste se ha realizado exclusivamente con datos Kinect de interiores del conjunto 7-Scenes, y el propio autor advierte de que no debe esperarse una escala métrica correcta en otras cámaras u otras escenas. La relevancia de este tipo de ajuste es práctica: la predicción de profundidad métrica permite reconstrucción 3D, medición de distancias, navegación y control robótico sin necesitar estimar la escala a posteriori.

El repositorio tiene un tamaño de 0,0 GB, 19 descargas y 0 likes en el momento de redactar esta ficha, por lo que se trata de un artefacto experimental de autor individual, no de un modelo publicado por un laboratorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de visión con cabeza ligera de profundidad métrica y adaptador LoRA sobre `facebook/VGGT-1B` |
| Parámetros totales | no disponible (el nombre indica base de 1B parámetros; el tamaño exacto del LoRA y de la cabeza no se detalla) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; el número de imágenes de entrada no se especifica) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (tarea de estimación de profundidad, sin entrada textual) |
| Licencia | other (se aplica también la licencia del checkpoint VGGT-1B) |
| Formato de pesos | pesos PyTorch (librería `pytorch`); formato concreto de los ficheros no disponible |

## Arquitectura y entrenamiento

El modelo parte de `facebook/VGGT-1B`, un transformer de visión que procesa una o varias imágenes y produce mapas geométricos, incluida la profundidad. Sobre esa base se añade una cabeza de predicción de profundidad métrica de tamaño reducido ("light") y un adaptador LoRA entrenado para ajustar las representaciones internas a la escala métrica. El repositorio no detalla el rango, los módulos objetivo ni el número de parámetros entrenables del LoRA.

El entrenamiento se ha hecho con datos de interiores capturados con Kinect del conjunto 7-Scenes. La model card no menciona número de tokens ni de imágenes, composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO (procedimiento no habitual en visión). Los resultados declarados por el autor muestran una reducción fuerte del error de escala: AbsRel pasa de 49,976 en el VGGT sin ajustar a 9,693 con cabeza + LoRA, y el ratio de escala se acerca a la unidad (0,947 frente a 0,502).

## Capacidades

- Estimación de profundidad métrica (en metros) a partir de imágenes, tarea declarada en el pipeline `depth-estimation`.
- Predicción de profundidad relativa, heredada del modelo base VGGT-1B.
- Procesamiento de entradas visuales de interiores similares a las del conjunto de entrenamiento (7-Scenes, Kinect).
- No hay soporte de tool calling ni de function calling documentado.
- No hay capacidades de agente ni de razonamiento multi-paso documentadas.
- Sin capacidades multilingües aplicables: la entrada es visual, no textual.
- No se declaran capacidades de vídeo, audio ni modo "thinking".

## Casos de uso

- Medición de distancias en interiores: el ajuste a escala métrica permite obtener distancias aproximadas en metros para escenas de interior capturadas con sensores tipo Kinect, lo que es útil en escaneo de espacios y levantamiento de planos.
- Reconstrucción 3D a escala: al disponer de profundidad métrica se pueden generar nubes de puntos o mallas con escala real sin post-procesado de alineación.
- Navegación de robots en interiores: un robot puede usar la profundidad métrica para estimar distancias a obstáculos, siempre que su cámara y escena se parezcan a las del dominio de entrenamiento.
- Investigación en visión por computador: sirve como punto de partida para experimentar con adaptadores LoRA sobre VGGT-1B en tareas de profundidad.
- Evaluación comparativa de métodos de ajuste fino: el repositorio publica métricas antes/después (AbsRel, RMSE, d1-d3) que permiten reproducir y comparar el efecto del LoRA más la cabeza ligera.
- Prototipado de realidad aumentada en interiores: la estimación de profundidad métrica facilita la colocación de objetos virtuales a distancias coherentes con la escena.

## Benchmarks y rendimiento

El autor publica en la model card una comparación entre el VGGT sin ajustar y su versión con cabeza + LoRA. Los valores corresponden a la evaluación sobre el conjunto de entrenamiento/validación descrito como 7-Scenes (Kinect), y no se especifica el protocolo exacto.

| Métrica | raw VGGT | head + LoRA |
|---|---|---|
| loss | 1,704 | 0,321 |
| AbsRel | 49,976 | 9,693 |
| SqRel | 0,515 | 0,029 |
| RMSE | 1,032 | 0,236 |
| RMSElog | 0,708 | 0,122 |
| d1 | 0,200 | 91,611 |
| d2 | 3,512 | 99,863 |
| d3 | 39,476 | 99,995 |
| scale_ratio | 0,502 | 0,947 |
| scale_error | 49,818 | 7,814 |
| AbsRel_aligned | 5,127 | 6,405 |

No se han publicado resultados de benchmarks en la información disponible más allá de esta tabla del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base tiene del orden de 1.000 millones de parámetros, por lo que en fp32 rondaría los 4 GB de pesos y en fp16/bf16 unos 2 GB, más el coste de activaciones; el adaptador LoRA y la cabeza añaden una cantidad marginal, pero el dato no está confirmado.
- GPU recomendadas: no disponible. Por tamaño, cabría razonablemente en GPU de consumo como RTX 3090 o RTX 4090 en fp16, pero el autor no lo indica.
- Compatibilidad con GPU de consumo: probable por el tamaño del modelo base, sin confirmación oficial.
- Opciones de despliegue: el repositorio usa PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas principalmente a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pritom-banik/vggt-1b-light-metric-head-lora` | base ~1B + LoRA y cabeza ligera | imágenes | AbsRel 9,693; d1 91,611 (7-Scenes, datos del autor) | other (hereda la del VGGT-1B) | Hugging Face, 19 descargas |
| `facebook/VGGT-1B` | ~1B | imágenes | AbsRel 49,976 sin ajuste (según la tabla del autor) | licencia del checkpoint original | Hugging Face |
| Otros modelos de profundidad métrica (p. ej. variantes de Depth Anything o ZoeDepth) | no disponible en la información proporcionada | imágenes | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo se entrenó con datos Kinect de interiores (7-Scenes) y que no debe esperarse escala métrica correcta en otras cámaras u otras escenas.
- El repositorio describe el ajuste como "light" y experimental, con muy pocas descargas y sin validación externa conocida.
- Riesgo alto de sobreajuste al dominio de entrenamiento: los resultados de la tabla pueden no generalizar a escenas exteriores, cámaras con otras ópticas o condiciones de iluminación distintas.
- El valor de `AbsRel_aligned` empeora ligeramente tras el ajuste (6,405 frente a 5,127), lo que sugiere que la mejora se concentra en la escala métrica y no en la forma de la profundidad.
- La licencia es "other" y hereda las restricciones del checkpoint VGGT-1B; no se detallan los términos exactos, por lo que conviene revisar la licencia original antes de cualquier uso comercial.
- El tamaño del repositorio aparece como 0,0 GB, lo que puede indicar que los pesos del adaptador no se han subido o que el cálculo de tamaño no se ha actualizado; conviene verificar los ficheros reales antes de usarlo.
- No se documentan sesgos, idiomas ni requisitos de hardware; la información disponible es muy limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pritom-banik/vggt-1b-light-metric-head-lora
- Modelo base: https://huggingface.co/facebook/VGGT-1B
- Conjunto de datos citado (7-Scenes): no se incluye enlace en la información disponible
