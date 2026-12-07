# rodders81/tilly

## Resumen

Tilly es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, desarrollado por el usuario rodders81 y publicado bajo licencia Apache 2.0. El adaptador se entrena sobre los pesos de Krea 2 RAW y se utiliza en inferencia sobre Krea 2 Turbo, la variante destilada para generacion rapida del mismo modelo base. Su proposito es introducir un concepto visual concreto invocado mediante el token "Tilly", que segun las muestras de la model card corresponde a un sujeto fotografiable en distintos entornos (interior, exterior y fondo neutro).

El repositorio es de pequeno tamano (1,0 GB) y no registra descargas ni interacciones en el momento de la consulta, lo que es coherente con un adaptador de publicacion reciente. No se proporcionan datos sobre el numero de imagenes de entrenamiento, la resolucion de las mismas, el rango del LoRA ni los hiperparametros empleados.

La relevancia de esta ficha es acotada: se trata de un LoRA de nicho, sin benchmarks publicados ni documentacion tecnica detallada, que solo resulta util a quien ya disponga del pipeline Krea 2 y quiera reproducir el concepto concreto entrenado. Toda la informacion disponible proviene de la model card y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen; el modelo base es Krea 2, de arquitectura no detallada en la informacion disponible |
| Parametros totales | no disponible (el repositorio ocupa 1,0 GB, pero no se desglosa el numero de parametros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de difusion de imagen en el sentido habitual) |
| Tipos de cuantizacion | no disponible; la model card solo muestra uso en bfloat16 |
| Idiomas soportados | no disponible (las etiquetas de idioma no estan presentes en el repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos compatibles con diffusers (carga mediante `load_lora_weights`); no se especifica si se distribuyen en safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con DreamBooth sobre Krea 2 RAW, segun indica la model card. DreamBooth es una tecnica de ajuste fino personalizado que asocia un token raro o unico ("Tilly") a un concepto visual concreto a partir de un conjunto reducido de imagenes de referencia, de modo que el modelo base aprenda a generar ese concepto en contextos nuevos descritos por el prompt. El LoRA se inyecta sobre las capas del modelo base sin modificar sus pesos originales, lo que reduce drasticamente el coste de almacenamiento y permite cargarlo y descargarlo en tiempo de inferencia.

No se especifican en la informacion disponible el numero de imagenes de entrenamiento, la resolucion, el rango (rank) del LoRA, la tasa de aprendizaje, el numero de pasos ni si se aplicaron tecnicas de regularizacion o prior preservation. Tampoco se detalla la composicion del dataset mas alla de las tres muestras cualitativas incluidas en la model card. El modelo se presenta como entrenado sobre la variante RAW y evaluado sobre la variante Turbo con 8 pasos de inferencia y `guidance_scale=0.0`, lo que sugiere que el adaptador es compatible con el regimen de destilacion de Turbo.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el token "Tilly", que activa el concepto entrenado.
- Personalizacion de un sujeto concreto en distintos entornos: las muestras incluyen escenas de interior, exterior y primer plano con fondo neutro.
- Compatibilidad con el pipeline `Krea2Pipeline` de diffusers mediante `load_lora_weights`.
- Inferencia rapida sobre Krea 2 Turbo: la model card documenta generacion con 8 pasos y `guidance_scale=0.0`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; no aplican a un adaptador de difusion.
- No se documentan capacidades multilingues; el prompt de activacion es en ingles.

## Casos de uso

- Generacion de imagenes consistentes de un sujeto concreto: el LoRA permite producir variaciones del concepto "Tilly" en escenas nuevas descritas por el prompt, util para ilustracion o contenido editorial con un personaje fijo.
- Creacion de material grafico para prototipos: un equipo de diseno puede generar rapidamente imagenes de ambientacion con el sujeto entrenado sobre fondos neutros para maquetas y presentaciones.
- Pruebas de integracion de LoRA en pipelines de difusion: sirve como ejemplo minimo de carga de un adaptador DreamBooth sobre Krea 2 con diffusers, util para validar flujos de trabajo antes de escalar a adaptadores propios.
- Generacion de variaciones de escena para catalogos: dado que las muestras cubren interior, exterior y fondo plano, el adaptador puede emplearse para producir imagenes del mismo sujeto en distintos contextos de un catalogo o storyboard.
- Experimentacion con destilacion y pocos pasos: al funcionar sobre Krea 2 Turbo con 8 pasos, permite estudiar la calidad de adaptadores LoRA en regimenes de inferencia acelerada.
- Educacion y demostraciones de DreamBooth: el repositorio, pequeno y con licencia permisiva, puede usarse como caso de estudio de personalizacion de modelos de difusion en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tres imagenes de muestra cualitativas generadas con Krea 2 Turbo a 8 pasos, sin metricas cuantitativas (FID, CLIP score, similitud de sujeto u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Krea 2 y de la precision empleada. La model card usa bfloat16, lo que implica requisitos propios de un modelo de difusion de gran tamano, no cuantificados en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada; el ejemplo de la model card emplea CUDA sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; el adaptador en si ocupa 1,0 GB, pero el modelo base determina el requisito real de memoria.
- Opciones de despliegue: `diffusers` con `Krea2Pipeline` y `load_lora_weights`, segun el ejemplo oficial. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de difusion de imagen en este contexto.
- Latencia y throughput: no disponibles; la model card solo indica 8 pasos de inferencia en la variante Turbo, sin tiempos medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores LoRA comparables para Krea 2 ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un adaptador entrenado sobre un conjunto de imagenes no descrito, puede heredar sesgos del modelo base y del dataset de personalizacion.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles anatomicos o de escena incorrectos, especialmente fuera del dominio de las imagenes de entrenamiento.
- Limitaciones de contexto e idioma: no se documentan idiomas soportados; los prompts de ejemplo estan en ingles y no hay evidencia de que el adaptador funcione igual de bien en castellano.
- Restricciones de licencia: el adaptador se publica bajo Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base Krea 2, que no se detalla en la informacion disponible y debe verificarse por separado.
- Caveat para produccion: el repositorio no registra descargas ni validacion de la comunidad, y no hay documentacion sobre hiperparametros de entrenamiento ni evaluacion cuantitativa; no se recomienda su uso en produccion sin una evaluacion propia de calidad y consistencia del sujeto.
- El token de activacion "Tilly" es obligatorio para invocar el concepto; sin el, el adaptador puede no aportar el efecto deseado o introducir artefactos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rodders81/tilly
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante Turbo empleada en las muestras: https://huggingface.co/krea/Krea-2-Turbo (referenciada en el codigo de la model card)
- Documentacion de diffusers sobre carga de LoRA: no disponible en la informacion proporcionada.
