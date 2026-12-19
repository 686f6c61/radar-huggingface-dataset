# qthullie/whenframe

## Resumen

whenframe es un modelo de recuperación de momentos en vídeo desarrollado por qthullie, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un fine-tuning de `timm/PE-Core-S-16-384` (Perception Encoder de Meta) que convierte una descripción textual en un intervalo temporal concreto dentro de un vídeo, es decir, resuelve la tarea de *moment retrieval* o *temporal grounding*. A diferencia de una búsqueda CLIP clásica, que devuelve el vídeo entero o fotogramas sueltos, whenframe localiza el segundo de inicio y de fin del momento descrito.

El modelo se distribuye en formatos optimizados para ejecución en CPU (OpenVINO con pesos int8) y en navegador (ONNX para onnxruntime-web), con un tamaño de repositorio de 0,2 GB. Incluye además una "order head" (una pequeña transformer) que interpreta descripciones de dos eventos en orden ("A, then B") como una secuencia temporal, algo que los modelos CLIP-style no pueden distinguir. Según la model card, el modelo procesa un vídeo en 4,7 ms en CPU.

Su relevancia actual radica en que ofrece búsqueda semántica de vídeo local, sin subida a la nube y sin GPU, con licencia permisiva para uso comercial, lo que lo hace adecuado para herramientas de escritorio, archivado personal y aplicaciones web estáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perception Encoder (PE-Core-S-16-384) con torre de imagen y torre de texto tipo CLIP, más una order head (pequeña transformer) para descripciones de dos eventos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa fotogramas a 1 fps; ventana de 4 s para el juicio contextual) |
| Tipos de cuantizacion | int8 (OpenVINO); float16 para el banco de consultas; ONNX para web |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO (.xml/.bin), ONNX (.onnx), NumPy (.npz/.npy) |

## Arquitectura y entrenamiento

whenframe parte de `timm/PE-Core-S-16-384`, el Perception Encoder de Meta, y lo fine-tunea sobre 1.980 vídeos con licencia abierta. El pipeline lee fotogramas a 1 fps, los embebe con la torre de imagen y embebe la descripción con la torre de texto. Un banco de consultas (4.096 descripciones de entrenamiento de DiDeMo, en float16) permite penalizar fotogramas que coinciden con casi cualquier descripción (habitaciones oscuras, cielos vacíos). Cada fotograma se juzga en el contexto de los clips de 4 s que lo rodean, técnica descrita en el paper "Matching in Context" (arXiv:2609.08850).

La innovación principal es la order head: una pequeña transformer que recibe los fotogramas junto con las dos cláusulas de una descripción compuesta ("A, then B") y coloca el momento cuyo inicio muestra A y cuyo final muestra B. Según la model card, esta cabeza distingue el orden de los eventos con una precisión del 66,4 % en OrderBench, frente al 48,3 % de una búsqueda CLIP-style (el azar es el 50 %). No se detalla el número de tokens de entrenamiento ni si se empleó RLHF o DPO.

## Capacidades

- Recuperación de momentos en vídeo (*moment retrieval*) a partir de descripciones en lenguaje natural, con localización temporal al segundo.
- *Temporal grounding*: devuelve intervalos de inicio y fin, no solo fotogramas o vídeos completos.
- Comprensión de descripciones compuestas de dos eventos en orden ("A, then B") mediante la order head.
- Búsqueda semántica texto-vídeo (*text-to-video retrieval*) sobre colecciones locales de vídeo.
- Ejecución en CPU y en navegador (OpenVINO y onnxruntime-web), sin GPU.
- Indexación de directorios de vídeo y búsqueda desde línea de comandos (`whenframe index`, `whenframe search`, `whenframe serve`).
- Capacidades multilingües: solo inglés.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general ni tool calling; es un encoder de percepción, no un modelo generativo.

## Casos de uso

- Archivado personal de vídeo: indexar una carpeta de grabaciones familiares o de viajes y localizar el momento exacto en que "el perro salta a la piscina" sin revisar horas de metraje, gracias a la localización temporal al segundo.
- Edición y postproducción: encontrar tomas concretas dentro de material bruto para montar un vídeo; la order head permite buscar secuencias de dos eventos ("un hombre abre la puerta, luego se sienta") y obtener el intervalo completo.
- Búsqueda en aplicaciones web estáticas: desplegar la búsqueda en una página con ONNX y WebGPU, sin servidor ni subida de datos, adecuado para herramientas de privacidad por diseño.
- Vigilancia y análisis de grabaciones de seguridad: localizar eventos descritos en vídeos de cámaras almacenados localmente, con procesamiento en CPU que evita enviar material sensible a la nube.
- Catalogación de vídeo educativo o documental: indexar cursos y tutoriales por pasos ("añade la harina, luego mezcla") para generar capítulos o marcadores automáticos.
- Búsqueda en archivos audiovisuales con subtítulos: la model card reporta resultados en YouCook2 con voz añadida, lo que sugiere uso en vídeos con narración para localizar pasos de recetas o procedimientos.
- Herramientas de accesibilidad: generar descripciones temporales de momentos clave para personas con discapacidad auditiva o para resúmenes navegables de vídeo.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en un equipo separado con conjuntos y criterios fijados antes de la evaluación:

