# will-taggart/AFFECTOR

## Resumen

AFFECTOR es un proyecto experimental publicado por William Taggart (Virginia Tech) que combina una aplicación nativa de macOS para Apple Silicon con un modelo de lenguaje concreto: Qwen3.5-0.8B, utilizado como motor local de inferencia. No se trata de un checkpoint afinado nuevo, sino de una herramienta de *activation steering* que interviene dentro de un transformer congelado para modificar el carácter emocional de un texto reescrito. El repositorio de Hugging Face (3,4 GB) distribuye principalmente la aplicación empaquetada, el código fuente, el paper técnico y los pesos completos del modelo base.

El problema que aborda es la reescritura controlada de documentos según una trayectoria emocional definida por el usuario: valencia (de -1 desagradable a +1 agradable), dirección (de -1 hacia uno mismo a +1 hacia el mundo) e intensidad (de 0 débil a 1 fuerte), cada punto con una posición normalizada dentro del documento. La intervención se aplica en bloques seleccionados del transformer mediante una base de activación calibrada con ejemplos contrastivos cortos, sin necesidad de entrenamiento.

Es relevante ahora como ejemplo práctico de *steering* interpretable sobre modelos pequeños y de despliegue local en hardware de consumo. Es importante subrayar que el propio autor lo describe como aplicación experimental, no como un modelo validado de transferencia emocional: la salida puede ser fluida pero no reflejar las emociones pedidas, o alterar hechos. La licencia no está disponible y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) con intervención de activation steering en bloques seleccionados |
| Parametros totales | 0,8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la app distribuye pesos completos; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos completos incluidos en el paquete de la app); no se documentan otros formatos |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros que se mantiene congelado durante todo el proceso. AFFECTOR no entrena ni afina el modelo: lo que hace es calibrar una base de activación editable a partir de ejemplos contrastivos cortos y aplicarla dentro de bloques del transformer seleccionados por el usuario. La geometría emocional se interpola en el punto medio de cada fragmento de entrada, y el objetivo para un fragmento permanece constante durante su generación.

Los controles técnicos de la intervención son cuatro: *strength* (escala la perturbación de activación), *budget* (RMS máximo de la perturbación respecto al RMS del hidden state actual), *inertia* (suaviza perturbaciones sucesivas dentro de un fragmento) y *layer weights* (escala o invierte la intervención en capas concretas indexadas desde cero). Además, los parámetros *axis top-k*, *mass* y *temperature* seleccionan y reforman los coeficientes del eje emocional. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que el modelo base no se reentrena en este proyecto.

## Capacidades

