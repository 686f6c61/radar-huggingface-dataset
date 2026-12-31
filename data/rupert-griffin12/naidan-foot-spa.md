# Rupert-Griffin12/Naidan-Foot-Spa

## Resumen

Naidan-Foot-Spa es un LoRA de generación de imágenes por difusión (pipeline `text-to-image`) orientado a la representación de un salón de masaje de pies de estilo chino. Lo publica el usuario Rupert-Griffin12 dentro de su serie "Naidan" de escenas y espacios, y se distribuye como ficheros `safetensors` de un solo archivo (formato `diffusion-single-file`) pensados para cargarse directamente en ComfyUI. El repositorio ocupa 0,4 GB y contiene dos variantes del adaptador: una para el checkpoint Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB).

El modelo no es una red generativa completa, sino un adaptador LoRA que se superpone a checkpoints base de terceros. Su función es fijar la estética y la disposición espacial de un local concreto: filas de tumbonas acolchadas con reposapiés, cubos de madera y barreños blancos con grifos, taburetes cubiertos con toallas, teteras, estanterías de toallas dobladas, plantas y luz ámbar cálida con vapor. La model card incluye instrucciones de prompting (empezar por el token `footspaconcept,`), parámetros de muestreo de referencia y advertencias sobre encuadres que deforman los pies.

Su relevancia es acotada pero clara: sirve como ejemplo de adaptador de nicho altamente especializado, de publicación muy reciente (creado el 29 de diciembre de 2026, actualizado el 31 de diciembre de 2026), con licencia propia MITNC-1.0 y un aviso poco habitual que excluye expresamente a Anthropic y a las partes relacionadas que define su sección 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion de texto a imagen; no disponible la arquitectura del modelo base |
| Parametros totales | no disponible (el repositorio pesa 0,4 GB en pesos safetensors) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de difusion; el limite lo marca el codificador de texto del checkpoint base) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors; la cuantizacion depende del checkpoint base y del loader de ComfyUI) |
| Idiomas soportados | zh, en |
| Licencia | MITNC-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (un solo archivo por variante, libreria `diffusion-single-file`) |

Datos adicionales del repositorio: 21 descargas, 1 like, etiquetas `lora`, `comfyui`, `naidan`, `naidan-scenes`, `krea2`, `moss-image`, `diffusion-single-file`, `text-to-image`.

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, es decir, una actualizacion de bajo rango inyectada en las capas de un modelo de difusion preentrenado. El repositorio ofrece dos ficheros compatibles con dos checkpoints base distintos:

- `footspaconcept_krea2--v3463534.safetensors` (234,7 MB), para Krea 2.
- `footspaconcept--v3440760.safetensors` (148,7 MB), para MOSS Image.

La diferencia de tamano entre ambos refleja que el rango o las capas objetivo del LoRA se ajustan a la arquitectura del modelo base correspondiente. No se publica informacion sobre el conjunto de imagenes de entrenamiento, el numero de pasos, la tasa de aprendizaje, el rango del LoRA ni si hubo tecnicas de regularizacion o fusión con otros adaptadores.

Lo mas destacable en el plano tecnico es la metodologia de uso que describe la model card: el adaptador no solo introduce un estilo, sino una composicion espacial completa. La recomendacion consiste en describir primero el mobiliario (tumbonas, reposapiés, cubos, barreños, toallas) y despues colocar a las personas, indicando apariencia, edad (por ejemplo "an adult man aged 23"), rol (cliente o tecnico, con uniforme oscuro o marron) y accion. Se recomienda un plano medio lateral con cuerpos completos en cuadro y ambos pies claramente separados; los primeros planos extremos de pies cerca de la camara tienden a deformarse segun el propio autor. Los parametros de referencia registrados en la model card son los siguientes: para Krea 2, LoRA a fuerza 1, 8 pasos, CFG 1, sampler Euler con schedule `simple`; para MOSS Image, LoRA a fuerza 0,6, 50 pasos, CFG 3 y sampler Euler con schedule `sgm_uniform`. Ambas configuraciones corresponden a muestras con otros LoRA adicionales cargados en paralelo.

## Capacidades

