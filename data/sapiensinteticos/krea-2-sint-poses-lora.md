# Sapiensinteticos/Krea-2-Sint-Poses-LoRA

## Resumen

Krea 2 Sint Poses es una colección de adaptadores LoRA para el modelo de difusión texto-a-imagen Krea 2 Turbo, desarrollada por Sapiensinteticos. Cada LoRA inyecta una pose corporal concreta y difícil de generar mediante prompt de texto: tumbado boca abajo con la barbilla apoyada en las manos y las espinillas levantadas, aterrizaje de superhéroe con una rodilla en el suelo y un puño apoyado, y estiramiento sentado con las piernas abiertas y el torso plegado lateralmente sobre una pierna. El modelo base tiende a deformar la anatomía cuando se le describe verbalmente estas posturas; el LoRA las reproduce de forma consistente dejando intactos el personaje, la ropa, el estilo y el escenario definidos en el prompt.

El repositorio contiene tres ficheros safetensors de 218 MB cada uno, uno por pose, cada uno con su propia palabra de activación (`sintpose_debrucos`, `sintpose_pouso`, `sintpose_alongamento`). Se distribuye bajo la licencia propietaria sint-fyi-model-license y está pensado para su uso con diffusers, ComfyUI o la interfaz web de Civitai. Es relevante para flujos de trabajo de ilustración, cómic, fotografía sintética y generación de personajes donde la corrección postural es un cuello de botella recurrente.

