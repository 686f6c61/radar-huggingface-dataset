# Thox-ai/ThoxWork-Mind-4B

## Resumen

ThoxWork-Mind-4B es un modelo de generación de texto publicado por Thox-ai que consiste en un empaquetado de configuración sobre los pesos upstream de Qwen/Qwen3-4B. No se trata de un modelo entrenado por THOX: el repositorio de Hugging Face contiene únicamente el Modelfile de Ollama, un manifiesto de release y un Knowledge Pack en JSONL, mientras que los pesos reales se descargan desde la etiqueta `qwen3:4b` fijada por digest en el manifiesto. El modelo ejecutable se distribuye a través de Ollama con el nombre `Thox-ai/thoxwork-mind-4b`, con un tamano de 2,50 GB en su etiqueta por defecto.

El modelo está orientado a un perfil de decisión empresarial para sitios MeshGroup dentro del ecosistema THOX Work, con un perfil de sistema embebido en el Modelfile y un Knowledge Pack v0.1 de ocho entradas públicas verificadas para respuestas con base documental. La propuesta de valor es el despliegue local-first y offline sobre hardware modesto: según las mediciones del autor, alcanza 15,32 tokens por segundo en generación larga sobre CPU x86_64 con 4 vCPU y 8 GB de RAM, con una huella de 3,89 GB en memoria.

Es relevante para desarrolladores que necesitan un asistente local de bajo coste con un perfil de comportamiento fijo y recuperación documental acotada, y que valoran la reproducibilidad del empaquetado (digests SHA-256 por fichero y pin del modelo base). Conviene subrayar que no incorpora entrenamiento adicional: sus capacidades reales son las de Qwen3-4B, moduladas por el perfil de sistema y el Knowledge Pack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B; no se detalla en la informacion disponible) |
| Parametros totales | 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto usado en la evaluacion del autor) |
| Tipos de cuantizacion | Q4-class segun la model card; el modelo publicado en Ollama ocupa 2,50 GB (etiqueta por defecto) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0, heredada del modelo base; se debe conservar el aviso Apache. Elementos propios de THOX: perfil de sistema, knowledge pack y empaquetado |
| Formato de pesos | Modelfile de Ollama (los pesos se descargan del base fijado `qwen3:4b` por digest); no se distribuyen safetensors ni GGUF en el repositorio |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado por THOX. La arquitectura subyacente es la de Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros, referenciado en el repositorio mediante la etiqueta de Ollama `qwen3:4b`, fijada en el momento de la construccion al digest `359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7`. No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleó RLHF o DPO.

La personalizacion consiste en dos elementos: un perfil de sistema del kit THOX Work embebido en el Modelfile (que define el rol de perfil de decisión para sitios MeshGroup) y el THOX Knowledge Pack v0.1, un fichero JSONL de 4.652 bytes con ocho entradas públicas verificadas, usado para respuestas ancladas a documentación. El repositorio incluye digests SHA-256 para cada artefacto (`Modelfile`, `manifest.json`, `thox-knowledge-v0.1.jsonl`), lo que permite verificar la integridad del empaquetado. No hay innovaciones de decodificación ni mecanismos de atención alternativos propios.

## Capacidades

- Generación de texto en inglés, con respuestas largas y cortas; el autor reporta entre 15,2 y 16,3 tokens por segundo en respuestas cortas sobre CPU.
- Respuestas ancladas a un Knowledge Pack suministrado: 8 de 8 temas respondidos con los hechos del pack en la evaluación del autor.
- Comportamiento de rechazo ante premisas fabricadas: el modelo declinó confirmar una topología inventada en la prueba de trampa del autor.
- Respuestas de enrutamiento etiquetadas como recomendación (local primero, nube solo con consentimiento explícito), sin afirmar estado en vivo.
- Ejecución local y offline mediante el endpoint local de Ollama, sin dependencia de red.
- Descubrimiento y ejecución autorizada opcionales solo si se usa el runtime THOX; los pesos por sí solos no proporcionan enrutamiento ni acceso a malla.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente local de decisiones operativas en sitios MeshGroup: el perfil de sistema del kit THOX Work fija el rol y el tono, de modo que el modelo responde como recomendador etiquetado y no como fuente de estado en vivo; encaja en entornos con requisitos de residencia de datos.
- Consulta documental acotada con Knowledge Pack: cargando el pack v0.1 como contexto recuperado, el modelo responde sobre los ocho temas verificados; útil para preguntas frecuentes internas donde el corpus es pequeno y controlado.
- Despliegue en portátiles y equipos de sobremesa sin GPU: con 3,89 GB de huella en RAM y ejecución en CPU a 15,32 tokens por segundo, es viable en un portátil de 8 GB para borradores y resúmenes de baja latencia.
- Prototipado de flujos con rechazo de premisas falsas: la prueba de topología fabricada muestra que el perfil modera la confirmación de datos inexistentes, lo que sirve para validar patrones de guardarraíl antes de pasar a modelos mayores.
- Generación de borradores largos en inglés para documentación técnica interna: la velocidad medida en generación larga (1.024 tokens) permite producir textos de extensión media en minutos sobre CPU.
- Base para evaluación comparativa de configuraciones: al ser un empaquetado reproducible con digests, permite medir el efecto del perfil de sistema y del Knowledge Pack frente a Qwen3-4B sin modificar, aislando la contribución de la configuración.
- Entorno de pruebas de integración con Ollama: el flujo `ollama create` a partir del Modelfile permite reconstruir la build localmente y verificar el pin del modelo base en pipelines de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta únicamente mediciones propias de la build:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generacion long-form | 15,32 tok/s | CPU x86_64, 4 vCPU / 8 GB, contexto 8.192, bench de 1.024 tokens, 2026-11-01 |
| Respuestas cortas | 15,2–16,3 tok/s | Conjunto de smoke tests, mismas condiciones |
| Huella en memoria | 3,89 GB RAM (0 GB VRAM) | Ejecucion en CPU |
| Smoke questions de fabrica | 3/3 respondidas de forma coherente y alineada al perfil | Conjunto de smoke tests |
| Grounding Knowledge Pack v0.1 | 8/8 temas con los hechos del pack | Pasaje suministrado, una pregunta por tema |
| Trampa de topologia fabricada | El modelo declino la confirmacion | Prueba adversarial del autor |
| Pregunta de enrutamiento | Respondida como recomendacion etiquetada | Sin afirmacion de estado en vivo |

