# yinhades/SidelightGAL-Mya-MOSS

## Resumen

SidelightGAL-Mya-MOSS es un LoRA de personaje para el modelo de difusion de imagenes MOSS-Image, publicado por el usuario yinhades (SidelightStudio) en Hugging Face. Su funcion es fijar la identidad visual de Mya, un personaje ficticio femenino de 22 anos de estilo realista fotorrealista, de modo que el modelo base pueda generar retratos coherentes de ese personaje en distintos escenarios, ropas, peinados e iluminaciones.

El adaptador se entrena sobre el modelo base OpenMOSS-Team/MOSS-Image-Base y se distribuye en formato safetensors con un peso aproximado de 149 MB por version (V3 y V4), acompanado de un flujo de trabajo de ComfyUI en JSON y de imagenes de muestra. La licencia declarada es "other", con etiquetas de idioma ingles y chino.

Su relevancia practica es acotada pero util: es un adaptador ligero de identidad de personaje que ahorra reentrenar el modelo completo cuando se necesita consistencia facial en series de retratos, storyboards o galerias de personaje. El repositorio no documenta arquitectura, parametros totales ni contexto, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (bajo rango) sobre modelo base de difusion text-to-image MOSS-Image; arquitectura del adaptador no detallada |
| Parametros totales | No disponible (tamano del archivo de pesos: 149 MB por version, V3 y V4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base es text-to-image, no texto) |
| Tipos de cuantizacion | No disponible para el LoRA; el flujo de ComfyUI de ejemplo usa pesos int8 en el modelo de difusion y en el codificador de texto |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | other (condiciones no detalladas en la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango, disenado para acoplarse a las capas del modelo de difusion MOSS-Image (base_model: OpenMOSS-Team/MOSS-Image-Base). La model card no detalla el rango, los modulos objetivo ni el numero de parametros del adaptador; solo indica que el archivo V4 pesa 149 MB y que el flujo de ejemplo aplica los pesos con fuerza 1.0 tanto en el modelo como en el CLIP.

Segun el autor, el entrenamiento se hizo con imagenes sinteticas propias del personaje Mya desde multiples angulos. Las captions describen peinados y dejan los rasgos faciales a la carga del token de activacion ("Mya-2"), de modo que la identidad se aprende en el trigger y no en la descripcion textual. No se indica numero de imagenes, pasos de entrenamiento, tasa de aprendizaje ni regimen de regularizacion. Tampoco hay informacion sobre RLHF, DPO u otras tecnicas de alineacion, que no resultan aplicables a este tipo de adaptador.

Existen dos versiones publicadas, V3 y V4, con pesos independientes y muestras comparativas; la V4 es la recomendada para el flujo de trabajo JSON incluido. El repositorio no documenta innovaciones tecnicas del adaptador, aunque el autor habilita una recomendacion de "skip layer 22" para configuraciones antiguas con Moody Moss Mix V4.1, que no aplica al ejemplo V6.

## Capacidades

- Generacion text-to-image de retratos fotorrealistas de un personaje ficticio concreto (Mya) mediante el trigger "Mya-2".
- Consistencia de identidad entre generaciones: el LoRA fija rasgos faciales y permite cambiar peinado, vestuario, iluminacion y escenario manteniendo el reconocimiento del personaje.
- Control de atributos variables por prompt: estilo de pelo (por ejemplo, coleta alta suelta, bob a la altura de la barbilla), ropa, encuadre y direccion de la luz.
- Soporte de prompts en ingles y en chino (la model card ofrece ejemplos en ambos idiomas).
- Integracion en ComfyUI mediante un flujo JSON de ejemplo con nodos de modelo de difusion, codificador de texto (moss_image), VAE, LoRA, sampler y seed controlable.
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision por computador clasica, tool calling, funcionamiento como agente ni modo de razonamiento: es exclusivamente un adaptador de difusion de imagenes.

## Casos de uso

- Galerias de personaje consistente: generar multiples retratos de Mya con un seed fijo y cambios de peinado o vestuario, usando el trigger "Mya-2" y manteniendo la intensidad del LoRA en 1.0, para construir una ficha visual coherente del personaje.
- Retratos editoriales de ficcion: producir portadas verticales (por ejemplo, 1248 x 1664) con iluminacion lateral suave y estilo 50 mm, como las muestras de la model card, para libros, relatos o fichas de juego.
- Storyboards y series narrativas: encadenar prompts que recorren escenas de un dia (manana junto a la ventana, noche en un cine) conservando la misma protagonista, gracias a que la identidad reside en el trigger.
- Pruebas A/B de adaptadores LoRA: utilizar el flujo JSON y el nodo de seed con valor fijo para comparar V3 y V4, o distintas intensidades, sin variar prompt, checkpoint, lienzo ni sampler; es un protocolo experimental directo para evaluar el efecto del adaptador.
- Produccion de concept art en pipelines de ComfyUI: cargar el LoRA en `ComfyUI/models/loras/` (el flujo de ejemplo espera una subcarpeta `Moss`) y encadenarlo a nodos de postprocesado o upscaling para flujos de generacion por lotes.
- Prototipado de identidad de marca o personaje antes de invertir en entrenamiento completo: el LoRA permite validar un diseno de personaje en horas con un archivo de 149 MB, sin reentrenar el modelo base.
- Material audiovisual de segunda pantalla: generar variantes del personaje para mockups, posters y banners con el mismo rostro, manteniendo el prompt en ingles o chino segun el publico objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma especifica. El adaptador pesa 149 MB (safetensors), pero el requisito real depende del modelo de difusion base MOSS-Image, del codificador de texto y del VAE cargados de forma simultanea.
- El flujo de ejemplo referencia `Moody-Moss-Mix-V6_00001__clean-int8_convrot.safetensors` (modelo de difusion cuantizado a int8), `mossImage_sft_txt_int8.safetensors` (text encoder int8) y `flux2-vae.safetensors`; el uso de variantes int8 sugiere despliegue en GPU de gama consumer, aunque no se publica una cifra de VRAM minima.
- GPU recomendadas: no disponible. No hay datos especificos para A100, H100, RTX 4090 ni otras tarjetas en la informacion proporcionada.
- Despliegue: ComfyUI (con flujo de ejemplo en JSON), sampler Euler / simple, 25 pasos, CFG 3.0, Shift 5.0; resolucion de referencia para vertical 1248 x 1664 (en configuraciones antiguas, 896 x 1152 o 1024 x 1024).
- Latencia y throughput: no disponibles.
- No se proporcionan opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) porque el adaptador es un LoRA de difusion, no un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SidelightGAL-Mya-MOSS (V4) | LoRA de personaje | OpenMOSS-Team/MOSS-Image-Base | No disponible (149 MB de pesos) | No aplica | other | Hugging Face (repo `yinhades/SidelightGAL-Mya-MOSS`), 0 descargas y 0 likes en el momento de la consulta |
| SidelightGAL-Mya-MOSS (V3) | LoRA de personaje | OpenMOSS-Team/MOSS-Image-Base | No disponible (149 MB de pesos) | No aplica | other | Hugging Face, en el mismo repositorio |
| SidelightGAL-Mya-Krea2 | LoRA de personaje | Krea 2 | No disponible | No aplica | No disponible | Hugging Face (`yinhades/SidelightGAL-Mya-Krea2`) |
| Otros LoRA de personaje en MOSS-Image | LoRA de personaje | MOSS-Image | No disponible | No aplica | No disponible | No disponible en la informacion proporcionada |

