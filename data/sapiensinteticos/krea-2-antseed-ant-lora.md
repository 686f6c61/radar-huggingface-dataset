# Sapiensinteticos/Krea-2-Antseed-Ant-LoRA

## Resumen

Krea 2 Antseed Ant es un LoRA (adaptador de bajo rango) para el modelo de difusion de imagenes Krea 2 Turbo, desarrollado por Sapiensinteticos. Su funcion es fijar la identidad visual de la mascota Antseed: una hormiga de cabeza redonda, dos brazos, dos piernas, ilustracion en acuarela con linea marron fina y ojos grandes con mirada divergente. El adaptador permite insertar ese personaje en practicamente cualquier escena descrita por prompt sin perder su diseno.

Tecnicamente se trata de un adaptador de tan solo 218 MB sobre el modelo base `krea/Krea-2-Turbo`, empaquetado en formato safetensors y compatible con el ecosistema `diffusers` y con ComfyUI. El modelo base es un text-to-image con licencia de terceros, por lo que conviene revisar las condiciones de ambos.

Su relevancia practica es la de un adaptador de personaje bien delimitado: activacion mediante una unica palabra de disparo (`sdantsint`), fuerza recomendada de 1.0, y unos parametros de inferencia fijos (10 pasos, CFG 1, sampler euler/simple) que lo hacen sencillo de integrar en flujos de generacion ya existentes basados en Krea 2 Turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base de difusion text-to-image (Krea 2 Turbo) |
| Parametros totales | LoRA de 218 MB; numero exacto de parametros no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | No disponible; el fichero publicado es un safetensors de adaptador |
| Idiomas soportados | No disponible en la informacion (prompts en ingles en los ejemplos) |
| Licencia | sint-fyi-model-license (`license: other`) |
| Formato de pesos | safetensors (LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se aplica sobre el modelo base Krea 2 Turbo para condicionar la generacion hacia un unico concepto de personaje. No hay red neuronal propia: la matriz de pesos del LoRA se inyecta en las capas del modelo de difusion base al cargar el pipeline en `diffusers` o ComfyUI.

La informacion disponible no detalla el procedimiento de entrenamiento: no se indica numero de imagenes, resolucion de entrenamiento, tipo de regimen (por ejemplo, dreambooth o texto-a-imagen clasico), ni si hubo curado de dataset. Si se indican parametros de inferencia recomendados: Krea 2 Turbo con 10 pasos, CFG 1, sampler euler con el programador simple y resoluciones de 1024x1024, 1152x896, 896x1152 o 1344x768. La model card insiste en describir siempre los ojos (por ejemplo, con la expresion "wall-eyed, each pupil drifting to the outer edge of its own eye") porque la mirada difusa es parte central de la identidad del personaje.

## Capacidades

- Generacion text-to-image de un personaje concreto (hormiga Antseed) en escenas arbitrarias.
- Consistencia del diseno del personaje: cabeza redonda, dos brazos, dos piernas, estilo acuarela con linea marron fina y ojos con mirada divergente.
- Variaciones de atuendo y accesorios indicados por prompt (bandana azul cielo, bandana verde lima, gafas redondas negras, sudadera gris carbon, auriculares verdes).
- Variaciones de expresion y accion (caminar, sentarse, sostener objetos, mirar, esperar).
- Composicion de escenas con multiples elementos (letreros con texto como "Happy 2027" o "OLÁ", objetos como teteras, portatiles, tarjetas graficas).
- Soporte de prompt de disparo unico (`sdantsint`) para activar el personaje.
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso: es un modelo de difusion de imagenes, no un LLM.
- No dispone de capacidades de vision, audio ni generacion de video en la informacion proporcionada.

## Casos de uso

- Generacion de ilustraciones de marca con la mascota Antseed: escribir la escena deseada con el disparo `sdantsint` al inicio y obtener una imagen del personaje en composicion, atuendo y escenario definidos en el prompt.
- Creacion de series editoriales o tiles de redes sociales: gracias al control del atuendo y la pose via prompt, se pueden producir variantes consistentes del personaje para portadas, banners o avatares.
- Prototipado rapido de storyboards: la model card incluye doce ejemplos con acciones concretas (echar una moneda en una maquina de chicles, llamar con un telefono de lata, encender una bengala, cargar una tarjeta grafica), lo que lo hace util para bocetar escenas narrativas breves.
- Iniciativas de community building: generar escenas con texto que lea "gm" o "Happy 2027" para dar identidad visual a la comunidad de Antseed.
- Integracion en flujos de ComfyUI o pipelines `diffusers`: al ser un LoRA safetensors de 218 MB, se puede cargar sobre Krea 2 Turbo en pipelines existentes sin reentrenar.
- Servicio de generacion bajo demanda sin GPU: la model card enlaza un endpoint de pago (AItag Connect) a 0,05 USD por imagen, util para pruebas o demostraciones puntuales.
- Construccion de datasets sinteticos del personaje: se pueden generar lotes controlados de imagenes de la hormiga en distintas configuraciones para fine-tuning posterior o para assets de videojuego o animacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los modelos de difusion de imagenes no suelen evaluarse con MMLU, HumanEval ni GSM8K, y la model card no incluye metricas cuantitativas (FID, CLIP score, etc.) del adaptador.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la informacion. Dependera del modelo base Krea 2 Turbo y de la resolucion elegida (1024x1024, 1152x896, 896x1152 o 1344x768) y del backend utilizado.
- Peso del LoRA: 218 MB en disco, carga en memoria minima comparada con el modelo base.
- GPU recomendadas: no disponibles en la informacion para este adaptador; dependen de los requisitos de Krea 2 Turbo.
- Cabe en GPU de consumo: no disponible en la informacion.
- Opciones de despliegue:
  - ComfyUI: copiar el safetensors en `models/loras` y cargarlo sobre Krea 2.
  - `diffusers`: indicado como libreria en los metadatos del repositorio.
  - AItag Connect: servicio en navegador sin GPU a 0,05 USD por imagen.
- Latencia y throughput: no disponibles. Se recomienda 10 pasos de muestreo con CFG 1, lo que suele reducir el coste computacional frente a CFGs mayores, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Krea 2 Antseed Ant LoRA (este) | LoRA de personaje sobre Krea 2 Turbo | 218 MB de adaptador | No aplica | sint-fyi-model-license | safetensors |
| Krea 2 Turbo (base) | Modelo text-to-image | No disponible | No aplica | No disponible | No disponible |
| Otros LoRA de personaje sobre Krea 2 | No disponible | No disponible | No aplica | No disponible | No disponible |

No se conocen en la informacion proporcionada modelos comparables en la misma categoria (LoRA de mascota especifica sobre Krea 2). Existen en el ecosistema otros adaptadores de personaje para modelos de difusion, pero no hay datos disponibles para una comparacion rigurosa.

## Limitaciones y advertencias

- El LoRA esta atado al modelo base `krea/Krea-2-Turbo`; no funciona sobre otros modelos de difusion.
- La licencia `sint-fyi-model-license` (etiquetada como `other`) debe revisarse en `LICENSE.md` antes de cualquier uso comercial; no se detalla en la informacion proporcionada si permite uso comercial.
- El personaje requiere escribir los ojos en el prompt segun la model card: si no se describe la expresion, el resultado puede perder uno de los rasgos clave (mirada divergente).
- La activacion depende de la palabra de disparo `sdantsint` colocada al inicio del prompt; usarla fuera de posicion o no usarla puede degradar el resultado.
- Los parametros de inferencia recomendados (10 pasos, CFG 1, euler/simple) son especificos de Krea 2 Turbo; desviarse de ellos puede afectar a la fidelidad del personaje.
- Estilo fijado: acuarela con linea marron fina; forzar estilos muy alejados puede degradar la consistencia del personaje.
- Riesgo de alucinacion de texto en la imagen: aunque la model card muestra ejemplos con letreros legibles ("Happy 2027", "OLÁ", "gm"), no hay garantias de ortografia correcta en textos largos.
- Idiomas soportados no disponibles; todos los ejemplos de la model card estan en ingles.
- No se publican benchmarks ni evaluaciones cuantitativas del adaptador.
- En campos como sesgos del personaje o del modelo base, no hay informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Antseed-Ant-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Demo en navegador (AItag Connect): https://www.aitag.app/connect/krea-2-antseed-ant?utm_source=huggingface&utm_medium=card&utm_campaign=krea-2-antseed-ant
- Video de presentacion en YouTube: https://www.youtube.com/watch?v=AlHwQGxldXo
- Sitio de Antseed: https://antseed.com
- Licencia (LICENSE.md del repositorio): https://huggingface.co/Sapiensinteticos/Krea-2-Antseed-Ant-LoRA/blob/main/LICENSE.md
