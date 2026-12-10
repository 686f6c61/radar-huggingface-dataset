# qthullie/whenframe

## Resumen

whenframe es un sistema de recuperación de momentos en vídeo desarrollado por el usuario independiente qthullie. Se presenta como un modelo de codificación imagen-texto de pequeno tamano, afinado a partir de timm/PE-Core-S-16-384 (un encoder de percepción de Meta), que permite localizar en un vídeo el momento exacto descrito en lenguaje natural, con resolución de un segundo. Su novedad principal es una cabeza de orden (order head) que interpreta descripciones compuestas como "A, then B" como dos eventos secuenciados, algo que los sistemas de búsqueda tipo CLIP no resuelven.

El modelo se distribuye en formato ONNX y OpenVINO con pesos de 8 bits, pensado para ejecutarse en CPU o en el navegador mediante onnxruntime-web, sin necesidad de GPU. El repositorio ocupa 0,2 GB y la licencia es Apache 2.0, lo que permite uso comercial. Los idiomas soportados se limitan al inglés.

Es relevante porque aborda la recuperación temporal de momentos (moment retrieval) y el grounding temporal con un coste computacional muy bajo: según la model card, procesa un vídeo en 4,7 ms en CPU. Su enfoque combina el encoder de imagen y texto con una búsqueda que evalúa cada fotograma en el contexto de clips de 4 segundos, y una cabeza de orden que coloca momentos delimitados por dos cláusulas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de percepción imagen-texto (base timm/PE-Core-S-16-384) con cabeza de orden transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa vídeo a 1 fotograma por segundo) |
| Tipos de cuantizacion | Pesos de 8 bits (int8) en OpenVINO; ONNX para web; npz en numpy para la cabeza de orden |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO (.xml/.bin), ONNX (.onnx), numpy (.npz, .npy) |

## Arquitectura y entrenamiento

El modelo parte de timm/PE-Core-S-16-384, un encoder de percepción de Meta, y se afina sobre él. La arquitectura consta de dos torres: una torre de imagen que procesa fotogramas de 240 × 240 píxeles y una torre de texto que codifica las descripciones. Sobre estas se anade una cabeza de orden, un pequeno transformer que lee los fotogramas junto con las dos cláusulas de una descripción compuesta y coloca el momento cuyo inicio muestra el primer evento y cuyo final muestra el segundo.

El entrenamiento se realizó exclusivamente con vídeos de licencia abierta: la model card indica que la torre de imagen se entrenó con 1.980 vídeos, cuyos autores se listan en el fichero de créditos. No se detalla el número total de tokens ni la composición completa del dataset, ni si hubo RLHF o DPO. La innovación técnica destacable es el uso de clips de 4 segundos alrededor de cada fotograma para juzgarlo en contexto (técnica descrita en el paper "Matching in Context", arXiv:2609.08850), así como el banco de consultas (query bank) que penaliza fotogramas que coinciden con casi cualquier descripción, como una habitación oscura o un cielo vacío.

## Capacidades

- Recuperación de momentos en vídeo a partir de descripciones en lenguaje natural, con resolución de un segundo.
- Recuperación texto-vídeo (text-to-video retrieval) y búsqueda de vídeo.
- Grounding temporal: localización del inicio y fin de un evento descrito.
- Interpretación de descripciones compuestas con orden ("A, then B") mediante la cabeza de orden.
- Procesamiento de vídeo a 1 fotograma por segundo.
- Ejecución en CPU y en navegador web (onnxruntime-web, WebGPU).
- Soporte de audio en algunos tests (UnAV-100 incluye sonido), aunque la model card no detalla un módulo de audio dedicado.
- No se mencionan capacidades de generación de texto, razonamiento general, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Búsqueda en archivos de vídeo personales o profesionales: el usuario describe un momento ("el perro salta a la piscina") y el sistema localiza el instante exacto, gracias a la indexación a 1 fotograma por segundo y a la resolución temporal de un segundo.
- Edición y postproducción: localizar tomas concretas dentro de material largo (por ejemplo, "el sol se pone, luego el cielo se vuelve rosa") para agilizar el montaje, aprovechando la cabeza de orden para eventos secuenciados.
- Moderación y auditoría de contenido: encontrar en un vídeo los momentos que coinciden con una descripción de evento, con la ventaja de ejecutarse en CPU y sin subir material a la nube.
- Análisis de vídeo de vigilancia o domótica: búsqueda local de eventos descritos ("una persona abre la puerta, luego se sienta") en grabaciones, con despliegue en dispositivos sin GPU.
- Investigación en recuperación de vídeo: servir como línea base ligera y reproducible para experimentos de moment retrieval y temporal grounding, con pesos en ONNX y OpenVINO.
- Aplicaciones web sin instalación: la demo en navegador permite a usuarios buscar en sus propios vídeos sin subirlos, útil para herramientas de productividad o educación que requieren privacidad.
- Catalogación de archivos audiovisuales: indexar grandes colecciones y generar metadatos temporales a partir de descripciones, con un coste de 4,7 ms por vídeo en CPU según la model card.