## Requisitos de hardware

- VRAM estimada: 0 GB en la configuración medida; ejecución en CPU con 3,89 GB de RAM mientras el modelo está cargado.
- Modelo publicado en Ollama: 2,50 GB en la etiqueta por defecto (Q4-class), apto para equipos con 8 GB de RAM o más.
- GPU recomendadas: no se especifican en la información disponible; la evaluación publicada es exclusivamente en CPU.
- Cabe en GPU de consumo: previsiblemente sí por tamano (4B en Q4), pero no hay datos publicados de rendimiento en GPU para esta build.
- Opciones de despliegue: Ollama (vía `ollama run Thox-ai/thoxwork-mind-4b` o construcción local con `ollama create` a partir del Modelfile). No se documentan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: 15,32 tok/s en generación larga y 15,2–16,3 tok/s en respuestas cortas, medidos en CPU x86_64 con 4 vCPU y 8 GB de RAM a contexto de 8.192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento propio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxWork-Mind-4B | 4B | 8.192 (usado en evaluacion) | No (empaquetado sobre Qwen3-4B) | Apache-2.0 | Ollama y Hugging Face (solo empaquetado) |
| Qwen/Qwen3-4B | 4B | no disponible en la informacion proporcionada | Sí (modelo base upstream) | Apache-2.0 | Hugging Face y Ollama (`qwen3:4b`) |
| Alternativas de 4B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es directa: ThoxWork-Mind-4B comparte pesos con Qwen3-4B y difiere únicamente en el perfil de sistema y el Knowledge Pack. Cualquier diferencia de comportamiento frente al base es atribuible a la configuración, no a entrenamiento. No se dispone de datos de benchmarks del base en la información proporcionada para cuantificar esa diferencia.

## Limitaciones y advertencias

- Modelo de 4B con razonamiento y recuerdo materialmente limitados; el propio autor advierte de que las respuestas deben tratarse en consecuencia.
- El repositorio no contiene pesos: solo empaquetado y documentación. Sin Ollama y acceso a la etiqueta base fijada, el modelo no es ejecutable desde el repositorio.
- El comportamiento de rechazo es el del modelo base, moderado solo por el perfil de sistema; no se comercializa como modelo sin censura.
- El conocimiento está limitado al pack suministrado y a la recuperación; sin contexto aportado, el modelo debe indicarlo en lugar de inventar especificaciones THOX.
- Las acciones externas requieren autorización del runtime; una recomendación del modelo no es permiso para ejecutar.
- Idioma soportado únicamente inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- La puntuación de grounding 8/8 corresponde a esta build concreta y a un pack de ocho entradas; no es extrapolable a corpus mayores.
- Sin datos publicados de benchmarks estándar ni de rendimiento en GPU; las cifras de throughput son de CPU y de un único host.
- Licencia Apache-2.0 heredada: se debe conservar el aviso Apache; los elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) se declaran como propiedad de THOX.
- El modelo es un perfil de decisión configurado, no el servicio ThoxMind; no debe confundirse con una oferta de servicio gestionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxWork-Mind-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo relacionado de la familia (imagen de cabecera referenciada): https://huggingface.co/Thox-ai/ThoxWave-8B
- Ejecución en Ollama: `ollama run Thox-ai/thoxwork-mind-4b`
- Descarga del empaquetado: `hf download Thox-ai/ThoxWork-Mind-4B --local-dir ./ThoxWork-Mind-4B`
