# Neural-Labs/cats-dogs-video

## Resumen

Animals & People Video (v3) es un adaptador LoRA para generación de vídeo corto mediante difusión, publicado por Neural-Labs bajo el identificador `Neural-Labs/cats-dogs-video`. No se trata de un modelo de lenguaje, sino de un módulo temporal de rango 16 que se aplica sobre la pila formada por el modelo de imagen epiCRealism (un fine-tune fotorrealista de Stable Diffusion 1.5) y el módulo de movimiento AnimateDiff-Lightning de ByteDance en su variante de 4 pasos.

El problema que aborda es la generación de clips realistas de 2 a 4 segundos a 384×256 y 16 fps a partir de una gramática cerrada de opciones: 26 sujetos (gatos, perros, animales salvajes, personas y objetos), 29 acciones y 13 fondos, con cámara opcional y texto libre adicional. Las combinaciones incoherentes se bloquean mediante un fichero `options.json`, lo que reduce el espacio de prompts y los fallos típicos de los modelos text-to-video abiertos.

Su relevancia radica en el método de ajuste: dos rondas de Diffusion-DPO con recompensas automáticas basadas en flujo óptico, CLIP de realismo y consistencia de identidad, ejecutadas íntegramente en CPU. El resultado declarado es un aumento del 66 % en movimiento respecto al modelo base y una reducción de clips prácticamente congelados del 25 % al 6 %, a costa de una ligera pérdida de realismo y algo más de parpadeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre difusión latente: SD 1.5 (epiCRealism) + AnimateDiff-Lightning 4-step + FreeNoise |
| Parametros totales | no disponible (LoRA de rango 16 sobre capas temporales; tamano del repo 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; clips de 2, 3 o 4 segundos a 16 fps |
| Tipos de cuantizacion | no disponible; el script admite `--precision` (bf16 probado) |
| Idiomas soportados | no disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | CreativeML OpenRAIL-M (heredada de los modelos base, con restricciones de uso) |
| Formato de pesos | safetensors (`lora_motion_v3.safetensors`; también `lora.safetensors` de la v1) |

## Arquitectura y entrenamiento

La generación combina tres piezas: epiCRealism como modelo de imagen base (Stable Diffusion 1.5 fotorrealista), AnimateDiff-Lightning en su checkpoint de 4 pasos como módulo de movimiento, y FreeNoise con ventanas deslizantes de 16 fotogramas para alargar los clips. Sobre los fotogramas generados se aplica interpolación por flujo óptico para pasar de 8 a 16 fps. El LoRA publicado actúa únicamente sobre las capas temporales (motion layers), con rango 16, y se distribuye a media intensidad "horneada" porque la versión a fuerza completa producía más movimiento pero peor realismo y más artefactos.

El ajuste se hizo con Diffusion-DPO en dos rondas sobre CPU. La v2 usó 256 clips de mascotas y objetos, cuatro semillas por prompt, puntuadas con una recompensa de flujo óptico penalizada por parpadeo y condicionada por CLIP a "un único sujeto correcto"; los pares enfrentaban el mejor y el peor clip de cada prompt, además de un clip en movimiento contra su copia congelada. La v3 partió de la v2 con 320 clips de cuatro segundos (40 % personas, 35 % animales salvajes, 25 % mascotas y objetos) y una recompensa que añadía movimiento sostenido en todo el clip, realismo CLIP (foto real frente a dibujo, render 3D o pintura) y consistencia de identidad, con pares adicionales de clip en movimiento contra el mismo clip congelado a mitad para evitar que el movimiento se agotase en clips largos.

## Capacidades

- Generación text-to-video de clips cortos de 2 a 4 segundos a 384×256 y 16 fps.
- Composición por menú cerrado: 26 sujetos, 29 acciones y 13 fondos definidos en `options.json`.
- Sujetos animales: gato, perro, conejo, zorro, león, leona, tigre, jirafa, elefante, cebra, caballo y oso pardo, entre otros.
- Sujetos humanos: hombre, mujer, niño, niña y anciano, con acciones como saludar, bailar, aplaudir, beber café, leer, teclear, cocinar, tocar la guitarra, montar en bici o barrer.
- Fondos predefinidos: césped de parque, playa, salón, nieve, bosque, calle de ciudad, jardín, sabana, orilla de río, pradera de montaña, cocina, oficina y cafetería.
- Control de cámara opcional: seguimiento, estática o primer plano.
- Campo de texto libre para detalles adicionales del prompt.
- Validación de combinaciones incoherentes (por ejemplo, jirafa saltando o elefante en una calle de ciudad).
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje; es un modelo generativo de vídeo.

## Casos de uso

- Prototipado rápido de storyboards: generar clips de 4 segundos de una acción concreta (por ejemplo, "mujer bebiendo café" en una cafetería) para validar una secuencia antes de producirla con herramientas más caras.
- Contenido para redes sociales: clips verticales u horizontales de mascotas y animales salvajes con movimiento sostenido, útiles como material de relleno o pruebas de concepto en canales de vídeo corto.
- Pruebas de concepto en publicidad: combinar sujeto, acción y fondo para explorar variantes de un anuncio (un perro corriendo en la nieve, un hombre montando en bici en una calle) sin rodaje.
- Docencia y divulgación: ilustrar acciones y escenarios (jirafa estirando el cuello en la sabana, elefante rociando agua) en materiales educativos con clips de bajo coste computacional.
- Investigación en difusión de vídeo: servir como referencia reproducible de Diffusion-DPO aplicado solo a capas temporales, con métricas automáticas de flujo óptico y CLIP publicadas para comparar.
- Generación de datos sintéticos de vídeo: producir clips etiquetados de acciones y sujetos para aumentar datasets de entrenamiento de modelos de visión (detección de acciones, seguimiento de sujetos) con las cautelas por artefactos.
- Demostraciones interactivas: desplegar el cuaderno de Colab o el pipeline `diffusers` en una GPU T4 para mostrar generación de vídeo en vivo en talleres o clases.

## Benchmarks y rendimiento

Evaluación held-out declarada por el autor: 24 combinaciones de opciones no vistas en entrenamiento por 2 semillas, 48 clips de 4 segundos, mismas semillas para todos los modelos. Métricas automáticas (flujo óptico y CLIP), no valoraciones humanas.

| Metrica | Base | v2 | v3 (media fuerza) | v3 fuerza completa |
|---|---|---|---|---|
| Movimiento (flujo, % ancho / fotograma) | 1,04 | 1,67 | 1,73 | 2,81 |
| Clips prácticamente congelados | 25 % | 6 % | 6 % | 0 % |
| Un solo sujeto (sin duplicados) | 54 % | 65 % | 62 % | 71 % |
| Realismo (CLIP p "foto real") | 0,28 | 0,19 | 0,23 | 0,15 |
| Parpadeo / morphing (menor es mejor) | 6,4 | 7,1 | 7,5 | 9,7 |
| Mismo sujeto inicio→fin (coseno CLIP) | 0,96 | 0,95 | 0,95 | 0,93 |

Prueba adicional de 2 segundos (v2 frente a base, solo mascotas): movimiento +43 %, clips congelados del 23 % al 10 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de SD 1.5 con AnimateDiff-Lightning de 4 pasos cabe previsiblemente en GPUs de consumo de 8-12 GB, aunque el autor no lo confirma.
- GPU recomendadas: el autor solo probó la ruta de CPU; en GPU el clip de 4 segundos "debería tardar segundos", pero la ruta GPU no fue validada por ellos.
- CPU: un clip de 4 segundos tarda aproximadamente 2 minutos en una CPU de 4 núcleos con bf16 (dato probado por el autor).
- Cabe en GPU de consumo: probable pero no verificado; el cuaderno de Colab apunta a una GPU T4.
- Opciones de despliegue: `diffusers` con `peft` y `safetensors`, script `inference.py` del repositorio y cuaderno `cats_dogs_video.ipynb` para Colab. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: solo el dato de CPU mencionado; sin cifras de GPU publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resolucion / duracion | Licencia | Notas |
|---|---|---|---|---|---|
| Neural-Labs/cats-dogs-video (v3) | LoRA temporal sobre SD 1.5 + AnimateDiff-Lightning | rango 16 sobre capas temporales | 384×256, 2-4 s, 16 fps | CreativeML OpenRAIL-M | Menú cerrado de opciones, DPO en CPU |
| ByteDance/AnimateDiff-Lightning | Módulo de movimiento (modelo base) | no disponible | según modelo de imagen asociado | no disponible en la información | 4 pasos, sin el ajuste DPO ni el menú de opciones |
| emilianJR/epiCRealism | Modelo de imagen SD 1.5 | no disponible | imagen fija | CreativeML OpenRAIL-M | Fotorrealismo; no genera vídeo por sí solo |
| Otros text-to-video abiertos (p. ej. familias tipo SVD o CogVideoX) | Difusión de vídeo completa | no disponible | mayor resolucion y duracion en general | variable | No se dispone de datos comparativos verificados en la información proporcionada |

## Limitaciones y advertencias

- Rostros y manos de personas aparecen a veces blandos o distorsionados.
- Objetos pequeños pueden duplicarse brevemente (por ejemplo, dos tazas de café).
- Acciones como "rugir" o "caerse" suelen ejecutarse solo parcialmente.
- Resolución limitada a 384×256 y duración máxima de 4 segundos.
- El ajuste aumenta el movimiento pero empeora ligeramente el realismo y el parpadeo respecto al modelo base (realismo CLIP 0,28 → 0,23; parpadeo 6,4 → 7,5).
- Solo el 62 % de los clips held-out muestran un único sujeto sin duplicados.
- El espacio de prompts está restringido al menú de `options.json`; el texto libre solo añade detalles y las combinaciones incoherentes se bloquean.
- Idioma de los prompts: los ejemplos están en inglés; no se declaran idiomas soportados.
- Licencia CreativeML OpenRAIL-M con restricciones de uso basadas en el modelo base; revisar antes de uso comercial.
- Las métricas son automáticas (flujo óptico y CLIP), no valoraciones humanas; pueden no reflejar la calidad percibida.
- La ruta GPU no fue probada por el autor; el rendimiento en producción GPU es una extrapolación.
- Riesgo de alucinación visual: el modelo puede generar sujetos o acciones no solicitados dentro de las combinaciones permitidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neural-Labs/cats-dogs-video
- Cuaderno de Colab: https://huggingface.co/Neural-Labs/cats-dogs-video/resolve/main/cats_dogs_video.ipynb
- Página de Spaces de Neural-Labs: https://huggingface.co/spaces/Neural-Labs/Neural-Labs
- Modelo de imagen base epiCRealism: https://huggingface.co/emilianJR/epiCRealism
- Módulo de movimiento AnimateDiff-Lightning: https://huggingface.co/ByteDance/AnimateDiff-Lightning
- Google Colab: https://colab.research.google.com
