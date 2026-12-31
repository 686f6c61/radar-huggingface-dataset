# Sapiensinteticos/Sint-Angle-FLUX-3-Klein-LoRA

## Resumen

Sint-Angle-FLUX-3-Klein-LoRA es un adaptador LoRA desarrollado por Sapiensinteticos para el modelo base black-forest-labs/flux-3-image-klein, publicado bajo el pipeline de image-to-image en la librería diffusers. Su funcion es modificar el angulo de camara de una imagen de referencia sin alterar el estilo ni el contenido del sujeto, permitiendo reposicionar la camara en multiples direcciones y alturas.

El adaptador se controla mediante frases activadoras en lenguaje natural que indican el movimiento de camara deseado, como orbitar 90 grados a izquierda o derecha, subir a vista de pajaro, bajar a vista de gusano o retroceder a un plano general. El modelo base espera la imagen de referencia delimitada con la etiqueta `<ref_image_1>`, seguida de la instruccion de camara y de la descripcion textual de la escena.

A fecha de la ultima actualizacion del repositorio (28 de diciembre de 2026) acumula 3018 descargas y 3 Likes. El repositorio ocupa 0,1 GB, lo que corresponde al tamano tipico de un LoRA de diffusers. El adaptador esta orientado a flujos de edicion de imagen que necesitan coherencia de sujeto y estilo a traves de cambios de perspectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base black-forest-labs/flux-3-image-klein (transformer de difusion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | sint-fyi-model-license (registrada en Hugging Face como license: other) |
| Formato de pesos | pesos compatibles con diffusers (repositorio de 0,1 GB); formato no especificado en la model card |

## Arquitectura y entrenamiento

Sint-Angle es un adaptador LoRA (relacion base_model_relation: adapter) acoplado a black-forest-labs/flux-3-image-klein. Las LoRA introducen matrices de bajo rango en las capas del transformer de difusion para ensenar un comportamiento nuevo sin reentrenar los pesos base. El adaptador esta disenado para tareas de imagen a imagen (pipeline_tag: image-to-image) con una imagen de referencia codificada en la etiqueta `<ref_image_1>`.

La model card documenta las frases activadoras que controlan el modelo, orientadas a transformaciones geometricas de la camara: orbita de 90 grados a izquierda y derecha, vista de pajaro (bird's-eye view), vista de gusano (worm's-eye view), retroceso a plano general (wide shot) y orbita de 180 grados para ver al sujeto de espaldas. Los ejemplos de la model card muestran al adaptador funcionando tanto sobre fotografias realistas (mujer con bob negro en un tranvia nocturno) como sobre renders 3D estilizados de personajes de videojuego e ilustraciones en cel shading, lo que indica que el control de angulo se mantiene independientemente del estilo.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros de entrenamiento de la LoRA (rango, alpha, pasos).

## Capacidades

- Edicion de imagen a imagen con cambio controlado del angulo de camara: orbita de 90 grados a izquierda y derecha del sujeto.
- Reposicionamiento vertical de camara: vista de pajaro (bird's-eye) y vista de gusano (worm's-eye).
- Cambio de distancia de plano: retroceso a plano general o plano abierto (wide shot).
- Orbita de 180 grados para obtener la vista trasera del sujeto.
- Preservacion del sujeto, la vestimenta, la iluminacion y el estilo artistico al cambiar la perspectiva.
- Funciona sobre fotografias realistas, renders 3D estilizados y ilustraciones con entintado y cel shading.
- Control mediante prompts en lenguaje natural con frases activadoras especificas.
- Consume una imagen de referencia delimitada mediante la etiqueta `<ref_image_1>`.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, audio o modo thinking, dado que la categoria del modelo es difusion de imagen, no generacion de texto.

## Casos de uso

- Edicion fotografica de retrato y producto: convertir una foto frontal en un perfil de 90 grados o en una vista cenital sin rehacer la sesion de fotos, manteniendo la identidad facial, el vestuario y la iluminacion.
- Produccion de assets para videojuegos: a partir de un render de personaje en A-pose, generar vistas laterales, superiores, inferiores y traseras coherentes con el material original para la ficha de personaje.
- Ilustracion para comics y storyboards: obtener el mismo personaje desde distintos angulos con el mismo estilo de entintado y cel shading, necesario para la consistencia visual entre vinetas.
- Previsualizacion de escenas y realizacion audiovisual: generar encuadres alternativos (contrapicado, picado, plano general) de un storyboard para valorar opciones de camara antes de rodar.
- Catalogos de ecommerce y marketplaces: transformar la foto de un producto o de un modelo con ropa en multiples angulos para galerias de producto, manteniendo la coherencia de la prenda.
- Diseno de personajes para modelos 3D y photogrametria: producir vistas ortogonales de referencia (perfil, cenital, trasera) que sirvan de guia a artistas y tecnicos de modelado.
- Prototipado en pipelines creativos con diffusers: el adaptador se integra como LoRA en diffusers junto con el modelo base FLUX.3 Klein, permitiendo automatizar la generacion de angulos alternativos para publicacion o pruebas A/B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Al tratarse de una LoRA de 0,1 GB sobre el modelo base FLUX.3 Klein, la memoria necesaria viene dominada por el modelo base, cuyos requisitos no figuran en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica library_name diffusers y pipeline image-to-image, por lo que el despliegue natural es mediante la libreria diffusers. No se mencionan vLLM, llama.cpp, Ollama ni TGI (opciones orientadas a modelos de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay otros adaptadores LoRA de control de angulo de camara sobre FLUX.3 Klein referenciados en la informacion proporcionada. Se usa el propio modelo base como referencia del expuesto.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sint-Angle-FLUX-3-Klein-LoRA | LoRA (adaptador) | no disponible (repo de 0,1 GB) | no disponible | sint-fyi-model-license | Hugging Face |
| black-forest-labs/flux-3-image-klein | Modelo base de difusion | no disponible | no disponible | no disponible | Modelo base referenciado por el adaptador |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia: sint-fyi-model-license, etiquetada como "other" en Hugging Face. Las condiciones exactas de uso comercial, redistribucion y atribucion no estan documentadas en la informacion disponible; es necesario revisar el archivo LICENSE.md del repositorio antes de desplegar en produccion.
- Hereda las limitaciones del modelo base FLUX.3 Klein, que no estan indicadas en la model card de la LoRA.
- La model card no documenta posibles sesgos de generacion de imagenes (representacion de personas, estereotipos de genero o etnia, etc.).
- Riesgo de alucinacion visual: no hay informacion sobre la tasa de aparicion de artefactos, distorsiones anatomicas o cambios no solicitados en el sujeto al aplicar cambios extremos de angulo (por ejemplo, vista de gusano o trasera).
- El control se realiza mediante frases activadoras concretas en ingles; el comportamiento ante instrucciones redactadas de otra forma o en otros idiomas no esta documentado.
- Idiomas soportados: no disponibles.
- No se indican resultados de benchmarks ni comparativas de calidad objetiva frente a otras tecnicas de cambio de perspectiva.
- No se documentan requisitos de hardware; el despliegue depende del modelo base, cuyos requisitos hay que consultar en su propia card.
- La falta de datos sobre cuantizacion puede dificultar la planificacion de memoria en entornos con GPU limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Sint-Angle-FLUX-3-Klein-LoRA
- Repositorio del modelo base: black-forest-labs/flux-3-image-klein (referenciado en los metadatos de la model card)
- Receta interactiva de Sint Angle en AItag Connect: https://www.aitag.app/connect/klein-sint-angle?utm_source=huggingface&utm_medium=card&utm_campaign=klein-sint-angle
- Licencia del modelo: LICENSE.md (referenciado en la model card como license_link)