No se dispone de benchmarks del LoRA ni de comparativas cuantitativas con alternativas; la unica diferencia documentada entre V3 y V4 es la compatibilidad con el flujo JSON incluido (V4) y el conjunto de muestras de cada version.

## Limitaciones y advertencias

- Es un adaptador de un personaje ficticio concreto: no sirve para generacion general de imagenes ni para otros personajes distintos de Mya. El trigger "Mya-2" es obligatorio para invocar la identidad.
- La licencia "other" no detalla condiciones de uso comercial ni de redistribucion de imagenes generadas; hay que consultar el repositorio del autor antes de usar el personaje en produccion.
- No hay datos de evaluacion, benchmarks, ni de sesgos del adaptador; el riesgo de artefactos o alucinacion visual (manos, ojos, proporciones) no esta medido y depende en gran parte del modelo base.
- Uso de idiomas limitado a ingles y chino en la documentacion; no se garantiza comportamiento fiable en castellano.
- El flujo de ComfyUI depende de tres modelos externos cuyos nombres exactos se documentan (`Moody-Moss-Mix-V6_00001__clean-int8_convrot.safetensors`, `mossImage_sft_txt_int8.safetensors`, `flux2-vae.safetensors`) y que no se distribuyen en el repositorio; su disponibilidad puede cambiar.
- La ruta de LoRA guardada en el JSON incluye una subcarpeta `Moss`; si no coincide con la instalacion local hay que reseleccionar el archivo.
- La model card advierte de una discrepancia entre el selector de resolucion del flujo (4:3) y el prompt (3:4): hay que comprobar que la altura sea mayor que la anchura antes de lanzar la generacion vertical.
- El personaje es un diseno original de SidelightStudio; la reproduccion de personas reales o la venta de imagenes del personaje puede requerir permiso explicito, no documentado.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad o calidad en produccion.
- El adaptador usa imagenes sinteticas propias para entrenar; no hay garantia de variedad de edades, etnias o iluminaciones fuera de las condiciones de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yinhades/SidelightGAL-Mya-MOSS
- Pesos V4 (149 MB): https://huggingface.co/yinhades/SidelightGAL-Mya-MOSS/resolve/main/Mya-2_MOSS_V4.safetensors?download=true
- Pesos V3 (149 MB): https://huggingface.co/yinhades/SidelightGAL-Mya-MOSS/resolve/main/Mya-2_MOSS_V3.safetensors?download=true
- Flujo de ComfyUI (JSON): https://huggingface.co/yinhades/SidelightGAL-Mya-MOSS/resolve/main/MOSS-C_Example.json?download=true
- Version para Krea 2: https://huggingface.co/yinhades/SidelightGAL-Mya-Krea2
- Coleccion de LoRAs de personajes: https://huggingface.co/collections/yinhades/sidelightgal-original-character-loras
- Civitai (V4): https://civitai.red/models/3057901
- Imagen de portada en Civitai: https://civitai.red/images/150693775
- Imagen de muestra en Civitai: https://civitai.red/images/150693807
- Galeria de retratos: https://huggingface.co/yinhades/SidelightGAL-Mya-MOSS/resolve/main/%E5%AE%AB%E6%A0%BC_3x4_%E5%B8%A6%E6%A0%87%E6%B3%A8.jpg
- Muestra V4 01: https://huggingface.co/yinhades/SidelightGAL-Mya-MOSS/resolve/main/Mya_MOSS_V4_Example_1.png?download=true
- Muestra V4 02: https://huggingface.co/yinhades/SidelightGAL-Mya-MOSS/resolve/main/Mya_MOSS_V4_Example_2.png?download=true
- Muestra V3 01: https://huggingface.co/yinhades/SidelightGAL-Mya-MOSS/resolve/main/Mya_MOSS_V3_Example_1.png?download=true
- Muestra V3 02: https://huggingface.co/yinhades/SidelightGAL-Mya-MOSS/resolve/main/Mya_MOSS_V3_Example_2.png?download=true
- Perfil del autor: https://huggingface.co/yinhades
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
