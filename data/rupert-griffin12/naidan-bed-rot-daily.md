# Rupert-Griffin12/Naidan-Bed-Rot-Daily

## Resumen

Naidan-Bed-Rot-Daily (en chino, 卧室日常 · Bed Rot Daily) es un pack de adaptadores LoRA de difusion para generacion de imagenes de texto a imagen, publicado por el usuario Rupert-Griffin12 en Hugging Face el 29 de diciembre de 2026. No es un modelo base: son pesos LoRA de un solo archivo (formato safetensors) que se cargan sobre dos checkpoints distintos, denominados Krea 2 y MOSS Image, ambos orientados a la generacion fotorrealista de escenas cotidianas en interiores.

El adaptador especializa al modelo base en la estetica de "bed rot": instantaneas de movil tomadas en habitaciones en penumbra, con iluminacion mixta de lampara calida y pantalla de movil o portatil en tono azul frio, ruido fino en las sombras y angulos inclinados o bajos. El prompt cue de activacion es `bedrotdaily` y se recomienda una estructura concreta de prompt que especifica numero de personas, atributos fisicos, accion, escenario y una frase final de luz y fotografia.

El repositorio ocupa 0,4 GB e incluye dos variantes: una de 234,7 MB para Krea 2 y otra de 148,7 MB para MOSS Image. La licencia es `mitnc-1.0` (etiquetada como `other`), con solo 19 descargas y 1 like en el momento de la consulta, lo que lo situa como un recurso muy nicho y de reciente publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion text-to-image (bases Krea 2 y MOSS Image); arquitectura del modelo base no disponible |
| Parametros totales | no disponible (peso de los adaptadores: 234,7 MB Krea 2 / 148,7 MB MOSS Image) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de difusion) |
| Tipos de cuantizacion | no especificado; los checkpoints de prueba se citan en bf16 (`darkbeast5C_K2T_bf16`, `pornmasterMoss_mix_v2_bf16`) |
| Idiomas soportados | zh, en |
| Licencia | mitnc-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (single-file LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango bajo pensado para inyectarse en modelos de difusion de texto a imagen. La model card no publica detalles sobre la arquitectura del modelo base (no se indica si es U-Net o DiT, ni el backbone de texto), ni el numero de rango de las matrices LoRA, ni los datos de entrenamiento, ni el numero de pasos, ni el dataset utilizado. Tampoco se documenta el uso de tecnicas como DPO, RLHF o refinamiento especifico.

Lo unico documentado es el procedimiento de uso y los ajustes de inferencia recomendados por el autor. Para Krea 2 se probo con el checkpoint `darkbeast5C_K2T_bf16` a 8 pasos, CFG 1, sampler Euler con schedule simple y fuerza de LoRA 1.0. Para MOSS Image se probo con `pornmasterMoss_mix_v2_bf16` a 35 pasos, CFG 3, sampler `er_sde` con schedule simple y fuerza de LoRA 1.0. En ambos casos el autor indica que las imagenes de prueba se generaron solo con este LoRA, aunque algunas muestras publicadas combinan otros LoRA adicionales.

## Capacidades

- Generacion de imagenes de texto a imagen en interiores: dormitorios, sofas y colchones en el suelo.
- Control de composicion mediante prompt estructurado: numero de personas, apariencia (etnia, edad exacta de 21 a 24 anos, peinado, ropa y calzado), accion y escenario.
- Reproduccion de una estetica fotografica concreta: iluminacion mixta calida y azul, ruido fino en sombras, angulos de camara inclinados y bajos, aspecto de captura con movil.
- Estilizacion de objetos de escena: ropa de cama arrugada, pijamas, mantas, aperitivos y comida para llevar.
- Compatibilidad con ComfyUI y con el ecosistema de single-file de difusion (etiquetas `comfyui`, `diffusion-single-file`).
- Soporte de prompts en chino y en ingles.
- Capacidad de combinacion con otros LoRA (el autor documenta muestras con LoRA adicionales apilados).
- No dispone de tool calling, razonamiento multi-paso, agentes ni capacidades de vision, audio o generacion de codigo: es exclusivamente un adaptador de generacion de imagenes.

## Casos de uso

- Ilustracion de estilo de vida en redes sociales: generar imagenes de "bed rot" para publicaciones o moodboards usando el prompt cue `bedrotdaily` seguido de la descripcion de personas y escena, aprovechando la estetica de captura con movil que el autor documenta.
- Prototipado de escenas para guiones o storyboards: permite fijar numero de personajes, edades y vestuario en el prompt, util para previsualizar planos de interiores sin sesion fotografica.
- Creacion de fondos y escenas interioristas para productos textiles: ropa de cama, pijamas o mantas pueden colocarse en escenas con luz calida de lampara y pantalla fria, un esquema de luz definido y reproducible.
- Generacion de variantes con consistencia de estilo en produccion creativa: al ser un LoRA de un solo archivo, se puede aplicar a multiples prompts sobre el mismo checkpoint base (Krea 2 o MOSS Image) manteniendo la estetica comun.
- Composicion de packs visuales para moda o catalogo editorial: la especificacion de ropa y calzado en el prompt, junto con angulos bajos y ruido fino, permite construir series coherentes de imagenes.
- Integracion en pipelines de ComfyUI para estudio de diseno: el repositorio publica ajustes de inferencia probados (8 pasos y CFG 1 en Krea 2; 35 pasos y CFG 3 en MOSS Image), lo que reduce la busqueda de hiperparametros en produccion.
- Generacion de imagenes de referencia para preproduccion audiovisual: la posibilidad de fijar edad, etnia y accion de cada persona en el prompt facilita la consistencia entre planos de una misma secuencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas ni comparativas numericas); solo describe cualitativamente las imagenes de ejemplo y los ajustes de inferencia usados para generarlas.

