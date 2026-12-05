# sgyliu8/second-light

## Resumen

Second Light (第二束光) es un adaptador de visión por computador desarrollado por el usuario sgyliu8 que se apoya en el modelo base facebook/dinov2-with-registers-base de Meta. El modelo aborda dos tareas acopladas: la selección de una segunda iluminación útil para revelar defectos en superficies metálicas y la predicción de la imagen resultante bajo esa luz, así como la localización de anomalías (marcas, arañazos o picaduras) en dichas superficies. Se enmarca en el ámbito del relighting aplicado a inspección visual y detección de anomalías.

La propuesta técnica combina un codificador DINOv2 ViT-B/14 con registers, adaptadores LoRA de rango 8 en las capas Q/V de los últimos cuatro bloques y una red convolucional auxiliar que procesa una segunda vista bajo otra iluminación. El entrenamiento se realizó sobre el subconjunto Holder del dataset M²AD, con 20 instancias intactas para entrenamiento y 10 para validación, en parches de 168 × 168 píxeles.

El resultado principal del autor es negativo y honesto: tanto la selección aprendida como la fija de la segunda luz fallan en la localización estricta (0 de 38 en ambas estrategias). El modelo reduce el error de reconstrucción RGB respecto a copiar la entrada (0,01692 frente a 0,03219 en imagen completa), pero no logra distinguir de forma fiable una marca real de una respuesta fuerte en material intacto. El propio autor lo declara no apto para inspección o decisiones de aceptación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre ViT-B/14 (DINOv2 con registers) más red convolucional auxiliar y cabezas de segmentación/renderizado |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 168 × 168 píxeles por parche) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de visión; la model card está en inglés y chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors (second_light.safetensors, más frozen.safetensors y lora.safetensors como checkpoints de comparación) |

## Arquitectura y entrenamiento

El modelo parte de DINOv2 ViT-B/14 con registers como extractor de características congelado. Sobre él se añade un adaptador LoRA de rango 8 que actualiza las proyecciones Q/V de los últimos cuatro bloques del transformer. En paralelo, una red convolucional procesa una segunda vista del mismo parche bajo otra iluminación (o una copia de la vista principal). Ambas ramas comparten inicialización, flujo de muestreo y 2.500 pasos de AdamW con ocho pares por paso. La rama congelada omite el adaptador LoRA y sirve como referencia de comparación.

El objetivo conjunto suma error Dice suave, 3 × focal loss, 4 × error absoluto suave en RGB, error de gradiente espacial y 2 × error residual emparejado dentro de cada marca simulada. La reconstrucción excluye los presets observados. El objetivo final de validación favorece ligeramente a LoRA (1,37338 frente a 1,38144 de la rama congelada). Con el detector fijado, se enumeran luces candidatas en 3.072 ensayos simulados y se optimiza el selector durante 500 pasos con una pérdida softplus ponderada por utilidad, descartando diferencias ≤ 0,015. La luz fija seleccionada es I04. En evaluación, el selector y el renderizador ven solo I05; se combinan 49 recortes solapados con ventana Hann recortada y se promedian las puntuaciones de luz sobre los cuatro parches con mayor pico en la primera imagen.

Los datos de entrenamiento proceden del subconjunto Holder de M²AD: 20 instancias intactas, cuatro vistas por instancia, diez condiciones de iluminación registradas y 16 recortes por vista. La validación usa diez instancias intactas distintas, manteniendo todas las vistas de una instancia juntas. Cada pila intacta se empareja con una pila idéntica más una alteración artificial (arañazo curvo o picadura pequeña) que modifica signo, intensidad y sombreado de borde en RGB codificado en raíz cuadrada. No hay supervisión con especímenes anómalos reales ni con etiquetas de detectabilidad por lámpara.

## Capacidades

- Selección de una segunda iluminación entre un conjunto de luces candidatas, mediante un selector entrenado sobre utilidad simulada.
- Predicción de la imagen RGB resultante bajo la luz seleccionada, con error absoluto medio de 0,01692 en escala [0, 1] sobre imagen completa.
- Detección y localización de anomalías superficiales (marcas, arañazos, picaduras) mediante una cabeza de localización que compara imágenes registradas tras la selección.
- Segmentación con pérdida Dice suave y focal loss sobre parches de 168 × 168 píxeles.
- Procesamiento de pares de vistas bajo iluminaciones distintas mediante la rama convolucional auxiliar.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de tarea única.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Estudio educativo sobre relighting: el modelo sirve para demostrar en un entorno interactivo cómo cambia la apariencia de una marca según la segunda luz elegida, con la galería del autor como ejemplo práctico.
- Investigación en selección activa de iluminación: el selector entrenado puede reutilizarse como línea base para comparar estrategias de elección de luz en experimentos académicos de visión industrial.
- Detección de anomalías en superficies metálicas como caso de estudio: el modelo ilustra los límites de los detectores basados en DINOv2 cuando no hay supervisión con defectos reales, útil para calibrar expectativas en proyectos de inspección.
- Generación de imágenes sintéticas de defectos: la red de renderizado puede producir vistas simuladas bajo luces no observadas, aprovechables para aumento de datos en pipelines de entrenamiento.
- Benchmark de adaptadores LoRA en visión: la comparación entre rama congelada y rama LoRA (1,38144 frente a 1,37338) sirve como referencia metodológica para estudiar el impacto de adaptadores de bajo rango en tareas de segmentación.
- Docencia en visión por computador: el protocolo detallado (parches, ventana Hann, bootstrap pareado) y los resultados negativos publicados lo convierten en material didáctico sobre evaluación rigurosa y reporte honesto de fallos.

