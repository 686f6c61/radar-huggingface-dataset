# Sapiensinteticos/Krea-2-Tinta-Bestiary-LoRA

## Resumen

Krea 2 Tinta Bestiary LoRA es un adaptador de bajo rango (LoRA) de estilo para generacion de texto a imagen, publicado por el usuario Sapiensinteticos en Hugging Face. Se monta sobre el modelo base Krea 2 Turbo (identificador `krea/Krea-2-Turbo`) y reproduce un estilo de ilustracion de fantasia oscura: linea de tinta fina, lavado de hueso y crema, toques de laton y oxido, y un fondo plano de verde salvia. El motivo recurrente son "objetos que han crecido un cuerpo": criaturas hibridas entre objeto y animal con un oficio reconocible.

Tecnicamente el repositorio es ligero (0,4 GB) y contiene dos variantes de pesos en formato safetensors de 138 MB (MOSS 1.0) y 218 MB (Krea 1.0). La licencia es propietaria, `sint-fyi-model-license`, no compatible con los modelos abiertos habituales. Aunque usa la etiqueta `text-to-image`, en la practica no genera texto ni soporta instrucciones conversacionales: es un adaptador estetico con una unica palabra disparadora, `tintasint`, que se aplica como comportamiento de estilo.

Es relevante ahora porque los LoRA de estilo especializados permiten fijar una direccion visual muy concreta sin reentrenar el modelo base, y este caso ofrece recetas verificadas de generacion, dos puntos de ejecucion en linea sin GPU y un flujo de trabajo documentado para ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image |
| Parametros totales | No aplica como modelo independiente; pesos del adaptador de 138 MB (MOSS 1.0) y 218 MB (Krea 1.0) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de generacion de imagen, no de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos safetensors en precision nativa |
| Idiomas soportados | No disponible (prompts de ejemplo en ingles) |
| Licencia | `sint-fyi-model-license` (propietaria, `license: other`) |
| Formato de pesos | safetensors (`krea-2-tinta-bestiary_moss-1-0.safetensors`, `krea-2-tinta-bestiary_krea-1-0.safetensors`) |

Otros datos del repositorio: biblioteca `diffusers`, pipeline `text-to-image`, modelo base `krea/Krea-2-Turbo` con relacion `adapter`, 1.039 descargas, 2 likes, creado el 7 de diciembre de 2026 y actualizado el 28 de diciembre de 2026.

## Arquitectura y entrenamiento

El adaptador es un LoRA de estilo aplicado sobre un modelo de difusion text-to-image (Krea 2 Turbo en la variante principal, y tambien compatible con MOSS Image). No se publica informacion sobre el numero de imagenes de entrenamiento, la composicion del conjunto de datos, el rango o el modulo al que se aplica el adaptador, ni si hubo etapas de ajuste adicionales.

El comportamiento documentado por el autor indica que el LoRA fija la linea de tinta, la paleta (hueso, crema, laton, oxido, verde salvia plano) y el marco compositivo, de modo que el prompt solo debe describir la criatura: primero la palabra disparadora `tintasint`, despues el nombre y a continuacion el objeto, el tipo de cuerpo y la accion. El autor advierte de que el nombre por si solo no aporta nada: sin descripcion se obtienen personas corrientes dibujadas con el mismo trazo. Tambien recomienda omitir palabras de estilo y de fondo, porque el adaptador ya los incorpora, y senala que el estilo se mantiene fuera del bestiario (faros, barcos pesqueros, un hombre remendando una red).

## Capacidades

- Generacion de imagem a partir de texto con un estilo de tinta coherente (linea fina, lavado claro, verde salvia plano).
- Representacion de criaturas-objeto hibridas: lamparas con patas de garza, maquinas de escribir con patas articuladas de laton, teteras sobre patas de ciguena.
- Consistencia de estilo entre generaciones mediante la palabra disparadora `tintasint` en primera posicion del prompt.
- Extrapolacion del estilo fuera del bestiario a escenas ilustradas (faros, embarcaciones, figuras humanas).
- Doble compatibilidad: una variante de pesos para Krea 2 Turbo y otra para MOSS Image.
- No soporta tool calling, function calling, agentes, razonamiento multietapa ni conversacion: no es un modelo de lenguaje.
- No hay capacidades de vision de entrada, audio ni modo de pensamiento.

## Casos de uso

