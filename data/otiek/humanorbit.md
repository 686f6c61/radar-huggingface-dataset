# otiek/HumanOrbit

## Resumen

HumanOrbit es un LoRA (Low-Rank Adaptation) desarrollado por el usuario otiek que se aplica sobre el modelo base Wan-AI/Wan2.1-I2V-14B-480P, un modelo de generacion de video imagen-a-video de 14.000 millones de parametros. Su funcion especifica es generar un video de orbita de 360 grados alrededor de una persona a partir de una unica imagen de entrada, es decir, sintetizar vistas consistentes del sujeto desde angulos arbitrarios manteniendo su identidad visual.

El modelo aborda un problema clasico en generacion de video: la sintesis de vistas noveles (novel view synthesis) sobre sujetos humanos a partir de una sola fotografia. A diferencia de tecnicas tradicionales de reconstruccion 3D, HumanOrbit aprovecha la capacidad generativa del modelo de difusion subyacente para "imaginar" las partes no visibles del sujeto y del entorno, produciendo un clip coherente temporalmente que rodea a la persona.

Es relevante porque demuestra como un ajuste ligero (LoRA, con un repo de solo 0,6 GB) puede especializar un modelo fundacional de video de gran tamano en una tarea concreta sin reentrenar el modelo completo. La model card es extremadamente escasa: solo incluye el nombre, la descripcion de una linea y enlaces a un paper (arXiv 2602.24148v1) y a un repositorio de GitHub. No se publican detalles de entrenamiento, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan2.1-I2V-14B-480P (modelo de difusion transformer para imagen-a-video) |
| Parametros totales | no disponible (el LoRA se aplica sobre un base de 14B; el adaptador en si es de bajo rango) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el base Wan2.1 opera por frames/imagenes, no por tokens de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,6 GB; el base Wan2.1 usa safetensors) |

## Arquitectura y entrenamiento

HumanOrbit no es un modelo independiente, sino un adaptador LoRA que se combina con Wan2.1-I2V-14B-480P. El modelo base es un difusion transformer (DiT) para generacion de video condicionada por imagen, con 14.000 millones de parametros y salida a resolucion 480P. El LoRA introduce matrices de bajo rango en determinadas capas del transformer para especializar el comportamiento hacia la generacion de orbitas de 360 grados de personas.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de pasos, la composicion de las imagenes o los hiperparametros del LoRA. La model card solo referencia un paper (arXiv 2602.24148v1) y un repositorio de GitHub donde presumiblemente se detalla la metodologia, pero su contenido no se ha incluido en la informacion proporcionada. No consta que se haya aplicado RLHF ni DPO; se trata de un ajuste supervisado tipico de LoRA sobre un modelo de difusion.

## Capacidades

- Generacion de video de orbita de 360 grados de una persona a partir de una unica imagen de entrada.
- Sintesis de vistas noveles del sujeto (perfil, espalda, angulos intermedios) manteniendo coherencia de identidad.
- Generacion de video imagen-a-video heredada del base Wan2.1-I2V-14B-480P.
- Salida a resolucion 480P.
- Demo publica de orbita de cuerpo completo disponible en la model card.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no aplica (modelo de video, no de texto).
- Capacidades especiales: especializacion en orbitas humanas; no se documentan modos thinking, vision adicional ni audio.

## Casos de uso

- Creacion de contenido para redes sociales: a partir de una foto de una persona se genera un video de orbita que muestra al sujeto desde todos los angulos, util para publicaciones llamativas sin necesidad de rodaje.
- Previsualizacion en comercio de moda: generar una vista rotatoria de un modelo o maniqui humano a partir de una imagen de catalogo para mostrar la prenda desde varios angulos.
- Prototipado en produccion audiovisual: crear previsiones (previsualizaciones) de planos orbitantes sobre un actor antes de rodar, aprovechando la coherencia temporal del video generado.
- Videojuegos y avatares: generar videos de rotacion de personajes para fichas de personaje, menus de seleccion o material promocional a partir de un retrato.
- Investigacion en sintesis de vistas noveles: servir como linea base reproducible para comparar tecnicas de generacion de orbitas humanas, dado que se apoya en un base publico y un LoRA ligero.
- Demostraciones de producto en realidad aumentada: producir clips de 360 grados de una persona para visores o fichas interactivas donde el usuario puede observar al sujeto desde cualquier angulo.
- Generacion de material para entrenamiento de modelos de reconstruccion 3D: usar los videos de orbita como datos sinteticos etiquetados para pipelines de fotogrametria o NeRF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA en si ocupa 0,6 GB, pero requiere cargar el modelo base Wan2.1-I2V-14B-480P (14.000 millones de parametros) para funcionar.
- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del base (14B) se requiere tipicamente una GPU de gama alta o profesional con al menos 24-40 GB en funcion de la precision y del pipeline de difusion.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del base, cabe esperar A100, H100 o RTX 4090/A6000 como minimo.
- Cabe en GPU de consumo: no confirmado; un base de 14B en difusion de video suele exceder la VRAM de GPUs consumer salvo con cuantizacion agresiva u offloading.
- Opciones de despliegue: no disponibles; al ser un LoRA sobre Wan2.1, se desplegaria con el stack compatible con Wan2.1 (Diffusers u otros frameworks de difusion), aunque no se documenta en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tarea | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HumanOrbit (LoRA) | adaptador sobre base 14B | LoRA sobre difusion transformer | orbita 360 de personas | 480P | no disponible | Hugging Face (0 descargas) |
| Wan-AI/Wan2.1-I2V-14B-480P | 14B | difusion transformer | imagen-a-video general | 480P | no disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas de sintesis de vistas noveles humanas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card es minima: no se documentan sesgos, datos de entrenamiento ni evaluaciones de calidad.
- Riesgo de alucinacion visual: al generar vistas no observadas (espalda, perfil), el modelo puede inventar detalles de la persona o del fondo de forma inconsistente.
- Identidad: la coherencia facial y corporal a lo largo de la orbita no esta cuantificada; puede degradarse en angulos extremos.
- Resolucion limitada a 480P, lo que restringe el uso en produccion de alta calidad.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; ademas, la licencia del LoRA puede estar condicionada por la del modelo base Wan2.1.
- Idiomas: no aplica, pero limita su uso a tareas de video, no de texto.
- Dependencia total del modelo base: el LoRA no funciona de forma aislada y hereda las limitaciones y requisitos de Wan2.1-I2V-14B-480P.
- Sin descargas registradas (0) y creado en diciembre de 2026: ecosistema y soporte practicamente inexistentes; riesgo de falta de mantenimiento.
- Posibles implicaciones de privacidad y consentimiento al generar videos de personas a partir de una sola imagen.

## Enlaces

- Hugging Face: https://huggingface.co/otiek/HumanOrbit
- Paper: https://arxiv.org/html/2602.24148v1
- GitHub: https://github.com/otiek/HumanOrbit
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P
- Demo (video de orbita de cuerpo completo): https://cdn-uploads.huggingface.co/production/uploads/68770fae5b2f4f706da4e720/PuPqP_TxUtkODgafgq16b.mp4
