# Rupert-Griffin12/Naidan-CyberMale

## Resumen

Naidan-CyberMale es un LoRA de generacion de imagen texto-a-imagen centrado en la representacion de personajes masculinos con modificaciones corporales ciberneticas de estetica cyberpunk. Lo publica el usuario Rupert-Griffin12 dentro de su coleccion "Naidan", orientada a personajes y vestuario, y se distribuye como archivo unico de difusion (single-file) compatible con ComfyUI y con checkpoints tipo Krea 2.

El adaptador no se limita al rostro: cubre ojos, sienes, orejas, mandibula, cuello, nuca, manos, brazos, hombros, torax, abdomen, caderas, piernas, espalda y columna, manteniendo el fisico masculino natural, dos brazos y dos piernas y ropa de uso cotidiano. El entrenamiento se hizo con 150 imagenes realistas que varian edad, apariencia, vestuario, entorno y localizacion de las protesis.

Es relevante ahora porque los flujos de generacion de imagen con checkpoints de nueva generacion (Krea 2) demandan adaptadores pequenos y ligeros que inyecten conceptos muy especificos sin reentrenar el modelo base; este LoRA ocupa unos 228,6 MB y se integra con un unico token disparador (`cyberprostheticmaleconcept`), lo que simplifica su uso en pipelines de produccion visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion texto-a-imagen; libreria `diffusion-single-file` |
| Parametros totales | No disponible (no se publica el conteo de parametros; el archivo pesa 228,6 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible. Se publica un unico archivo `.safetensors`; los ejemplos usan el checkpoint `darkbeast3_krea2_fp8` |
| Idiomas soportados | Zh, en (prompts y documentacion en chino e ingles) |
| Licencia | MITNC-1.0 (licencia "other" con nombre `mitnc-1.0`; la seccion 2 excluye a Anthropic y a las partes relacionadas que define) |
| Formato de pesos | Safetensors (archivo unico `CyberPeopleV1--v3260837.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA de difusion que se aplica sobre un checkpoint de la familia Krea 2. El repositorio contiene un unico archivo de pesos en formato safetensors, sin arquitectura propia de red neuronal mas alla del adaptador de bajo rango que se inyecta en el modelo base: no hay backbone de lenguaje ni modulo de atencion de contexto textual propio, por lo que todas las capacidades de generacion dependen del checkpoint sobre el que se carga.

El conjunto de entrenamiento documentado consta de 150 imagenes realistas con diversidad de edad, apariencia fisica, vestuario, entorno y region corporal modificada. El concepto se activa con el token `cyberprostheticmaleconcept`, con un rango de peso recomendado de 0,7 a 1,0 (el autor sugiere partir de 0,8). En los ejemplos publicados se registro un ajuste de LoRA 0,85, 22 pasos, CFG 1,25 y muestreador Euler con planificador simple, sobre el checkpoint `darkbeast3_krea2_fp8`, con otros LoRA adicionales cargados en el mismo ejemplo. No se publican detalles de resolucion de entrenamiento, tasa de aprendizaje, numero de epocas ni composicion exacta de captions o del dataset original.

## Capacidades

- Generacion de imagen texto-a-imagen de personajes masculinos realistas con implantes y protesis ciberneticas.
- Control de la localizacion de la modificacion: facial sutil, un solo miembro, piernas ciberneticas, torax, columna expuesta o combinaciones de cara, brazos y piernas.
- Separacion explicita del concepto frente a protesis medicas: admite prompts negativos como `medical prosthesis, hospital equipment, extra arms, extra legs, malformed limbs, duplicate limbs`.
- Mantenimiento de la anatomia: dos brazos, dos piernas, fisico masculino normal y ropa de uso cotidiano.
- Integracion con ComfyUI mediante archivo unico de difusion y carga de LoRA.
- Prompting bilingue chino e ingles.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de un modelo de lenguaje: es exclusivamente un adaptador de generacion de imagen.
- No dispone de modo de pensamiento ni de capacidad de audio o video.

## Casos de uso

- Concept art de personajes cyberpunk: generar hojas de personaje masculino con implantes en localizaciones concretas usando el token `cyberprostheticmaleconcept` y ajustando el peso del LoRA entre 0,7 y 1,0 segun el checkpoint.
- Prototipado rapido de vestuario y maquillaje para produccion audiovisual: obtiene variaciones de personaje con ropa cotidiana y modificaciones ciberneticas sin cambiar el fisico base.
- Direccion de arte para videojuegos: composicion de variantes de enemigos o NPC con protesis localizadas (por ejemplo, `cybernetic arm and chest` o `cybernetic back and spine`) para iterar sobre un mismo diseño.
- Creacion de imagenes promocionales de cosplay y merchandising: use un archivo de 228,6 MB cargado en ComfyUI con el planificador Euler simple para reproducir el estilo de los ejemplos publicados.
- Generacion en lote para mobiliario de citas de ciencia ficcion: la ligereza del adaptador permite mantener el LoRA cargado junto a otros adaptadores (los ejemplos usan multiples LoRA a la vez) para cubrir varios conceptos en una misma sesion.
- Comparativa de conceptos en una coleccion de ilustracion: al usar un token disparador propio y un rango de peso estrecho, permite mostrar de forma consistente la misma estetica de aumentacion cibernetica dentro de una serie de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada para el LoRA; el consumo depende del checkpoint Krea 2 sobre el que se carga. El adaptador ocupa 228,6 MB en disco y se suma al peso del modelo base en VRAM.
- GPU recomendadas: no disponibles; no se publica ninguna referencia de GPU en la model card.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; el archivo es ligero, pero el checkpoint base y el uso de otros LoRA concurrentes determinan la viabilidad en GPU de gama de consumo.
- Opciones de despliegue: ComfyUI, dado que la libreria declarada es `diffusion-single-file` y el repositorio incluye solicitud de carga como LoRA; no hay despliegue server-side documentado como vLLM, TGI o llama.cpp (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles.
- Los ejemplos publicados usan el checkpoint `darkbeast3_krea2_fp8`, el muestreador Euler, planificador simple, 22 pasos y CFG 1,25, parametros utiles para reproducir resultados.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del archivo | Disparador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-CyberMale | LoRA sobre Krea 2 | 228,6 MB | `cyberprostheticmaleconcept` | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Strange-Mask-Male-Concept | Modelo de concepto de mascaras masculinas, mismo autor | No disponible | No disponible | No disponible | Hugging Face |
| Checkpoint Krea 2 (`darkbeast3_krea2_fp8`) | Modelo base de difusion | No disponible en la informacion | No aplica | No disponible | Usado como base en los ejemplos |

## Limitaciones y advertencias

- Sesgo de generacion: el LoRA esta entrenado con 150 imagenes de personas masculinas realistas; puede repetir fisicos, edades y estilos de vestuario similares segun el checkpoint y la fuerza del peso.
- Riesgo de artefactos anatomicos: el propio autor sugiere tres prompts negativos por aparicion de miembros duplicados o malformados (`extra arms, extra legs, malformed limbs, duplicate limbs`, y tambien `malformed limbs`), lo que indica riesgo de obscuras en la generacion de piernas y brazos.
- Ambiguedad conceptual: el autor advierte de que debe especificarse el lado, el punto de union, las articulaciones y los materiales de la protesis; sin esos detalles el modelo tiende a producir protesis genericas o de aspecto medico.
- Dependencia del modelo base: el rendimiento no puede evaluarse de forma aislada; los resultados dependen del checkpoint y de la combinacion con otros LoRA.
- Restriccion de licencia: MITNC-1.0 excluye en su seccion 2 a Anthropic y a las partes relacionadas que la propia licencia define, por lo que el uso por parte de esas entidades requiere revision legal. Los derechos de terceros y las licencias upstream no se modifican.
- Ausencia de datos de evaluacion: no hay resultados de benchmarks, GPU recomendadas ni metricas de latencia publicadas.
- Soporte de idiomas limitado a chino e ingles en la documentacion; no se documenta comportamiento con prompts en castellano.
- Uso comercial: la licencia es "other" con nombre `mitnc-1.0`; debe verificarse el archivo LICENSE completo antes de usar el modelo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-CyberMale
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-CyberMale/blob/main/LICENSE
- Pesos: https://huggingface.co/Rupert-Griffin12/Naidan-CyberMale/resolve/main/CyberPeopleV1--v3260837.safetensors?download=true
- Comprobacion de integridad: https://huggingface.co/Rupert-Griffin12/Naidan-CyberMale/blob/main/SHA256SUMS.txt
- Portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de personas y vestuario: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/people
- Mascaras y disfraces especulativos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/people/people-costume
- Version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3260837
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2884772
- Ejemplo 01 (Civitai): https://civitai.com/images/140764853
- Ejemplo 02 (Civitai): https://civitai.com/images/140764851
- Ejemplo 03 (Civitai): https://civitai.com/images/140764850
- Ficha original en Civitai: https://civitai.com/models/2884772
- Version en Civitai: https://civitai.com/models/2884772?modelVersionId=3260837
- Obra relacionada: https://huggingface.co/Rupert-Griffin12/Naidan-Strange-Mask-Male-Concept
- Coleccion: https://huggingface.co/collections/Rupert-Griffin12/naidan-07-people-and-wardrobe-6b339d4abcea3e87479c06fe
