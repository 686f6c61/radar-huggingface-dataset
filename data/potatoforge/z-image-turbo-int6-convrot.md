# PotatoForge/Z-Image-Turbo-INT6-Convrot

## Resumen

Z-Image-Turbo-INT6-Convrot es una cuantizacion experimental en INT6 (6 bits) del modelo de generacion de imagenes Z-Image-Turbo, desarrollado originalmente por Tongyi-MAI y adaptada aqui por PotatoForge. La cuantizacion emplea la tecnica ConvRot y se distribuye como un repositorio de 5,1 GB, con el objetivo de reducir el tamano del modelo y los requisitos de VRAM y RAM manteniendo la calidad de imagen proxima al modelo original, situandose entre INT4 e INT8 tanto en almacenamiento como en calidad.

El modelo base Z-Image-Turbo es un modelo de difusion texto-a-imagen, y esta variante cuantizada esta pensada para entornos con GPU de gama baja: el autor la probo en una GTX 1660 SUPER de 6 GB. Los pesos INT6 empaquetados se desempaquetan a INT8 en tiempo de ejecucion y se ejecutan mediante kernels INT8 optimizados de Comfy Kitchen.

Es importante senalar que el propio autor marca este modelo como obsoleto y recomienda usar una version W6A8 en su lugar, que tambien es un formato de pesos de 6 bits pero de mejor calidad y soporte nativo en ComfyUI sin nodos personalizados. Este archivo se mantiene disponible unicamente para flujos de trabajo existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (base Z-Image-Turbo); arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT6 ConvRot (pesos empaquetados a 6 bits, desempaquetados a INT8 en runtime) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos INT6 empaquetados (tamano de repo 5,1 GB); formato de archivo exacto no disponible |

## Arquitectura y entrenamiento

La informacion disponible indica que Z-Image-Turbo es un modelo de generacion de imagenes texto-a-imagen, y que esta variante es una cuantizacion post-entrenamiento en formato INT6 con la tecnica ConvRot, creada con la herramienta PotatoForge Quants. No se dispone de detalles sobre la arquitectura interna del modelo base (tipo de backbone, mecanismo de difusion, parametros totales) ni sobre los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO).

La innovacion tecnica destacable de esta variante es el esquema de cuantizacion: los pesos INT6 se empaquetan para almacenamiento y se desempaquetan a INT8 en tiempo de ejecucion, ejecutandose a traves de kernels INT8 optimizados del paquete Comfy Kitchen. Esto permite reducir el espacio en disco y los requisitos de memoria respecto a INT8, a cambio de una pequena perdida de calidad frente al modelo original.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts descriptivos en ingles, con ejemplos en la model card de fotografia de producto, paisajes fantasticos, retratos y escenas conceptuales.
- Soporte de prompts detallados con multiples atributos (iluminacion, composicion, textura, profundidad de campo), como muestran los widget de la model card.
- Capacidad de renderizar texto legible dentro de la imagen en ciertos casos (el ejemplo del widget incluye una etiqueta con texto especifico).
- Integracion con ComfyUI mediante un nodo personalizado especifico (ComfyUI-PotatoForge-INT6).
- No se dispone de informacion sobre tool calling, soporte de agentes, capacidades multilingues, modos de razonamiento o capacidades de vision/audio.

## Casos de uso

