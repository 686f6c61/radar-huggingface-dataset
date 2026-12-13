# ThakiCloud/ThakiImage-Edit-FewStep-v0.1

## Resumen

ThakiImage-Edit-FewStep-v0.1 es un adaptador LoRA de rango 16 desarrollado por ThakiCloud para el modelo de edición de imágenes FLUX.2 [klein] 4B de Black Forest Labs. Su objetivo no es mejorar la capacidad de edición del modelo base, sino modificar su comportamiento para que preserve mejor la imagen de origen en las zonas que la instrucción de edición no debería alterar. Se trata, por tanto, de un adaptador orientado a la preservación, no de un modelo de edición de propósito general.

El adaptador se publica como vista previa de investigación (research preview) y su entrenamiento consistió en 300 actualizaciones sobre 80 módulos LoRA, con un anclaje de autodestilación que mantiene la dirección de edición del modelo oficial y una preservación específica por tipo de edición: las ediciones locales conservan el área fuera del sujeto, las ediciones de fondo conservan el sujeto y las ediciones de estilo conservan la estructura. El coste de inferencia es idéntico al del modelo oficial: 4 pasos y sin red adicional.

Es relevante ahora porque demuestra una vía de bajo coste (37,4 MB de pesos) para controlar el equilibrio entre fidelidad a la fuente y fuerza de la edición en un modelo de difusión ya destilado a pocos pasos. No obstante, el propio autor advierte de que no es mejor que el modelo oficial en todos los ejes: la edición de estilo global y la de color resultan claramente más débiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, BF16) sobre el modelo de difusión FLUX.2 [klein] 4B |
| Parametros totales | no disponible (el adaptador pesa 37,4 MB en BF16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | BF16 (único formato publicado) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ThakiImage-Edit-FewStep-v0.1.safetensors) |

## Arquitectura y entrenamiento

El adaptador añade 80 módulos LoRA de rango 16 en BF16 sobre el modelo base FLUX.2 [klein] 4B, que ya opera en régimen de 4 pasos con guidance 1.0. El entrenamiento se realizó durante 300 actualizaciones con un doble objetivo: un anclaje de autodestilación que mantiene el comportamiento de edición del modelo oficial (con un suelo de dirección de edición igual al del propio modelo base) y una preservación específica por tipo de edición. En el paso 0 el adaptador es bit a bit idéntico al modelo oficial, verificado sobre 8 muestras.

No se trata de un modelo destilado a pocos pasos: el modelo oficial ya es de 4 pasos y el sufijo "FewStep" hace referencia a esa configuración. La evaluación se realizó sobre un conjunto de 300 filas (60 escenas por 5 atributos de edición: objeto, material, color, fondo y estilo), generado a partir de imágenes producidas por FLUX.2 [klein] base 4B con prompts de plantilla e instrucciones no vistas en entrenamiento. Tras excluir 10 filas mediante una regla basada en una referencia independiente de 50 pasos, quedaron 290 filas. La comparación es candidato menos modelo oficial, con las mismas entradas y el mismo ruido, sobre un checkpoint congelado (sha256 f0f34e06df187ee18af694b6ca2e9bf7784bb78980cab0f220c0fb87a16976c5).

## Capacidades

- Edición de imágenes por instrucción en modo image-to-image, con 4 pasos de inferencia y guidance 1.0.
- Preservación reforzada de la imagen de origen en las zonas no editadas, medida con DINOv2 y LPIPS.
- Preservación específica por tipo de edición: local (objeto, material, color), fondo y estilo global.
- Compatibilidad con el ecosistema diffusers mediante `load_lora_weights` sobre el pipeline de FLUX.2 [klein] 4B.
- Funcionamiento a 512x512 evaluado; 1024x1024 probado a nivel de humo pero sin evaluación de calidad.
- No incluye tool calling, agentes, capacidades multilingües ni modalidades de audio o vídeo.
- No incorpora modo de razonamiento ni etiquetas think.

## Casos de uso

- Retoque fotográfico conservador: sustituir un objeto concreto (por ejemplo, un perchero por un carillón de viento) manteniendo intacto el resto de la escena, gracias al refuerzo de preservación fuera del sujeto en ediciones locales.
- Edición de producto en catálogo: cambiar el material o el color de un artículo conservando el fondo y la iluminación originales, adecuado porque las ediciones de material muestran una dirección de edición neutra (+0,0007 de diferencia) y mayor similitud con la fuente.
- Sustitución de fondos en fotografía de retrato: reemplazar el fondo manteniendo al sujeto, uno de los grupos donde la edición sigue siendo efectiva (dirección +0,0113) con mayor similitud a la fuente (+0,056).
- Flujos de posproducción con requisito de fidelidad: pipelines donde se exige que la imagen resultante no se aleje de la original, aprovechando la ganancia de +0,0629 en DINOv2 y -0,0053 en LPIPS fuera de la región cambiada.
- Prototipado e investigación en control de difusión: estudiar cómo un LoRA de bajo coste (37,4 MB) modula el equilibrio preservación-edición en un modelo ya destilado a 4 pasos.
- Edición local iterativa en 512x512: aplicar cambios puntuales encadenados sobre una misma imagen con coste de inferencia idéntico al modelo oficial (4 pasos, sin red adicional).
- No recomendado para edición de estilo global ni para cambios de color, donde el adaptador rinde por debajo del modelo oficial.