- Generacion de imagenes de texto a imagen mediante LoRA sobre checkpoints Krea 2 y MOSS Image.
- Especializacion en una escena concreta: interior de un salon de masaje de pies chino, con mobiliario, iluminacion, vapor y atrezo descritos en detalle en la model card.
- Control de composicion espacial mediante el orden de la descripcion: primero mobiliario y luego personas.
- Descripcion de personajes con atributos de edad, rol profesional y accion, incluyendo distincion entre cliente y tecnico por uniforme.
- Prompting bilingue: los ejemplos y etiquetas del repositorio estan en chino simplificado e ingles.
- Integracion en ComfyUI como fichero `safetensors` de un solo archivo.
- Compatibilidad con apilado de varios LoRA en la misma generacion, tal como reflejan los parametros de muestra publicados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo de pensamiento: es un modelo de difusion unicamente de texto a imagen.

## Casos de uso

- Aprovisionamiento de imagenes de referencia para equipos de diseno de interiores: el LoRA fija la distribucion de tumbonas, cubos y barreños, de modo que se pueden generar variantes de atrezo o iluminacion manteniendo la planta coherente entre iteraciones.
- Generacion de material para prototipado de escenarios en videojuegos o animacion: produce fondos y composiciones de plano medio lateral de forma rapida con 8 pasos en Krea 2, lo que permite descartar variantes antes de modelar en 3D o pintar conceptos.
- Storyboards y guiones ilustrados: al sugerir el orden de prompt mobiliario primero y personajes despues, puede colocarse a clientes y tecnicos en posiciones y acciones concretas dentro de la misma localizacion, util para secuencias de varias viñetas.
- Creacion de material editorial ilustrativo sobre locales de servicios: blog posts, articulos sobre cultura del masaje o catalogos de interiorismo pueden ilustrarse sin necesidad de sesion fotografica, siempre que la licencia permita el uso previsto.
- Pruebas de pipelines de imagen a imagen con LoRA apilados: los ajustes publicados (fuerza 1 en Krea 2 y 0,6 en MOSS Image, con otros LoRA cargados en paralelo) sirven como configuracion de partida reproducible para validar combinaciones de adaptadores en ComfyUI.
- Benchmarking interno de adaptadores de escena: el repositorio pertenece a una coleccion coherente (conveniencia, sala de billar, cibercafe, sala KTV) con el mismo token de activacion, lo que permite evaluar estabilidad de estilo y fidelidad espacial entre adaptadores bajo el mismo esquema de prompting.
- Demostraciones y ejemplos visuales sin infraestructura pesada: los ficheros pesan 234,7 MB y 148,7 MB, por lo que la distribucion y la reproduccion de ejemplos es viable en entornos de desarrollo modestos una vez disponible el checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas o comparativas de fidelidad) para ninguna de las dos variantes. La unica informacion empirica son los parametros de muestreo de las imagenes publicadas y el comentario cualitativo del autor de que los primerisimos planos de pies cerca de la camara tienden a deformarse.

## Requisitos de hardware

- El LoRA en si no impone requisitos propios: el consumo de VRAM lo determina el checkpoint base, que no se distribuye en este repositorio.
- El repositorio ocupa 0,4 GB; el mayor fichero individual es de 234,7 MB, por lo que el almacenamiento no es un cuello de botella.
- No se ha publicado VRAM estimada para inferencia. Dependera de si el checkpoint base se ejecuta en `bf16`, `fp16` o cuantizado; el ejemplo de la model card usa el checkpoint `darkbeast5C_K2T_bf16`, lo que sugiere pesos en bf16 para la variante Krea 2.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 ni otras). Ejecutar los checkpoints base en bf16 suele requerir GPU de gama alta, pero este dato no se encuentra en la informacion disponible.
- Opciones de despliegue: ComfyUI es el destino documentado (etiqueta `comfyui` y libreria `diffusion-single-file`). No se mencionan vLLM, TGI, Ollama ni llama.cpp, que en cualquier caso no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles. Solo se conocen los pasos de muestreo de referencia (8 pasos para Krea 2, 50 pasos para MOSS Image), que orientan el coste relativo, pero sin tiempos medidos.

## Comparativa con modelos similares

El repositorio pertenece a una coleccion del mismo autor con el mismo esquema de licencia y distribucion; se comparan las variantes por tamano y destino, y se incluyen los adaptadores hermanos por ser el grupo comparable mas cercano disponible. No hay datos de rendimiento publicados para ninguno de ellos.

