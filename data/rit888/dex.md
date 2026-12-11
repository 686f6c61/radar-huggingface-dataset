# Rit888/DEX

## Resumen

DEX es un conjunto de checkpoints publicados por el desarrollador Rit888 (con código asociado en el repositorio de GitHub de Suchisrit) que acompaña al artículo "From Perspective to Fisheye Depth Estimation and Open-Vocabulary Segmentation" (arXiv:2608.27860). No se trata de un modelo de lenguaje generativo, sino de un modelo de visión por computador orientado a dos tareas concretas sobre imágenes de ojo de pez: estimación de profundidad y segmentación de vocabulario abierto.

El problema que aborda es la brecha entre los modelos entrenados con imágenes en perspectiva (cámaras convencionales) y las imágenes capturadas con lentes de ojo de pez, que presentan distorsiones radiales severas y un campo de visión muy amplio. El artículo propone adaptar el conocimiento de modelos de perspectiva hacia el dominio de ojo de pez, combinando estimación de profundidad con segmentación abierta, lo que resulta relevante para robótica, conducción autónoma y sistemas de percepción envolvente.

La información publicada en Hugging Face es extremadamente escasa: el repositorio tiene un tamaño de 0.0 GB, no declara pipeline, idiomas ni parámetros, y no incluye model card más allá de la licencia y la referencia al paper. Por tanto, muchos datos técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión para profundidad y segmentación; detalles en arXiv:2608.27860) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio figura con 0.0 GB) |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos en la información proporcionada. Por el título del artículo asociado ("From Perspective to Fisheye Depth Estimation and Open-Vocabulary Segmentation") se deduce que el trabajo combina un módulo de estimación de profundidad monoculo con un módulo de segmentación de vocabulario abierto, y que emplea alguna forma de transferencia o adaptación desde el dominio de imágenes en perspectiva hacia el dominio de ojo de pez. La naturaleza exacta de esa adaptación (destilación, fine-tuning, capas de deformación, etc.) no está disponible.

Tampoco se especifican el volumen de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO (poco probables en un modelo de visión de este tipo). Cualquier afirmación sobre innovaciones técnicas concretas requeriría consultar el paper, que no forma parte de la información proporcionada.

## Capacidades

- Estimación de profundidad en imágenes de ojo de pez, según el título del artículo asociado.
- Segmentación de vocabulario abierto, es decir, segmentación guiada por texto sin un conjunto cerrado de clases predefinido.
- Transferencia de conocimiento desde el dominio de perspectiva al de ojo de pez, según la formulación del trabajo.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, audio ni tool calling.
- No se documenta soporte multilingüe ni modo de razonamiento explícito.
- No se documentan capacidades de agente ni razonamiento multi-paso.

## Casos de uso

- Percepción en robótica móvil: un robot equipado con cámara de ojo de pez podría usar el modelo para estimar profundidad del entorno cercano y segmentar objetos por nombre, lo que facilita la navegación y la manipulación sin un mapa previo de clases.
- Conducción autónoma y ADAS: las cámaras surround de los vehículos emplean lentes gran angular; el modelo permitiría obtener mapas de profundidad y máscaras de objetos (peatones, señales, vehículos) directamente en ese dominio distorsionado.
- Segmentación abierta en vigilancia: en instalaciones con cámaras ojo de pez de techo, el modelo podría localizar y segmentar objetos descritos por texto ("persona con casco", "carrito") sin reentrenamiento por clase.
- Drones y visión aérea de gran angular: estimación de profundidad y segmentación de vocabulario abierto para evitar obstáculos y detectar elementos de interés en el terreno.
- Reconstrucción 3D y mapeo: los mapas de profundidad en dominio de ojo de pez alimentarían pipelines de SLAM o reconstrucción densa, reduciendo la necesidad de undistorsión previa de la imagen.
- Análisis de imágenes médicas o industriales con lentes gran angular: inspección de cavidades o superficies curvas donde la segmentación abierta permite definir clases ad hoc en cada despliegue.
- Investigación en adaptación de dominio: serviría como checkpoint de referencia para estudiar la transferencia perspectiva a ojo de pez y comparar estrategias de adaptación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el número de parámetros ni el formato de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; al ser un modelo de visión, requeriría un runtime de inferencia de PyTorch o similar, pero no se documenta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DEX | Profundidad en ojo de pez y segmentación abierta | no disponible | no aplica | Apache 2.0 | Hugging Face (repo vacio de 0.0 GB) |
| Alternativas de profundidad monoculo (p. ej., Depth Anything, MiDaS) | Profundidad en perspectiva | no disponible en esta ficha | no aplica | licencias variadas | publicas |
| Alternativas de segmentación abierta (p. ej., SAM, GroundingDINO) | Segmentación guiada por texto/puntos | no disponible en esta ficha | no aplica | licencias variadas | publicas |

No se dispone de datos suficientes para una comparación cuantitativa con alternativas concretas; la tabla anterior es orientativa y no incluye cifras de rendimiento.

## Limitaciones y advertencias

- El repositorio de Hugging Face figura con un tamaño de 0.0 GB, lo que sugiere que los pesos podrían no estar efectivamente subidos o que la información está incompleta; conviene verificar antes de cualquier uso.
- No hay model card detallada, ni idiomas, ni pipeline declarado, lo que impide conocer el preprocesado esperado, los formatos de entrada y las clases o prompts válidos.
- El modelo está especializado en imágenes de ojo de pez; su comportamiento fuera de ese dominio (perspectiva estándar, otras distorsiones) no está documentado.
- Riesgo de alucinación en segmentación abierta: al aceptar vocabulario libre, puede generar máscaras para conceptos no presentes en la imagen.
- No se documentan sesgos conocidos, pero al ser un modelo de visión entrenado con datos no especificados, pueden existir sesgos de dominio, iluminación o geografía.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se recomienda revisar el paper y el repositorio de código para condiciones adicionales de los datos de entrenamiento.
- No hay información sobre robustez ante oclusiones, condiciones meteorológicas adversas o escenas nocturnas.
- No se han publicado métricas de rendimiento en la información disponible, por lo que no es posible avalar su calidad frente a alternativas establecidas.

## Enlaces

- Hugging Face: https://huggingface.co/Rit888/DEX
- Paper: https://arxiv.org/abs/2608.27860
- Código: https://github.com/Suchisrit/DEX