La ficha se centra en la naturaleza de adaptador del modelo: no es un modelo base autónomo, sino un complemento que requiere Krea 2 Turbo para funcionar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión texto-a-imagen Krea 2 Turbo |
| Parámetros totales | no disponible (el rango y las dimensiones del adaptador no se detallan; cada fichero pesa 218 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (los prompts de ejemplo están en inglés) |
| Licencia | sint-fyi-model-license (propietaria, fichero LICENSE.md en el repo) |
| Formato de pesos | safetensors |
| Modelo base | krea/Krea-2-Turbo |
| Pipeline | text-to-image |
| Tamaño del repositorio | 0,7 GB |
| Palabras de activación | `sintpose_debrucos`, `sintpose_pouso`, `sintpose_alongamento` |
| Fuerza recomendada | 1.0 |
| Pasos recomendados | 10 |
| CFG recomendado | 1 |
| Sampler recomendado | euler / simple |
| Resolución recomendada | 1536 x 1024 (paisaje) o retrato |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (Low-Rank Adaptation) aplicado sobre Krea 2 Turbo, un modelo de difusión texto-a-imagen. Cada fichero corresponde a una pose entrenada de forma independiente, con una palabra de activación única que la invoca. El adaptador modifica los pesos del modelo base mediante matrices de bajo rango, de modo que no altera la arquitectura subyacente ni requiere un modelo distinto: se carga sobre Krea 2 Turbo en ComfyUI (`models/loras`) o mediante diffusers.

La información disponible no detalla el número de imágenes de entrenamiento, la composición del dataset, el número de pasos de entrenamiento ni si se aplicaron técnicas de regularización o aumento de datos. Tampoco se especifica el rango del adaptador ni la estrategia de entrenamiento (por ejemplo, DreamBooth o fine-tuning de atención). La model card indica que el LoRA "aporta la pose y nada más": el personaje, la cara, la ropa, el acabado y el escenario provienen del prompt del usuario, lo que sugiere un entrenamiento orientado a aislar la variable postural del resto de atributos visuales.

## Capacidades

- Generación de imágenes con una pose corporal específica y anatómicamente difícil de describir por texto, controlada mediante una palabra de activación.
- Tres poses distintas, una por fichero y por versión: `sintpose_debrucos` (tumbado boca abajo, barbilla en ambas manos, espinillas levantadas), `sintpose_pouso` (aterrizaje de héroe: una rodilla en el suelo, un puño apoyado, el otro brazo echado atrás) y `sintpose_alongamento` (estiramiento sentado, piernas rectas y abiertas, torso plegado lateralmente sobre una pierna).
- Preservación del personaje y del escenario definidos en el prompt: el adaptador no impone identidad, vestuario ni entorno.
- Compatibilidad con múltiples acabados visuales: fotografía, anime, 3D y cómic.
- Funcionamiento con una sola persona por imagen.
- Integración con ComfyUI y con la generación online en Civitai; compatible con diffusers.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo: es exclusivamente un adaptador de imagen.

## Casos de uso

- Ilustración de cómic y novela gráfica: para escenas de aterrizaje de superhéroes o personajes en posturas de acción, el LoRA `sintpose_pouso` garantiza la pose de rodilla en tierra y puño apoyado sin necesidad de retocar la anatomía a mano, manteniendo el diseño del personaje y el estilo de entintado definidos en el prompt.
- Fotografía sintética de personajes en exteriores: un LoRA como `sintpose_debrucos` permite generar retratos editoriales de personas tumbadas boca abajo en un entorno natural (playa, pradera) con una postura creíble, útil para bancos de imágenes o maquetas de campaña.
- Diseño de personajes para videojuegos y animación: los artistas pueden iterar sobre un mismo personaje en las tres poses para estudiar silueta y proporciones, ya que el adaptador aísla la postura del resto de atributos.
- Contenido para redes sociales y moda: generar figuras en estiramiento (`sintpose_alongamento`) para ilustrar rutinas de yoga o fitness, con control del vestuario y del entorno (estudio, gimnasio, salón).
- Prototipado rápido en estudios de ilustración: sustituir referencias fotográficas de poses difíciles por generaciones controladas, reduciendo el tiempo de búsqueda de referencias y de corrección anatómica.
- Pruebas de concepto para storyboards: combinar las tres poses en una secuencia narrativa (aterrizaje, estiramiento, descanso) manteniendo coherencia de personaje y escenario entre viñetas.
- Docencia y demostración de técnicas de difusión: como ejemplo práctico de cómo un LoRA de bajo rango puede especializar un modelo base en una tarea concreta sin reentrenarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, precisión postural) ni comparaciones numéricas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Al ser un adaptador LoRA de 218 MB por fichero, el requisito dominante es el del modelo base Krea 2 Turbo, no el del adaptador; el LoRA añade una sobrecarga mínima de memoria.
- GPU recomendadas: no disponibles en la información proporcionada. Al tratarse de un adaptador sobre un modelo de difusión, se aplican los requisitos del modelo base.
- ¿Cabe en GPU de consumo? No disponible; depende enteramente de Krea 2 Turbo.
- Opciones de despliegue: ComfyUI (copiar el fichero a `models/loras` y cargarlo sobre Krea 2), diffusers (librería indicada en el repo) y generación online en Civitai sin instalación.
- Latencia y throughput: no disponibles. La configuración recomendada es de 10 pasos, CFG 1 y sampler euler/simple, lo que sugiere un régimen de inferencia rápido típico de los modelos Turbo, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores LoRA comparables de poses para Krea 2 u otros modelos de difusión en la documentación proporcionada. Se indica "no disponible".

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Sint Poses | LoRA sobre Krea 2 Turbo | no disponible | no aplica | sint-fyi-model-license | Hugging Face, Civitai |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere Krea 2 Turbo para funcionar; no puede usarse por sí solo.
- Una persona por imagen: la model card restringe explícitamente el uso a figuras individuales.
- Conflicto con palabras de pose en el prompt: si se describen verbalmente posturas junto con la palabra de activación, el resultado se degrada; se recomienda omitir la descripción postural y dejar que el trigger la determine.
- Licencia propietaria (sint-fyi-model-license): es imprescindible revisar el fichero LICENSE.md antes de cualquier uso comercial, ya que las condiciones no se detallan en la información disponible.
- Riesgo de anatomía incorrecta fuera de la pose entrenada: el adaptador solo garantiza la pose concreta para la que fue entrenado; otras posturas quedan sujetas al comportamiento del modelo base.
- Sesgos conocidos: no se documentan en la model card; al heredar el comportamiento del modelo base, pueden persistir sesgos de representación de Krea 2 Turbo.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir artefactos anatómicos (manos, extremidades) fuera de la pose controlada.
- Idiomas: no se especifican; los ejemplos están en inglés y no hay confirmación de soporte multilingüe en los prompts.
- Sin métricas publicadas: no hay benchmarks que permitan evaluar cuantitativamente la fidelidad postural frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Poses-LoRA
- Página en Civitai (generación online y recetas): https://civitai.com/models/3069226
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia: LICENSE.md en el repositorio de Hugging Face