- Generación de texto y reescritura de documentos con control de tono emocional mediante trayectorias de valencia, dirección e intensidad.
- Intervención local sobre activaciones de un modelo congelado, sin entrenamiento adicional.
- Modo local con Qwen3.5-0.8B sobre GPU de Apple Silicon, con *fallback* a CPU.
- Modo API con proveedores externos (OpenAI, VT ARC) que transmite las coordenadas mediante instrucciones, no mediante activaciones.
- Importación y exportación de documentos en TXT, RTF y DOCX (preserva el contenido de texto, no el diseño, imágenes, cambios registrados ni formato enriquecido).
- Cuatro niveles de intervención: Minimal, Restrained, Balanced y Creative, desde cambios pequeños de redacción hasta invención sustancial.
- Vista de verificación separada para contrastar el texto original y el revisado con las coordenadas solicitadas.
- Puntos de control (*transfer checkpoints*) para reanudar el trabajo y exportación del informe de la ejecución.
- No se documenta soporte de *tool calling*, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Reescritura editorial con tono controlado: cargar un artículo o capítulo y definir una trayectoria de valencia e intensidad para que la revisión suba o baje la tensión emocional a lo largo del texto, útil en edición literaria y corrección de estilo.
- Adaptación de material de marketing: generar variantes de un mismo mensaje con distinta carga emocional (más cercano, más intenso, más orientado al mundo) para pruebas A/B, verificando después con un evaluador independiente.
- Investigación en interpretabilidad: usar la app como banco de pruebas para estudiar cómo responde un transformer pequeño a perturbaciones de activación en capas concretas, con controles de *strength*, *budget* e *inertia*.
- Docencia en humanidades digitales: experimentar con la geometría emocional del texto en un entorno local, sin cuenta de API ni instalación de Python, apropiado para cursos de lenguas y literaturas.
- Prototipado de asistentes de escritura en macOS: integrar la app o su código fuente en flujos de trabajo de escritorio para macOS 26 o superior en equipos Apple Silicon, con inferencia offline.
- Revisión de correspondencia y comunicaciones internas: suavizar o intensificar el tono de correos y documentos antes de enviarlos, con inspección manual obligatoria del resultado.
- Comparación de estrategias de control: contrastar el modo local (steering sobre activaciones) con el modo API (instrucciones en el prompt) para evaluar qué enfoque preserva mejor los hechos del documento original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no presenta métricas cuantitativas de MMLU, HumanEval, GSM8K ni evaluaciones automáticas de transferencia emocional; la model card advierte explícitamente que se trata de una aplicación experimental y recomienda un evaluador independiente para valorar la salida del modelo local pequeño.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,8 mil millones de parámetros y pesos completos, la huella es reducida y cabe holgadamente en GPU de consumo, aunque el proyecto está empaquetado para Apple Silicon.
- Plataforma soportada: macOS 26 o superior en Apple Silicon; el paquete no soporta Macs Intel ni macOS 15.
- GPU: inferencia sobre GPU de Apple (Metal) cuando está disponible, con *fallback* a CPU. No se documentan requisitos para A100, H100 ni RTX 4090.
- Tamaño del paquete: aproximadamente 1,67 GB, incluyendo pesos de Qwen3.5-0.8B, Python y dependencias.
- Despliegue: aplicación nativa firmada con Developer ID y notarizada por Apple; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AFFECTOR (Qwen3.5-0.8B + steering) | 0,8 B | no disponible | Reescritura con activation steering y app macOS | no disponible | Hugging Face, app empaquetada |
| Qwen3.5-0.8B (base) | 0,8 B | no disponible | Generación de texto general | no disponible | Hugging Face |
| Alternativas de steering (p. ej. repeng, steering-vectors) | variable | depende del base | Librerías de vectores de activación | variable | Repositorios de código |

No se dispone de datos de rendimiento comparativo entre AFFECTOR y otras herramientas de *steering* o modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El autor la describe como aplicación experimental, no como modelo validado de transferencia emocional: la salida fluida puede no reflejar las emociones pedidas o alterar hechos.
- El *steering* extremo puede provocar repeticiones y generaciones fallidas.
- Un texto corto muestrea solo unas pocas posiciones de una trayectoria larga; no reproduce todas las transiciones.
- Las instrucciones de preservación son preferencias, no garantías: el contenido factual puede cambiar.
- El modo API no accede a las activaciones del modelo alojado y usa instrucciones de coordenadas; *strength* y *budget* no afectan a las activaciones en ese modo.
- Los valores de valencia, dirección e intensidad son etiquetas interpretativas, no mediciones psicológicas.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Licencia no disponible: no puede confirmarse el uso comercial ni la redistribución de los pesos o de la app.
- Requiere macOS 26 o superior en Apple Silicon; no funciona en Macs Intel ni en macOS 15.
- La importación de documentos no preserva diseño, imágenes, cambios registrados ni formato enriquecido.
- Se recomienda verificar con un evaluador independiente, especialmente con el modelo local pequeño.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/will-taggart/AFFECTOR)
- [Paper técnico (PDF)](https://huggingface.co/will-taggart/AFFECTOR/resolve/main/paper/AFFECTOR.pdf?download=true)
- [Fuente LaTeX del paper](https://huggingface.co/will-taggart/AFFECTOR/blob/main/paper/AFFECTOR.tex)
- [Paper en Markdown](https://huggingface.co/will-taggart/AFFECTOR/blob/main/paper/TECHNICAL_PAPER.md)
- [ZIP con el código fuente completo](https://huggingface.co/will-taggart/AFFECTOR/resolve/main/paper/AFFECTOR-source.zip?download=true)
- [Aplicación macOS para Apple Silicon (.zip)](https://huggingface.co/will-taggart/AFFECTOR/resolve/main/downloads/AFFECTOR-macOS-AppleSilicon.zip?download=true)
- [Listado de archivos del repositorio](https://huggingface.co/will-taggart/AFFECTOR/tree/main)
- [Sumas de verificación SHA256](https://huggingface.co/will-taggart/AFFECTOR/blob/main/SHA256SUMS.txt)
- [Estado del lanzamiento en Apple](https://huggingface.co/will-taggart/AFFECTOR/blob/main/RELEASE_STATUS.md)
- [Modelo base Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
