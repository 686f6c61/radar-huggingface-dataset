# Rupert-Griffin12/Naidan-Real-Fog-Day

## Resumen

Naidan-Real-Fog-Day es un LoRA de difusion para generacion de imagenes text-to-image especializado en escenas fotograficas reales de niebla densa diurna. Lo publica el autor Rupert-Griffin12 dentro de la serie "Naidan" (coleccion de estilos fotograficos y climaticos), y se distribuye en dos variantes single-file en formato safetensors: una para el checkpoint Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB). El objetivo es inyectar un aspecto climatico muy concreto: luz gris-blanca difusa y sin sombras, primer plano humedo con gotas de agua, y capas de niebla que se desvanecen progresivamente con la distancia.

El modelo resuelve un problema tipico de los modelos base de difusion: la niebla suele generarse como un velo uniforme o como "humo" generico, sin comportamiento optico coherente (atenuacion por distancia, contraste cercano, perdida de saturacion en el fondo). Aqui el LoRA se activa con la palabra clave `realfogday` y esta ajustado con 100 imagenes de calles, muelles de canal, paseos lacustres, pistas de parque, carreteras rurales, estaciones y puertos, con y sin personas.

Es relevante ahora porque el ecosistema de LoRAs para modelos de imagen de nueva generacion (Krea 2, MOSS Image) se esta consolidando como la via practica para los desarrolladores de controlar estilos fotograficos sin reentrenar el modelo base. El repo ocupa 0,4 GB y se publica bajo licencia MITNC 1.0 con etiquetas para ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion text-to-image; libreria `diffusion-single-file` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye en safetensors, compatible con checkpoints en fp16/bf16 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | other, `mitnc-1.0` |
| Formato de pesos | safetensors (single-file): `realfogday_krea2--v3510289.safetensors` (234,7 MB) y `realfogday_moss--v3510323.safetensors` (148,7 MB) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un modelo con arquitectura propia. El LoRA se aplica sobre dos checkpoints base distintos, lo que explica la existencia de dos ficheros:

- Variante Krea 2: probada sobre `darkbeast5C_K2T_bf16`, 8 pasos, CFG 1, sampler Euler con schedule simple.
- Variante MOSS Image: probada sobre `pornmasterMoss_mix_v2_bf16`, 35 pasos, CFG 3, sampler `er_sde` con schedule simple.

El entrenamiento se realizo con 100 imagenes de fotografia real en niebla diurna densa, cubriendo una lista concreta de escenarios: calles, muelles de canal, paseos ribereños, pistas de parque, carreteras rurales, estaciones y puertos, con y sin personas. Segun la model card, el objetivo estetico es una luz gris-blanca difusa sin sombras y de baja saturacion, con superficies mojadas y reflectantes en primer plano (barandillas, madera, piedra, piel) y una perdida de detalle y de color progresiva con la distancia. No se indica el numero de pasos de entrenamiento, el rango del LoRA ni la composicion completa del dataset; estos datos son no disponibles.

La receta de prompting que documenta el autor es relevante para la reproducibilidad: iniciar con `realfogday`, describir primero el escenario y las condiciones de luz, luego los detalles humedos del primer plano, luego la persona y finalmente las capas de niebla. Advierte explicitamente de no escribir "persona sosteniendo una camara", porque puede aparecer un fotografo extra en el encuadre. La fuerza recomendada del LoRA es 1,0.

## Capacidades

- Generacion de imagenes fotorrealistas de niebla densa diurna mediante difusion text-to-image.
- Aplicacion de un regimen optico especifico: detalle nitido en primer plano (aproximadamente uno o dos metros), ablandamiento a partir de los cinco metros, palidez gris a partir de los diez y desaparicion en blanco mas alla.
- Generacion de superficies humedas: gotas finas en barandillas, madera, piedra y piel; suelo mojado y brillante.
- Control de composicion mediante prompt en dos idiomas, chino e ingles, con la palabra clave de activacion `realfogday`.
- Escenas con personas o sin personas; la model card indica que tambien funciona en escenas para adultos.
- Integracion en ComfyUI y en pipelines basados en single-file safetensors; tan solo requiere cargar el LoRA sobre un checkpoint compatible.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o video.

## Casos de uso

- Direccion de arte para scene setting urbano: generacion de fondos de calle, muelle o estacion bajo niebla para moodboards y previsualizacion de proyectos audiovisuales, usando el LoRA sobre Krea 2 con 8 pasos, lo que permite iterar rapido con CFG 1.
- Produccion de stock fotografico climatico: series coherentes de imagenes de niebla con una estetica uniforme, aprovechando que el LoRA impone el mismo comportamiento de atenuacion en todas las composiciones.
- Edicion y ambientacion de escenas existentes en ComfyUI: aplicar el LoRA al final del pipeline para convertir una escena diurna despejada en una escena de niebla, o para reforzar la profundidad atmosferica de un render 3D.
- Diseño de niveles y matte painting para videojuegos: generacion de referencias de profundidad atmosferica (fog layers) que sirven como guia para la implementacion de niebla volumetrica por distancia.
- Ilustracion editorial y portadas: composiciones con presencia humana (por ejemplo, una figura con impermeable caminando hacia camara) donde la niebla delimita el plano focal y jerarquiza la lectura.
- Fotografia publicitaria de producto y moda con atmosfera humeda: primer plano con gotas y superficies mojadas, con fondo disuelto, util para campanas de impermeables, calzado o equipamiento de exterior.
- Generacion de variantes por checkpoint segun presupuesto de pasos: la variante MOSS Image admite 35 pasos y CFG 3 para mayor fidelidad, mientras que Krea 2 ofrece resultados con 8 pasos y CFG 1 para prototipado rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta configuraciones de muestreo (pasos, CFG y sampler) para las imagenes de ejemplo, sin metricas cuantitativas como FID, CLIP score o comparaciones numericas.

