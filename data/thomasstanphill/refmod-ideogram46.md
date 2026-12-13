# thomasstanphill/RefMod-Ideogram46

## Resumen

RefMod-Ideogram46 es una extensión para ComfyUI desarrollada por el usuario thomasstanphill que empaqueta varias imágenes de referencia de un mismo sujeto en un único archivo `.safetensors` reutilizable, para usarlo con el modelo de generación de imágenes Ideogram 4.6. No entrena ningún modelo: las imágenes se almacenan tal cual y se entregan al modelo como referencias en el momento de la inferencia. El objetivo es simplificar el flujo de trabajo cuando se quiere mantener la identidad de un personaje a lo largo de varias generaciones sin recargar manualmente las mismas fotos en cada sesión.

El proyecto es un work in progress (WIP) que el autor describe como funcional aunque dependiente de la forma del rostro del sujeto. Aporta dos cosas sobre el setup por defecto de Ideogram 4.6 en ComfyUI: no utiliza Magic Prompt (el prompt del usuario se pasa tal cual) y persiste las referencias en un solo fichero, en lugar de depender de nodos de imagen individuales. Incluye además un script `pack.py` para generar esos ficheros fuera de ComfyUI.

No se trata de un modelo de IA en sentido estricto, sino de una herramienta de orquestación y empaquetado alrededor de Ideogram 4.6 y sus componentes asociados (modelo de difusión, text encoder Qwen3-VL 8B y VAE de Flux 2). Por tanto, sus capacidades reales de generación dependen enteramente de los modelos subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta de empaquetado de referencias para ComfyUI); el modelo subyacente es Ideogram 4.6 (difusión) |
| Parametros totales | No disponible (no es un modelo entrenado; el repo pesa 0.0 GB) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica al proyecto; los modelos referenciados usan int8 (archivos `int8_convrot.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Unlicense (los modelos subyacentes tienen sus propias licencias) |
| Formato de pesos | `.safetensors` para los ficheros `.refmod.safetensors`; workflow en JSON; script Python (`pack.py`) |

## Arquitectura y entrenamiento

El proyecto no entrena nada. Su función es serializar un conjunto de imágenes de referencia (típicamente entre 4 y 6 fotos del mismo sujeto desde ángulos distintos) junto con un texto descriptivo de los rasgos invariables (`look`) en un archivo `.safetensors`. Ese archivo se carga después en el flujo de ComfyUI y se inyecta en el pipeline de Ideogram 4.6 como referencias visuales. Técnicamente es un contenedor de datos más un nodo personalizado de ComfyUI, no una red neuronal.

El pipeline subyacente que requiere el proyecto incluye tres modelos: `ideogram_4.6_int8_convrot.safetensors` (modelo de difusión), `qwen3vl_8b_int8_convrot.safetensors` (text encoder basado en Qwen3-VL de 8B parámetros) y `flux2-vae.safetensors` (VAE). La instalación exige una versión de ComfyUI que incluya los nodos de Ideogram 4. El nodo permite activar o desactivar slots de imagen individuales (Ctrl+B), guardar los ficheros en `ComfyUI/models/ideogram_refmods` y, opcionalmente, anteponer una frase de contexto al prompt (`add_subject_sentence`) que indica al modelo que las imágenes son el mismo sujeto desde distintos ángulos.

## Capacidades

- Generación de imágenes condicionada por referencias de identidad (rostro, peinado, colores) mediante Ideogram 4.6.
- Empaquetado persistente de múltiples imágenes de referencia en un único `.safetensors` reutilizable.
- Separación explícita entre rasgos invariables (`look`) y descripción de la escena nueva (`prompt`).
- Soporte de entre 4 y 6 imágenes de referencia por sujeto, con slots activables individualmente.
- Modo sin ComfyUI mediante el script `pack.py` para generar ficheros RefMod desde línea de comandos.
- Control del prompt sin Magic Prompt: el texto del usuario se pasa literalmente al modelo.
- Frase de contexto opcional que describe las imágenes como vistas del mismo sujeto antes del prompt de escena.
- No incluye tool calling, razonamiento multi-paso ni capacidades de audio o vídeo; su alcance es la generación de imagen con consistencia de personaje.

## Casos de uso

- Consistencia de personaje en cómic o storyboard: guardar una vez las fotos de referencia del protagonista y reutilizar el `.refmod.safetensors` en cada viñeta, cambiando solo el `prompt` de escena (ángulo, acción, vestuario, iluminación).
- Ilustración editorial seriada: mantener el mismo sujeto reconocible a lo largo de varias piezas (por ejemplo, una columna con personaje fijo) sin recargar manualmente las referencias en cada sesión de ComfyUI.
- Prototipado de avatares o personajes de marca: empaquetar fotos de un modelo o mascota corporativa y generar variaciones controladas de pose y entorno para presentaciones.
- Generación de retratos contextuales: producir la misma persona en escenarios distintos (subterráneo, taxi nocturno, muelle con viento) manteniendo rasgos faciales, tal como muestran los ejemplos del autor.
- Flujos por lotes fuera de ComfyUI: usar `pack.py` para crear ficheros RefMod de forma programática y alimentar un pipeline automatizado de generación de imágenes con identidad fija.
- Pruebas de concepto de consistencia facial: comparar cuántas imágenes de referencia (4 frente a 6) y qué ángulos producen mejores resultados antes de fijar un flujo de producción.
- Integración en estudios pequeños con ComfyUI: estandarizar la biblioteca de personajes del equipo en archivos `.refmod.safetensors` versionables y compartibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica cualitativamente que "funciona bastante bien, aunque depende de la forma del rostro" y que "unos cuantos ángulos funcionan mejor que un primer plano", sin métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende enteramente del pipeline de Ideogram 4.6 con text encoder Qwen3-VL 8B en int8 y VAE de Flux 2, no del proyecto RefMod en sí, que apenas añade almacenamiento de imágenes.
- GPU recomendadas: no disponibles en la información proporcionada; vienen determinadas por los requisitos de Ideogram 4.6 en ComfyUI.
- GPU de consumo: no confirmado; la viabilidad en tarjetas consumer depende de los modelos subyacentes, no de esta herramienta.
- Despliegue: ComfyUI con nodos de Ideogram 4 (requisito explícito); el script `pack.py` funciona como utilidad Python independiente para crear los ficheros.
- Almacenamiento: los `.refmod.safetensors` se guardan en `ComfyUI/models/ideogram_refmods`; el tamaño depende del número y resolución de las imágenes empaquetadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Función | Formato de salida | Requiere ComfyUI | Licencia |
|---|---|---|---|---|
| RefMod-Ideogram46 | Empaquetar referencias de identidad para Ideogram 4.6 | `.refmod.safetensors` | Sí (o `pack.py`) | Unlicense |
| Setup por defecto de Ideogram 4.6 en ComfyUI | Referencias mediante nodos de imagen + Magic Prompt | Nodos de imagen en el workflow | Sí | Según ComfyUI e Ideogram |
| IP-Adapter (familia) | Inyección de referencias visuales en modelos de difusión | Pesos de adaptador | No necesariamente | Variable según versión |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Proyecto en estado work in progress: el propio autor advierte que la calidad depende de la forma del rostro del sujeto.
- No entrena nada: la consistencia depende por completo de la capacidad de Ideogram 4.6 para usar las imágenes de referencia; no hay adaptación al sujeto.
- Una sola imagen de referencia tiende a "pegarse" en el resultado; se recomiendan varios ángulos.
- Requiere una instalación de ComfyUI con los nodos de Ideogram 4 y los tres modelos concretos indicados; versiones distintas pueden romper el workflow.
- Sin Magic Prompt: el prompt no se expande automáticamente, por lo que la calidad depende de la precisión del texto del usuario.
- El repo pesa 0.0 GB y no tiene descargas ni likes registrados; no hay evidencia de uso en producción ni comunidad que lo respalde.
- Licencia Unlicense para el código, pero los modelos subyacentes (Ideogram 4.6, Qwen3-VL, Flux 2 VAE) tienen sus propias licencias que el usuario debe verificar antes de un uso comercial.
- No hay información sobre sesgos, idiomas soportados ni evaluación de alucinación visual; aplican los sesgos y limitaciones de Ideogram 4.6.
- El uso de fotos de personas reales como referencias plantea cuestiones de consentimiento y derechos de imagen que la licencia Unlicense no resuelve.

## Enlaces

- Hugging Face: https://huggingface.co/thomasstanphill/RefMod-Ideogram46
- Repositorio de ComfyUI (requisito de instalación): https://github.com/comfyanonymous/ComfyUI
- No se han encontrado en la información disponible otros enlaces a papers, blogs, demos o repositorios adicionales.
