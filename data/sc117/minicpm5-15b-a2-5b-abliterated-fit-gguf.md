# SC117/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF

## Resumen

MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF es una cuantización en formato GGUF de un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de openbmb/MiniCPM5-15B-A2.5B, publicado por el usuario SC117. El modelo original pertenece a la familia MiniCPM5 de OpenBMB y combina 15.002.556.640 parámetros totales con aproximadamente 2.500 millones de parámetros activos por token, lo que permite ejecutar inferencia con un coste computacional propio de un modelo de ~2.5B pese a disponer de la capacidad de representación de un modelo de 15B.

La variante aquí publicada aplica dos transformaciones sobre el modelo base: por un lado, un proceso de "abliteration" (eliminación de direcciones de rechazo en los pesos) que da lugar a una versión sin censura ("uncensored"); por otro, una cuantización GGUF optimizada mediante la metodología FIT-GGUF-v2, con ocho niveles de cuantización e imatrix. Está pensada para ejecución en local (llama.cpp, Ollama y compatibles) y para despliegue en dispositivos con recursos limitados, con soporte declarado de contexto largo, razonamiento y tool calling.

El modelo se distribuye con licencia Apache-2.0, soporta únicamente inglés y chino, y su relevancia actual radica en ofrecer una alternativa MoE de 15B totales/2.5B activos ejecutable en hardware de consumo, pero con la advertencia de que se trata de una derivada no oficial del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2.5B (según denominación A2.5B del modelo base) |
| Longitud de contexto | no disponible (etiqueta "long-context" en el repositorio, sin cifra concreta) |
| Tipos de cuantizacion | GGUF en 8 niveles FIT-GGUF-v2 (incluye Q4_K_M y otros); cuantizaciones concretas no listadas en la información disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (single-file); imatrix incluida para reproducción |
| Libreria / runtime | gguf, llama-cpp |
| Tamano del repositorio | 81.5 GB (todos los niveles de cuantización) |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B |

## Arquitectura y entrenamiento

El modelo base openbmb/MiniCPM5-15B-A2.5B emplea una arquitectura Mixture of Experts con 15.002.556.640 parámetros totales y aproximadamente 2.5B parámetros activos, lo que reduce el coste de inferencia por token respecto a un modelo denso de 15B. La información disponible no detalla el número de expertos, la dimensión del modelo, el número de capas ni la estrategia de enrutamiento.

En cuanto al entrenamiento, no se dispone de datos sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras. La model card sí etiqueta el modelo con capacidades de razonamiento, tool calling, contexto largo y ejecución en dispositivo ("on-device"), lo que sugiere un entrenamiento orientado a agentes y uso local, pero sin cifras verificables en la información proporcionada.

La derivada de SC117 aplica abliteration sobre el modelo base para eliminar comportamientos de rechazo, y posteriormente cuantiza con FIT-GGUF-v2 usando imatrix (matriz de importancia) y ocho niveles de cuantización. La imatrix incluida en el repositorio es para reproducción, no necesaria para inferencia. No se detalla el método exacto de abliteration ni el calibrado.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento (etiqueta "reasoning" en el repositorio; no se especifica si usa etiquetas think).
- Tool calling / function calling (etiqueta "tool-calling").
- Soporte de contexto largo (etiqueta "long-context", sin cifra concreta).
- Ejecución en dispositivo ("on-device") gracias a la cuantización GGUF y a los 2.5B parámetros activos.
- Variante "uncensored": el proceso de abliteration elimina comportamientos de rechazo, lo que amplía el rango de respuestas generables.
- No se declaran capacidades de visión, audio ni multimodalidad.
- No se declara soporte de agentes multi-paso más allá de lo que implica el tool calling.

## Casos de uso

- Asistente conversacional local en inglés o chino: el modelo puede gestionar diálogos multi-turno en un equipo de sobremesa o portátil con GPU de consumo gracias a sus ~2.5B parámetros activos y a la cuantización GGUF.
- Automatización de agentes con tool calling: puede integrarse en flujos que invocan funciones externas (APIs, consultas a bases de datos) usando la capacidad de function calling declarada.
- Generación de texto en entornos sin conexión: al ejecutarse con llama.cpp u Ollama, permite procesamiento de texto en dispositivos aislados o con requisitos de privacidad.
- Investigación sobre modelos sin censura: la variante abliterated sirve para estudiar comportamientos de rechazo y su eliminación en modelos MoE, así como para evaluar el impacto de la abliteration en la calidad.
- Procesamiento de documentos largos en inglés o chino: la etiqueta "long-context" indica idoneidad para tareas de resumen o extracción sobre textos extensos, aunque la longitud exacta no está disponible.
- Evaluación de cuantizaciones FIT-GGUF-v2: el repositorio con ocho niveles e imatrix permite comparar calidad y tamaño entre cuantizaciones para elegir el equilibrio adecuado en producción.
- Prototipado de aplicaciones de razonamiento en local: útil para desarrolladores que quieren probar pipelines de razonamiento y tool calling sin depender de APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; con 15B parámetros totales en GGUF, las cuantizaciones de 4 bits suelen ocupar del orden de 8-10 GB, pero la información proporcionada no confirma cifras por nivel.
- GPU recomendadas: no disponible en la información; por tamaño, cabría esperar ejecución en GPUs de consumo de gama alta (por ejemplo, RTX 4090) y en GPUs de datacenter (A100, H100), pero no se confirma.
- Cabe en GPU de consumo: probablemente sí en cuantizaciones bajas, dado el tamaño de 15B y la cuantización GGUF; sin confirmación en la información disponible.
- Opciones de despliegue: llama.cpp (etiqueta "llama-cpp"), Ollama y cualquier runtime compatible con GGUF; endpoints compatibles según la etiqueta "endpoints_compatible".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas concretas en la información proporcionada. La comparativa se limita a características estructurales:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF (este) | ~15B | ~2.5B | no disponible | Apache-2.0 | GGUF |
| openbmb/MiniCPM5-15B-A2.5B (base) | ~15B | ~2.5B | no disponible | Apache-2.0 | no disponible |
| Otras alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido sensible, dañino o inapropiado; requiere filtros y políticas de uso en producción.
- Es una derivada no oficial del modelo base; el autor original (OpenBMB) no respalda esta versión.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Solo soporta inglés y chino; no hay soporte declarado de español ni de otros idiomas.
- La longitud de contexto no está especificada, lo que dificulta planificar cargas de trabajo de contexto largo.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse que el modelo base y la derivada cumplan las condiciones de atribución.
- El repositorio ocupa 81.5 GB por incluir múltiples niveles de cuantización; conviene descargar solo el archivo GGUF necesario.
- No se dispone de información sobre sesgos conocidos ni sobre el impacto de la cuantización en la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SC117/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Documentación técnica del repositorio: https://huggingface.co/SC117/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF/blob/main/TECHNICAL.md
- Lista de archivos: https://huggingface.co/SC117/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF/tree/main
- README en chino: https://huggingface.co/SC117/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF/blob/main/README.zh-CN.md