- **Ilustracion de bestiarios y libros de juego de rol**: el LoRA produce fichas visuales de criaturas-objeto coherentes con un mismo estilo, usando prompts del tipo `tintasint, <nombre>, <objeto> con <cuerpo> <accion>`, tal como muestran las recetas publicadas con semillas concretas (por ejemplo, semilla 101 a 1248x832 para Lampwick y semilla 202 a 1216x832 para Inkjaw).
- **Direccion de arte rapida en proyectos de fantasia oscura**: al fijar paleta y trazo, permite generar un lote amplio de conceptos en una misma linea visual sin reentrenar y con recetas reproducibles (pasos, CFG y muestreador documentados para cada base).
- **Generacion de mascotas y personajes de marca con motivo de objeto animado**: el flujo de prompt recomendado (un objeto, un tipo de cuerpo, un oficio) encaja con encargos de personajes recurrentes para merchandising o narrativa transmedia.
- **Prototipado visual en ComfyUI**: la integracion es directa (colocar el archivo en `models/loras` y cargarlo sobre Krea 2 o MOSS Image), lo que permite encadenar el LoRA en grafos existentes con control de fuerza a 1.0.
- **Pruebas de generacion sin GPU**: el servicio AItag Connect permite lanzar prompts en el navegador a 0,05 USD por imagen, util para validar ideas de direccion artistica antes de montar infraestructura propia.
- **Exploracion creativa con Civitai**: la pagina del modelo publica recetas completas (prompt, semilla y pesos) que se pueden pegar y modificar cambiando solo el sujeto, lo que reduce el coste de iteracion en encargos de ilustracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 138 MB (variante MOSS 1.0) y 218 MB (variante Krea 1.0); el requisito real de memoria depende del modelo base de difusion sobre el que se monta, cuyo tamano no se detalla en la informacion disponible.
- GPU recomendadas concretas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible como dato explicito; el uso en ComfyUI y en servicios en linea sugiere ejecucion local viable, pero no se especifica el modelo de tarjeta.
- Opciones de despliegue documentadas: ComfyUI (cargando el archivo en `models/loras`), el servicio en navegador AItag Connect (sin GPU local, 0,05 USD por imagen) y la generacion en linea en Civitai.
- Latencia y throughput estimados: no disponible.
- Ajustes recomendados de inferencia: Krea 2 Turbo a 10 pasos, CFG 1, muestreador euler/simple y resolucion 1248x832; MOSS Image (SFT) a 30 pasos, CFG 3, euler/simple y 1216x832; fuerza del LoRA 1.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Tinta Bestiary LoRA | LoRA de estilo sobre Krea 2 Turbo | 138 MB (MOSS) y 218 MB (Krea) | No aplica | `sint-fyi-model-license` | Hugging Face, ComfyUI, AItag Connect, Civitai |
| Krea 2 Turbo | Modelo base de difusion | No disponible | No aplica | No disponible en la informacion proporcionada | Hugging Face |
| MOSS Image (SFT) | Modelo base de difusion alternativo | No disponible | No aplica | No disponible en la informacion proporcionada | Hugging Face |
| Otros LoRA de estilo para difusion | Adaptadores de bajo rango | No disponible | No aplica | Variable | Hugging Face, Civitai |

No se dispone de datos de modelos comparables con parametros, contexto ni rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La licencia `sint-fyi-model-license` no es de codigo abierto; el uso comercial, la redistribucion y la generacion de derivados estan sujetos a los terminos de `LICENSE.md`, que no se detallan en la informacion disponible.
- El estilo del LoRA es su rasgo principal y practicamente no se puede desactivar; el propio autor recomienda no usar palabras de estilo ni de fondo en el prompt.
- Depende de un modelo base concreto: las recetas y resultados varian entre Krea 2 Turbo y MOSS Image (distinto numero de pasos, CFG y resolucion).
- El nombre de la criatura no aporta contenido: sin descripcion detallada del objeto, cuerpo y accion, el modelo devuelve figuras humanas con el mismo trazo.
- Riesgo de deriva de estilo y consistencia limitada entre generaciones; las recetas publicadas dependen de semillas especificas, por lo que la reproducibilidad exacta exige fijar la semilla.
- Sesgos, riesgo de alucinacion y limitaciones idiomaticas: no disponible; no obstante, los prompts documentados estan en ingles y el comportamiento con otros idiomas no esta verificado.
- Al ser un adaptador solo de imagen, no debe emplearse para tareas de texto, codigo, agentes ni razonamiento.
- Los resultados de calidad no se han cuantificado con benchmarks, por lo que no hay una evaluacion objetiva publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Tinta-Bestiary-LoRA
- Licencia: https://huggingface.co/Sapiensinteticos/Krea-2-Tinta-Bestiary-LoRA/blob/main/LICENSE.md
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Generacion en navegador (AItag Connect): https://www.aitag.app/connect/krea-2-tinta?utm_source=huggingface&utm_medium=card&utm_campaign=krea-2-tinta
- Pagina en Civitai con recetas: https://civitai.com/models/3047205
