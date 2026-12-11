# Sapiensinteticos/Krea-2-Golden-Age-Fairy-Tale-LoRA

## Resumen

Krea 2 Golden Age Fairy Tale es un LoRA de estilo para el modelo de difusion Krea 2 Turbo, desarrollado por Sapiensinteticos (Sint.fyi). Su funcion es transferir al modelo base el registro visual de la ilustracion de libros de cuentos de la Edad Dorada, en la linea de Arthur Rackham y Edmund Dulac: linea de tinta que se adelgaza hasta desaparecer, aguadas de acuarela que no rellenan del todo la forma y figuras de proporciones alargadas. El LoRA se activa con la palabra de disparo `dulacsint` y esta pensado para generar laminas ilustradas de escenas narrativas.

Tecnicamente es un adaptador de bajo rango (LoRA) en formato safetensors de 218 MB, distribuido a traves de la libreria diffusers y pensado para cargarse sobre Krea 2 Turbo. El repositorio ocupa 0,2 GB. No se trata de un modelo de lenguaje ni de un modelo fundacional: no procesa texto como un LLM, sino que actua como modificador de estilo de un pipeline text-to-image.

Su relevancia es de nicho: cubre una estetica concreta (ilustracion editorial de cuento, acuarela y tinta) que el modelo base no reproduce de forma fiable por si solo, y lo hace con un unico token de activacion. Esta publicado bajo la licencia propia Sint.fyi Model License, con requisitos de atribucion y restricciones sobre reuploads y hosting de pago.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Krea 2 Turbo |
| Parametros totales | no disponible (adaptador; el modelo base no se especifica en la informacion proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt se escribe en lenguaje natural; los ejemplos de la model card estan en ingles) |
| Licencia | Sint.fyi Model License (license_name: sint-fyi-model-license); se aplica tambien la licencia del modelo base |
| Formato de pesos | safetensors (`krea-2-golden-age-fairy-tale_krea-1-0.safetensors`, 218 MB) |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base Krea 2 Turbo para modificar su comportamiento generativo sin reentrenar los pesos completos. El modelo base es un modelo de difusion text-to-image de la familia Krea 2, en su variante Turbo, orientada a generacion con pocos pasos (la model card recomienda 10 pasos con CFG 1 y sampler euler / simple a 1024 x 1280).

La model card indica que el estilo se aprendio a partir de laminas de ilustracion de dominio publico de la Edad Dorada del libro de cuentos, en el registro de Rackham y Dulac. No se especifican el numero de imagenes de entrenamiento, el numero de pasos, el rango del LoRA ni la composicion exacta del dataset. Tampoco se documenta el uso de tecnicas adicionales como regularizacion, captions automaticos o entrenamiento con preferencias. La version del archivo es Krea 1.0 y la relacion con el modelo base es de tipo adapter.

## Capacidades

- Generacion text-to-image con estetica de lamina de libro de cuentos: tinta, acuarela, papel grueso y figuras estilizadas.
- Transferencia de estilo mediante un unico token de activacion (`dulacsint`), que debe ir como primera palabra del prompt.
- Composicion de escenas narrativas complejas: personajes multiples, objetos simbolicos (una rosa, una corona, un guisante bajo veinte colchones) y direccion de camara indicada en el prompt (full figure, medium shot, wide view, low angle).
- Estilos compatibles con escenas de cuento clasico: jardines helados, palacios, bosques de abedules a la luz de la luna, interiores de alcoba.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento: es un modelo de imagen, no de texto.
- No se documentan capacidades multilingues; los prompts de ejemplo estan en ingles.
- No se documentan capacidades de vision, audio ni video.

## Casos de uso

