# wangyunf/AURORAL-Mist

## Resumen

AURORAL Mist (极光雾梦) es un LoRA para generación de texto a imagen desarrollado por el usuario wangyunf dentro de la serie AURORAL. Está entrenado sobre el modelo base Krea 2, una arquitectura de difusión de tipo transformer para text-to-image, y el repositorio se distribuye en formato diffusers con pesos seguros en cuatro rangos de fidelidad (r16, r32, r64 y r128). La especialización es concreta: estilizado de ilustración anime o 2D con cel shading y lineart limpio, además de una mejora explícita del iluminado frontal del rostro que reduce los casos de sombra parcial o «cara mitad y mitad».

El modelo llega como adaptador ligero, no como un modelo completo: ocupa 1,7 GB en el repositorio con la suma de las cuatro variantes, y la versión recomendada (r128) pesa 872 MB. Su relevancia ahora es más bien de nicho: los desarrolladores que generan ilustraciones anime con Krea 2 pueden incorporarlo con un nodo `LoraLoaderModelOnly` a fuerza 1,0 y obtener un sesgo estilístico y de iluminación sin reentrenar ni sustituir el modelo base. No hay datos de idiomas, benchmarks ni métricas publicadas en la información disponible.

La licencia propia, «auroral-nostalgia», permite renders comerciales, obras derivadas, fusiones y encargos, pero prohíbe la reventa o redistribución de los ficheros del modelo. El autor advierte que no debe combinarse con el LoRA hermano AURORAL Nostalgia, orientado a un estilo más cinematográfico y semirrealista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión text-to-image Krea 2 (transformer de difusión); no se especifica el backbone interno |
| Parametros totales | No disponible (adaptador LoRA; el repositorio ocupa 1,7 GB en total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (text-to-image); el prompt admite seis segmentos extensos sin límite documentado |
| Tipos de cuantizacion | No disponible; se distingue por rango de LoRA: r16 (109 MB), r32 (218 MB), r64 (436 MB), r128 (872 MB) |
| Idiomas soportados | No disponible en la model card (los prompts de ejemplo están en inglés y chino) |
| Licencia | auroral-nostalgia (licencia propia, `license: other`) |
| Formato de pesos | SafeTensors (\*.safetensors), cargable con la librería diffusers |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango entrenado sobre Krea 2, con el modelo base declarado como `krea2`. La model card indica que el modelo base recomendado es Krea 2 Turbo en versión NVFP4, con codificador de texto Qwen3-VL 4B (`type=krea2`) y VAE `qwen_image_vae`. El adaptador se aplica con el nodo `LoraLoaderModelOnly` con `strength_model = 1.0`, ajustable en el intervalo 0,8–1,5. La configuración de muestreo sugerida es sampler euler, scheduler simple, 8–10 pasos, CFG 1,0 y lado corto de 1024 píxeles, con prompt negativo vacío.

No se documentan el número de imágenes de entrenamiento, la composición del dataset, el número de pasos ni si hubo técnicas de refuerzo o preferencia. La única innovación descrita es el ajuste específico del iluminado facial: el LoRA se orienta a aumentar la probabilidad de iluminación frontal uniforme sobre el rostro, reduciendo la sombra a media cara, y a reforzar el estilizado anime. La model card recomienda describir la luz en el prompt con una frase específica que pida relleno frontal suave y ambos ojos bien iluminados, sin sombra cruzando la cara. El prompt se recomienda en formato de párrafo de seis secciones (sujeto, plano, luz, fondo, paleta y estilo) y no requiere palabra de activación.

## Capacidades

- Generación de imagen text-to-image mediante difusión, heredada del modelo base Krea 2.
- Estilizado anime y de ilustración 2D con cel shading y lineart limpio.
- Mejora del iluminado frontal del rostro y reducción de sombras parciales.
- Ajuste de intensidad del efecto mediante el parámetro `strength_model` (0,8–1,5).
- Cuatro tamaños de adaptador intercambiables, desde r16 hasta r128, para equilibrar calidad y coste de carga.
- Búsqueda en prompts sin palabra de activación obligatoria.
- No dispone de tool calling, razonamiento multi-paso, capacidades de audio ni modo de razonamiento explícito.

## Casos de uso

- Ilustración anime para avatares y perfiles: generación de retratos 2D con iluminación frontal uniforme para evitar sombras a media cara en avatares de usuario, con prompts en seis secciones y 8–10 pasos de muestreo.
- Producción de arte para juegos indie: creación de variantes de personajes en estilo cel shading con lineart limpio, aplicando el LoRA sobre Krea 2 a 1024 píxeles de lado corto para reutilizar la estética sin cambiar el pipeline.
- Encargos de retrato ilustrado en estilo anime: encargo comercial con entrega de imágenes derivadas; la licencia permite encargos y renders comerciales.
- Prototipado visual de fondos y escenas 2D: generar fondos en estilo anime para vídeos, libros o merchandising usando el mismo prompt segmentado y el ajuste de luz frontal.
- Concursos y prompts en Civitai: la página del autor publica 31 imágenes de ejemplo, útil como referencia de estilo y para calibrar fuerzas de LoRA y frases de luz.
- Fusión y modificación del adaptador: la licencia autoriza fusiones y derivados, por lo que se puede integrar el LoRA en un pipeline propio o trocear con diferentes rangos (r16 a r128) para distintas cargas.
- Evaluación comparativa de estilos en investigación: permite contrastar el comportamiento de Krea 2 con y sin el adaptador en el mismo prompt y semilla, midiendo el efecto sobre la iluminación facial y el estilizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas de calidad, FID, CLIP score ni evaluaciones de preferencia. Solo se declaran resultados cualitativos: mejor estilizado anime y mayor probabilidad de luz frontal completa en el rostro.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El adaptador ocupa entre 109 MB (r16) y 872 MB (r128); el peso real lo determina el modelo base Krea 2, del que no se publican requisitos en esta información.
- GPU recomendadas: no disponible para el LoRA en concreto. El autor indica que el modelo base se usa con Krea 2 Turbo NVFP4 y VAE Qwen Image, lo que encaja con pipelines de difusión de 8–10 pasos a 1024 píxeles.
- ¿Cabe en GPU consumer? No confirmado; depende íntegramente de Krea 2 y de la cuantización<｜place▁holder▁no▁625｜> elegida.
- Opciones de despliegue: la librería es diffusers; el nodo indicado es `LoraLoaderModelOnly`. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI (son stacks de LLM y no aplican a difusión).
- Latencia y throughput estimados: no disponibles. La inferencia es de 8–10 pasos con sampler euler y scheduler simple, con CFG 1,0 y Lado corto 1024.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AURORAL Mist (AURORAL-1.0) | LoRA sobre Krea 2 | 109–872 MB (r16–r128) | 1024 lado corto; 8–10 pasos | No hay benchmarks publicados | auroral-nostalgia | HF, GitHub Release y Civitai |
| AURORAL Nostalgia (AURORAL-旧梦) | LoRA sobre Krea 2 | No disponible | 1024 lado corto (inferido de la misma familia) | No hay benchmarks publicados | auroral-nostalgia | HF/GitHub/Civitai según la ficha del autor |
| Krea 2 Turbo | Modelo de difusión base | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa más directa es la que el propio autor establece entre AURORAL Mist y AURORAL Nostalgia: la segunda está orientada a un resultado cinematográfico y semirrealista con mayor variedad temática, mientras que Mist está especializada en anime y en la iluminación frontal del rostro. El autor advierte explícitamente de que no deben cargarse ni apilarse ambos LoRA a la vez. Para el modelo base Krea 2 no hay datos de parámetros, contexto ni benchmarks en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Los modelos de generación de imagen de este tipo suelen reflejar los sesgos de su dataset de entrenamiento, pero no hay datos disponibles al respecto.
- Riesgo de alucinación: no aplica en el sentido textual; sí puede haber artefactos propios de la difusión, como manos o lineart imperfecto, sin datos documentados.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados ni se especifica el límite de longitud del prompt del codificador de texto Qwen3-VL 4B.
- Restricciones de licencia: la licencia auroral-nostalgia permite renders comerciales, obras derivadas, fusiones y encargos; prohíbe revender o redistribuir los ficheros del modelo.
- No mezclar con AURORAL Nostalgia ni apilar varios rangos del propio adaptador: el autor indica que se cargue un único fichero y recomienda r128.
- El repositorio presenta 0 descargas y 0 «likes» a fecha de la consulta; no hay evidencia pública de uso en producción.
- El fichero recomendado pesa 872 MB y el repositorio completo 1,7 GB; conviene validar el SHA-256 publicado antes de cargarlo, especialmente si se descarga desde el espejo.
- Es un adaptador, no un modelo autónomo: sin el modelo base Krea 2, el codificador Qwen3-VL 4B y el VAE Qwen Image no puede usarse.

## Enlaces

- Hugging Face: https://huggingface.co/wangyunf/AURORAL-Mist
- Espejo de descarga: https://hf-mirror.com/wangyunf/AURORAL-Mist
- GitHub Releases v1.0: https://github.com/AURORAL793/AURORAL-Mist/releases/tag/v1.0
- Licencia: https://github.com/AURORAL793/AURORAL-Nostalgia/blob/main/LICENSE.md
- Civitai (31 imágenes de ejemplo): https://civitai.com/models/3093360
- Tutorial en Bilibili: https://www.bilibili.com/video/BV15zk9zeEpU/
