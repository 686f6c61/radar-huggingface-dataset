# zeekay/zen-3d

## Resumen

Zen 3D (`zeekay/zen-3d`) es un fork de investigacion personal derivado del modelo maestro `zenlm/zen-3d`, publicado por Zach Kelling (zeekay) bajo la iniciativa Zen LM. El modelo pertenece a la categoria de generacion de activos y geometria 3D, con pipeline declarado `image-to-3d`, y se distribuye en formato compatible con la libreria `transformers`.

El modelo original `zenlm/zen-3d` esta co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation, una entidad sin animo de lucro con estatus 501(c)(3), y se publica con licencia MIT. La relevancia de esta variante reside en ser un punto de partida abierto y de bajo coste de licencia para experimentar con generacion de mallas 3D a partir de imagenes en entornos de investigacion.

Las etiquetas del repositorio declaran soporte para `image-to-3d`, `3d-generation` y `text-to-3d`, lo que sugiere un modelo orientado a reconstruccion o sintesis de geometria tridimensional. El tamano del repositorio es de 3,3 GB, lo que acota el orden de magnitud de los pesos, aunque la arquitectura concreta, el numero de parametros y la longitud de contexto no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no indicado si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible (libreria declarada: transformers; tamano de repo 3,3 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo en la model card disponible. El unico dato estructural es el pipeline declarado `image-to-3d` y su encuadre dentro de la suite multimodal de Zen LM, lo que apunta a un modelo de generacion de geometria 3D condicionado por imagen. Tampoco se indica si se trata de un transformer, un modelo hibrido o una arquitectura de difusion, ni se detalla la naturaleza del codificador de imagen que precede al generador de geometria.

Tampoco hay informacion sobre el regimen de entrenamiento: numero de tokens o muestras, composicion del dataset, uso de metodos de alineacion como RLHF o DPO, ni innovaciones tecnicas destacables. El modelo se presenta como un finetune del pesos base `zenlm/zen-3d` (relacion `finetune` declarada en la metadata), pero no se especifica que datos se usaron en ese finetune ni que hiperparametros se aplicaron.

## Capacidades

- Generacion de geometria 3D a partir de imagenes de entrada (pipeline `image-to-3d`).
- Etiquetas que sugieren tambien soporte de generacion 3D a partir de texto (`text-to-3d`), aunque no hay documentacion sobre el modo de invocacion ni sobre la calidad esperada.
- Generacion de activos 3D (`3d-generation`), presumiblemente mallas o formas geometricas.
- Compatibilidad con el ecosistema `transformers` y con endpoints compatibles (`endpoints_compatible` en las etiquetas).
- Idioma declarado: ingles.
- No se documentan capacidades de tool calling, function calling, uso agente, modo pensamiento ni modalidades adicionales como audio o vision mas alla del condicionamiento por imagen.

## Casos de uso

- Reconstruccion de objetos a partir de fotografias unicas: el pipeline `image-to-3d` permitiria convertir una imagen de producto en una malla aproximada para catalogos de e-commerce y previsualizacion en tiempo real, con la ventaja de una licencia MIT sin restricciones comerciales.
- Prototipado rapido de assets para videojuegos y VR: un desarrollador puede generar borradores de geometria a partir de referencias visuales y luego retocarlos en Blender o Maya, reduciendo el tiempo de modelado inicial.
- Investigacion academica en generacion 3D: al ser un modelo abierto con licencia permisiva y pesos descargables via `hf download`, resulta adecuado como linea base para comparar metodos de reconstruccion 3D o para fine-tuning sobre dominios especificos.
- Generacion de referencias 3D para diseno industrial: a partir de bocetos o imagenes de conceptos se pueden obtener formas 3D preliminares para evaluar proporciones antes de pasar a CAD.
- Creacion de contenido para impresion 3D: el modelo puede servir como primer paso para generar geometrias de objetos decorativos o protesis simples que se validan y reparan posteriormente con herramientas de mallado.
- Integracion en pipelines de CI/CD de arte: al ser un modelo de `transformers` y con etiqueta `endpoints_compatible`, puede desplegarse tras un endpoint HTTP que genere assets bajo demanda en un flujo automatizado de produccion de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 3,3 GB, lo que sugiere pesos en precision completa o de 16 bits de un modelo del orden de 1.500 millones de parametros; la VRAM necesaria para inferencia no se detalla, pero para un modelo de ese calibre se estimaria en el rango de 4-8 GB en float16, y menos con cuantizacion de 8 o 4 bits.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Es plausible que quepa en GPU de consumo (por ejemplo, RTX 3060 de 12 GB o superiores), pero este dato no esta confirmado por el autor.
- Opciones de despliegue: al declarar la libreria `transformers` y la etiqueta `endpoints_compatible`, se puede servir con la infraestructura estandar de Hugging Face Inference Endpoints o con `transformers` en un servidor propio; no se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. El modelo se presenta como finetune de `zenlm/zen-3d`, por lo que la comparacion mas directa seria con ese modelo base, del que solo se conoce el identificador y la relacion de linaje.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zeekay/zen-3d` | no disponible | no disponible | no disponible | MIT | Hugging Face |
| `zenlm/zen-3d` (base) | no disponible | no disponible | no disponible | MIT | Hugging Face |
| Otros modelos image-to-3d | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo entrenado predominantemente en ingles, es esperable un sesgo hacia objetos y conceptos frecuentes en datasets occidentales, pero esto no esta confirmado por el autor.
- Riesgo de alucinacion geometrica: en modelos de generacion 3D es habitual producir geometria topologicamente incorrecta, agujeros o proporciones irreales; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- Limitaciones de idioma: el unico idioma declarado es el ingles, por lo que las instrucciones en castellano u otros idiomas pueden degradar el resultado.
- Restricciones de licencia: la licencia MIT permite uso comercial, modificacion y redistribucion, pero debe conservarse el aviso de copyright y la nota de licencia; se recomienda revisar `LICENSE` y `NOTICE` del repositorio.
- Es una edicion de investigacion personal ("Zach Kelling Research Edition") derivada de un modelo canonico, por lo que su mantenimiento, soporte y actualizaciones no estan garantizados y pueden divergir del maestro `zenlm/zen-3d`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No hay informacion sobre la calidad de la salida, formatos de exportacion (OBJ, GLB, etc.) ni sobre si las mallas generadas son directamente utilizables en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeekay/zen-3d
- Modelo base: https://huggingface.co/zenlm/zen-3d
- Coleccion Zen 3D: https://huggingface.co/collections/zenlm/zen-3d-shape-generation
- Archivos del modelo base: https://huggingface.co/zenlm/zen-3d/tree/main
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zach Kelling (zeekay): https://zeekay.io · https://blog.zeekay.io
