# t8star/Unlimited-SVG-Comfy

## Resumen

Unlimited-SVG-Comfy es un paquete de checkpoints en formato nativo de ComfyUI para Unlimited-SVG, el modelo de vectorizacion de imagen a SVG desarrollado por Baidu. El modelo original convierte una imagen de mapa de bits en un grafico vectorial SVG editable, resolviendo el problema de la conversion automatica de raster a vector sin intervencion manual. Este repositorio, mantenido por el usuario t8star, no entrena un modelo nuevo: redistribuye los pesos de `baidu/Unlimited-SVG` en tres variantes cuantizadas (W4A8, W6A8 e INT8) mas el BF16 original, empaquetadas como checkpoints de un solo archivo para su uso con el nodo personalizado Unlimited-SVG T8.

La relevancia de esta ficha es practica: el repositorio reduce la barrera de entrada al modelo de Baidu al ofrecer una variante de 2,35 GB frente a los 6,67 GB del BF16, con integracion directa en el ecosistema ComfyUI. La licencia es MIT, lo que facilita su uso comercial. No obstante, la informacion publicada es escasa: no se detallan la arquitectura interna, el numero de parametros, la longitud de contexto ni los idiomas soportados del modelo base.

El pipeline declarado es `image-text-to-text`, coherente con un modelo que recibe imagen (y presumiblemente una instruccion textual) y emite codigo SVG como texto. El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, y fue creado el 2 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (Hybrid), W6A8 (Quality), INT8 (ConvRot), BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoints de un solo archivo para las variantes cuantizadas; BF16 como directorio completo con configuracion y tokenizer) |

Tamano de los checkpoints publicados:

| Variante | Ruta | Pesos |
|---|---|---:|
| Hybrid W4A8 | `converted/unlimited-svg-hybrid-w4a8.safetensors` | 2,35 GB |
| Quality W6A8 | `converted/unlimited-svg-quality-w6a8.safetensors` | 2,98 GB |
| INT8 ConvRot | `converted/unlimited-svg-int8-convrot.safetensors` | 3,49 GB |
| Original BF16 | `Unlimited-SVG/` | 6,67 GB |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base `baidu/Unlimited-SVG` en los datos disponibles: se desconoce si es un transformer denso, un modelo multimodal con codificador visual, un modelo de difusion o una arquitectura hibrida. El pipeline declarado (`image-text-to-text`) sugiere una entrada multimodal imagen-texto y una salida textual, que en este caso seria el codigo SVG generado.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa. Lo unico documentado en este repositorio es el proceso de conversion: los pesos originales de Baidu (revision `b639846504cd82058351bd2db65da17c4a848b6c`) se han cuantizado a tres precisiones distintas y se han empaquetado como checkpoints compatibles con el nodo Unlimited-SVG T8 para ComfyUI. La variante INT8 se etiqueta como "ConvRot", lo que apunta a una rotacion de pesos previa a la cuantizacion, pero no se detalla el algoritmo.

## Capacidades

- Conversion de imagen raster a SVG editable: la funcion principal del modelo, segun la model card ("converts a bitmap into editable SVG").
- Generacion de codigo vectorial como salida textual, coherente con el pipeline `image-text-to-text`.
- Integracion nativa con ComfyUI mediante el nodo Unlimited-SVG T8, con seleccion de checkpoint desde la interfaz.
- Cuatro niveles de precision para equilibrar tamano de descarga, calidad y consumo de VRAM.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision adicional o audio: no disponible.

## Casos de uso

