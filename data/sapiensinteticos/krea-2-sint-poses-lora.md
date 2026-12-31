# Sapiensinteticos/Krea-2-Sint-Poses-LoRA

## Resumen

Krea 2 Sint Poses es una colección de adaptadores LoRA publicada por Sapiensinteticos para el modelo de difusion texto-a-imagen Krea 2 Turbo (krea/Krea-2-Turbo). Cada archivo LoRA ensena al modelo base una unica postura corporal dificil (estiramiento lateral sentado, aterrizaje de heroe con rodilla en el suelo y tumbado boca abajo con la barbilla en las manos) mediante una palabra disparadora especifica.

Krea 2 Turbo genera casi cualquier escena descrita por prompt, pero tiende a deformar la anatomia cuando se le piden poses corporales complejas. Este adaptador separa personaje, ropa, estilo y escenario (que siguen definiendose en el prompt) de la postura corporal, que queda fijada por el LoRA. El resultado es una solucion modular y ligera (218 MB por archivo en safetensors) frente a un ajuste completo del modelo.

El repositorio tiene 2374 descargas y 4 likes en el momento de la consulta, se publico el 5 de diciembre de 2026 y se actualizo el 28 de diciembre de 2026. Es relevante para creadores de imagenes que necesiten poses controladas sin reentrenar un checkpoint completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base de difusion (Krea 2 Turbo); arquitectura interna del modelo base no disponible |
| Parametros totales | No disponible (tres archivos LoRA de 218 MB cada uno) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el prompt es en ingles en todos los ejemplos) |
| Licencia | sint-fyi-model-license (licencia personalizada, etiquetada en Hugging Face como "other") |
| Formato de pesos | safetensors (compatible con diffusers y ComfyUI) |

## Arquitectura y entrenamiento

El repositorio contiene tres archivos LoRA en formato safetensors de 218 MB cada uno, pensados para cargarse sobre el modelo base Krea 2 Turbo. Los archivos son:

- `krea-2-sint-poses_straddle-stretch-krea-2.safetensors` (variante Straddle Stretch, disparador `sintpose_alongamento`): sentado con las piernas extendidas y abiertas, inclinado lateralmente sobre una pierna.
- `krea-2-sint-poses_hero-landing-krea-2.safetensors` (variante Hero Landing, disparador `sintpose_pouso`): una rodilla en el suelo, un puno apoyado y el otro brazo hacia atras.
- `krea-2-sint-poses_prone-chin-rest-krea-2.safetensors` (variante Prone Chin Rest, disparador `sintpose_debrucos`): tumbado boca abajo, barbilla en ambas manos y espinillas levantadas.

No se documenta en la informacion disponible el metodo de entrenamiento (tipo de dataset, numero de pasos, learning rate, resolucion de entrenamiento ni si se uso regularizacion). El material de referencia indica que la intencion es que el LoRA aporte unicamente la postura, sin imponer rasgos del personaje ni del escenario.

Configuracion de inferencia recomendada por el autor: Krea 2 Turbo, 10 pasos, CFG 1, sampler euler / simple, fuerza del LoRA 1.0, resolucion 1536 x 1024 (horizontal para poses amplias, vertical tambien funciona), una persona por imagen, y colocar la palabra disparadora al inicio del prompt para despues anadir personaje y escena. Se advierte de no repetir palabras de postura en el prompt, ya que compiten con el disparador.

## Capacidades

- Generacion de imagenes texto-a-imagen (pipeline text-to-image) con Krea 2 Turbo como modelo base.
- Control de una postura corporal especifica por variante de LoRA, activada con una palabra disparadora (`sintpose_alongamento`, `sintpose_pouso`, `sintpose_debrucos`).
- Estilos de acabado multiples segun el material de referencia: fotografico, anime, 3D y comic.
- Independencia de personaje: el prompt controla cuerpo, cara, ropa, estilo y escenario.
- Compatibilidad con diffusers (biblioteca declarada) y con ComfyUI (según instrucciones del autor).
- Funcionamiento con 10 pasos de inferencia y CFG 1, típico de distilacion tipo turbo.
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso, vision, audio, modo de pensamiento o capacidades multilingues (no aplican a un adaptador de difusion).