| Version | Checkpoint de prueba | LoRA | Pasos | CFG | Sampler y schedule |
|---|---|---|---|---|---|
| Krea 2 | `darkbeast5C_K2T_bf16` | 1 | 8 | 1 | Euler / simple |
| MOSS Image | `pornmasterMoss_mix_v2_bf16` | 1 | 35 | 3 | er_sde / simple |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el LoRA; el consumo depende del checkpoint base. El adaptador ocupa 234,7 MB (Krea 2) y 148,7 MB (MOSS Image) en disco.
- GPU recomendadas: no disponibles en la documentacion. Al tratarse de un LoRA de difusion text-to-image sobre modelos base, la VRAM vendra determinada por el checkpoint y la resolucion de salida, no por el adaptador.
- Cabida en GPU consumer: no disponible; depende del checkpoint base y de la resolucion, que no se documentan.
- Opciones de despliegue: ComfyUI (etiqueta oficial `comfyui`), y cualquier cargador de LoRA que acepte single-file safetensors para difusion. Compatible con el flujo habitual de carga de checkpoint mas LoRA con fuerza 1,0.
- Latencia y throughput estimados: no disponibles. La unica referencia indirecta es el coste de muestreo documentado: 8 pasos con CFG 1 en Krea 2 y 35 pasos con CFG 3 en MOSS Image.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad | Parametros / contexto |
|---|---|---|---|---|---|
| Naidan-Real-Fog-Day | LoRA de clima (niebla) | 0,4 GB de repo; 234,7 MB y 148,7 MB por fichero | MITNC 1.0 | Hugging Face y Civitai | no disponible |
| Naidan-Real-Rainy-Day | LoRA de clima (lluvia) | no disponible | no disponible | Hugging Face | no disponible |
| Naidan-Real-Snow-Day | LoRA de clima (nieve) | no disponible | no disponible | Hugging Face | no disponible |

Los dos modelos comparables son los otros dos trabajos de la misma serie climatologica del autor, orientados a lluvia y nieve respectivamente. No se dispone de datos de parametros, licencia ni rendimiento de esas fichas en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es `mitnc-1.0` bajo la etiqueta generica `other`; conviene revisar el fichero LICENSE enlazado antes de cualquier uso comercial, ya que no se describe en la model card que usos autoriza.
- La model card advierte de un artefacto concreto de prompting: si se escribe "una persona sosteniendo una camara", puede aparecer un fotografo adicional en el encuadre.
- El modelo esta entrenado sobre 100 imagenes, un volumen reducido; es esperable una cobertura limitada de escenas fuera de las categorias documentadas (calles, muelles, paseos, pistas, carreteras, estaciones y puertos).
- Solo se documentan prompt en chino e ingles; el comportamiento con otros idiomas no esta verificado.
- No existen metricas cuantitativas publicadas, por lo que no puede estimarse objetivamente la mejora frente a un prompt de niebla sin LoRA.
- El LoRA se valido con una fuerza de 1,0; no se documenta el efecto de valores superiores o inferiores.
- El fichero MOSS Image se probo sobre el checkpoint `pornmasterMoss_mix_v2_bf16`, y la model card menciona que el efecto se mantiene en escenas para adultos; conviene revisar la adecuacion del checkpoint base para el caso de uso previsto.
- Riesgo habitual de los modelos de difusion: artefactos anatomicos y de perspectiva en primer plano, y posible inconsistencia de la niebla cuando la escena incluye superficies reflectantes o fuentes de luz directa, no documentado como probado en estos casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Real-Fog-Day
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Real-Fog-Day/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Real-Fog-Day/blob/main/SHA256SUMS.txt
- Peso Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Real-Fog-Day/resolve/main/realfogday_krea2--v3510289.safetensors
- Peso MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Real-Fog-Day/resolve/main/realfogday_moss--v3510323.safetensors
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de luz y clima: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/light
- Subserie lluvia, nieve y niebla: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/light/light-weather
- Version Krea 2 en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3510289
- Version MOSS Image en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3510323
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3079237
- Modelo en Civitai: https://civitai.com/models/3079237
- Version Krea 2 en Civitai: https://civitai.com/models/3079237?modelVersionId=3510289
- Version MOSS Image en Civitai: https://civitai.com/models/3079237?modelVersionId=3510323
- Imagen de ejemplo 01 (MOSS Image): https://civitai.com/images/151711214
- Imagen de ejemplo 02 (Krea 2): https://civitai.com/images/151709349
- Imagen de ejemplo 03 (MOSS Image): https://civitai.com/images/151711234
- Imagen de ejemplo 04 (Krea 2): https://civitai.com/images/151709587
- Imagen de ejemplo 05 (MOSS Image): https://civitai.com/images/151711253
- Modelo relacionado (lluvia): https://huggingface.co/Rupert-Griffin12/Naidan-Real-Rainy-Day
- Modelo relacionado (nieve): https://huggingface.co/Rupert-Griffin12/Naidan-Real-Snow-Day