- Vectorizacion de logotipos para diseno grafico: se introduce un logotipo en mapa de bits y el modelo devuelve un SVG editable que el disenador puede retocar en Illustrator o Inkscape, evitando el trazado manual.
- Conversion de ilustraciones para impresion a gran formato: al obtener vectores, la imagen se puede escalar sin perdida de calidad, lo que resulta adecuado para carteleria y serigrafia.
- Preparacion de assets para desarrollo web: generar iconos y graficos SVG ligeros que se integran directamente en el HTML/CSS de una aplicacion, con mejor rendimiento que las imagenes raster.
- Digitalizacion de material escaneado: convertir bocetos o planos escaneados en vectores para su posterior edicion en herramientas CAD o de ilustracion.
- Automatizacion de pipelines de diseno en ComfyUI: encadenar el nodo Unlimited-SVG con otros nodos de generacion o postprocesado de imagen para producir lotes de SVG de forma desatendida.
- Prototipado rapido de infografias: transformar graficos raster de referencia en SVG que luego se ajustan a mano, reduciendo el tiempo de maquetacion.
- Despliegue en equipos con VRAM limitada: la variante Hybrid W4A8 (2,35 GB) permite ejecutar el modelo en GPU de consumo, segun el propio autor, que recomienda empezar por ella por ser la descarga mas pequena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica. El autor indica que el consumo de memoria depende de la resolucion, el modelo y los ajustes de decodificacion.
- Orientacion practica por variante: Hybrid W4A8 (2,35 GB) es la opcion mas ligera y la recomendada para el primer uso; Quality W6A8 (2,98 GB) e INT8 ConvRot (3,49 GB) ofrecen mayor precision a costa de mas memoria; BF16 (6,67 GB) requiere descargar el directorio completo con configuracion y tokenizer.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: plausible para las variantes cuantizadas dado su tamano, pero no confirmada por el autor.
- Opciones de despliegue: ComfyUI con el nodo Unlimited-SVG T8 (https://github.com/T8mars/Comfyui-Unlimited-SVG-T8). Los checkpoints se colocan en `ComfyUI/models/unlimited_svg/` o en una ruta compartida configurada en `Settings.cmd` del paquete de Windows. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de arquitectura del modelo base, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de vectorizacion. La unica comparacion documentada es interna, entre las propias variantes del repositorio:

| Variante | Pesos | Precision | Uso recomendado por el autor |
|---|---:|---|---|
| Hybrid W4A8 | 2,35 GB | 4 bits pesos / 8 bits activaciones | Primera opcion, descarga minima |
| Quality W6A8 | 2,98 GB | 6 bits pesos / 8 bits activaciones | Mayor calidad con tamano contenido |
| INT8 ConvRot | 3,49 GB | 8 bits con rotacion de pesos | Precision alta |
| Original BF16 | 6,67 GB | 16 bits | Referencia, requiere directorio completo |

Comparativa con modelos alternativos de vectorizacion: no disponible.

## Limitaciones y advertencias

- La informacion publicada sobre el modelo base es muy limitada: se desconocen arquitectura, parametros, contexto e idiomas, lo que dificulta evaluar su idoneidad antes de desplegarlo.
- No hay benchmarks ni evaluaciones de calidad de la vectorizacion; el autor no aporta metricas objetivas.
- Las variantes cuantizadas pueden degradar la fidelidad del SVG resultante respecto al BF16; el autor no cuantifica esa perdida.
- El repositorio tiene 0 descargas y 2 likes, por lo que no existe validacion por parte de la comunidad.
- La licencia MIT se aplica a este repositorio de conversion; conviene verificar la licencia del checkpoint original de Baidu antes de un uso comercial, ya que la model card solo enlaza a la licencia MIT de este repositorio.
- El uso esta ligado al ecosistema ComfyUI y al nodo Unlimited-SVG T8; no se documentan otras vias de inferencia.
- Riesgo de alucinacion en la generacion de SVG: no evaluado ni documentado.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/t8star/Unlimited-SVG-Comfy
- Modelo base en Hugging Face: https://huggingface.co/baidu/Unlimited-SVG
- Nodo ComfyUI Unlimited-SVG T8: https://github.com/T8mars/Comfyui-Unlimited-SVG-T8
- Perfil del autor en Hugging Face: https://huggingface.co/t8star
- Bilibili del autor: https://space.bilibili.com/385085361
- YouTube del autor: https://www.youtube.com/@T8star-Aix/
- Paquete de Windows (Quark): https://pan.quark.cn/s/264edb7e36bd
