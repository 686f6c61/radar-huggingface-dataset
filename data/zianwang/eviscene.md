# ZiAnwang/EviScene

## Resumen

EviScene es un agente multimodal desarrollado por ZiAnwang que aborda la verificacion de la factualidad de imagenes: no se limita a determinar si una imagen fue generada por IA, sino que evalúa si los hechos que la imagen representa están respaldados por evidencia. Dado un imagen, el agente inspecciona los detalles visuales, busca evidencia externa y produce un veredicto acompañado de un informe fundamentado en pruebas. No se requiere una afirmación escrita por el usuario en el momento de la inferencia.

El modelo se distribuye como un checkpoint multimodal para la librería transformers, con un tamaño de repositorio de 68,9 GB, lo que sugiere un modelo de escala grande con pesos en safetensors. La política del agente se basa en un único bucle ReAct que elige entre inspección visual, búsqueda web, recuperación de imágenes e inspección de evidencia según lo que quede por resolver. El entrenamiento combina SFT sobre trayectorias revisadas de un modelo profesor con destilación proactiva privilegiada (PSD), que refina decisiones seleccionadas con pistas disponibles solo en entrenamiento.

Su relevancia actual reside en que propone un enfoque de verificación factual más allá de la detección de deepfakes, evaluando también la calidad de la fundamentación del informe final mediante el conjunto de evaluación EviLens. Soporta inglés y chino, y su licencia es "other", lo que obliga a revisar los términos concretos antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); política de agente tipo ReAct sobre un modelo multimodal servido vía endpoint compatible con OpenAI |
| Parametros totales | no disponible (repositorio de 68,9 GB, sin desglose de parámetros en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | other |
| Formato de pesos | safetensors (inferido del pipeline transformers y del tamaño del repo; no confirmado explícitamente) |

## Arquitectura y entrenamiento

EviScene combina un modelo multimodal con una política de agente que opera en un bucle ReAct: en cada paso elige una acción entre inspección visual, búsqueda web de texto, búsqueda y recuperación de imágenes, e inspección de evidencia, de acuerdo con lo que permanezca sin resolver. Las herramientas externas se integran mediante proveedores configurables: Serper para búsqueda de texto e imágenes, Jina Reader para obtener contenido legible de páginas web, OSS para subir imágenes y permitir búsqueda inversa, y OCR mediante la API de Baidu.

El entrenamiento tiene dos fases. Primero, supervisión fina (SFT) sobre trayectorias revisadas de un modelo profesor. Después, destilación proactiva privilegiada (PSD), que utiliza pistas de entrenamiento para refinar decisiones seleccionadas; el estudiante desplegado no recibe dichas pistas en inferencia. La evaluación se realiza con EviLens, que mide tanto la precisión de clasificación de la factualidad de la imagen como si el informe final tiene fundamento factual suficiente. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO más allá de la SFT y la PSD descritas.

## Capacidades

- Análisis de imágenes para evaluar la factualidad de su contenido, sin necesidad de una afirmación del usuario.
- Inspección iterativa de detalles visuales mediante una política de agente ReAct.
- Búsqueda web de texto e imágenes y recuperación de imágenes para contrastar evidencia externa.
- Búsqueda inversa de imágenes previa subida a almacenamiento OSS.
- OCR de texto presente en la imagen mediante la API de Baidu.
- Inspección de evidencia recuperada y generación de un veredicto con informe fundamentado.
- Razonamiento multi-paso orientado a agentes.
- Soporte multilingüe en inglés y chino.
- Integración con servidores multimodales compatibles con el endpoint de chat-completions de OpenAI.

## Casos de uso

- Verificación de imágenes en medios informativos: dado un imagen publicada, el agente inspecciona detalles, busca la fuente original y evidencia relacionada, y emite un veredicto con informe sobre si los hechos representados son sostenibles.
- Moderación de contenido en plataformas: integrado como paso de revisión sobre imágenes subidas por usuarios, el agente puede señalar imágenes con contenido factual dudoso y adjuntar la evidencia consultada para revisión humana.
- Análisis de imágenes en redes sociales: el agente puede contrastar imágenes virales con búsqueda web e inversa para determinar si el contexto afirmado se corresponde con la evidencia disponible.
- Flujos de fact-checking periodístico: sirve como asistente de investigación que reúne y cita evidencia de fuentes abiertas antes de que un redactor emita una conclusión.
- Auditoría de imágenes en contextos de seguros o reclamaciones: el agente puede inspeccionar visualmente detalles relevantes, aplicar OCR a documentos o carteles en la imagen y buscar evidencia externa para fundamentar una evaluación.
- Detección de contenido engañoso en catálogos o comercio electrónico: al combinar OCR y búsqueda inversa, puede detectar imágenes reutilizadas o manipuladas y generar un informe con las pruebas encontradas.
- Investigación sobre verificación multimodal: el repositorio incluye el runtime del agente, las integraciones de herramientas y el código de entrenamiento SFT y PSD, lo que permite reproducir o adaptar el pipeline para experimentos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la existencia de una sección de resultados y del conjunto de evaluación EviLens, pero no incluye cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 68,9 GB, lo que implica pesos de gran tamaño y requiere GPU de alta capacidad; no se especifica el desglose por cuantización.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del checkpoint se anticipan GPU de clase A100 u H100, pero no hay confirmación.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio hace improbable su ejecución en GPU de consumo sin cuantización, dato no disponible.
- Opciones de despliegue: el agente requiere un servidor multimodal con endpoint compatible con OpenAI chat-completions e imágenes. El repositorio ofrece los comandos `eviscene` para inferencia y `eviscene-train` para preparación de entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EviScene (ZiAnwang) | no disponible (repo 68,9 GB) | no disponible | Agente multimodal de verificación factual de imágenes | other | Hugging Face, código en GitHub |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: el veredicto final depende de la evidencia recuperada mediante herramientas externas; la calidad y disponibilidad de esa evidencia condicionan el resultado.
- Dependencia de servicios externos: el agente requiere claves y disponibilidad de Serper, Jina Reader, OSS y la API de Baidu OCR. El OCR envía contenido de imagen a Baidu y no utiliza un modelo OCR local ni alternativas.
- Idiomas limitados a inglés y chino, según los metadatos.
- Licencia "other": deben revisarse los términos concretos antes de cualquier uso comercial o redistribución.
- No se especifican la longitud de contexto, la cuantización ni requisitos de hardware, lo que dificulta planificar despliegues de producción.
- Sesgos conocidos: no disponible.
- Restricciones de contexto o idioma más allá de los dos idiomas indicados: no disponible.
- El aula de herramientas no incluye un motor de inferencia cuantizado documentado; la ejecución requiere un servidor multimodal compatible con el formato de chat-completions de OpenAI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZiAnwang/EviScene
- Repositorio de código: https://github.com/wangzian828/EVISCENE
- Sitio del proyecto: https://wangzian828.github.io/EVISCENE/
- Paper en arXiv: https://arxiv.org/abs/2610.14609
- Página del paper en Hugging Face: https://huggingface.co/papers/2610.14609
- README en chino: https://huggingface.co/ZiAnwang/EviScene/blob/main/README_zh-CN.md