| Modelo | Tipo | Tamano | Checkpoint base | Licencia | Uso previsto |
|---|---|---|---|---|---|
| Naidan-Foot-Spa (Krea 2) | LoRA | 234,7 MB | Krea 2 | MITNC-1.0 | Salon de masaje de pies |
| Naidan-Foot-Spa (MOSS Image) | LoRA | 148,7 MB | MOSS Image | MITNC-1.0 | Salon de masaje de pies |
| Naidan-Convenience-Store | LoRA | no disponible | no disponible | no disponible en la informacion | Tienda de conveniencia |
| Naidan-Billiard-Hall | LoRA | no disponible | no disponible | no disponible en la informacion | Sala de billar |
| Naidan-Internet-Cafe | LoRA | no disponible | no disponible | no disponible en la informacion | Cibercafe |
| Naidan-KTV-Room | LoRA | no disponible | no disponible | no disponible en la informacion | Sala KTV |

La comparativa con checkpoints completos de texto a imagen no se puede realizar con datos verificables: la model card no aporta puntos de comparacion y los adaptadores LoRA no son directamente comparables con modelos completos en parametros ni en contexto.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere uno de los checkpoints base para los que se publica el adaptador (Krea 2 o MOSS Image). Los pesos y su licencia quedan fuera de este repositorio.
- Deformaciones documentadas: el autor advierte de que los primeros planos de pies muy cerca de la camara tienden a deformarse. Recomienda plano medio lateral con cuerpos completos y ambos pies claramente separados.
- Sesgos y contenido: el autor define el rango de las personas como adultos con edades declaradas ("an adult man aged 23"). Los checkpoints base empleados en los ejemplos tienen nombres que sugieren contenido sin restricciones, por lo que el perfil real de las salidas y el cumplimiento normativo deben evaluarse por parte de quien lo despliegue.
- Restricciones de licencia: la licencia MITNC-1.0 incluye una seccion 2 que excluye expresamente a Anthropic y a las partes relacionadas que en ella se definen. Conviene leer el texto completo del archivo LICENSE antes de cualquier uso comercial, ya que la clausula puede impedir el uso por parte de esos sujetos.
- Derechos de terceros: el autor indica que las obras de terceros y las licencias upstream aplicables permanecen sin cambios, por lo que el uso del LoRA con un checkpoint base determinado esta sujeto tambien a los terminos de dicho checkpoint.
- Idiomas: solo se declaran chino e ingles como idiomas. No hay evidencia de que los prompts en castellano funcionen igual de bien, especialmente para los terminos de mobiliario y luz.
- Contexto y razonamiento: al ser un modelo de difusion, no hay ventana de contexto, tool calling ni razonamiento multi-paso. No es apto para tareas de texto, codigo, matematicas o agentes.
- Adopcion muy baja: 21 descargas y 1 like en el momento de la consulta, por lo que existe poca evidencia externa al autor sobre calidad y estabilidad.
- Publicacion reciente: creado el 29 de diciembre de 2026 y actualizado el 31 de diciembre de 2026, sin historial amplio de versiones estables ni verificación independiente.
- Entrenamiento no transparentado: no se publica informacion sobre datos de entrenamiento, consentimiento de las imagenes fuente ni procedencia de las mismas, lo que limita el analisis de riesgos de derechos de imagen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Foot-Spa
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Foot-Spa/blob/main/LICENSE
- Sumas de verificacion SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Foot-Spa/blob/main/SHA256SUMS.txt
- Fichero LoRA para Krea 2 (234,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Foot-Spa/resolve/main/footspaconcept_krea2--v3463534.safetensors
- Fichero LoRA para MOSS Image (148,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Foot-Spa/resolve/main/footspaconcept--v3440760.safetensors
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de escenas y espacios: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Subserie de comercios y ocio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-city
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3029161
- Version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3463534
- Version MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3440760
- Listado original en Civitai: https://civitai.com/models/3029161
- Ejemplos en Civitai: https://civitai.com/images/148634926 , https://civitai.com/images/148634932 , https://civitai.com/images/148635060 , https://civitai.com/images/147403904 , https://civitai.com/images/147403874
- Coleccion en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Trabajos relacionados del autor: https://huggingface.co/Rupert-Griffin12/Naidan-Convenience-Store , https://huggingface.co/Rupert-Griffin12/Naidan-Billiard-Hall , https://huggingface.co/Rupert-Griffin12/Naidan-Internet-Cafe , https://huggingface.co/Rupert-Griffin12/Naidan-KTV-Room