- Prototipado rapido de conceptos visuales en equipos con GPU de gama baja: la cuantizacion INT6 permite ejecutar el modelo en tarjetas con 6 GB de VRAM, como la GTX 1660 SUPER en la que fue probado, facilitando la generacion de imagenes en estaciones de trabajo sin GPU de alta gama.
- Generacion de imagenes de producto para catalogos y prototipos de marketing: el modelo puede producir fotografias de producto con iluminacion y composicion controladas a partir de prompts descriptivos, util para borradores antes de una sesion fotografica real.
- Creacion de arte conceptual para videojuegos o ilustracion: la capacidad de generar escenas fantasticas y composiciones cinematograficas lo hace adecuado para iterar rapidamente sobre ideas visuales, siempre que se disponga del nodo personalizado de ComfyUI.
- Integracion en flujos de trabajo de ComfyUI existentes: los usuarios que ya disponen de pipelines con este formato cuantizado pueden seguir generando imagenes sin cambiar su configuracion, aunque el autor recomienda migrar a W6A8.
- Generacion de retratos y escenas para medios editoriales o redes sociales: los ejemplos de la model card (retratos con iluminacion natural, escenas de fantasia) muestran resultados de calidad util para borradores editoriales.
- Educacion e investigacion sobre cuantizacion de modelos de difusion: como ejemplo practico de cuantizacion INT6 con desempaquetado a INT8 en runtime, puede servir de referencia para estudiar tecnicas de compresion de modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: disenado para caber en GPU de 6 GB; fue probado en una GTX 1660 SUPER de 6 GB. El repositorio ocupa 5,1 GB.
- GPU recomendadas: no se dispone de recomendaciones oficiales mas alla de la GTX 1660 SUPER en la que fue probado; por el tamano del modelo cuantizado, deberia funcionar en GPUs consumer con 6 GB o mas, aunque no hay datos confirmados para otras tarjetas.
- Cabe en GPU consumer: si, al menos en la GTX 1660 SUPER de 6 GB.
- Opciones de despliegue: ComfyUI con el nodo personalizado ComfyUI-PotatoForge-INT6; el modelo no carga correctamente sin ese nodo. No se dispone de informacion sobre vLLM, llama.cpp, Ollama o TGI (no son aplicables a un modelo de difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-INT6-Convrot (este) | No disponible | No disponible | Sin benchmarks publicados; calidad intermedia entre INT4 e INT8 segun el autor | Apache 2.0 | Hugging Face, requiere nodo ComfyUI personalizado |
| Z-Image-Turbo (modelo base, Tongyi-MAI) | No disponible | No disponible | Sin datos en la informacion proporcionada | Apache 2.0 | Referenciado como base_model |
| Version W6A8 de Z-Image-Turbo | No disponible | No disponible | Segun el autor, mejor que esta INT6 y con soporte nativo en ComfyUI | Apache 2.0 (asumida del base) | Generable con PotatoForge Quants |

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el autor: se recomienda usar una version W6A8, que es tambien de 6 bits pero de mayor calidad y con soporte nativo en ComfyUI sin nodos personalizados.
- Requiere un nodo personalizado de ComfyUI (ComfyUI-PotatoForge-INT6); sin el, el modelo no carga correctamente.
- Cuantizacion experimental: la calidad de imagen puede degradarse respecto al modelo original y a la version INT8, aunque el autor afirma que se mantiene cercana.
- Al ser una cuantizacion INT6, el modelo ocupa un punto intermedio en calidad y almacenamiento entre INT4 e INT8, con la perdida de precision que ello implica.
- Riesgo de alucinacion: no se dispone de evaluacion; se recomienda validar las imagenes generadas, especialmente en prompts con requisitos de texto o detalles finos.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: no se dispone de informacion sobre idiomas soportados; los prompts de ejemplo de la model card estan en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no se identifican restricciones adicionales en la informacion disponible.
- Para produccion: al tratarse de un formato experimental y obsoleto con dependencia de nodo propio, no se recomienda como opcion principal en nuevos flujos de trabajo.

## Enlaces

- Hugging Face: https://huggingface.co/PotatoForge/Z-Image-Turbo-INT6-Convrot
- Repositorio del modelo base: Tongyi-MAI/Z-Image-Turbo (referenciado en la model card; URL no disponible en la informacion proporcionada)
- Herramienta de cuantizacion: https://github.com/bakapotatolord/potatoforge-quantization
- Nodo ComfyUI personalizado: https://github.com/bakapotatolord/ComfyUI-PotatoForge-INT6
