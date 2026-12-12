# ntc-ai/glimmer-particle-sliders

## Resumen

Glimmer Particle Sliders es una colección de adaptadores de comportamiento (behavior adapters) desarrollada por ntc-ai sobre el modelo base meta-models/Muse-Glimmer-30B, un transformer de 30.000 millones de parámetros orientado a generación de texto. No se trata de un modelo independiente, sino de un catálogo de 20 checkpoints RAW basados en una arquitectura propia de "partículas" y 20 aproximaciones LoRA PEFT estándar derivadas de estos, que modifican el estilo o la voz de las respuestas del modelo congelado sin redistribuir los pesos base.

La innovación técnica principal es el uso de un banco compartido de 128 partículas (vectores de cuatro dimensiones) combinado con un router dependiente de la entrada y una red no lineal, lo que permite al adaptador mezclar señales aprendidas de forma flexible para cada token en lugar de aplicar una única transformación lineal de bajo rango. Cada slider (Sleepy, Chaotic Texting, Fantasy, entre otros) representa un comportamiento entrenado que el usuario puede aplicar con una intensidad configurable.

El repositorio tiene un tamaño de 2,5 GB, se distribuye bajo licencia MIT y está etiquetado únicamente para inglés. Es relevante para desarrolladores que quieran experimentar con adaptadores de estilo no convencionales y para investigadores interesados en arquitecturas de adaptación que van más allá del LoRA clásico, aunque su naturaleza experimental y la ausencia de benchmarks publicados limitan su uso directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre transformer (modelo base Muse-Glimmer-30B); banco de 128 partículas de 4 dimensiones, router de anchura 16, red no lineal de anchura 48 y proyecciones down/up de rango 8 |
| Parametros totales | No disponible (el adaptador es un conjunto de pesos auxiliares; el modelo base tiene 30B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (RAW particle checkpoints y LoRA PEFT); librería peft |

## Arquitectura y entrenamiento

El adaptador opera sobre las proyecciones de atención del modelo base (q_proj, k_proj, v_proj, o_proj) mediante una modificación aditiva. Para una entrada x en una proyección congelada W(x), el adaptador calcula una proyección down A de rango 8, aplica un router q que asigna pesos a las 128 partículas del banco compartido P, mezcla sus vectores según esos pesos y combina el resultado con la proyección down mediante una red no lineal f de anchura 48. La salida final es y = W(x) + s·U·B(Ax, P), donde s es la intensidad configurable por el usuario y el factor alpha/rank guardado es 8/8 = 1. El modelo base permanece completamente congelado durante el entrenamiento y la inferencia.

El entrenamiento se realiza por comportamiento individual: se define una instrucción de comportamiento que se usa para construir los objetivos de entrenamiento, pero no es necesario incluirla en el prompt de inferencia. La variante LoRA destilada se obtiene mediante un ajuste ridge basado en activaciones que conserva la matriz up U del profesor y aproxima el cuello de botella no lineal con una matriz down lineal, omitiendo partículas y routers. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica explícitamente que la flexibilidad adicional del esquema de partículas no constituye prueba de mejores respuestas ni de superioridad frente a otros adaptadores no lineales.

## Capacidades

- Modificación del estilo y la voz de las respuestas del modelo base Glimmer mediante 20 sliders entrenados (Sleepy, Chaotic Texting, Fantasy, entre otros).
- Control de intensidad independiente del alpha/rank intrínseco mediante el parámetro de fuerza s.
- Composición de múltiples sliders nativos compatibles, con posibilidad de añadir residuales; la composición no garantiza preservar las respuestas individuales de cada slider.
- Ámbitos de fase (phase scopes) que permiten aplicar el adaptador solo a Thinking, solo a Response o a ambos.
- Dos formatos de despliegue: adaptador RAW nativo (con banco de partículas y router) y LoRA destilado compatible con cargadores PEFT estándar.
- Generación de texto en inglés; no se declaran capacidades de visión, audio, tool calling ni razonamiento multi-paso en la información disponible.
- No se documentan modos de pensamiento ni etiquetas think en la model card.

## Casos de uso

- Experimentación estilística controlada: un desarrollador puede aplicar el slider Sleepy con intensidad 2 para generar respuestas con un tono somnoliento y comparar la salida con la del modelo base sin adaptador, usando la página de ejemplos del Space para validar el efecto antes de integrarlo.
- Prototipado de personajes conversacionales: el slider Chaotic Texting permite generar respuestas con un registro informal y caótico adecuado para bots de entretenimiento o demos interactivas, ajustando la fuerza s para calibrar la intensidad del estilo.
- Generación creativa de narrativa: el slider Fantasy puede emplearse para producir texto con tono de relato fantástico en tareas de escritura asistida, aplicando el adaptador solo a la fase de respuesta para mantener el razonamiento del modelo base intacto.
- Investigación sobre adaptadores no lineales: el formato RAW con banco de partículas y router sirve para estudiar empíricamente si la flexibilidad de mezcla dependiente de la entrada aporta ventajas frente a LoRA lineal en tareas de control de estilo, comparando ambos formatos sobre las mismas entradas.
- Evaluación de fidelidad de destilación: el catálogo incluye hashes y métricas de fidelidad en loras/manifest.json, lo que permite a un equipo medir cuánto comportamiento se pierde al pasar del adaptador RAW al LoRA destilado antes de decidir qué formato desplegar.
- Despliegue ligero en pipelines PEFT: el LoRA destilado, al ser un conjunto de matrices A/B estándar, puede cargarse con librerías PEFT habituales sin necesidad del cargador nativo ni del banco de partículas, lo que simplifica la integración en entornos que ya usan LoRA.
- Composición de estilos en una misma sesión: un equipo puede combinar varios sliders nativos compatibles para explorar estilos híbridos, teniendo en cuenta que la model card advierte que la composición no garantiza preservar las respuestas individuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las capturas de pantalla son salidas guardadas, no inferencia nueva ni una evaluación de precisión factual. El catálogo incluye métricas de fidelidad de exportación en loras/manifest.json, pero no se proporcionan valores numéricos en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 2,5 GB en el repositorio, pero requiere cargar el modelo base Muse-Glimmer-30B para la inferencia; los requisitos de VRAM vienen determinados por el modelo base, no por el adaptador.
- VRAM estimada para el modelo base de 30B: no disponible en la información proporcionada; dependerá de la cuantización empleada (no documentada) y del backend de inferencia.
- GPU recomendadas: no disponible. Para un modelo de 30B se requerirían habitualmente GPUs de centro de datos (A100, H100) o configuraciones multi-GPU, pero este dato no se confirma en la información disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el formato LoRA destilado es compatible con cargadores PEFT estándar; el formato RAW requiere el cargador nativo del repositorio (meta-glimmer-particle-slider). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores de estilo sobre modelos de 30B) ni datos de rendimiento que permitan una comparación fundamentada. El propio autor advierte que no se ha demostrado superioridad frente a otros adaptadores no lineales.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base meta-models/Muse-Glimmer-30B y no redistribuye sus pesos.
- Solo soporta inglés; no se declaran capacidades multilingües.
- La model card no reporta benchmarks de precisión factual ni de calidad de respuesta; las muestras son salidas guardadas, no evaluaciones.
- El formato LoRA destilado es una aproximación del adaptador RAW: omite partículas y routers y puede generar respuestas diferentes o perder parte del comportamiento original.
- La composición de varios sliders no garantiza preservar las respuestas individuales de cada uno.
- El banco de partículas no tiene significados asignados (no hay partículas "sleepy" o "funny" etiquetadas); el comportamiento emerge del entrenamiento conjunto del banco y las redes.
- Riesgo de alucinación: inherente al modelo base; el adaptador no lo mitiga y puede alterar el estilo sin mejorar la veracidad.
- Sesgos conocidos: no documentados en la información disponible; al modificar el estilo, el adaptador podría amplificar sesgos estilísticos del modelo base.
- Licencia MIT: permite uso comercial, pero al requerir el modelo base, las condiciones de este último también aplican y no se detallan en la información disponible.
- El repositorio registra 0 descargas y 0 likes, lo que sugiere escasa validación por parte de la comunidad; conviene tratarlo como material experimental.
- No se documentan limitaciones de longitud de contexto específicas del adaptador, pero el contexto efectivo queda acotado por el modelo base (no disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ntc-ai/glimmer-particle-sliders
- Space con ejemplos interactivos OFF/ON: https://huggingface.co/spaces/ntc-ai/glimmer-particle-sliders
- Repositorio fuente y sampler nativo: https://github.com/HyperGAN/meta-glimmer-particle-slider
- Guía de carga de adaptadores (FULL-CATALOG-QUICKSTART.md): https://huggingface.co/ntc-ai/glimmer-particle-sliders/blob/main/FULL-CATALOG-QUICKSTART.md
- Documentación sobre el contenido de los pesos de partículas (PARTICLE-WEIGHTS.md): https://huggingface.co/ntc-ai/glimmer-particle-sliders/blob/main/PARTICLE-WEIGHTS.md
- Catálogo legible por máquina (catalog.json): https://huggingface.co/ntc-ai/glimmer-particle-sliders/blob/main/catalog.json
- Hashes y fidelidad de los LoRA (loras/manifest.json): https://huggingface.co/ntc-ai/glimmer-particle-sliders/blob/main/loras/manifest.json
