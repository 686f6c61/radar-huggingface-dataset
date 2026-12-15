# qompass/g-ident

## Resumen

g-ident es una familia de ajustes finos (fine-tunes) del modelo de vision DINOv2-base de Meta, publicados por el usuario qompass bajo licencia Apache-2.0. No es un modelo generativo de lenguaje, sino un instrumento de medicion de identidad facial: una cabeza de clasificacion de identidad de tres capas (768 → 512 → 256) entrenada sobre el backbone congelado o parcialmente descongelado de DINOv2-base. El repositorio agrupa tres variantes (`estate_ft`, `estate_ft2` y `estate_ft3`) destinadas a la calibracion de una "puerta de identidad" (identity gate) dentro de un sistema interno denominado "estate".

El modelo resuelve un problema acotado: verificar o medir si un rostro pertenece a un conjunto cerrado de identidades de personajes definidas por el autor. Se publica principalmente por trazabilidad y recuperacion (provenance and recovery), no como un modelo de proposito general. Su relevancia es limitada fuera de ese contexto: no hay pipeline declarado, no se publican listas de identidades, ni datos de entrenamiento, ni resultados de benchmarks. El tamano del repositorio es de 0,4 GB y el backbone subyacente es `facebook/dinov2-base`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2-base (Vision Transformer) con cabeza de identidad MLP 768 → 512 → 256 |
| Parametros totales | no disponible (backbone DINOv2-base, ~86 M; cabeza no cuantificada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` en `estate_ft2`) y PyTorch (`head.pt` en las tres variantes) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-base`, un Vision Transformer auto-supervisado de Meta disenado para extraer representaciones visuales densas. Sobre ese backbone se anade una cabeza de identidad con dimensiones 768 (salida del backbone) → 512 → 256, entrenada con un margen de 0,3, lo que sugiere una funcion de perdida de tipo margin-based (cosine o triplet con margen). En `estate_ft` y `estate_ft3` el backbone permanece congelado y solo se entrena la cabeza; en `estate_ft2` se descongelan los ultimos 4 bloques del encoder y el pooler, con lo que se ajusta tambien parte de la representacion visual.

Los datos de entrenamiento no se publican: solo se indica el numero de identidades usadas (7 en `estate_ft`, 6 en `estate_ft2` y 21 en `estate_ft3`) y que dos identidades quedaron fuera de los tres conjuntos de entrenamiento (held out). Los ficheros `train_features.npz` no estan disponibles. No hay informacion sobre numero de imagenes, composicion del dataset, aumentos de datos, ni si hubo tecnicas de regularizacion o validacion cruzada. El `config.json` de cada directorio es la configuracion de entrenamiento con las listas de identidades sustituidas por conteos. Se publican hashes SHA-256 de los pesos para verificacion de integridad.

## Capacidades

- Extraccion de representaciones visuales de rostros mediante DINOv2-base.
- Clasificacion o medicion de identidad facial sobre un conjunto cerrado de identidades de personajes definido por el autor.
- Calibracion de una "puerta de identidad" (identity gate) en el sistema interno "estate".
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (es un modelo de vision).
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Verificacion de identidad en un conjunto cerrado de personajes: el modelo puede asignar un rostro a una de las identidades de entrenamiento (7, 6 o 21 segun la variante) usando la cabeza de 256 dimensiones y el margen de 0,3 como umbral de decision. Es adecuado solo si el rostro pertenece a ese conjunto.
- Calibracion de umbrales de una puerta de identidad: las tres variantes permiten comparar el efecto de congelar frente a descongelar los ultimos bloques del backbone (`estate_ft` vs `estate_ft2`) y el efecto del numero de identidades (`estate_ft` con 7 frente a `estate_ft3` con 21) sobre la separacion de clases.
- Evaluacion de generalizacion a identidades no vistas: las dos identidades held out permiten medir la tasa de rechazo o falsa aceptacion ante rostros fuera del conjunto de entrenamiento.
- Recuperacion y trazabilidad de pesos: los hashes SHA-256 publicados permiten verificar que un checkpoint recuperado coincide con el original en un pipeline de auditoria.
- Prototipado de sistemas de reconocimiento facial en entornos controlados: al estar construido sobre DINOv2-base, se puede integrar en pipelines de vision existentes que ya usen ese backbone sin cambiar la extraccion de caracteristicas.
- Investigacion sobre ajuste fino parcial de backbones auto-supervisados: la comparativa entre `estate_ft` (backbone congelado) y `estate_ft2` (ultimos 4 bloques descongelados) sirve como caso de estudio de coste-beneficio del fine-tuning parcial en tareas de identidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el backbone DINOv2-base (~86 M de parametros) y una cabeza de tres capas caben holgadamente en GPUs de consumo, pero no se publican mediciones.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del backbone, aunque no hay confirmacion en la documentacion.
- Opciones de despliegue: no disponible; el repositorio entrega pesos en `head.pt` y `model.safetensors`, sin scripts de inferencia ni pipeline declarado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qompass/g-ident | no disponible (backbone DINOv2-base ~86 M) | no disponible (vision) | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| facebook/dinov2-base | ~86 M | no disponible (vision) | no disponible en esta ficha | Apache-2.0 | Hugging Face, ampliamente usado |
| Otros fine-tunes de identidad sobre DINOv2 | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa se limita al backbone de origen porque no se dispone de datos de rendimiento ni de otros fine-tunes de identidad comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo reconoce identidades presentes en su conjunto de entrenamiento (7, 6 o 21 segun la variante); no es un sistema de reconocimiento facial abierto.
- No se publican listas de identidades ni datos de entrenamiento, lo que impide auditar sesgos demograficos, de genero, edad o iluminacion.
- Riesgo de alucinacion en el sentido de falsas aceptaciones: sin datos de validacion ni umbrales recomendados, no se puede garantizar la tasa de error en produccion.
- El margen de 0,3 y la arquitectura de la cabeza estan fijados; no se documenta como recalibrarlos.
- El uso comercial esta permitido por la licencia Apache-2.0, pero el contexto de aplicacion (medicion de identidad facial) puede estar sujeto a normativa de proteccion de datos y biometria en la UE (RGPD, Reglamento de IA), que no se aborda en la model card.
- Los ficheros `train_features.npz` no se publican, lo que limita la reproducibilidad del entrenamiento.
- No hay pipeline declarado en Hugging Face, por lo que la integracion requiere implementar la carga de `head.pt` y `model.safetensors` manualmente.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/qompass/g-ident
- Modelo base: https://huggingface.co/facebook/dinov2-base
