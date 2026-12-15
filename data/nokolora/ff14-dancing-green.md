# nokolora/ff14-dancing-green

## Resumen

`nokolora/ff14-dancing-green` es un conjunto de adaptadores LoRA para generacion de imagenes (text-to-image) publicado por el usuario nokolora en Hugging Face. Su proposito es reproducir al personaje Eheeya, tambien conocido por su nombre de ring "Dancing Green", un personaje de Final Fantasy XIV, sobre el modelo base `circlestone-labs/Anima`. Se distribuye bajo licencia CC0-1.0 y la libreria diffusers.

El repositorio incluye tres variantes del LoRA: `ff14-eheeya-default` (entrenada con el atuendo por defecto del personaje), `ff14-eheeya-face` (entrenada solo con los rasgos faciales) y `ff14-eheeya-frog` (experimental, orientada a recordar al personaje en su forma de monstruo jefe). El peso del repositorio es de aproximadamente 0,1 GB, lo que es coherente con adaptadores LoRA de bajo rango.

Es relevante para la comunidad de generacion de imagenes anime que trabaja con el ecosistema Anima y para quienes producen fan art de Final Fantasy XIV. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador especializado de un personaje concreto, con un uso muy acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; modelo base `circlestone-labs/Anima` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | cc0-1.0 |
| Formato de pesos | safetensors (libreria diffusers, template `diffusion-lora`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, es decir, una matriz de bajo rango que se inyecta en las capas del modelo base de difusion `circlestone-labs/Anima` (familia Anima v1.0). No se dispone de informacion sobre el rango del LoRA, las capas objetivo, el numero de pasos de entrenamiento, el dataset utilizado ni si se aplicaron tecnicas de regularizacion o DreamBooth. La model card solo indica que se recomienda usar un checkpoint de la misma familia que Anima v1.0 y que el autor prueba principalmente con Turbo.

El entrenamiento se organiza en tres variantes con propositos distintos: la version por defecto captura el atuendo completo (gafas de sol rosadas, chaqueta morada, pantalones blancos y accesorios), la version "face" captura solo los rasgos faciales, y la version "frog" es experimental y busca representar al personaje como monstruo jefe. El autor advierte que la fidelidad de los accesorios de pelo es inferior a la del modelo "sugar" y que la proporcion corporal tiende a ser demasiado alargada.

## Capacidades

- Generacion de imagenes text-to-image de un personaje concreto de Final Fantasy XIV (Eheeya / Dancing Green) mediante el token disparador `Eheeya (ff14)`.
- Tres variantes especializadas: atuendo por defecto, solo rostro y forma de monstruo jefe (experimental).
- Compatibilidad con prompts negativos estandar del ecosistema anime (worst quality, low quality, score_1, blurry, jpeg artifacts, etc.).
- Generacion de imagenes con fondo simple o blanco, poses y expresiones variadas segun el prompt.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de modelos de lenguaje: es un modelo de difusion.
- No dispone de modo de pensamiento ni capacidades de vision o audio.

## Casos de uso

- Fan art de Final Fantasy XIV: generar ilustraciones del personaje Eheeya con su atuendo caracteristico usando el token disparador y la variante `default`, adecuada para publicar en redes sociales y comunidades de ilustracion.
- Retratos y avatares: la variante `face` permite generar primeros planos del personaje especificando el atuendo en el prompt, util para avatares o fichas de personaje.
- Ilustraciones de cuerpo completo: combinando la variante `default` con indicaciones como pantalones blancos con flecos y tacones, el autor sugiere que se obtienen mejores resultados de cuerpo entero.
- Contenido tematico de monstruo jefe: la variante `frog` permite explorar representaciones experimentales del personaje como enemigo, aunque el propio autor la califica de broma.
- Integracion en pipelines de diffusers: al ser un LoRA en formato diffusers, puede cargarse en flujos de generacion por lotes para producir variaciones de un mismo personaje de forma consistente.
- Prototipado de personajes para proyectos derivados: sirve como base para quien quiera entrenar variantes propias o combinar el LoRA con otros adaptadores del mismo modelo base Anima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un LoRA sobre un modelo de difusion, los requisitos vienen determinados por el modelo base Anima, no por el adaptador (0,1 GB).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del checkpoint Anima utilizado.
- Opciones de despliegue: libreria diffusers (formato nativo del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nokolora/ff14-dancing-green | LoRA sobre Anima | no disponible | no aplica | cc0-1.0 | Hugging Face |
| Modelo "sugar" (mencionado por el autor) | LoRA de personaje comparable | no disponible | no aplica | no disponible | no disponible |
| circlestone-labs/Anima (modelo base) | Modelo de difusion text-to-image | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la unica referencia del autor es que la reproduccion de accesorios de pelo es inferior a la del modelo "sugar".

## Limitaciones y advertencias

- Modelo especializado en un unico personaje: no es util para generacion de imagenes generica fuera de ese dominio.
- El autor advierte que la calidad puede ser baja al no estar acostumbrado a crear contenido masculino.
- La reproduccion de accesorios de pelo es inferior a la del modelo "sugar" y la proporcion corporal tiende a ser demasiado alargada.
- La variante `frog` es altamente experimental y el autor recomienda tratarla como una broma; no hay planes de una version final.
- Requiere usar un checkpoint de la familia Anima v1.0; no se garantiza compatibilidad con otros modelos base.
- La model card pide etiquetar el contenido R-18 y el contenido generado por IA al publicarlo.
- Riesgo de sesgos y alucinaciones visuales no evaluado en la informacion disponible.
- Licencia CC0-1.0: sin restricciones legales de uso comercial, aunque la model card solicita usar el modelo para fan art de Final Fantasy XIV y respetar las condiciones de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nokolora/ff14-dancing-green
- Archivos del modelo: https://huggingface.co/nokolora/ff14-dancing-green/tree/main
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Ko-fi del autor: https://ko-fi.com/nokolora
