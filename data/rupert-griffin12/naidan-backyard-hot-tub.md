# Rupert-Griffin12/Naidan-Backyard-Hot-Tub

## Resumen
Naidan-Backyard-Hot-Tub es un LoRA de imagen para generación de texto a imagen, publicado por Rupert-Griffin12, orientado a la representación de un jacuzzi de patio trasero cuadrado con revestimiento oscuro y borde blanco, o con pared frontal semitransparente. Se distribuye en dos variantes de pesos compatibles con dos checkpoints base distintos: Krea 2 y MOSS Image. El modelo está marcado como contenido para adultos ("not-for-all-audiences") y su temática incluye escenas maduras.

El repositorio pesa 0,4 GB en total y contiene dos ficheros safetensors de 234,7 MB (Krea 2) y 148,7 MB (MOSS Image). No requiere palabra de activación (trigger word): el autor recomienda empezar la instrucción con una de las frases de apertura usadas durante el entrenamiento, describiendo el ángulo de cámara (a la altura de los ojos, tres cuartos elevado o cenital), y después detallar a las personas, lo que ocurre sobre el agua y lo que se ve bajo ella. La licencia es MITNC-1.0, con una cláusula que excluye a Anthropic y a las partes relacionadas que define.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (LoRA de difusión para modelos de texto a imagen; no se especifica si el backbone es transformer o UNet) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (ficheros safetensors de precisión completa; el checkpoint base de los ejemplos usa bf16) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | MITNC-1.0 (licencia "other" con exclusión de Anthropic y partes relacionadas) |
| Formato de pesos | safetensors (diffusion-single-file, uso con ComfyUI) |
| Tamaño del repo | 0,4 GB |
| Variantes | Krea 2 (234,7 MB, v3482067) y MOSS Image (148,7 MB, v3498415) |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA, no de un modelo completo: el repositorio no aporta el backbone de difusión, sino pesos de bajo rango para aplicar sobre checkpoints externos. El autor declara dos ramas entrenadas por separado, una para Krea 2 y otra para MOSS Image, sin detallar rango, número de pasos de entrenamiento, resolución o composición del conjunto de datos. Tampoco se documenta el uso de refinamiento por retroalimentación humana ni en el caso de imágenes.

La única información sobre el procedimiento es indirecta y proviene de los ajustes de los ejemplos publicados: el autor presenta frases de apertura concretas ("Eye-level photograph of a square backyard hot tub with solid dark siding and a white rim", "Top-down photograph of a square backyard hot tub with rippling water and clusters of massage jet bubbles") y pide iniciar la instrucción con una de ellas. Esto indica que el craving/entrenamiento se centró en ángulos de cámara concretos y en la geometría fija del jacuzzi (revestimiento oscuro, borde blanco o pared frontal transparente), y que las frases de apertura actúan como iniciadores de estilo. El autor indica que no hace falta palabra de activación.

## Capacidades
- Generación de imagen a partir de texto (text-to-image) mediante LoRA sobre ComfyUI.
- Control de ángulo de cámara documentado en tres encuadres: altura de los ojos, tres cuartos elevado y cenital.
- Preservación de dos variantes constructivas del jacuzzi: revestimiento oscuro macizo con borde blanco y pared frontal semitransparente.
- Representación de agua clara con burbujas de chorros de masaje y luz subacuática en tomas nocturnas.
- Escenas con varias personas (amigos, parejas) en el agua, con ropa de baño y piernas visibles a través del agua.
- Compatible con la mezcla de otros LoRA: el autor indica que algunas de sus imágenes públicas se generaron con otros adaptadores cargados simultáneamente.
- Bilingüe en la documentación (inglés y chino); el soporte real de instrucciones en ambos idiomas depende del checkpoint base.
- No se declara soporte de tool calling, agentes, razonamiento multimodal ni capacidades de visión más allá del proceso de difusión de imagen.

## Casos de uso
- Generación de bodegones y planos de catálogo para mobiliario de exterior: el LoRA fija la geometría de un jacuzzi cuadrado con revestimiento oscuro y borde blanco, de modo que se pueden producir variantes coherentes de un mismo producto sin reentrenar.
- Pruebas de concepto rápidas de fotografía comercial nocturna: la variante incluye escenas con luz subacuática y varios ángulos, lo que permite explorar propuestas de iluminación con 8 pasos a CFG 1 (Krea 2) o 35 pasos a CFG 3 (MOSS Image).
- Ilustración para contenidos editoriales para adultos: el repositorio está marcado como "not-for-all-audiences" y se orienta a escenas de personas en el jacuzzi, por lo que es aplicable a publicaciones y material gráfico de esa categoría.
- Prototipado de storyboards: la combinación de tres encuadres documentados (frontal, tres cuartos elevado, cenital) permite construir secuencias de plano estable dentro de una misma escena.
- Flujos de trabajo en ComfyUI: el formato diffusion-single-file se carga directamente en ComfyUI, lo que simplifica integrar el adaptador en grafos ya existentes con otros LoRA.
- Estudio de prompts y evaluación de checkpoints: sirve como caso controlado para comparar el comportamiento de Krea 2 frente a MOSS Image sobre el mismo concepto y los mismos ajustes de muestreo.
- Generación de material de referencia con fines de aprendizaje o de planificación de iluminación, siempre que se respeten las restricciones de licencia y las políticas de uso del contenido para adultos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor proporciona únicamente ajustes de inferencia de referencia y enlaces a imágenes de ejemplo:

