# sculptors-community/TRELLIS.2-4B

## Resumen

TRELLIS.2-4B es un modelo de generacion 3D image-to-3D desarrollado por Microsoft Research que produce mallas con texturas PBR (physically based rendering) a partir de una unica imagen de entrada. El modelo emplea tres etapas de flow matching sobre vóxeles dispersos para generar primero la estructura, luego la forma y finalmente la textura del objeto, con variantes de resolución 512 y 1024. El repositorio aqui descrito es una conversion de layout realizada por la comunidad sculptors-community para el ecosistema `sculptors`, no un modelo nuevo: los pesos son identicos a los originales de `microsoft/TRELLIS.2-4B`.

La relevancia de esta ficha radica en que el modelo esta empaquetado como pipeline modular (un subdirectorio por componente mas un `sculptors_index.json`), lo que facilita su integracion en flujos de trabajo de escultura y generacion 3D. El modelo base tiene aproximadamente 4.000 millones de parametros y se distribuye bajo licencia MIT, aunque depende de un codificador de imagen externo (DINOv3 de Meta) que no se incluye en el repositorio por tener su propia licencia restringida.

La arquitectura combina transformadores de flujo (flow transformers) para estructura, forma y textura con decodificadores especificos, operando sobre vóxeles dispersos. La fecha de creacion del repositorio (diciembre de 2026) y la ausencia de descargas o likes indican que se trata de una publicacion muy reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre vóxeles dispersos; transformadores de estructura, forma y textura con decodificadores |
| Parametros totales | 4B (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se cargan en bfloat16 (bloques de flow transformers) y float16 (decodificadores); se puede forzar float32 |
| Idiomas soportados | no disponible (modelo image-to-3D, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TRELLIS.2-4B genera una malla con texturas PBR desde una sola imagen mediante tres etapas de flow matching sobre vóxeles dispersos. El pipeline incluye un transformador de estructura (`structure_transformer`), transformadores de forma a resolucion 512 y 1024 (`shape_transformer_512`, `shape_transformer_1024`), transformadores de textura a 512 y 1024 (`texture_transformer_512`, `texture_transformer_1024`) y decodificadores correspondientes de estructura, forma y textura. El modelo esta condicionado por un codificador de imagen DINOv3 (ViT-L/16, `facebook/dinov3-vitl16-pretrain-lvd1689m`), que no se incluye en el repositorio y debe cargarse por separado aceptando su licencia en el Hub.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El paper asociado, "Native and Compact Structured Latents for 3D Generation" (arXiv:2512.14692), es la referencia tecnica del trabajo original. La innovacion principal es el uso de latentes estructurados compactos y nativos para generacion 3D, con un esquema de tres etapas que separa estructura, forma y textura, y variantes de resolucion que permiten escalar el detalle geometrico y de textura de forma independiente.

## Capacidades

- Generacion de mallas 3D con texturas PBR a partir de una unica imagen RGBA (recorte con transparencia).
- Generacion en tres etapas: estructura, forma y textura, con resoluciones de 512 y 1024.
- Exportacion a formato GLB mediante `sc.export_to_glb`.
- Condicionamiento por imagen a traves de DINOv3 ViT-L/16.
- Carga modular por componentes con configuraciones individuales.
- Soporte de offload a CPU (`enable_model_cpu_offload`) para gestion de memoria.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo linguistico).
- No dispone de capacidades multilingues ni de modo thinking.
- No dispone de vision general (clasificacion, deteccion); su unica tarea es image-to-3D.

## Casos de uso

- Prototipado rapido de assets 3D: un artista introduce una imagen de referencia de un objeto y obtiene una malla texturizada en GLB lista para importar en Blender o motores de juego, gracias a las etapas de forma y textura a 1024.
- Escaneo a malla para e-commerce: a partir de una fotografia de producto con fondo recortado (RGBA) se genera un modelo 3D texturizado para visores web o configuradores, usando la etapa de textura PBR para un aspecto realista.
- Generacion de props para videojuegos: el pipeline produce mallas con texturas PBR que pueden integrarse en pipelines de asset pipeline, reduciendo el tiempo de modelado manual de objetos secundarios.
- Realidad aumentada y visualizacion: la exportacion a GLB permite cargar los modelos en visores WebXR o apps moviles, y las dos resoluciones (512/1024) permiten elegir entre rendimiento y detalle segun el dispositivo.
- Iteracion conceptual en diseno industrial: el modelo permite generar variantes 3D de un concepto a partir de bocetos o renders, con la etapa de estructura controlando la topologia global antes de refinar forma y textura.
- Investigacion en generacion 3D: el repositorio modular y el paper asociado facilitan experimentar con cada etapa (estructura, forma, textura) de forma aislada, sustituyendo componentes o ajustando resoluciones.
- Automatizacion de catalogos 3D: integrado en un servicio batch, se pueden procesar lotes de imagenes recortadas y producir GLB de forma desatendida, con offload a CPU para reducir requisitos de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 15,0 GB en safetensors, por lo que la carga completa en bfloat16/float16 requiere del orden de 15 GB o mas de VRAM, ademas del codificador DINOv3 ViT-L/16 cargado aparte.
- GPU recomendadas: no especificadas por el autor; por tamano, se requieren GPU con al menos 16-24 GB de VRAM para carga completa (A100, H100, RTX 4090, RTX A6000). No se confirma compatibilidad con GPU de consumo de gama media.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con carga completa; en GPUs de 8-12 GB seria necesario offload a CPU, soportado via `enable_model_cpu_offload`.
- Opciones de despliegue: libreria `sculptors` (unica via documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo 3D).
- Latencia y throughput: no disponibles.
- Nota: para ejecucion en CPU se debe pasar `dtype=torch.float32`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRELLIS.2-4B (este) | ~4B | no aplica | image-to-3D con texturas PBR | MIT | Hugging Face |
| Modelos alternativos de image-to-3D | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; no se inventan datos de rendimiento ni de parametros de alternativas.

## Limitaciones y advertencias

- El codificador de imagen DINOv3 no esta incluido: es necesario aceptar su licencia en el Hub y autenticarse (`hf auth login`) antes de la primera carga; DINOv3 se distribuye bajo licencia propia de Meta, distinta de la MIT del modelo.
- La entrada debe ser una imagen RGBA recortada (cut-out); no se documenta el comportamiento con imagenes sin canal alfa o con fondos complejos.
- Riesgo de artefactos geometricos o de textura en objetos con topologias complejas, oclusiones o materiales no difusos; no se aportan metricas de calidad.
- No es un modelo linguistico: no soporta texto, razonamiento, codigo ni tool calling, por lo que no debe evaluarse con benchmarks de lenguaje.
- La licencia MIT cubre los pesos y esta conversion, pero el uso comercial debe verificar por separado los terminos de DINOv3.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de robustez en produccion.
- Los pesos se cargan en precision mixta (bfloat16 en flow transformers, float16 en decodificadores); forzar float32 en CPU incrementa el uso de memoria y reduce la velocidad.
- No se documentan sesgos, pero al ser un modelo generativo 3D puede reproducir sesgos de los datos de entrenamiento originales de Microsoft, no detallados aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sculptors-community/TRELLIS.2-4B
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
- Paper: https://huggingface.co/papers/2512.14692 (arXiv:2512.14692, "Native and Compact Structured Latents for 3D Generation")
- Codificador DINOv3: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