- Ilustracion editorial de cuentos: generar laminas para ediciones de relatos clasicos usando prompts que describan la escena (quien, donde, que sostiene, la luz) y el token `dulacsint` al inicio.
- Prototipado de libros infantiles: producir rapidamente un conjunto de ilustraciones coherentes de estilo para maquetas y presentaciones a editoriales antes de encargar el arte final.
- Direccion de arte y moodboards: fijar una referencia visual de estilo Rackham/Dulac para equipos de diseno que necesitan comunicar una estetica concreta.
- Juegos de rol y narrativa interactiva: generar retratos de personajes y escenas de ambientacion fantastica clasica bajo demanda.
- Contenido para productos derivados: postales, laminas decorativas y material promocional con estetica de cuento de hadas.
- Exploracion creativa en ComfyUI: encadenar el LoRA con otros nodos del pipeline de Krea 2 Turbo para iterar variaciones de una misma escena manteniendo el estilo.
- Generacion de escenas simbolicas: la model card demuestra que el LoRA reproduce motivos narrativos concretos (la muerte junto al emperador, el genio saliendo de la jarra), util para ilustrar fabulas y alegorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (FID, CLIP score, evaluaciones humanas) ni comparaciones cuantitativas con otros LoRA de estilo.

## Requisitos de hardware

- El adaptador pesa 218 MB en safetensors; los requisitos reales vienen determinados por el modelo base Krea 2 Turbo, cuyas especificaciones no se detallan en la informacion proporcionada.
- VRAM estimada para inferencia: no disponible para el modelo base; el LoRA anade una sobrecarga minima sobre la del base.
- GPU recomendadas: no disponibles en la informacion proporcionada. La generacion a 1024 x 1280 con 10 pasos es coherente con un flujo de inferencia rapido, pero no se confirman requisitos de VRAM.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: ComfyUI (indicado en la model card: copiar el archivo en `models/loras` y cargarlo sobre Krea 2) y generacion online en la pagina de Civitai. Tambien es compatible con la libreria diffusers segun los metadatos del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Krea 2 Golden Age Fairy Tale LoRA | LoRA de estilo | Krea 2 Turbo | no disponible (adaptador de 218 MB) | no aplica | Sint.fyi Model License | Hugging Face, Civitai |
| Ever After Inc | LoRA de estilo (mismo autor) | Krea 2 | no disponible | no aplica | Sint.fyi Model License | Civitai |
| Krea 2 Turbo | Modelo de difusion base | no aplica | no disponible | no aplica | licencia del modelo base (no detallada) | Hugging Face |

La model card presenta Ever After Inc como la «hermana clasica» de este LoRA: mismo autor y mismo modelo base, pero con una estetica contemporanea (el cuento con smartphone) frente al registro historico de la Edad Dorada. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El LoRA esta especializado en escenas de cuento clasico; segun la model card, las escenas modernas derivan hacia un grabado gris y pierden el estilo.
- Quirk conocido: ocasionalmente aparece un garabato tenue en una esquina inferior, a modo de firma; hay que recortarlo o retocarlo.
- Si en el encuadre hay un cartel en blanco, puede salir con la palabra de activacion impresa.
- La model card recomienda no incluir palabras de estilo en el prompt (ink, watercolor, illustration, plate, nombres de artistas), porque el LoRA ya aporta el aspecto.
- Riesgo de alucinacion visual y de composiciones incoherentes inherente a los modelos de difusion; no se documentan sesgos especificos.
- Restricciones de licencia: se exige atribucion, las fusiones mantienen los mismos terminos y no se permiten reuploads ni hosting de pago sin permiso. Reentrenar otro modelo con las salidas del LoRA requiere autorizacion previa. Se aplica ademas la licencia del modelo base (ver NOTICE).
- No se documentan limitaciones de idioma ni de contexto de texto; los prompts de referencia estan en ingles.
- El modelo tiene un unico descendiente registrado en el repositorio (1 descarga, 0 likes en el momento de la consulta), por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Golden-Age-Fairy-Tale-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Pagina original en Civitai: https://civitai.com/models/3061044
- LoRA hermano Ever After Inc: https://civitai.com/models/3040114
- Sitio del autor (Sint.fyi): https://www.sapiensinteticos.com/
- Contacto del autor: https://www.sapiensinteticos.com/en/contact
- Telegram del autor: https://t.me/ariamaiven
- Perfil del autor en Civitai: https://civitai.com/user/AriaMaiven
- AItag: https://www.aitag.app
- Helen Ailith: https://helenai.wtf
- Instagram: https://www.instagram.com/sapiensinteticos/
