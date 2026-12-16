# ThakiCloud/ThakiImage-Edit-FewStep-v0.1

## Resumen

ThakiImage-Edit-FewStep-v0.1 es un adaptador LoRA de rango 16 desarrollado por ThakiCloud sobre el modelo de edicion de imagenes FLUX.2 [klein] 4B de Black Forest Labs. Su proposito es especifico: hacer que el editor oficial de 4 pasos conserve la imagen fuente con mayor fidelidad durante la edicion, es decir, reducir los cambios no deseados fuera de la region que deberia modificarse. No es un modelo de edicion generalista ni una destilacion: el modelo base ya opera en 4 pasos con guidance 1.0, y el adaptador mantiene exactamente ese coste de inferencia (4 pasos, sin red adicional).

El adaptador anade 80 modulos LoRA (rango 16, precision BF16, 37,4 MB) y se entrena durante 300 actualizaciones con un ancla de autodestilacion que preserva el comportamiento de edicion del modelo oficial. La preservacion es especifica por tipo de edicion: las ediciones locales conservan el area fuera del sujeto, las ediciones de fondo conservan el sujeto y las ediciones de estilo conservan la estructura. Se publica como research preview con licencia Apache 2.0 y evaluacion limitada a un unico entrenamiento y un conjunto de 290 filas.

Es relevante porque aborda un problema practico recurrente en edicion de imagenes por difusion: la deriva de la imagen fuente en tareas donde solo deberia cambiar un elemento concreto. Sin embargo, el propio autor advierte de que el adaptador no es mejor que el modelo oficial en todos los ejes, y los datos publicados muestran una degradacion medible en el seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, 80 modulos) sobre modelo de difusion FLUX.2 [klein] 4B |
| Parametros totales | No disponible (adaptador de 37,4 MB en BF16; parametros del modelo base no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | BF16 para el adaptador; cuantizacion del modelo base no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); modelo base en formato diffusers |
| Tamano del repo | 0,1 GB |
| Pipeline | image-to-image |
| Modelo base | black-forest-labs/FLUX.2-klein-4B |
| Libreria | diffusers |

## Arquitectura y entrenamiento

El adaptador se construye sobre FLUX.2 [klein] 4B, un modelo de difusion para edicion de imagenes que ya funciona en regimen de 4 pasos con guidance 1.0. El LoRA anade 80 modulos de rango 16 en BF16 (37,4 MB) y se entrena durante 300 actualizaciones. El entrenamiento combina dos objetivos: un ancla de autodestilacion que mantiene el comportamiento de edicion del modelo oficial (con un suelo de direccion de edicion igual al del propio modelo oficial) y una preservacion especifica por tipo de edicion (local, fondo, estilo).

No es un modelo destilado a pocos pasos: el nombre "FewStep" hace referencia al regimen de 4 pasos que ya utiliza el modelo base. En el paso 0 el adaptador es bit-identico al modelo oficial (verificado en 8 muestras). La evaluacion se realizo en un unico entrenamiento con una semilla y un conjunto de 300 filas (290 tras exclusion) usado una sola vez, sin evaluacion humana.

## Capacidades

- Edicion de imagenes image-to-image con preservacion reforzada de la imagen fuente.
- Ediciones locales (objeto, material, color) con conservacion del area fuera del sujeto.
- Ediciones de fondo con conservacion del sujeto.
- Ediciones de estilo con conservacion de la estructura (aunque con menor eficacia que el modelo oficial).
- Inferencia en 4 pasos con guidance 1.0, mismo coste que el modelo oficial.
- Compatible con el pipeline `DiffusionPipeline` de diffusers y carga mediante `load_lora_weights`.
- Soporte de resolucion 512x512 evaluada; 1024x1024 solo con smoke test.
- No dispone de tool calling, agentes, razonamiento multimodal ni capacidades de audio o video.

## Casos de uso

- Retoque local de producto en comercio electronico: sustituir un accesorio o cambiar el material de un objeto manteniendo intacto el resto de la escena, aprovechando la preservacion del area fuera del sujeto en ediciones locales.
- Edicion de color en fotografia de catalogo: ajustar el color de un articulo concreto sin alterar el fondo ni la iluminacion, aunque el autor advierte de que las ediciones de color son mas debiles que en el modelo oficial.
- Composicion publicitaria con fondo controlado: cambiar el fondo manteniendo el sujeto principal, gracias a la preservacion especifica de ediciones de fondo.
- Prototipado rapido de variantes visuales en 4 pasos: generar multiples variantes de una imagen fuente en pipelines de diseno con coste de inferencia bajo.
- Investigacion en edicion de imagenes por difusion: usar el adaptador como referencia para estudiar el compromiso entre preservacion de la fuente y seguimiento de la instruccion.
- Integracion en flujos de trabajo con diffusers: cargar el LoRA sobre FLUX.2 [klein] 4B en scripts Python existentes sin cambios de arquitectura ni red adicional.
- Pruebas de concepto de edicion preservativa en entornos con GPU de consumo, dado el reducido tamano del adaptador y los 4 pasos de inferencia.