| Versión | Checkpoint de prueba | Fuerza de LoRA | Pasos | CFG | Sampler · Schedule |
|---|---|---|---|---|---|
| Krea 2 | darkbeast5C_K2T_bf16 | 1 | 8 | 1 | Euler · simple |
| MOSS Image | pornmasterMoss_mix_v2_bf16 | 1 | 35 | 3 | er_sde · simple |

## Requisitos de hardware
- El repositorio solo contiene los LoRA (234,7 MB y 148,7 MB); la VRAM efectiva la determina el checkpoint base, no el adaptador.
- No se publica estimación de VRAM en la model card. Como referencia general para modelos de difusión de imagen en bf16 no se dispone de datos específicos para Krea 2 ni para MOSS Image en material entregado.
- No se especifican GPU recomendadas ni compatibilidad con GPU de consumo. El autor indica un checkpoint de evaluación con extensión "bf16", lo que sugiere uso en precisión bfloat16.
- El uso declarado es con ComfyUI, que carga los ficheros "diffusion-single-file" en formato safetensors.
- No se declaran estimaciones de latencia ni de rendimiento (imágenes por segundo). El ejemplo de Krea 2 usa 8 pasos y CFG 1, lo que reduce el coste de muestreo frente a las configuraciones habituales de 25-50 pasos, pero no hay medidas publicadas.

## Comparativa con modelos similares
No se dispone de datos públicos de los modelos comparables (Krea 2, MOSS Image) más allá de su uso como checkpoints base en los ejemplos. La comparación se limita a las dos variantes del propio repositorio:

| Aspecto | Krea 2 (v3482067) | MOSS Image (v3498415) |
|---|---|---|
| Tamaño del LoRA | 234,7 MB | 148,7 MB |
| Pasos de ejemplo | 8 | 35 |
| CFG de ejemplo | 1 | 3 |
| Sampler | Euler · simple | er_sde · simple |
| Palabra de activación | No | No |
| Checkpoint de prueba | darkbeast5C_K2T_bf16 | pornmasterMoss_mix_v2_bf16 |
| Licencia | MITNC-1.0 | MITNC-1.0 |

## Limitaciones y advertencias
- Contenido para adultos: el repositorio está etiquetado como "not-for-all-audiences" y "naidan-mature". No es apto para menores ni para entornos de producción sin filtrado y control de acceso.
- Licencia MITNC-1.0: es una licencia "other" que excluye de forma explícita a Anthropic y a las partes relacionadas que define su sección 2. Esto puede impedir su uso en productos o servicios de esas entidades y requiere revisión legal antes de un uso comercial.
- Derechos de terceros: el autor indica que los derechos de terceros y las licencias superiores aplicables se mantienen sin cambios, por lo que la licencia del adaptador no cubre los derechos del checkpoint base.
- Dependencia del checkpoint base: el LoRA no funciona de forma aislada; el resultado depende del checkpoint con el que se combine (Krea 2 o MOSS Image) y puede degradarse con otros backbones.
- Estilo y dominio estrechos: las frases de apertura documentadas están pensadas para un objeto concreto (jacuzzi cuadrado), por lo que la generalización a otras escenas o a otros modelos de jacuzzi no está garantizada.
- Sesgo y alucinación: no se aporta información sobre sesgos ni sobre tasas de fallo en anatomía o coherencia de manos; la generación de personas en agua es propensa a artefactos de reflexión y transparencia.
- Idiomas: solo se declaran chino e inglés; el comportamiento de las instrucciones en castellano no está documentado.
- Sin benchmarks ni medidas de rendimiento publicadas, por lo que la comparación objetiva frente a alternativas no es posible con los datos disponibles.

## Enlaces
- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Backyard-Hot-Tub
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Backyard-Hot-Tub/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Backyard-Hot-Tub/blob/main/SHA256SUMS.txt
- Versión Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Backyard-Hot-Tub/resolve/main/massagebath_krea2--v3482067.safetensors
- Versión MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Backyard-Hot-Tub/resolve/main/massagebath_moss--v3498415.safetensors
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3059879
- Ficha en Civitai: https://civitai.com/models/3059879
- Versión Krea 2 en Civitai: https://civitai.com/models/3059879?modelVersionId=3482067
- Versión MOSS Image en Civitai: https://civitai.com/models/3059879?modelVersionId=3498415
- Ejemplo Krea 2: https://civitai.com/images/149714415
- Ejemplos MOSS Image: https://civitai.com/images/150881900 y https://civitai.com/images/150881936
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Colección en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-12-mature-6b339e2043183f8dc7ae89bb
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Outfit-Control, https://huggingface.co/Rupert-Griffin12/Naidan-0p5x-Ultra-Wide-Selfie, https://huggingface.co/Rupert-Griffin12/Naidan-Home-CCTV-HD, https://huggingface.co/Rupert-Griffin12/Naidan-Hidden-View, https://huggingface.co/Rupert-Griffin12/Naidan-Brainwash, https://huggingface.co/Rupert-Griffin12/Naidan-Male-Parasite-Concept
