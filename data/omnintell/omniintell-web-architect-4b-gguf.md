# omnintell/OmniIntell-Web-Architect-4B-GGUF

## Resumen

OmniIntell Web-Architect 4B (GGUF) es un ajuste fino del modelo base Qwen/Qwen3.5-4B, publicado por el usuario omnintell y atribuido en la model card a Omkareshwar Sinha (OmniIntell Technologies). Está especializado en ingeniería frontend y diseño de interfaces 3D: generación de HTML de archivo único, Tailwind CSS, GSAP y escenas Three.js, con soporte de llamadas a herramientas mediante bloques JSON etiquetados como tool_call.

El modelo se distribuye únicamente en formato GGUF para llama.cpp, con un total de 4.326.350.848 parámetros de pesos según los metadatos del Hub y un repositorio de 2,1 GB. La cuantización recomendada por el autor es Q3_K_S (unos 2,0 GB), pensada para dispositivos móviles con 6-8 GB de RAM y una ventana de contexto de 4096 tokens.

Su relevancia radica en el enfoque de flujo de trabajo "aclarar antes de codificar": cuando la petición es ambigua, el modelo formula tres preguntas de arquitectura antes de generar código, y en producción emite código limpio sin relleno conversacional. La licencia es Apache 2.0, lo que facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.326.350.848 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (n_ctx recomendado por el autor) |
| Tipos de cuantizacion | GGUF; el autor recomienda Q3_K_S (~2,0 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen/Qwen3.5-4B, por lo que hereda la arquitectura transformer del modelo base. No se han publicado en la información disponible detalles sobre el proceso de ajuste: ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras.

La innovación declarada por el autor es de comportamiento, no de arquitectura: un flujo de trabajo que exige aclaraciones (tres preguntas concisas de arquitectura) ante prompts incompletos, la emisión nativa de bloques JSON estructurados etiquetados como tool_call para búsqueda web, recuperación de recursos y operaciones de ficheros, y la generación de código de producción en un solo archivo sin texto conversacional superfluo. Los ajustes de inferencia recomendados son temperatura 0,2-0,3, repeat penalty 1,05 y 4 hilos.

## Capacidades

- Generación de código frontend: HTML de archivo único, Tailwind CSS, animaciones con GSAP y escenas 3D con Three.js.
- Flujo "aclarar antes de codificar": formula tres preguntas de arquitectura cuando el prompt está poco especificado.
- Llamadas a herramientas y MCP: emite bloques JSON estructurados etiquetados como tool_call para búsqueda web en vivo, obtención de recursos y operaciones sobre ficheros del espacio de trabajo.
- Capacidades agénticas: orientado a flujos de varios pasos con herramientas.
- Generación de texto conversacional (etiqueta conversational en el Hub).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Generación de landing pages de archivo único: el modelo produce HTML con Tailwind CSS y animaciones GSAP listo para desplegar, sin texto conversacional, lo que reduce el postprocesado en pipelines de publicación automática.
- Prototipado rápido de escenas Three.js: a partir de una descripción de producto o visualización 3D, genera la escena completa con contexto de 4096 tokens, suficiente para escenas de complejidad moderada.
- Asistentes de desarrollo con aclaración previa: integrado en un IDE o chat de desarrollo, formula tres preguntas de arquitectura antes de escribir código cuando la petición es ambigua, evitando implementaciones equivocadas.
- Agentes de búsqueda y recuperación de recursos: mediante bloques tool_call puede invocar búsqueda web en vivo y descargar assets (fuentes, imágenes, librerías) antes de componer la interfaz.
- Automatización de operaciones sobre el espacio de trabajo: las llamadas a herramientas permiten leer y escribir ficheros, encajando en agentes que modifican repositorios de frontend.
- Despliegue en móvil o entornos con poca memoria: con la cuantización Q3_K_S (~2,0 GB) y 4096 tokens de contexto funciona en dispositivos de 6-8 GB de RAM, útil para asistentes de código offline.
- Generación de componentes UI responsivos: especializado en Tailwind, puede producir componentes reutilizables para sistemas de diseño existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~2,0 GB con la cuantización Q3_K_S recomendada por el autor; el repositorio completo ocupa 2,1 GB.
- GPU recomendadas: no disponibles en la información proporcionada. El autor orienta el modelo a dispositivos móviles con 6-8 GB de RAM, lo que sugiere ejecución en CPU o GPU integrada.
- Compatibilidad con GPU de consumo: cabe en cualquier GPU de consumo con al menos 3-4 GB de VRAM libre en Q3_K_S; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (librería declarada); el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estándar. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor recomienda 4 hilos (núcleos de rendimiento) y n_ctx de 4096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| OmniIntell Web-Architect 4B | 4,33 B | 4096 (recomendado) | Frontend, Three.js, tool calling | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-4B (base) | No disponible | No disponible | Generalista | No disponible | No disponible |
| Alternativas de 4B para código | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la información proporcionada; la única referencia directa es su modelo base, Qwen/Qwen3.5-4B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de un modelo base generalista, hereda los sesgos de este, que no se documentan.
- Riesgo de alucinación: no evaluado; en generación de código puede producir APIs o librerías inexistentes, especialmente en escenas Three.js complejas.
- Limitación de contexto: la ventana recomendada de 4096 tokens restringe proyectos grandes; no es adecuado para refactorizar bases de código extensas.
- Idiomas: no se documentan los idiomas soportados; la especialización declarada es en código y prompts en inglés.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B, cuya licencia no se detalla en la información disponible.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados; debe validarse en producción antes de adoptarlo.
- Cuantización Q3_K_S: es agresiva y puede degradar la calidad de generación de código frente a cuantizaciones superiores (Q4_K_M, Q5_K_M), no evaluadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/omnintell/OmniIntell-Web-Architect-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