## Benchmarks y rendimiento

Evaluacion sobre conjunto de confirmacion independiente: 60 escenas x 5 atributos de edicion (objeto, material, color, fondo, estilo) = 300 filas, 290 tras exclusion. Comparacion candidato menos modelo oficial, mismas entradas y mismo ruido, checkpoint congelado.

| Metrica (candidato - oficial) | Media | IC 95% (bootstrap por fila) | IC 95% (bootstrap por escena) |
|---|---|---|---|
| Similitud con fuente, DINOv2 (mayor = mas cercano) | +0,0629 | [+0,0551, +0,0711] | [+0,0550, +0,0711] |
| LPIPS fuera de la region cambiada (menor = mas cercano) | -0,0053 | [-0,0071, -0,0035] | [-0,0075, -0,0032] |
| Coincidencia de direccion de edicion, SigLIP 2 (mayor = sigue instruccion) | -0,0133 | [-0,0229, -0,0039] | [-0,0231, -0,0038] |
| Margen de edicion, SigLIP 2 | -0,0123 | [-0,0145, -0,0101] | [-0,0146, -0,0101] |

Desglose por tipo y atributo (candidato - oficial):

| Grupo | n | Similitud fuente (DINOv2) | Direccion de edicion | Edicion efectiva |
|---|---|---|---|---|
| Local (objeto, material, color) | 170 | +0,048 | -0,0059 [-0,0184, +0,0060] | si |
| Fondo | 60 | +0,056 | +0,0113 [-0,0080, +0,0272] | si |
| Estilo global | 60 | +0,111 | -0,0590 [-0,0818, -0,0376] | no |
| Objeto | 53 | +0,064 | +0,0004 [-0,0096, +0,0096] | si |
| Material | 58 | +0,055 | -0,0007 [-0,0162, +0,0147] | si |
| Color | 59 | +0,028 | -0,0167 [-0,0488, +0,0123] | no |

Juez automatico (Qwen3-VL-8B, no evaluacion humana):

| Pregunta | Candidato preferido sobre oficial | IC 95% |
|---|---|---|
| Conserva el original | 65% | [59%, 71%] |
| Menos artefactos | 67% | [59%, 74%] |
| Sigue la instruccion de edicion | 41% | [35%, 47%] |

Sonda independiente si/no de seguimiento de instrucciones: -0,071 (IC [-0,107, -0,038]). No se ha realizado evaluacion humana.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 37,4 MB en BF16 y se suma a la memoria del modelo base FLUX.2 [klein] 4B (parametros del base no disponibles en la informacion).
- GPU recomendadas: no disponibles; el ejemplo de uso emplea `torch_dtype=torch.bfloat16` y `.to("cuda")`.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; el modelo base tiene 4B de parametros, lo que sugiere viabilidad en GPU de gama alta de consumo, pero no se aportan datos.
- Opciones de despliegue: `DiffusionPipeline` de diffusers con `load_lora_weights`; script `inference.py` incluido en el repositorio.
- Latencia y throughput: inferencia en 4 pasos con guidance 1.0, mismo coste que el modelo oficial; no se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiImage-Edit-FewStep-v0.1 | LoRA 37,4 MB sobre FLUX.2 [klein] 4B | No aplica | Preserva mas la fuente (+0,0629 DINOv2); sigue peor la instruccion (-0,0133 SigLIP 2) | Apache 2.0 | Hugging Face |
| FLUX.2 [klein] 4B (oficial) | 4B | No aplica | Referencia de edicion; mejor seguimiento de instrucciones | No disponible en la informacion | Hugging Face (black-forest-labs) |
| FLUX.2 [klein] base 4B | 4B | No aplica | Variante base usada para generar fuentes de evaluacion | No disponible en la informacion | Hugging Face (black-forest-labs) |

No se dispone de datos de otros adaptadores LoRA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las ediciones de estilo global son claramente mas debiles que en el modelo oficial (direccion de edicion -0,059, fuera de la tolerancia preestablecida).
- Las ediciones de color son mas debiles de media y no cumplen el criterio de efectividad para ese atributo.
- El juez automatico prefiere el modelo oficial en seguimiento de instrucciones (candidato preferido solo en el 41% de los pares).
- Parte de la mayor similitud con la fuente probablemente se debe a una edicion mas debil, no solo a mejor localizacion; los datos no permiten separar ambos efectos.
- No se ha realizado evaluacion humana.
- Los resultados provienen de un unico entrenamiento (una semilla) y un conjunto de evaluacion usado una sola vez.
- La evaluacion se realizo en 512x512, 4 pasos y guidance 1.0; 1024x1024 solo se sometio a smoke test y la calidad no se evaluo, con una rejilla de sigmas distinta en el scheduler.
- No se deben pasar sigmas personalizados al pipeline (el scheduler los desplaza de nuevo).
- Debe usarse el repositorio oficial de 4 pasos `FLUX.2-klein-4B`, no la variante `-base-`.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base tiene su propia licencia no detallada en la informacion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Estado research preview: no recomendado para produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/ThakiImage-Edit-FewStep-v0.1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