## Benchmarks y rendimiento

La model card presenta resultados medidos en un equipo separado, con conjuntos y criterios fijados antes de las pruebas.

| Test, con su medida | whenframe | sin los clips | PE core S/16 tal cual | Búsqueda tipo CLIP |
|---|---|---|---|---|
| DiDeMo: 3.902 descripciones sobre 979 vídeos, R@5 | 22,7 | 22,4 | 20,2 | 1,7 |
| Charades-STA: 3.720 frases, cada una en su vídeo, R@1 | 41,6 | 41,1 | 41,2 | 21,1 |
| YouCook2: 1.331 pasos sobre 252 vídeos, con voz anadida, R@5 | 22,8 | 21,3 | 22,5 | 0,8 |
| UnAV-100: 262 vídeos, imagen y sonido, P@10 | 52,1 | 51,0 | 52,4 | 7,1 |
| Media | 34,8 | 33,9 | 34,1 | 7,7 |

R@k: el momento correcto está entre los primeros k encontrados, con solapamiento de al menos la mitad (IoU ≥ 0,5). P@10: proporción de los diez primeros momentos encontrados que caen dentro de un evento de la etiqueta. La model card indica que los clips anaden 0,9 puntos de media y no empeoran ningún test (sign test p = 0,017); sin ellos, el modelo y PE core S/16 tal cual están a la par (p = 0,14).

Además, en OrderBench (1.200 pares), el momento se encuentra en el 56,3 % de los casos frente al 23,3 % de una búsqueda tipo CLIP, y el orden es correcto en el 66,4 % frente al 48,3 %, donde el azar es el 50 %.

## Requisitos de hardware

- Inferencia en CPU: el modelo está disenado para ejecutarse en CPU con OpenVINO, con pesos int8; la model card indica 4,7 ms por vídeo en CPU.
- VRAM estimada: no aplica para el despliegue previsto en CPU; no se proporcionan cifras de VRAM para GPU.
- GPU recomendadas: no se especifican; el modelo no requiere GPU.
- Cabe en GPU de consumo: no es el objetivo; el despliegue previsto es CPU y navegador.
- Opciones de despliegue: OpenVINO (Python 3.10+ y ffmpeg), onnxruntime-web (WebGPU) en navegador, y la herramienta de línea de comandos whenframe (index, search, serve).
- Latencia y throughput: 4,7 ms por vídeo en CPU según la model card; no se detalla throughput para lotes grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whenframe | no disponible | vídeo a 1 fps | Media 34,8 en cuatro tests de moment retrieval | Apache 2.0 | Hugging Face, GitHub, demo web |
| timm/PE-Core-S-16-384 (Meta) | no disponible | no disponible | Media 34,1 en los mismos tests | no disponible en la información | Hugging Face (timm) |
| Búsqueda tipo CLIP | no disponible | no disponible | Media 7,7 en los mismos tests | no disponible | genérica |

La model card compara principalmente con PE core S/16 tal cual y con una búsqueda tipo CLIP. No se aportan datos de otros modelos de recuperación de vídeo como InternVideo o VideoCLIP, por lo que la comparativa con alternativas de la misma categoría queda limitada a estos dos referentes.

## Limitaciones y advertencias

- Solo soporta inglés; las descripciones en otros idiomas no están contempladas.
- Resolución temporal de un segundo y procesamiento a 1 fotograma por segundo, lo que puede perder eventos muy breves.
- La model card reconoce que, sin los clips de contexto, el modelo y PE core S/16 están a la par (p = 0,14); la mejora sobre la base es significativa solo en DiDeMo.
- Riesgo de alucinación en la localización: el sistema puede devolver momentos que no corresponden a la descripción, especialmente en descripciones ambiguas o eventos poco visuales.
- Sesgos potenciales derivados de los 1.980 vídeos de entrenamiento, de composición no detallada; pueden afectar a la cobertura de dominios y culturas.
- La cabeza de orden está pensada para descripciones de dos cláusulas; descripciones más complejas pueden no resolverse correctamente.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la licencia y los avisos (NOTICE) y atribuir los cambios.
- El rendimiento medido en la model card corresponde a un equipo concreto; no se garantizan las mismas cifras en otros entornos.
- No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ya que el modelo no es de generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/qthullie/whenframe
- Demo en navegador: https://qthullie.github.io/whenframe/
- GitHub: https://github.com/qthullie/whenframe
- Paper "Matching in Context": https://arxiv.org/abs/2609.08850
- Paper arXiv:2504.13181 (referenciado en los tags): https://arxiv.org/abs/2504.13181
- Releases del modelo: https://github.com/qthullie/whenframe/releases/tag/models-4 y https://github.com/qthullie/whenframe/releases/tag/models-5
- Código de la cabeza de orden: https://github.com/qthullie/whenframe/blob/main/whenframe/order.py
- Código de preparación de datos: https://github.com/qthullie/whenframe/blob/main/whenframe/encoder.py
- Modelo base: https://huggingface.co/timm/PE-Core-S-16-384