## Benchmarks y rendimiento

Evaluación real retenida sobre el ángulo A120 de 66 especímenes oficiales de test: 38 vistas marcadas, 19 soportes intactos y 9 soportes anómalos sin máscara en esa vista. Umbral de pico fijado en el percentil 95 empírico superior sobre diez vistas intactas de validación.

| Estrategia | Acierto estricto | Dentro de 12 px | Alarma en vistas marcadas | Falsa alarma en intactos | AP de píxel media |
|---|---:|---:|---:|---:|---:|
| single | 0,00 % | 0,00 % | 0,00 % | 5,26 % | 30,57 % |
| fixed | 0,00 % | 0,00 % | 0,00 % | 5,26 % | 32,48 % |
| orthogonal07 | 0,00 % | 0,00 % | 0,00 % | 5,26 % | 32,69 % |
| random | 0,00 % | 0,00 % | 1,75 % | 5,26 % | 34,50 % |
| learned | 0,00 % | 0,00 % | 2,63 % | 5,26 % | 33,09 % |

Métricas de reconstrucción en escala RGB [0, 1]: error absoluto medio de 0,01692 en imagen completa y 0,07234 dentro de máscaras de referencia; copiar I05 da 0,03219 y 0,11700 respectivamente. Error de gradiente con signo dentro de máscaras: 0,02650 frente a 0,03048 al copiar. Diferencia de aciertos estrictos entre aprendida y fija: +0,00 puntos porcentuales, con intervalo bootstrap pareado del 95 % de [+0,00, +0,00] sobre 10.000 remuestreos. Ignorando las alarmas, las posiciones de pico cayeron dentro de la máscara en 12 de 38 elecciones aprendidas y 11 fijas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 0,0 GB y el adaptador LoRA es de rango 8, por lo que la huella del adaptador es mínima, pero requiere cargar el ViT-B/14 base de DINOv2 (aproximadamente 86 M de parámetros del backbone, cifra no confirmada en la model card).
- GPU recomendadas: no disponible; por el tamaño del backbone, una GPU consumer moderna (RTX 3060 o superior) sería suficiente en teoría, pero el autor no publica requisitos.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del ViT-B/14 y los parches de 168 × 168, aunque no está confirmado en la documentación.
- Opciones de despliegue: no disponible; el modelo se distribuye como adaptador PyTorch personalizado con safetensors y requiere el base de Meta descargado por separado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second Light (sgyliu8) | no disponible (LoRA rango 8 sobre ViT-B/14) | parches 168 × 168 px | Relighting + detección de anomalías | no disponible | Hugging Face, 0 descargas |
| DINOv2 with registers base (Meta) | ~86 M (backbone) | imágenes de resolución variable | Extracción de características visuales | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado |
| M²AD (dataset de referencia) | no aplica | imágenes multi-iluminación | Detección de anomalías multi-ángulo | no disponible | Hugging Face |

No se han identificado en la información proporcionada otros modelos directamente comparables en la combinación específica de relighting y detección de anomalías sobre M²AD. La comparación con DINOv2 base es pertinente porque Second Light lo utiliza como extractor congelado.

## Limitaciones y advertencias

- El autor declara explícitamente que el experimento es educativo y no apto para inspección o decisiones de aceptación.
- Localización estricta nula: 0 de 38 aciertos tanto en selección aprendida como fija; el detector no distingue de forma fiable una marca real de una respuesta fuerte en material intacto.
- Calibración de umbral débil: solo diez vistas intactas de validación, lo que no garantiza una tasa de falsa alarma del 5 %.
- Entrenamiento con defectos simulados (arañazos y picaduras artificiales), sin supervisión con especímenes anómalos reales ni etiquetas de detectabilidad por lámpara.
- Las alteraciones simuladas aproximan la apariencia real sin un modelo óptico de material calibrado.
- El intervalo bootstrap degenerado [+0,00, +0,00] solo describe esta muestra y no establece equivalencia poblacional.
- Evaluación restringida a un único ángulo (A120) de 66 especímenes oficiales de test.
- Licencia no especificada: riesgo para uso comercial hasta que el autor la defina.
- El repositorio no incluye pesos fundacionales, credenciales ni imágenes originales del dataset; es necesario descargar el base de Meta por separado.
- Los checkpoints frozen.safetensors y lora.safetensors preceden al ajuste de política y sus selectores no están entrenados; solo los pesos primarios tienen selector entrenado.
- Riesgo de alucinación visual: los resaltados sintetizados pueden ocultar o inventar marcas, según advierte el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sgyliu8/second-light
- Experimento interactivo: https://sgyliu8.github.io/lab/second-light/
- Versión en chino del experimento: https://sgyliu8.github.io/lab/second-light/?lang=zh
- Modelo base DINOv2 with registers: https://huggingface.co/facebook/dinov2-with-registers-base
- Dataset M²AD: https://huggingface.co/datasets/ChengYuQi99/M2AD
- Repositorio M²AD en GitHub: https://github.com/hustCYQ/M2AD
