# RunningHubAI/rh-krea2-006-2500-lora

## Resumen

rh-krea2-006-2500-lora es un adaptador LoRA de edicion de imagen publicado por RunningHubAI en Hugging Face, derivado del modelo base krea2. Se distribuye como un unico fichero de pesos en formato safetensors de 218 MiB, pensado para cargarse en flujos de ComfyUI o en la plataforma RunningHub. Su pipeline declarado es image-text-to-image y su propósito es la edicion o generacion de imagenes condicionada por texto sobre el modelo base krea2.

El adaptador esta etiquetado por el autor como "Krea2-美女006-沙漏型身材美女-2500", lo que indica que el ajuste fino se ha orientado a la generacion de retratos femeninos con una estetica concreta. No es un modelo fundacional autonomo: requiere el modelo base krea2 para funcionar, y su utilidad depende enteramente de la compatibilidad con ese checkpoint.

La informacion publicada es muy escasa. No se detallan parametros del modelo base, longitud de contexto, idiomas soportados, licencia explicita ni resultados de evaluacion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 12 de diciembre de 2026. Esta ficha refleja unicamente lo que consta en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2; arquitectura del base no disponible |
| Parametros totales | no disponible (pesos LoRA de 218 MiB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card remite a la licencia del proyecto original o upstream) |
| Formato de pesos | safetensors (`Krea2-美女006-沙漏型身材美女-2500.safetensors`, 218 MiB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base krea2 para modificar su comportamiento sin reentrenar todos los pesos. El modelo base krea2 no se describe en la informacion disponible, por lo que no se puede confirmar si emplea un transformer de difusion, un modelo de flujo o una arquitectura hibrida. El pipeline declarado, image-text-to-image, sugiere un modelo generativo de imagen condicionado por texto y, opcionalmente, por una imagen de entrada.

No se especifican el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El nombre del fichero incluye el sufijo "2500", que podria corresponder al numero de pasos o muestras de entrenamiento, pero la model card no lo confirma. El autor indica que el modelo se ha entrenado en RunningHub y ofrece un enlace a su plataforma de entrenamiento.

## Capacidades

- Generacion y edicion de imagenes condicionada por texto sobre el modelo base krea2 (pipeline image-text-to-image).
- Especializacion estetica en retratos femeninos, segun la etiqueta del autor ("沙漏型身材美女", silueta de reloj de arena).
- Integracion en flujos de ComfyUI mediante carga del fichero safetensors.
- Ejecucion en la plataforma RunningHub, que permite probar el modelo en linea y llamarlo por API.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision analitica, audio ni modo de pensamiento.
- No consta soporte multilingue declarado; la unica referencia linguistica es el titulo en chino del adaptador.

## Casos de uso

- Retratos de estudio: el adaptador se aplica sobre krea2 para generar retratos femeninos con una silueta y estetica concretas, utiles en pruebas de concepto de fotografia sintetica.
- Prototipado de personajes: en un pipeline de ComfyUI se encadena el LoRA con prompts de texto para explorar variaciones de un personaje antes de fijar el diseno final.
- Pruebas de estilismo y moda: generacion de imagenes de referencia para bocetos de vestuario, aprovechando la especializacion del adaptador en proporciones concretas.
- Contenido para redes sociales: produccion rapida de imagenes ilustrativas en entornos controlados donde no se requiera realismo fotografico estricto.
- Evaluacion de LoRAs: servir como caso de prueba para comparar adaptadores sobre el mismo modelo base dentro de un banco de experimentos de generacion de imagen.
- Demostraciones en RunningHub: uso del endpoint publico de la plataforma para mostrar el efecto del adaptador sin montar infraestructura propia.
- Docencia y talleres: ejemplo practico de como se entrena y despliega un LoRA de imagen en ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 218 MiB, por lo que su carga en memoria es marginal; el requisito real lo impone el modelo base krea2, cuyas dimensiones no constan.
- VRAM estimada para inferencia: no disponible, al depender del modelo base.
- GPU recomendadas: no disponible; para modelos de difusion de imagen de tamano medio suele ser habitual disponer de 8-24 GB de VRAM, pero no se puede confirmar para krea2.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base y de la cuantizacion empleada.
- Opciones de despliegue: ComfyUI (mencionado por el autor), plataforma RunningHub y su API. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a un LoRA de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-krea2-006-2500-lora | LoRA de imagen sobre krea2 | no disponible (218 MiB de pesos) | no disponible | no disponible | Hugging Face, RunningHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores LoRA del mismo modelo base ni sobre modelos de edicion de imagen directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada de forma explicita; la model card remite a la licencia del proyecto original o upstream, por lo que el uso comercial exige verificar los terminos de krea2 y de RunningHub.
- No es un modelo autonomo: sin el checkpoint base krea2 el adaptador no es utilizable.
- Sesgos conocidos: el ajuste esta orientado a un ideal estetico concreto (retratos femeninos con una silueta determinada), lo que puede reforzar estereotipos de genero y de cuerpo en las imagenes generadas.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede producir anatomias incorrectas, artefactos en manos y rostros, o detalles incoherentes con el prompt.
- Ausencia de datos de evaluacion: no hay benchmarks ni metricas objetivas que permitan estimar su calidad frente a otros adaptadores.
- Trazabilidad limitada: el repositorio tiene 0 descargas y 0 likes, y la documentacion es minima; no hay historial de versiones ni notas de entrenamiento detalladas.
- Idiomas: no se declara soporte linguistico; los prompts en castellano pueden comportarse de forma distinta a los prompts en chino o ingles.
- Uso responsable: al generar imagenes de personas, conviene evitar la produccion de contenido que suplante identidades reales o que resulte difamatorio.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-krea2-006-2500-lora
- Modelo original en RunningHub: https://www.runninghub.ai/model/public/2131632803359227905
- Pagina del autor: https://www.runninghub.ai/user-center/2086779936668495874
- RunningHub International: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentacion de la API (en): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion de la API (cn): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