## Benchmarks y rendimiento

Resultados de la evaluación del autor (candidato menos modelo oficial, 290 filas, mismo ruido):

| Metrica (candidato - oficial) | Media | IC 95% (bootstrap por fila) | IC 95% (bootstrap por escena, 60 escenas) |
|---|---|---|---|
| Similitud con la fuente, DINOv2 (mayor = más cerca) | +0,0629 | [+0,0551, +0,0711] | [+0,0550, +0,0711] |
| LPIPS fuera de la región cambiada (menor = más cerca; 157 filas) | -0,0053 | [-0,0071, -0,0035] | [-0,0075, -0,0032] |
| Coincidencia de dirección de edición, SigLIP 2 (mayor = sigue la instrucción) | -0,0133 | [-0,0229, -0,0039] | [-0,0231, -0,0038] |
| Margen de edición, SigLIP 2 | -0,0123 | [-0,0145, -0,0101] | [-0,0146, -0,0101] |

Desglose por tipo de edición y atributo (candidato menos oficial):

| Grupo | n | Similitud fuente (DINOv2) | Dirección de edición | ¿Edición aún efectiva? |
|---|---|---|---|---|
| Local (objeto, material, color) | 170 | +0,048 | -0,0059 [-0,0184, +0,0060] | sí |
| Fondo | 60 | +0,056 | +0,0113 [-0,0080, +0,0272] | sí |
| Estilo global | 60 | +0,111 | -0,0590 [-0,0818, -0,0376] | no |
| Objeto | 53 | +0,064 | +0,0004 [-0,0096, +0,0096] | sí |
| Material | 58 | +0,055 | -0,0007 [-0,0162, +0,0147] | sí |
| Color | 59 | +0,028 | -0,0167 [-0,0488, +0,0123] | no (límite inferior -0,0488 < -0,0417) |

Evaluación con juez automático Qwen3-VL-8B (60 pares de imágenes, no es evaluación humana):

| Pregunta | Candidato preferido sobre el oficial | IC 95% |
|---|---|---|
| Conserva el original | 65% | [59%, 71%] |
| Menos artefactos | 67% | [59%, 74%] |
| Sigue la instrucción de edición | 41% | [35%, 47%] |

Una sonda separada de seguimiento de instrucciones (sí/no) también fue inferior para el candidato (-0,071, IC [-0,107, -0,038]). No se ha realizado evaluación humana.

## Requisitos de hardware

- El adaptador en sí ocupa 37,4 MB en BF16; el requisito real lo determina el modelo base FLUX.2 [klein] 4B.
- VRAM estimada para el modelo base: no disponible en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Despliegue mediante diffusers (`DiffusionPipeline.from_pretrained` y `load_lora_weights`); el autor proporciona un script `inference.py` con requisitos en `requirements.txt`.
- Latencia y throughput: no disponibles; el coste de inferencia es el mismo que el del modelo oficial (4 pasos, sin red adicional).
- Configuración evaluada: 512x512, 4 pasos, guidance 1.0, planificador nativo del pipeline. No se deben pasar sigmas propias porque el planificador las desplaza de nuevo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| ThakiImage-Edit-FewStep-v0.1 | LoRA sobre FLUX.2 [klein] 4B | 37,4 MB (adaptador) | no aplica | Apache 2.0 | Preservación reforzada; edición de estilo y color más débiles |
| FLUX.2 [klein] 4B (oficial) | Modelo de difusión de edición | 4B | no aplica | no disponible en la información | Base de 4 pasos, guidance 1.0; referencia de la comparación |
| FLUX.2 [klein] base 4B | Modelo de difusión generativo | 4B | no aplica | no disponible en la información | Usado para generar las imágenes fuente de la evaluación |
| Otros adaptadores LoRA de edición para FLUX.2 | LoRA | no disponible | no aplica | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Las ediciones de estilo global son claramente más débiles que el modelo oficial (dirección de edición -0,059, fuera de la tolerancia preestablecida).
- Las ediciones de color son más débiles de media y no cumplen el criterio de efectividad (límite inferior -0,0488 por debajo de -0,0417).
- El juez automático prefiere el modelo oficial en seguimiento de instrucciones (41% frente a 59%), y la sonda sí/no también es inferior (-0,071).
- Parte de la mayor similitud con la fuente probablemente se deba a una edición más débil, no solo a una mejor localización; los datos no permiten separar ambos efectos.
- No se ha realizado evaluación humana; los resultados provienen de un único entrenamiento (una semilla) y un conjunto de evaluación usado una sola vez.
- La calidad a 1024x1024 no está evaluada y el planificador usa una rejilla de sigmas distinta en esa resolución.
- Solo se ha evaluado en inglés (idioma declarado: en).
- Estado de vista previa de investigación: no apto para producción sin validación adicional.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base FLUX.2 [klein] 4B, no detallada en la información disponible.
- Debe usarse el repositorio oficial de 4 pasos `FLUX.2-klein-4B`, no la variante `-base-`.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/ThakiImage-Edit-FewStep-v0.1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
