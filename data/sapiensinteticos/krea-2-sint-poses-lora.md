# Sapiensinteticos/Krea-2-Sint-Poses-LoRA

## Resumen

Krea-2-Sint-Poses-LoRA es un adaptador LoRA para el modelo de difusion texto-a-imagen Krea-2-Turbo, desarrollado por el usuario Sapiensinteticos bajo la marca Sint (sint-fyi). Su proposito es acotado y concreto: forzar al modelo base a generar cuerpos humanos en tres poses dificiles que Krea 2 tiende a dibujar mal cuando se describen solo con palabras. Cada pose se empaqueta como una version independiente del LoRA, con su propio archivo y su propia palabra de activacion.

El adaptador no anade personajes, estilos ni escenarios: segun el autor, aporta unicamente la pose y deja al prompt del usuario el control del cuerpo, la cara, la ropa, el acabado y el lugar. Se distribuye en tres archivos safetensors de 218 MB cada uno, uno por pose, con un peso total de repositorio de aproximadamente 0,7 GB. La libreria de referencia es diffusers y la etiqueta de pipeline es text-to-image.

Es relevante para flujos de trabajo de generacion de imagenes que necesitan control postural preciso sin recurrir a ControlNet o a referencias de esqueleto, especialmente en produccion de ilustracion, comic, fotografia sintetica y contenido para redes. La licencia es propia (sint-fyi-model-license) y el modelo base es Krea-2-Turbo, por lo que hereda sus requisitos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen; no disponible el detalle interno del modelo base |
| Parametros totales | no disponible (adaptador LoRA; el repositorio ocupa 0,7 GB en tres archivos de 218 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); no disponible el limite de tokens de prompt del modelo base |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors y se aplica sobre el modelo base en la precision que este use |
| Idiomas soportados | no disponible; los prompts de ejemplo estan en ingles |
| Licencia | sint-fyi-model-license (license_name: sint-fyi-model-license, license_link: LICENSE.md) |
| Formato de pesos | safetensors (compatible con diffusers y ComfyUI) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA pensado para cargarse sobre Krea-2-Turbo, un modelo de difusion texto-a-imagen. No se dispone de informacion sobre el rango del adaptador, las capas objetivo, el numero de pasos de entrenamiento, el dataset utilizado ni la composicion de las imagenes de entrenamiento. La model card no documenta el proceso de entrenamiento mas alla de la relacion base_model_relation: adapter.

La innovacion practica no esta en la arquitectura sino en la organizacion del producto: cada pose dificil se aisla en un LoRA independiente y se activa con una unica palabra de disparo, de modo que el usuario no tiene que describir la postura en el prompt. El autor advierte explicitamente que las palabras de pose en el prompt compiten con el disparador y empeoran el resultado, lo que sugiere un entrenamiento centrado en la asociacion directa entre el token de activacion y la postura.

## Capacidades

- Generacion texto-a-imagen con control postural forzado mediante tres disparadores: `sintpose_debrucos` (tumbado boca abajo, menton en ambas manos, espinillas levantadas), `sintpose_pouso` (aterrizaje de superheroe: una rodilla en el suelo, un puno apoyado, el otro brazo echado atras) y `sintpose_alongamento` (estiramiento sentado con piernas rectas y abiertas, tronco plegado lateralmente sobre una pierna).
- Preservacion de los atributos definidos por el usuario: cuerpo, rostro, vestuario, acabado y escenario se controlan desde el prompt, no desde el LoRA.
- Compatibilidad con acabados fotografico, anime, 3D y comic, segun los ejemplos de la model card.
- Integracion con ComfyUI (carpeta `models/loras`) y con la libreria diffusers.
- Generacion online sin instalacion a traves de la pagina de Civitai del autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o video: es un modelo generativo de imagen.
- Restriccion funcional: una persona por imagen.

## Casos de uso

