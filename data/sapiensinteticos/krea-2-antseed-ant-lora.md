# Sapiensinteticos/Krea-2-Antseed-Ant-LoRA

## Resumen

Krea-2-Antseed-Ant-LoRA es un adaptador LoRA de tipo text-to-image entrenado por Sapiensinteticos sobre el modelo base krea/Krea-2-Turbo (difusión, pipeline text-to-image). Su proposito es fijar un personaje concreto, la mascota de Antseed: una hormiga de cabeza redonda, dos brazos y dos piernas, dibujada en acuarela con linea fina marron y ojos grandes que miran en dos direcciones a la vez.

El adaptador se activa con la palabra disparadora `sdantsint` al inicio del prompt y permite renderizar al personaje en escenas arbitrarias descritas en lenguaje natural (vestuario, accion, direccion de la mirada y entorno). Segun la model card, incorpora un conjunto definido de variantes de vestuario (panuelo verde lima, panuelo azul cielo, gafas redondas con sudadera, gorro rojo, auriculares verdes y gafas de sol) y ejemplos de prompt con resultados publicados en la galeria.

Es relevante para equipos que necesiten coherencia visual de marca en generacion de imagenes: un LoRA de 218 MB que se aplica sobre Krea 2 sin reentrenar el modelo base, con licencia propia (`sint-fyi-model-license`) distinta de la del modelo subyacente. El repositorio ocupa 0,2 GB y se publica en formato diffusers/ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Krea 2 Turbo |
| Parametros totales | No disponible (el fichero de pesos ocupa 218 MB; no se declara el numero de parametros del adaptador) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; la ventana de texto depende del codificador del modelo base Krea 2 Turbo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los prompts de ejemplo estan en ingles) |
| Licencia | `sint-fyi-model-license` (etiqueta `license: other`, fichero LICENSE.md en el repo) |
| Formato de pesos | safetensors (`krea-2-antseed-ant_krea-1-0.safetensors`), compatible con diffusers y ComfyUI |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un adaptador de bajo rango que se carga sobre el modelo base Krea 2 Turbo sin modificar sus pesos. El repositorio declara `base_model_relation: adapter` y `library_name: diffusers`. El fichero `krea-2-antseed-ant_krea-1-0.safetensors` pesa 218 MB y se etiqueta como version Krea 1.0 para ejecutarse sobre Krea 2.

No se publican en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset, el numero de pasos, el rank del LoRA ni si hubo tecnicas de ajuste fino adicionales (DreamBooth, captions estructurados, etc.). La model card si detalla el procedimiento de inferencia recomendado: fuerza 1.0, Krea 2 Turbo con 10 pasos, CFG 1, sampler euler / simple y resoluciones de 1024 x 1024, 1152 x 896, 896 x 1152 o 1344 x 768. El prompt debe iniciarse con `sdantsint` y describir despues vestuario, accion, direccion de la mirada y escenario; las palabras que deban aparecer como texto en la imagen se escriben entre comillas. La model card indica explicitamente que no deben anadirse palabras de estilo, porque el LoRA ya aporta la acuarela y la linea.

## Capacidades

- Generacion text-to-image del personaje Antseed (hormiga antropomorfa) en escenas descritas en lenguaje natural.
- Consistencia de personaje mediante la palabra disparadora `sdantsint`.
- Control de vestuario mediante frases predefinidas: panuelo verde lima, panuelo azul cielo, gafas redondas negras con sudadera carbon, gorro rojo de punto, auriculares verdes y gafas de sol opacas.
- Control de la mirada: expresion "wall-eyed" para poses estaticas y frases como `looking at the coin`, `looking at the path ahead` o `looking at the screen` para acciones.
- Renderizado de texto dentro de la imagen mediante cadenas entrecomilladas (por ejemplo, carteles con "Happy 2027", "OLÁ" o una taza con "gm").
- Estilo visual fijado por el adaptador: acuarela con linea marron fina.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, vision, audio ni modo de pensamiento: es exclusivamente un adaptador de generacion de imagenes.

## Casos de uso

