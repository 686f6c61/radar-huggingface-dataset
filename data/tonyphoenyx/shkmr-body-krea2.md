# Tonyphoenyx/shkmr-body-krea2

## Resumen

`Tonyphoenyx/shkmr-body-krea2` es un adaptador LoRA de generación de imagen a partir de texto (text-to-image) entrenado sobre el modelo base `krea/Krea-2-Turbo`. Su función es incorporar el personaje Shikimori Miyako en plano de cuerpo completo mediante una palabra de activación (`shkmr_body`). El autor publica el adaptador como repositorio de 0,2 GB en la librería diffusers, con licencia MIT.

El modelo resuelve un problema muy acotado: fijar la identidad visual de un personaje concreto y su encuadre de cuerpo entero sin necesidad de describirlo cada vez en el prompt. Es relevante para creadores de contenido que quieran reproducir el personaje de forma consistente dentro de una pipeline de difusión compatible con LoRA, si bien el alcance es estrecho: no es un modelo fundacional, sino un parche de pesos que requiere el checkpoint base para inferir.

No hay información sobre arquitectura interna del adaptador, tamaño de parámetros, datos de entrenamiento ni evaluación. Se trata de un repositorio con nulo o muy bajo interés público (1 like, 0 descargas en el momento de la consulta) y recién creado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA de difusión (adaptador de bajo rango) sobre base `krea/Krea-2-Turbo` |
| Parámetros totales | No disponible (repo de 0,2 GB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (prompts en texto, idioma no especificado) |
| Licencia | MIT |
| Formato de pesos | No especificado; la tarjeta indica que se puede descargar desde la pestaña Files & versions y usa la librería `diffusers` |

## Arquitectura y entrenamiento

El repositorio es un adaptador LoRA etiquetado con la plantilla `template:diffusion-lora` y encadenado al modelo base `krea/Krea-2-Turbo` (`base_model:adapter`). No se incluye información sobre el rango del LoRA, el learning rate, el scheduler, los datasets empleados, el número de pasos ni la composición del conjunto de entrenamiento. Tampoco hay indicio de entrenamiento con técnicas como DPO o RLHF, algo que no aplica típicamente a LoRA de difusión.

La tarjeta únicamente indica el mecanismo de equilibrio de datos: la palabra de activación `shkmr_body`, que debe aparecer en el prompt para activar los pesos aprendidos. Cualquier opción técnica adicional (rank, alpha, target modules, texto de entrenamiento, imágenes reguladoras) es no disponible.

## Capacidades

- Generación de imágenes text-to-image usando el checkpoint base Krea-2-Turbo como soporte.
- Personalización de identidad y encuadre del personaje Shikimori Miyako en cuerpo completo mediante la palabra clave `shkmr_body`.
- Combinable con otros LoRA y con el prompt del modelo base, siempre que la pipeline sea compatible con adaptadores de diffusers.
- No se han documentado otras capacidades (edición, inpainting, control estructural, tool calling, multimodalidad, idioma, etc.).

## Casos de uso

- Generación de ilustraciones de personaje con encuadre de cuerpo entero: cargando el LoRA en diffusers con el modelo base `krea/Krea-2-Turbo` e incluyendo `shkmr_body` en el prompt se obtienen imágenes del personaje en plano completo sin repetir la descripción en cada generación.
- Consistencia de personaje en series de viñetas o storyboards: reutilizando la misma palabra de activación se reduce la variación de identidad entre prompts dentro de la misma sesión.
- Prototipado de fan artwork: pintores que necesitan una referencia rápida del personaje pueden generar variaciones antes de trabajar la versión final por medios tradicionales.
- Aportación a pipelines ComfyUI o AUTOMATIC1111 cuando el nodo de carga de LoRA y el modelo base estén disponibles; la etiqueta `diffusers` indica que también se puede usar con el cargador de adaptadores de esa librería.
- Fichas de personaje para proyectos de cómic: el LoRA aporta la base visual y el artista añade el vestuario o la pose con el prompt.
- Experimentación académica sobre adaptadores de bajo rango: donado a un benchmark de personalización, el repositorio sirve de ejemplo pequeño de LoRA text-to-image.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No disponible información concreta sobre VRAM, GPU recomendadas ni throughput.
- Como orientación indirecta del adaptador, el repo pesa 0,2 GB; el requisito dominante será el del checkpoint base `krea/Krea-2-Turbo`, del cual no se dispone de datos.
- No consta compatibilidad confirmada con vLLM, llama.cpp u Ollama; lo esperable para un LoRA de difusión con etiqueta `diffusers` es `diffusers`, ComfyUI o interfaces equivalentes que carguen adaptadores LoRA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Benchmark | Contexto / resolución |
|---|---|---|---|---|---|
| `Tonyphoenyx/shkmr-body-krea2` | LoRA text-to-image | krea/Krea-2-Turbo | MIT | No disponible | No disponible |
| Krea-2-Turbo | Checkpoint base | — | No disponible en la información | No disponible | No disponible |
| Otros LoRA de personaje sobre Krea-2 | LoRA | krea/Krea-2-Turbo | MIT (orientativo) | No disponible | No disponible |

No se dispone de resultados comparativos oficiales ni de modelos alternativos concretos con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere el checkpoint `krea/Krea-2-Turbo` para producir imágenes.
- No se ha documentado la calidad ni la fidelidad de la generación; el número de descargas y likes es muy bajo, por lo que no hay validación comunitaria.
- Sin información sobre datos de entrenamiento, sesgos, resolución preferente, rango del LoRA ni prompts negativos recomendados.
- Riesgo de sobreajuste o de deriva de identidad no evaluado; la única guía es usar `shkmr_body` como palabra de activación.
- La licencia MIT del adaptador no exime de verificar la licencia del modelo base (`krea/Krea-2-Turbo`) antes de uso comercial.
- Para producción no se puede asumir estabilidad: el repositorio no tiene evidencia de pruebas, ni versiones, ni mantenimiento; su uso debe considerarse experimental.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tonyphoenyx/shkmr-body-krea2
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Descarga de archivos: https://huggingface.co/Tonyphoenyx/shkmr-body-krea2/tree/main