## Casos de uso

- Ilustracion de personajes con poses complejas: usar `sintpose_pouso` para escenas de aterrizaje de heroe en portadas de comic o carteles, donde el modelo base suele fallar la anatomia de extremidades.
- Fotografia y render generativo para publicidad: `sintpose_debrucos` con prompt fotografico y escenario de estudio para imagenes editoriales de ropa o productos con modelo tumbado.
- Contenido de bienestar y yoga: `sintpose_alongamento` con prompts de fotografia y lugares (estudio de baile, salon iluminado) para material grafico de rutinas de estiramiento.
- Narrativa visual y storyboards: mantener una misma pose de accion (hero landing) con diferentes personajes y localizaciones cambiando solo el prompt, util para planos consecutivos de una secuencia.
- Produccion de arte de fantasia y videojuegos: generar bocetos de PNJ (vikingos, elfos, orcos) en poses especificas para fichas de personaje y concept art.
- Prototipado rapido en ComfyUI: cargar el LoRA en `models/loras` sobre un flujo de Krea 2 Turbo con 10 pasos y CFG 1 para iterar sobre variaciones de personaje sin reentrenar.
- Generacion de imagenes para fichas de rol o novelas ligeras: combinar el disparador con estilos anime o comic para ilustraciones de una sola persona por imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; depende del modelo base Krea 2 Turbo, cuyo tamano no aparece en la informacion suministrada.
- Peso del adaptador: 218 MB por archivo LoRA, carga ligera adicional sobre el modelo base.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: diffusers (biblioteca declarada), ComfyUI (instrucciones del autor), generacion en linea mediante la pagina de Civitai y la receta en AItag Connect.
- Latencia y throughput estimados: no disponibles; el autor recomienda 10 pasos de inferencia con CFG 1, lo que reduce el coste por imagen.

## Comparativa con modelos similares

No disponible. La informacion suministrada no incluye datos de otros adaptadores LoRA de poses comparables ni resultados de rendimiento de modelos de la misma categoria.

## Limitaciones y advertencias

- Una persona por imagen: el autor indica explicitly que el LoRA esta pensado para imagenes con un solo sujeto; no hay informacion sobre comportamiento con multiples personas.
- Cada archivo cubre una unica pose; no existe una version combinada en la informacion disponible.
- Las palabras de postura escritas en el prompt compiten con el disparador y empeoran el resultado, segun el autor.
- Fuerza del LoRA recomendada fija en 1.0; no se documenta el efecto de otros valores.
- Alcance de estilos: el material cita foto, anime, 3D y comic, pero no hay evaluacion objetiva de fidelidad en cada estilo.
- Licencia personalizada (sint-fyi-model-license): no se detallan las condiciones de uso comercial en la informacion suministrada; debe consultarse `LICENSE.md` y la licencia del modelo base Krea 2 Turbo antes de produccion.
- Riesgo de alucinacion anatomica no cuantificado: aunque el LoRA reduce los errores de postura, siguen siendo posibles deformaciones de manos y extremidades.
- No hay datos sobre sesgos ni sobre soporte de idiomas en prompts; todos los ejemplos publicados estan en ingles.
- Origen de la columna vertebral: el repositorio declara `base_model_relation: adapter`, por lo que el LoRA no funciona de forma autonoma sin Krea 2 Turbo.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Poses-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Pagina en Civitai: https://civitai.com/models/3069226
- Receta en AItag Connect: https://www.aitag.app/connect/krea-2-sint-poses
- Licencia: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Poses-LoRA/blob/main/LICENSE.md
