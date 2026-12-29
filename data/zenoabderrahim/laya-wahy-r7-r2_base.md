# ZenoAbderrahim/laya-wahy-r7-r2_base

## Resumen

laya-wahy-r7-r2_base es un modelo de clasificación de texto en árabe desarrollado por ZenoAbderrahim, ajustado a partir del modelo base convaiinnovations/laya-multilingual. Su propósito es muy concreto: dado un fragmento de transcripción de una conferencia islámica junto al texto de una obra de referencia (Corán o hadiz), determinar si lo que dice el orador es una cita real del libro o son sus propias palabras. Forma parte de Tadqeeq, una aplicación de transcripción de conferencias islámicas con detección de citas.

El modelo tiene 321.908.998 parámetros (unos 322 millones) y se distribuye en formato safetensors con licencia Apache 2.0. Es un modelo pequeño, pensado para ejecutarse en hardware modesto (el autor indica unos 1,2 GB de memoria gráfica), y su tarea es acotada: verificación de citas, no generación de texto general. Su relevancia radica en que aborda un problema práctico de verificación factual en contenido religioso árabe, donde la precisión de las citas es crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ajustado sobre convaiinnovations/laya-multilingual) |
| Parametros totales | 321.908.998 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de convaiinnovations/laya-multilingual (Apache 2.0) y se ajustó durante 4 épocas en dos GPU T4 en Kaggle. La arquitectura exacta del modelo base no se detalla en la información disponible; se sabe que la librería asociada es "laya" y que la tarea es clasificación de texto.

El conjunto de entrenamiento consta de 5.931 ejemplos extraídos de conferencias y fatwas en árabe. Las etiquetas (las respuestas) fueron generadas por modelos de IA (Claude Sonnet y Gemini), no por expertos humanos. El autor probó además un segundo esquema de entrenamiento que partía del modelo anterior (r6), con resultados ligeramente peores, y señala que añadir más datos del mismo tipo no produjo una mejora clara.

## Capacidades

- Clasificación binaria de citas: determina si un fragmento de transcripción corresponde a una cita real de una obra de referencia o a palabras propias del orador.
- Verificación de citas coránicas y de hadices en transcripciones de conferencias islámicas.
- Funcionamiento integrado en el pipeline de Tadqeeq mediante el formato de entrada `wahy_envelope` 3, con pasajes.
- Trabajo en árabe exclusivamente.
- No es un modelo generativo: no produce texto ni razonamiento multi-paso.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Verificación de citas coránicas en transcripciones: el modelo recibe un fragmento de la transcripción junto al texto del versículo candidato y responde si la cita es real, permitiendo filtrar falsas atribuciones antes de publicar la transcripción.
- Verificación de hadices en conferencias y fatwas: integrado tras la detección automática de citas, mejora la precisión de los hadices mostrados (según el autor, de un 72,8% a un 80,9% de hadices mostrados que son reales).
- Control de calidad editorial en plataformas de contenido islámico: revisión previa de transcripciones antes de su publicación para reducir citas erróneas.
- Asistencia a estudiantes de ciencias islámicas: marcado de citas dudosas en apuntes o transcripciones de clases para su posterior comprobación manual en las fuentes.
- Integración en aplicaciones de transcripción: el modelo se descarga y se usa automáticamente tras cada detección con `WAHY_EXTRAS="laya" ./run.sh`, junto al motor v7 de Tadqeeq.
- Investigación sobre verificación factual en árabe: como punto de partida para experimentos de detección de citas en dominios religiosos con recursos limitados de hardware (unos 1,2 GB de memoria gráfica).

## Benchmarks y rendimiento

El autor publica una evaluación sobre 8 conferencias (13.560 palabras) no vistas por el motor ni por Laya. Las citas fueron marcadas por lectores de IA, sin revisión humana completa.

| Configuracion | Versiculos encontrados | Versiculos mostrados que son reales | Hadices encontrados | Hadices mostrados que son reales |
|---|---|---|---|---|
| Motor v7 solo | 86,9% | 78,7% | 79,5% | 72,8% |
| Motor v7 + este modelo (casos seguros) | 86,9% | 78,3% | 79,5% | 80,9% |
| Motor v7 + este modelo (con "revisar") | 92,6% | 66,0% | 83,1% | 68,0% |

Según el autor, el modelo ayuda en la verificación de hadices pero apenas cambia los resultados en versículos.

## Requisitos de hardware

- Memoria gráfica estimada: unos 1,2 GB según el autor.
- Puede ejecutarse en CPU, aunque el autor advierte que funciona lentamente.
- Cabe en GPU de consumo: con 1,2 GB de memoria gráfica es apto para tarjetas domésticas de gama media y baja (el dato concreto de modelos no está disponible).
- Entrenado en dos GPU T4 de Kaggle.
- Opciones de despliegue: integrado en Tadqeeq mediante `WAHY_EXTRAS="laya" ./run.sh`; no se documentan otros servidores de inferencia (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El único punto de comparación documentado es el motor v7 de Tadqeeq sin este modelo (ver la tabla de benchmarks), que no es un modelo comparable sino el sistema de detección previo.

## Limitaciones y advertencias

- El modelo juzga si unas palabras son una cita, no si un hadiz es auténtico; el autor advierte explícitamente que no debe usarse para ese fin.
- Comete errores: el autor recomienda comprobar cada versículo o hadiz en el libro antes de publicarlo.
- Las etiquetas de entrenamiento fueron generadas por modelos de IA (Claude Sonnet, Gemini), no por expertos humanos, lo que puede introducir sesgos y errores en el criterio aprendido.
- La evaluación se hizo con marcas de lectores de IA, sin revisión humana completa de todas las anotaciones.
- Soporte exclusivo de árabe; no se documentan otros idiomas.
- Contexto máximo no documentado.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- En la configuración con aviso de "revisar", la precisión de las citas mostradas cae notablemente (66,0% en versículos y 68,0% en hadices), por lo que conviene usar la variante de casos seguros si prima la precisión.

## Enlaces

- Hugging Face: https://huggingface.co/ZenoAbderrahim/laya-wahy-r7-r2_base
- Repositorio Tadqeeq: https://github.com/AbderrahimZineddineEsi/Tadqeeq-islamic-lecture-transcription-with-quote-detection
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