- Ilustracion de comics y novelas graficas: el disparador `sintpose_pouso` permite generar de forma consistente la pose de aterrizaje de superheroe en distintas viñetas sin redibujar la postura a mano, manteniendo el mismo personaje mediante el prompt.
- Fotografia sintetica de producto y estilo de vida: `sintpose_alongamento` sirve para escenas de yoga y estiramiento en estudios o exteriores, donde el modelo base suele fallar la geometria de las piernas y el tronco.
- Contenido para redes sociales y avatares: `sintpose_debrucos` genera retratos tumbados boca abajo con el menton apoyado, una postura habitual en fotografia de moda y lifestyle que los modelos de difusion tienden a romper.
- Previsualizacion de personajes en videojuegos: el LoRA fija la pose y el prompt define la raza, la armadura y el entorno, lo que permite iterar variantes de un mismo personaje (vikingo, orco, elfo) en la misma postura para comparar diseños.
- Direccion de arte y moodboards: con 10 pasos, CFG 1 y resolucion 1536x1024, el coste por iteracion es bajo y permite generar hojas de poses de referencia para equipos de ilustracion.
- Generacion de assets para animacion y storyboard: las tres poses cubren momentos dramaticos y de reposo que se pueden reutilizar como plantillas base antes de un retoque manual.
- Creacion de contenido para comunidades de Civitai y ComfyUI: el flujo de instalacion es inmediato (copiar el safetensors a `models/loras`), lo que facilita su uso en pipelines existentes de generacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas de calidad, similitud de pose ni comparaciones numericas con otros adaptadores.

## Requisitos de hardware

- El adaptador pesa 218 MB por archivo (0,7 GB el repositorio completo), pero requiere cargar el modelo base Krea-2-Turbo, cuyo tamaño y requisitos de VRAM no se detallan en la informacion disponible.
- No se dispone de la VRAM estimada para inferencia del modelo base ni de la lista de GPU recomendadas (A100, H100, RTX 4090 u otras).
- No se dispone de confirmacion sobre si el conjunto base mas LoRA cabe en GPU de consumo; el dato no aparece en la model card.
- Opciones de despliegue documentadas: ComfyUI (copiar el archivo a `models/loras` y cargarlo sobre Krea 2) y la libreria diffusers. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de imagen.
- Ajustes de inferencia recomendados por el autor: Krea 2 Turbo, 10 pasos, CFG 1, sampler euler / simple, fuerza del LoRA 1.0 y resolucion 1536x1024 en horizontal (el vertical tambien funciona).
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de informacion sobre adaptadores LoRA comparables para Krea-2-Turbo ni de datos de rendimiento de alternativas. La model card no incluye comparaciones con otros modelos. Los datos de parametros, contexto y rendimiento de los competidores no estan disponibles en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Sint-Poses-LoRA | no disponible (LoRA de 218 MB por pose) | no aplica | no disponible | sint-fyi-model-license | Hugging Face y Civitai |
| Krea-2-Turbo (modelo base) | no disponible | no aplica | no disponible | no disponible | Hugging Face (krea/Krea-2-Turbo) |
| Alternativas LoRA de pose | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador solo funciona sobre Krea-2-Turbo; no es un modelo autonomo y no puede usarse sin el base.
- Una persona por imagen: las escenas con varias figuras no estan soportadas segun el autor.
- Incluir palabras de pose en el prompt compite con el disparador y degrada el resultado; hay que dejar la postura fuera del texto.
- La fuerza recomendada es 1.0; no se documenta el comportamiento con otros valores.
- No se documentan sesgos demograficos, culturales o de representacion del dataset de entrenamiento.
- Riesgo de alucinacion visual: al ser un modelo generativo de imagen, puede producir anatomia incorrecta, manos deformes o artefactos, especialmente fuera de las resoluciones y ajustes recomendados.
- La licencia sint-fyi-model-license es propia y remite a LICENSE.md; no se detallan en la informacion disponible las restricciones concretas para uso comercial, por lo que debe revisarse el archivo de licencia antes de un despliegue en produccion.
- El modelo base Krea-2-Turbo puede imponer sus propias restricciones de uso que se heredan al aplicar el adaptador.
- No hay informacion sobre idiomas soportados en los prompts; los ejemplos estan en ingles.
- El repositorio tiene pocas descargas (192) y un solo like en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Poses-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Pagina de Civitai (generacion online y recetas): https://civitai.com/models/3069226
- Licencia: LICENSE.md en el repositorio de Hugging Face
