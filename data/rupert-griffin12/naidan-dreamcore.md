# Rupert-Griffin12/Naidan-Dreamcore

## Resumen

Naidan-Dreamcore es un LoRA de imagen para el modelo base MOSS Image, orientado a la estetica de "dreamcore" china ("中式梦核"): espacios reconocibles de la infancia china de los anos 90 y 2000 (pasillos de colegio, azulejos, patios de vecindad, salas de espera, antiguas casas de banos) con luz calida difusa, colores pastel desaturados y grano de pelicula. Lo publica el autor Rupert-Griffin12 dentro de su coleccion Naidan, que agrupa adaptadores artisticos para distintos estilos ilustrativos.

Tecnicamente no es un modelo fundacional sino un archivo unico de pesos (single-file) de tipo LoRA, con un peso de aproximadamente 148,7 MB y un diseno pensado para cargarse sobre checkpoints de MOSS Image en ComfyUI. Se activa mediante el disparador textual `zhongshi_menghe, Chinese dreamcore,` y admite apilado con otros LoRA de realismo a intensidades bajas.

Su relevancia es acotada pero concreta: permite a quienes generan imagenes con MOSS Image reproducir una estetica muy especifica (espacios vacios, arquitectura repetida, escala inesperada) sin necesidad de ingenieria de prompts compleja, y con una licencia propia (MITNC-1.0) que introduce una exclusion explicita de Anthropic y partes relacionadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base de difusion (MOSS Image); no disponible la arquitectura interna del checkpoint base |
| Parametros totales | no disponible (peso del archivo LoRA: 148,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen a partir de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en (prompts en chino e ingles) |
| Licencia | MITNC-1.0 (declarada como "other" en Hugging Face) |
| Formato de pesos | safetensors (difusion single-file, compatible con ComfyUI) |

## Arquitectura y entrenamiento

El repositorio contiene un unico adaptador LoRA en formato safetensors (archivo `zhongshi_menghe--v3442914.safetensors`, 148,7 MB) disenado para inyectarse sobre checkpoints de MOSS Image, segun la libreria declarada `diffusion-single-file`. No es un modelo completo: no incluye el UNet/DiT, el encoder de texto ni el VAE, que deben aportarse desde el checkpoint base. La model card no detalla el rango del LoRA, las capas objetivo ni la arquitectura del modelo subyacente.

No hay informacion publicada sobre el dataset de entrenamiento (numero de imagenes, composicion, resolucion), el metodo de entrenamiento (pasos, learning rate, precision) ni si hubo etapas de ajuste adicionales. La model card si documenta el estilo objetivo y una receta de prompting: nombrar el lugar antiguo y objetos concretos (terrazo, zocalo verde, tazas esmaltadas, sabanas floreadas), anadir un elemento perturbador (repeticion infinita, escala incorrecta) y cerrar con "warm hazy daylight, faded pastel colors, film grain". Tambien recomienda apilar un LoRA de realismo a intensidad aproximada de 0,3 para un resultado mas fotografico.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) sobre MOSS Image.
- Reproduccion de estetica "Chinese dreamcore": arquitectura china de finales del siglo XX, espacios vacios, luz difusa calida, colores pastel desaturados, grano de pelicula.
- Composicion de escenas con personas: la model card recomienda describir aspecto, edad explicita (por ejemplo "an adult man aged 23"), posicion y accion.
- Inyeccion de anomalias oniricas: repeticion de estructuras, escalas imposibles, puertas demasiado pequenas.
- Prompts en chino y en ingles, con disparador `zhongshi_menghe`.
- Compatible con ComfyUI y con flujos de difusion single-file.
- Apilado con otros LoRA (documentado con un LoRA de realismo a ~0,3; los ejemplos oficiales cargan ademas otros LoRA con intensidad 0,8 del presente archivo).
- No soporta tool calling, agentes, razonamiento multi-paso ni texto conversacional: es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion editorial y de portada: generar imagenes de escenas de colegio o vivienda obrera china de los anos 90-2000 usando el disparador `zhongshi_menghe` junto a una descripcion de objetos concretos; adecuado para articulos sobre nostalgia, arquitectura o cultura urbana china.
- Concept art para videojuegos y narrativa: construir fondos de pasillos interminables, patios de vecindad o salas de espera con repeticiones imposibles, aprovechando la receta de "anadir un elemento que esta mal" para escenas de terror onirico o walking sims.
- Direccion de arte y moodboards: fijar una paleta pastel desaturada con grano de pelicula de forma consistente sobre MOSS Image, evitando variaciones de estilo entre generaciones del mismo proyecto.
- Produccion de imagenes para redes y comunidad en ComfyUI: al ser un single-file de 148,7 MB, se integra en flujos existentes sin reentrenar el checkpoint y con tiempos de carga bajos.
- Serie fotografica simulada: apilando un LoRA de realismo a ~0,3, obtener imagenes de aspecto fotografico con la estetica dreamcore para instalaciones artisticas o fanzines.
- Generacion de personajes en entorno: la model card documenta prompts con personas concretas (edad, posicion, accion), util para ilustracion de personajes ambientada en ese imaginario.
- Prototipado rapido de estilo en encargos: validar con pocas generaciones si el cliente busca un look "nostalgico chino" antes de invertir en un LoRA propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (FID, CLIP score, evaluaciones humanas ni comparativas cuantitativas). El unico dato operativo documentado son los parametros de generacion de los ejemplos oficiales: checkpoint `pornmasterMoss_v1`, LoRA a intensidad 0,8, 50 pasos, CFG 3 y sampler Euler con schedule `sgm_uniform`. Los ejemplos marcados con "+" apilaban otros LoRA adicionales.

