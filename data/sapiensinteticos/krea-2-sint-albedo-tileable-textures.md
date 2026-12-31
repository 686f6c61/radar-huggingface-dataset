# Sapiensinteticos/Krea-2-Sint-Albedo-Tileable-Textures

## Resumen

Krea 2 Sint Albedo Tileable Textures es un adaptador LoRA de generacion de texto a imagen desarrollado por Sapiensinteticos, publicado bajo la licencia propietaria `sint-fyi-model-license`. Su proposito concreto es convertir modelos base como Krea 2 Turbo, MOSS Image o Z-Image Turbo en una herramienta especializada en mapas de albedo planos, cenitales y sin iluminacion, pensados para texturas repetibles (tileables) de videojuegos y activos 3D.

El adaptador se activa con la palabra clave `sintalbedo` y esta disenado para generar patrones cuadrados que se repiten sin costuras, algo que en Krea 2 se consigue sin nodos de tiling adicionales. Se distribuye en cuatro variantes de pesos compatibles con distintos modelos base, con tamanos de fichero entre 138 MB y 218 MB, lo que lo hace muy ligero frente a modelos completos.

Su relevancia actual radica en que resuelve una tarea muy especifica de la produccion de videojuegos (generar mapas de difusion listos para el motor grafico) con pocos pasos de inferencia (9 a 10 steps, CFG 1, sampler euler) y resoluciones de hasta 2048x2048, sin necesidad de infraestructura GPU propia si se consume a traves de las APIs o interfaces web que el autor ofrece.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de pesos para modelos de difusion de texto a imagen) |
| Parametros totales | no disponible (tamano de fichero de 138 MB a 218 MB segun variante) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de generacion de imagen, no texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | `sint-fyi-model-license` (licencia propietaria, enlazada en LICENSE.md del repositorio) |
| Formato de pesos | safetensors (integracion con diffusers; uso en ComfyUI) |

| Parametro | Valor |
|---|---|
| Modelo base | krea/Krea-2-Turbo (relacion: adapter) |
| Variantes incluidas | `krea-2-sint-albedo-tileable-textures_krea-1-0.safetensors` (218 MB, Krea 2); `krea-2-sint-albedo-tileable-textures_zit-1-0.safetensors` (162 MB, Z-Image Turbo); `krea-2-sint-albedo-tileable-textures_moss-1-1.safetensors` (138 MB, MOSS 1.1); `krea-2-sint-albedo-tileable-textures_moss-1-0.safetensors` (138 MB, MOSS 1.0) |
| Palabra de activacion | `sintalbedo` |
| Pipeline | text-to-image |
| Libreria | diffusers |
| Tamano del repositorio | 0.7 GB |
| Fecha de creacion | 2026-11-28 |
| Ultima actualizacion | 2026-12-28 |
| Descargas | 2993 |
| Likes | 2 |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de pesos adaptadores de bajo rango que se cargan sobre un modelo de difusion base congelado. La model card indica compatibilidad con Krea 2, MOSS Image (versiones 1.0 y 1.1) y Z-Image Turbo, y en la descripcion textual se menciona tambien Qwen-Image 2.1 como modelo base transformable en "maquina de texturas". Cada variante tiene su propio fichero safetensors, por lo que el adaptador no es universal: debe elegirse el fichero correspondiente al modelo base que se vaya a usar.

La model card no proporciona detalles sobre el dataset de entrenamiento, el numero de imagenes, el metodo de entrenamiento, el rango del LoRA ni el uso de tecnicas como RLHF o DPO, que por otra parte no aplican al entrenamiento de adaptadores de difusion. La innovacion principal es de comportamiento: el adaptador fuerza salidas planas, cenitales, sin iluminacion y repetibles, e incluye ajustes recomendados de fuerza (1.0 como valor por defecto; en Krea 2, 0.8 conserva mas profundidad pero puede inclinar la camara, y 1.2 aplana mas con menor escala; en MOSS 1.1 se recomienda mantener 1.0 porque bajar la fuerza reordena el patron sin recuperar profundidad) y la restriccion de generar solo en formato cuadrado, ya que los encuadres anchos rompen la repeticion.

## Capacidades

- Generacion de mapas de albedo (mapas de difusion) planos y sin iluminacion a partir de descripciones textuales de materiales.
- Generacion de texturas tileables (repetibles sin costuras) para activos de videojuegos en Krea 2 sin nodos de tiling adicionales.
- Salidas en resolucion hasta 2048x2048 en formato cuadrado.
- Inferencia con muy pocos pasos (9 a 10 steps), CFG 1 y sampler euler, segun las recetas publicadas.
- Especializacion en categorias de material concretas: roca volcanica, adoquin con musgo, cristal alienigena, hierba estilizada, paneles metalicos de ciencia ficcion, arcilla agrietada, entre otras.
- Compatible con flujos de trabajo en ComfyUI (carpeta `models/loras`) y con la libreria diffusers.
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de pensamiento (thinking mode), vision ni audio.

## Casos de uso