## Requisitos de hardware

- El adaptador LoRA ocupa 234,7 MB (Krea 2) y 148,7 MB (MOSS Image), por lo que la VRAM necesaria depende del checkpoint base sobre el que se cargue, no del LoRA en si. La VRAM del modelo base no esta documentada en la informacion disponible.
- Los checkpoints de prueba citados (`darkbeast5C_K2T_bf16` y `pornmasterMoss_mix_v2_bf16`) se indican en bf16, lo que en modelos de difusion de imagen suele implicar decenas de GB de VRAM en precision completa; el dato concreto no esta disponible.
- No se indica si cabe en GPU de consumo (RTX 4090, RTX 3090, etc.); no disponible.
- Opciones de despliegue documentadas: ComfyUI (etiqueta `comfyui` y formato `diffusion-single-file`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles. Lo unico registrado son los pasos de muestreo utilizados en las imagenes de prueba: 8 pasos con CFG 1 (Krea 2) y 35 pasos con CFG 3 (MOSS Image).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Bed-Rot-Daily | LoRA de difusion text-to-image (bases Krea 2, MOSS Image) | Adaptador de 234,7 MB / 148,7 MB; base no disponible | no aplica | mitnc-1.0 | Hugging Face y Civitai (19 descargas) |
| Naidan-University-Classroom (mismo autor) | LoRA de difusion text-to-image | no disponible | no aplica | no disponible en la informacion suministrada | Hugging Face |
| Naidan-Chinese-Dorm (mismo autor) | LoRA de difusion text-to-image | no disponible | no aplica | no disponible en la informacion suministrada | Hugging Face |
| Naidan-Cramped-Private-Space (mismo autor) | LoRA de difusion text-to-image | no disponible | no aplica | no disponible en la informacion suministrada | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks, FID u otros) para contrastar este adaptador con los modelos de la misma serie ni con otros LoRA de escenas de interior, por lo que la comparativa se limita a disponibilidad y encuadre tematico.

## Limitaciones y advertencias

- El modelo es un LoRA, no un modelo completo: requiere cargar un checkpoint base compatible (Krea 2 o MOSS Image) para funcionar. Usarlo con una base distinta puede degradar la calidad.
- La licencia `mitnc-1.0` figura como `other` en Hugging Face; sus terminos no estan detallados en la informacion disponible, por lo que hay que revisar el archivo LICENSE antes de cualquier uso comercial.
- El contenido de las muestras y de los checkpoints de prueba tiene connotaciones de contenido para adultos (se citan checkpoints con nombres que apuntan a ese ambito), lo que puede limitar su uso en entornos profesionales o en productos dirigidos a publico general.
- El prompt recomienda especificar edades concretas de 21 a 24 anos, lo que refleja la orientacion del autor hacia personajes adultos; el uso con otros rangos de edad no esta documentado y debe evitarse en entornos sensibles.
- Riesgo de alucinacion y artefactos visuales propios de los modelos de difusion: manos, textos en la imagen, simetrias de mobiliario y coherencia de las extremidades no estan garantizados y no se han publicado evaluaciones al respecto.
- No hay datos de sesgos de generacion (representacion de etnias, genero, tipos de cuerpo) mas alla de la especificacion manual en el prompt.
- La model card esta mayoritariamente en chino; solo se proporciona documentacion resumida en ingles, lo que puede dificultar la interpretacion de los parametros recomendados.
- El repositorio es muy reciente (creado el 29 de diciembre de 2026) y con traccion baja (19 descargas, 1 like): no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se documentan versiones cuantizadas ni pesos GGUF/ONNX del adaptador; solo safetensors.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Bed-Rot-Daily
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Bed-Rot-Daily/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Bed-Rot-Daily/blob/main/SHA256SUMS.txt
- Descarga Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Bed-Rot-Daily/resolve/main/bedrotdaily_krea2--v3486663.safetensors?download=true
- Descarga MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Bed-Rot-Daily/resolve/main/bedrotdaily_moss--v3486604.safetensors?download=true
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de escenas y espacios: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Serie de campus y espacios habitados: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-campus
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3062993
- Modelo en Civitai: https://civitai.com/models/3062993
- Version Krea 2 en Civitai: https://civitai.com/models/3062993?modelVersionId=3486663
- Version MOSS Image en Civitai: https://civitai.com/models/3062993?modelVersionId=3486604
- Imagenes de ejemplo en Civitai: https://civitai.com/images/150034337, https://civitai.com/images/150034343, https://civitai.com/images/150034361, https://civitai.com/images/150029559, https://civitai.com/images/150029564
- Modelo relacionado (University Classroom): https://huggingface.co/Rupert-Griffin12/Naidan-University-Classroom
- Modelo relacionado (Chinese Dorm): https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Dorm
- Modelo relacionado (American Dorm): https://huggingface.co/Rupert-Griffin12/Naidan-American-Dorm
- Modelo relacionado (Male Everyday Spaces): https://huggingface.co/Rupert-Griffin12/Naidan-Male-Everyday-Spaces
- Modelo relacionado (Cramped Private Space): https://huggingface.co/Rupert-Griffin12/Naidan-Cramped-Private-Space