| Test (medida) | whenframe | sin clips | PE core S/16 original | Búsqueda CLIP-style |
|---|---|---|---|---|
| DiDeMo: 3.902 descripciones, 979 vídeos, R@5 | 22,7 | 22,4 | 20,2 | 1,7 |
| Charades-STA: 3.720 frases, R@1 | 41,6 | 41,1 | 41,2 | 21,1 |
| YouCook2: 1.331 pasos, 252 vídeos, con voz, R@5 | 22,8 | 21,3 | 22,5 | 0,8 |
| UnAV-100: 262 vídeos, imagen y sonido, P@10 | 52,1 | 51,0 | 52,4 | 7,1 |
| Media | 34,8 | 33,9 | 34,1 | 7,7 |

R@k: el momento correcto está entre los k primeros encontrados con solapamiento IoU ≥ 0,5. P@10: proporción de los diez primeros momentos que caen dentro de un evento etiquetado.

Además, en OrderBench (1.200 pares): momento encontrado 56,3 % frente a 23,3 % de CLIP-style; orden correcto 66,4 % frente a 48,3 % (azar = 50 %).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el repositorio ocupa 0,2 GB y los pesos están cuantizados a int8 (OpenVINO) u ONNX.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Puede ejecutarse en GPU mediante ONNX/OpenVINO, pero no se documentan requisitos.
- Cabe en cualquier equipo con CPU moderna; la model card indica 4,7 ms por vídeo en CPU.
- Opciones de despliegue: OpenVINO (Python 3.10+ y ffmpeg), onnxruntime-web en navegador, CLI `whenframe` y servidor local `whenframe serve`.
- Latencia y throughput: 4,7 ms por vídeo en CPU según la model card; no se publican más cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto temporal | Orden de eventos | Licencia | Ejecución |
|---|---|---|---|---|---|
| whenframe | Encoder de percepción + order head | Sí (inicio y fin al segundo) | Sí (66,4 % en OrderBench) | Apache 2.0 | CPU y navegador |
| PE-Core-S-16-384 (original) | Encoder de percepción | No nativo; requiere búsqueda externa | No | Licencia de Meta (no disponible en detalle) | GPU/CPU |
| Búsqueda CLIP-style | Embeddings imagen-texto | No (devuelve fotogramas o vídeo) | No (coseno 0,99 entre órdenes inversos) | Variable | Variable |

Frente a PE-Core-S/16 original, whenframe mejora en DiDeMo (22,7 vs 20,2) y queda a la par en el resto; la ganancia principal es la localización temporal y la order head. Frente a CLIP-style, la diferencia es de un orden de magnitud en la media (34,8 vs 7,7).

## Limitaciones y advertencias

- Solo inglés: las descripciones deben estar en inglés.
- Riesgo de alucinación temporal: puede devolver intervalos plausibles pero incorrectos, especialmente en vídeos largos o con eventos ambiguos.
- La evaluación se hizo sobre conjuntos reutilizados en varias rondas, por lo que los resultados pueden estar parcialmente sesgados por la selección de ideas.
- Entrenado con 1.980 vídeos de licencia abierta; el dominio cubierto es limitado y puede generalizar peor a contenido muy específico (médico, industrial, etc.).
- No es un modelo generativo: no produce texto, solo embeddings y localizaciones.
- La order head está entrenada para descripciones de dos cláusulas; descripciones más complejas pueden degradar su precisión.
- Aunque la licencia es Apache 2.0, el modelo base PE-Core-S-16-384 tiene su propia licencia que conviene revisar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/qthullie/whenframe
- Demo en navegador: https://qthullie.github.io/whenframe/
- Repositorio GitHub: https://github.com/qthullie/whenframe
- Paper "Matching in Context": https://arxiv.org/abs/2609.08850
- Paper adicional citado: https://arxiv.org/abs/2504.13181
- Releases de modelos: https://github.com/qthullie/whenframe/releases/tag/models-4 y https://github.com/qthullie/whenframe/releases/tag/models-5
- Modelo base: https://huggingface.co/timm/PE-Core-S-16-384