- Produccion de texturas para videojuegos indie: generar mapas de difusion de materiales (roca, hierba, metal, arcilla) en 2048x2048 con 9-10 pasos y CFG 1 reduce el coste de creacion de assets; el adaptador ya entrega albedo plano sin iluminacion, que es el formato que consumen los motores graficos.
- Prototipado rapido de entornos 3D: con la palabra clave `sintalbedo` y una descripcion del material se obtienen patrones repetibles en cuadrado que pueden aplicarse a superficies grandes sin costuras visibles, acelerando la iteracion de niveles en fases tempranas.
- Generacion de activos bajo demanda mediante API: el modelo `krea-2-sint-albedo` esta disponible en la API de Sapiens Sinteticos a 0,05 USD por imagen, con activacion automatica del trigger, lo que permite integrar la generacion en pipelines de produccion sin GPU propia.
- Agentes autonomos con pago por llamada: el endpoint x402 (`POST https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-sint-albedo`) permite a agentes con monedero pagar en USDC sobre Base, util para pipelines automatizados de generacion de assets.
- Estilo artistico consistente en packs de texturas: las recetas publicadas fijan seed (101), pasos y sampler, de modo que cambiando solo el material se obtienen texturas de la misma familia visual, adecuadas para un unico conjunto de assets coherente.
- Uso sin infraestructura local: la generacion en navegador mediante AItag Connect (0,05 USD por imagen) o en Civitai permite a artistas evaluar el adaptador sin instalar ComfyUI ni disponer de GPU.
- Flujos de trabajo existentes en ComfyUI: colocar el fichero safetensors en `models/loras` y cargarlo sobre Z-Image Turbo, MOSS Image o Krea 2 permite reutilizar pipelines ya montados con la fuerza y los pasos recomendados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El adaptador ocupa entre 138 MB y 218 MB, pero el requisito real de VRAM depende del modelo base (Krea 2 Turbo, MOSS Image o Z-Image Turbo) sobre el que se aplique, cuyas especificaciones no se detallan.
- GPU recomendadas: no disponible; depende del modelo base seleccionado.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de la resolucion de salida (las recetas usan 2048x2048, lo que aumenta la memoria necesaria).
- Opciones de despliegue: ComfyUI (carpeta `models/loras`), libreria diffusers, API de Sapiens Sinteticos, AItag Connect en navegador y Civitai sin instalacion.
- Latencia y throughput estimados: no disponible.
- Inferencia en numero de pasos: 9 a 10 steps con CFG 1 y sampler euler segun las recetas publicadas (una receta de arcilla agrietada indica 30 steps, aunque el texto aparece cortado en la model card).

## Comparativa con modelos similares

| Modelo | Naturaleza | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Sint Albedo Tileable Textures | LoRA para texturas de albedo tileables | 138-218 MB por variante | no disponible | `sint-fyi-model-license` (propietaria) | Hugging Face, ComfyUI, API, AItag Connect, Civitai |
| Krea 2 Turbo | Modelo base de difusion | no disponible | no disponible | no disponible | krea/Krea-2-Turbo |
| MOSS Image (1.0 / 1.1) | Modelo base de difusion | no disponible | no disponible | no disponible | No detallado en la ficha |
| Z-Image Turbo | Modelo base de difusion | no disponible | no disponible | no disponible | No detallado en la ficha |

No hay en la informacion disponible datos de rendimiento ni modelos LoRA equivalentes de albedo tileable con los que comparar directamente. Los tres modelos citados en la tabla son los modelos base soportados por el adaptador, no alternativas equivalentes en funcionalidad.

## Limitaciones y advertencias

- Licencia propietaria `sint-fyi-model-license`: las condiciones para uso comercial, redistribucion o despliegue en produccion no se detallan en la informacion disponible y deben revisarse en el fichero LICENSE.md del repositorio.
- Las generaciones solo funcionan correctamente en formato cuadrado; los encuadres anchos rompen la repeticion (tileado).
- La fuerza del LoRA afecta al resultado: en Krea 2, bajar a 0.8 puede inclinar la camara; en MOSS 1.1, bajar de 1.0 reordena el patron sin recuperar profundidad. Usar los valores recomendados (1.0) es importante para resultados predecibles.
- Cada fichero safetensors corresponde a un modelo base concreto; cargar la variante equivocada sobre otro modelo puede producir resultados degradados.
- El adaptador no elimina la posibilidad de alucinacion o artefactos visuales propios del modelo de difusion subyacente (repeticiones, incoherencias de material, costuras en bordes), y la informacion disponible no documenta tasas de fallo.
- No hay datos sobre sesgos del conjunto de entrenamiento ni sobre el rendimiento en materiales fuera de los casos documentados (5 recetas publicadas).
- No hay informacion sobre requisitos de VRAM ni sobre comportamiento en resoluciones distintas de 2048x2048.
- Las recetas publicadas fijan seed (101), pasos y sampler; desviarse de ellos puede cambiar la reproducibilidad.
- El numero de likes (2) y las descargas (2993) sugieren un modelo de adopcion reciente; no hay evidencia de pruebas extensivas en produccion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Albedo-Tileable-Textures
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Ficha en Civitai: https://civitai.com/models/3049124
- Civitai (mirror): https://civitai.red/models/3049124
- AItag Connect (generacion en navegador): https://www.aitag.app/connect/krea-2-sint-albedo?utm_source=huggingface&utm_medium=card&utm_campaign=krea-2-sint-albedo
- Precios de la API: https://www.sapiensinteticos.com/en/api-pricing
- Endpoint x402: https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-sint-albedo
- Licencia (referencia): LICENSE.md en el repositorio de Hugging Face