## Requisitos de hardware

- Peso del adaptador LoRA: aproximadamente 148,7 MB (no requiere memoria adicional apreciable frente al checkpoint base).
- VRAM para inferencia: no disponible. Depende por completo del checkpoint MOSS Image sobre el que se cargue y de la resolucion de salida, no del LoRA.
- GPU recomendadas: no disponibles. Al ser un adaptador, las necesidades reales vienen marcadas por el modelo base (tipicamente GPUs con al menos 8-24 GB de VRAM en cuantizaciones habituales, dato no confirmado en la informacion proporcionada).
- Compatibilidad con GPU de consumo: no disponible; depende del checkpoint base y del formato de cuantizacion elegido.
- Opciones de despliegue: ComfyUI (soporte declarado via tag `comfyui` y libreria `diffusion-single-file`); otros entornos que admitan LoRA en safetensors (por ejemplo, la interfaz web de difusion, segun la informacion no confirmado).
- Latencia y throughput: no disponibles. Con los ajustes de ejemplo (50 pasos, Euler + sgm_uniform) se infiere una generacion de decenas de pasos por imagen, pero no hay tiempos publicados.
- Almacenamiento: el repositorio ocupa aproximadamente 0,1 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Dreamcore | LoRA para MOSS Image | 148,7 MB (peso del adaptador) | no aplica | MITNC-1.0 | Hugging Face, Civitai |
| Naidan-Pulp-Fantasy-Cover-Male | LoRA artistico (misma coleccion) | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| Naidan-Flat-Cinematic-Sci-Fi-Adventure-Game | LoRA artistico (misma coleccion) | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| Naidan-Y2K-Neon | LoRA artistico (misma coleccion) | no disponible | no aplica | no disponible en la informacion | Hugging Face |

La comparacion con alternativas de estetica "dreamcore" fuera de la coleccion Naidan no esta disponible en la informacion proporcionada. Los tres modelos de la misma coleccion cubren estilos distintos (portadas pulp de fantasia, ciencia ficcion plana cinematografica y neon Y2K), por lo que no son sustitutos directos sino complementarios.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un checkpoint de MOSS Image compatible; cargarlo sobre otro checkpoint puede degradar la calidad.
- Sesgos conocidos: el LoRA esta entrenado sobre un imaginario muy concreto (China de los anos 90-2000), por lo que sesga las generaciones hacia esa geografia, epoca y paleta, y puede empobrecer otros estilos solicitados en el mismo prompt.
- Riesgo de alucinacion: no aplica en el sentido textual, pero si la aparicion de artefactos propios de la difusion en estructuras repetidas y escalas imposibles, que son precisamente el efecto buscado y pueden resultar no deseados en encargos no oniricos.
- Limitaciones de idioma: documentado soporte de zh y en; no hay evidencia de rendimiento con prompts en castellano, que pueden perder matices culturales del estilo.
- Restricciones de licencia: MITNC-1.0 excluye en su seccion 2 a Anthropic y a las partes relacionadas que define; los derechos de terceros y las condiciones aguas arriba (MOSS Image) siguen vigentes. Es imprescindible revisar el archivo LICENSE y la licencia del checkpoint base antes de uso comercial.
- Uso comercial: la licencia se declara como "other" en Hugging Face; no hay confirmacion en la informacion disponible de que permita uso comercial sin condiciones adicionales.
- Los ejemplos oficiales emplean un checkpoint base cuyo nombre indica contenido para adultos (`pornmasterMoss_v1`); conviene verificar las implicaciones de licencia y politicas de contenido de la plataforma antes de desplegarlo.
- Repositorio de baja traccion: 13 descargas y 1 me gusta en el momento de la consulta, con lo que el soporte, la documentacion y la validacion por terceros son limitados.
- No hay ficha tecnica de entrenamiento: se desconoce el origen y la licencia de las imagenes usadas para entrenar el LoRA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Dreamcore
- Pesos del adaptador: https://huggingface.co/Rupert-Griffin12/Naidan-Dreamcore/resolve/main/zhongshi_menghe--v3442914.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Dreamcore/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Dreamcore/blob/main/SHA256SUMS.txt
- Pagina original en Civitai: https://civitai.com/models/3030741
- Version en Civitai: https://civitai.com/models/3030741?modelVersionId=3442914
- Ejemplos en Civitai: https://civitai.com/images/147522459, https://civitai.com/images/147522466, https://civitai.com/images/147522467, https://civitai.com/images/147522471, https://civitai.com/images/147522457
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Version MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3442914
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3030741
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Coleccion en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-09-art-and-miniatures-6b339d8a2d45f98187feffea
- Modelos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Pulp-Fantasy-Cover-Male, https://huggingface.co/Rupert-Griffin12/Naidan-Flat-Cinematic-Sci-Fi-Adventure-Game, https://huggingface.co/Rupert-Griffin12/Naidan-Y2K-Neon