- Coherencia de marca en redes sociales: generar ilustraciones del personaje Antseed en escenarios distintos (playa, oficina, dormitorio) manteniendo el mismo diseno y estilo gracias al trigger `sdantsint` y a las variantes de vestuario documentadas.
- Creacion de merchandais y stickers: producir poses y expresiones controladas (wall-eyed, sonrisa pequena, mirada a un objeto) a 1024 x 1024 para impresion o recorte.
- Ilustracion editorial y blog: escenas narrativas con texto integrado en carteles o tazas, util para portadas y cabeceras de articulos tecnicos.
- Storytelling y comic ligero: encadenar prompts con el mismo personaje cambiando accion y entorno (por ejemplo, la secuencia de la galeria: moneda en la maquina de chicles, tarjeta grafica a cuestas, espera frente al portatil).
- Prototipado rapido de conceptos visuales: explorar vestuarios y situaciones antes de encargar arte final, con 10 pasos y CFG 1 sobre Krea 2 Turbo para iterar a bajo coste.
- Contenido para campanas estacionales: mensajes y escenas tematicas (fuegos artificiales, carteles con texto) generados a partir de prompts con cadenas entrecomilladas.
- Generacion por lotes en pipelines de difusion: al ser un safetensors de 218 MB compatible con diffusers y ComfyUI, se puede cargar como adaptador en un flujo automatizado de produccion de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una galeria de imagenes de ejemplo con sus prompts, sin metricas cuantitativas (FID, CLIP score, similitud de personaje ni evaluaciones humanas).

## Requisitos de hardware

- El adaptador pesa 218 MB en safetensors; el requisito real de VRAM lo determina el modelo base Krea 2 Turbo, cuyos pesos y huella de inferencia no se detallan en la informacion disponible.
- No se dispone de datos sobre GPU recomendadas (A100, H100, RTX 4090, etc.) ni sobre si el conjunto base + LoRA cabe en GPU de consumo.
- Opciones de despliegue documentadas: ComfyUI (copiar el fichero en `models/loras` y cargarlo sobre Krea 2) y la libreria diffusers (`library_name: diffusers`).
- Ajustes de inferencia recomendados por el autor: 10 pasos, CFG 1, sampler euler / simple, fuerza del LoRA 1.0, resoluciones 1024 x 1024, 1152 x 896, 896 x 1152 o 1344 x 768.
- Latencia y throughput: no disponibles. El uso de 10 pasos con CFG 1 reduce el coste frente a configuraciones de difusion tipicas, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Krea-2-Antseed-Ant-LoRA (este) | LoRA sobre Krea 2 Turbo | No disponible (218 MB en disco) | No aplica | `sint-fyi-model-license` | Personaje Antseed, estilo acuarela, trigger `sdantsint` |
| Krea 2 Turbo (modelo base) | Modelo de difusion text-to-image | No disponible | No aplica | No disponible en la informacion | Base sobre la que se aplica este adaptador |
| Otros LoRA de personaje para Krea 2 | LoRA | Variable | No aplica | Variable | No disponible informacion concreta de alternativas |

No se dispone de datos de benchmarks ni de comparativas publicadas frente a otros adaptadores de personaje para este modelo base.

## Limitaciones y advertencias

- La licencia `sint-fyi-model-license` es una licencia propia distinta de la del modelo base; hay que revisar el fichero LICENSE.md del repositorio antes de cualquier uso comercial.
- El modelo esta especializado en un unico personaje: fuera de su dominio (otras mascotas, ilustracion generica) no se garantiza ninguna ventaja frente al modelo base.
- El uso correcto exige seguir las convenciones del autor: trigger al inicio del prompt, descripcion explicita de los ojos en cada prompt y ausencia de palabras de estilo; ignorarlas puede degradar la fidelidad del personaje.
- Riesgo de alucinacion en elementos de la escena y en el texto renderizado dentro de las imagenes, especialmente en cadenas largas o entrecomilladas.
- No hay datos sobre sesgos demograficos o culturales del adaptador ni sobre el idioma de los prompts; la model card solo documenta ejemplos en ingles.
- El repositorio no registra descargas ni valoraciones (0 descargas, 0 likes) y la version publicada es la 1.0, sin historial de madurez ni informes de estabilidad en produccion.
- La ficha del repositorio ocupa 0,2 GB; el almacenamiento y la VRAM reales dependen del modelo Krea 2 Turbo, no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Antseed-Ant-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Sitio del personaje: https://antseed.com
