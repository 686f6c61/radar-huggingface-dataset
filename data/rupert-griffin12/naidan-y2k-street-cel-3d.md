# Rupert-Griffin12/Naidan-Y2K-Street-Cel-3D

## Resumen

Naidan-Y2K-Street-Cel-3D es un LoRA de estilo visual para generacion de imagen texto-a-imagen, publicado por Rupert-Griffin12 dentro de su coleccion de arte "Naidan". El adaptador reproduce la estetica de los videojuegos de deportes callejeros de principios de los anos 2000: mallas 3D de baja poligonizacion, sombreado cel con bloques de color duros, planos faciales poligonales con contorno negro y pliegues de ropa triangulares. No es un modelo base, sino un peso adicional (single file, diffusion-single-file) pensado para cargarse sobre el checkpoint Krea 2 y usarse desde ComfyUI.

El entrenamiento se construyo a partir de una coleccion de 150 imagenes repartidas en 15 escenarios urbanos (plazas de skate, grafitis en azoteas, pistas de baloncesto, estaciones de metro, mercados nocturnos de neon, muelles, etc.), con 10 imagenes por escenario y personajes masculinos adultos en actitudes propias de la cultura streetwear. El disparador es el token `y2kstreetcelmale`.

Su relevancia es acotada pero clara: cubre un nicho estetico concreto (retro low-poly Y2K) que los checkpoints generalistas no reproducen de forma fiable, y lo hace con un peso pequeno (234,7 MB) que se integra en flujos de trabajo de difusion existentes sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen; el modelo base no se distribuye en este repositorio |
| Parametros totales | no disponible (adaptador de 234,7 MB en un unico archivo safetensors) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en precision de entrenamiento y la cuantizacion depende del checkpoint base (la configuracion publicada usa `darkbeast3_krea2_fp8`, es decir, base en FP8) |
| Idiomas soportados | zh, en |
| Licencia | MITNC-1.0 (licencia propia del autor, con exclusion expresa de Anthropic y las partes que define la seccion 2); los derechos de terceros y las licencias upstream aplican sin cambios |
| Formato de pesos | safetensors (archivo unico, `y2kstreetcelmale--v3391558.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de difusion en un unico archivo, sin repositorio completo de pipeline. El modelo base objetivo es Krea 2, y la unica configuracion de referencia publicada es `darkbeast3_krea2_fp8` con el LoRA a fuerza 0,85, 30 pasos, CFG 1,35 y muestreador Euler con planificador simple. En esas muestras se cargaron otros LoRA adicionales, de modo que el efecto medido no es aislado.

La arquitectura interna del adaptador (rango, dimension de las matrices, modulos atacados) no esta documentada en la informacion disponible. Tampoco hay datos sobre hiperparametros, tasa de aprendizaje, numero de repeticiones por imagen ni tecnica de captions. Si se publica la composicion del dataset: 15 escenarios distintos x 10 imagenes = 150 imagenes, con tematica urbana y personajes masculinos adultos; las captions usan el token `y2kstreetcelmale` junto con descripciones de la estetica buscada. No consta el uso de RLHF, DPO ni ninguna tecnica de refuerzo, algo por otra parte ajeno a un adaptador de difusion.

## Capacidades

- Generacion de imagenes texto-a-imagen bajo demanda estetica: estilo low-poly de principios de los 2000 con sombreado cel y contornos negros.
- Control de vestuario streetwear y de accesorios propios de la escena (monopatines, aerosoles, bicicletas, patines, bebidas).
- Reproduccion de entornos urbanos concretos: plazas de skate, azoteas con grafiti, pistas de baloncesto, estaciones de metro, parkings subterraneos de skate, mercados nocturnos de neon, muelles, talleres y pasarelas.
- Posado y narrativa cotidiana: personajes en reposo, sentados en bancos, agachados, empujando el monopatín, caminando con la bicicleta.
- Consistencia de estilo entre escenarios distintos, al compartir el mismo tratamiento de mallas y color.
- Modo de integracion como LoRA sobre Krea 2 con peso ajustable (0,85 en la configuracion de referencia).
- No dispone de tool calling, razonamiento multipaso, modo thinking, vision de entrada ni capacidades de audio: es un adaptador de difusion puro.
- Prompts en chino y en ingles; no hay evidencia de soporte de otros idiomas.

## Casos de uso

- Concept art para videojuegos retro: generar bocetos de personajes y escenarios con la estetica exacta de los juegos de deportes callejeros de los 2000, fijando el look mediante el token `y2kstreetcelmale` antes de pasar a modelado low-poly en 3D.
- Diseno de escenarios urbanos para prototipado: producir variantes de una misma zona (plaza de skate, metro, mercado nocturno) y validar composicion y paleta antes de invertir trabajo en el entorno jugable.
- Creacion de fichas de personaje y avatares: el autor enlaza un editor de personajes y un panel de captura como trabajos relacionados, y este LoRA encaja como capa de estilo para generar retratos de cuerpo completo coherentes con esa coleccion.
- Ilustracion editorial o merchandising de tematica Y2K: portadas, posters y camisetas con estetica retro, aprovechando el estilo consistente y el coste reducido del adaptador (234,7 MB) frente a reentrenar un modelo.
- Lloyd de preproduccion de moda streetwear: generar propuestas de vestuario y accesorios sobre personajes con la estetica del periodo, para iterar rapidamente en diseno antes de producir muestras fisicas.
- Storyboards para contenido musical o de danza urbana: el propio dataset incluye plazas de musica y danza, lo que permite generar frames coherentes para un videoclip o una animacion 2D/3D.
- Automatizacion con ComfyUI: al ser un single file compatible con ComfyUI, se puede insertar en pipelines por lotes para generar bibliotecas de imagenes de un mismo mundo visual (por ejemplo, 150 variantes de escenarios) sin intervencion manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existen metricas cuantitativas (FID, CLIP score, comparativas con otros LoRA) ni evaluaciones humanas en la model card. Las unicas referencias objetivas son la configuracion de muestreo documentada (30 pasos, CFG 1,35, Euler simple, LoRA a 0,85) y la galeria de ejemplos en Civitai y en el portafolio del autor.

## Requisitos de hardware

- El LoRA ocupa 234,7 MB en disco, pero el requisito real lo marca el checkpoint base Krea 2, no el adaptador.
- VRAM estimada: no disponible en la informacion proporcionada. Depende del modelo base; la configuracion publicada usa una variante en FP8 (`darkbeast3_krea2_fp8`), lo que reduce el consumo frente a FP16.
- GPU recomendadas: no disponibles de forma especifica. Como referencia general para modelos de difusion de esta categoria, se usan GPU de datacenter (A100, H100, L40S) para lotes y GPU de consumo de gama alta (RTX 3090/4090) para una sola imagen. No hay datos confirmados por el autor.
- Cabe en GPU de consumo: no disponible; depende del checkpoint base y de la precision.
- Opciones de despliegue: ComfyUI (soporte explicito en las etiquetas y la libreria `diffusion-single-file`), y cualquier interfaz que cargue LoRA en formato safetensors sobre el modelo base.
- Latencia y throughput estimados: no disponibles. La unica referencia operativa es el coste de muestreo documentado de 30 pasos con CFG 1,35 sobre la base en FP8.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Estilo objetivo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Y2K-Street-Cel-3D | LoRA sobre Krea 2 | 234,7 MB (adaptador) | Low-poly Y2K, cel shading, contorno negro | zh, en | MITNC-1.0 (excluye Anthropic) | Hugging Face y Civitai |
| Naidan-Male-Character-Creator | Modelo relacionado del mismo autor | no disponible | Edicion de personajes masculinos | no disponible | no disponible | Hugging Face (enlazado) |
| Naidan-Male-Capture-Pokemon-Panel | Modelo relacionado del mismo autor | no disponible | Panel de captura/coleccion | no disponible | no disponible | Hugging Face (enlazado) |
| Checkpoint base Krea 2 | Modelo de difusion completo | no disponible | Generico | no disponible | no disponible | Requerido como dependencia |

No se han identificado en la informacion disponible otros LoRA publicos directamente comparables en la misma estetica, por lo que la comparativa de rendimiento frente a alternativas no puede establecerse.

## Limitaciones y advertencias

- Estilo muy restringido: el LoRA fue entrenado para una estetica concreta (low-poly Y2K con personajes masculinos adultos); fuera de ese dominio puede degradar la calidad o forzar el estilo de forma no deseada.
- Dataset pequeno: 150 imagenes en total. Es probable un sobreajuste a composiciones, poses y escenarios concretos presentes en la coleccion.
- Sesgo de contenido: el entrenamiento se centra en personajes masculinos adultos; la representacion de otros generos, edades o corporalidades no esta cubierta por los datos declarados.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomias incorrectas, extremidades duplicadas y textos ilegibles, especialmente en escenas con varios personajes o detalles finos del vestuario.
- Dependencia de terceros: no funciona de forma autonoma; requiere el checkpoint base Krea 2, cuyas condiciones de licencia no se describen aqui.
- Licencia no estandar: MITNC-1.0 es una licencia propia con exclusion expresa de Anthropic y las partes definidas en su seccion 2. Debe revisarse el texto completo antes de cualquier uso comercial o institucional.
- Compatibilidad de idiomas limitada: solo chino e ingles en las etiquetas; no hay evidencia de que los prompts en castellano funcionen correctamente.
- Configuracion de referencia contaminada: los ejemplos publicados se generaron con otros LoRA cargados simultaneamente, por lo que los resultados aislados con este adaptador pueden diferir.
- Mantenimiento y soporte: 16 descargas y 1 like en el momento de la consulta; el modelo es un proyecto individual sin garantias de soporte a largo plazo.
- Fechas y versionado: el repositorio se actualizo el 31 de diciembre de 2026; existen sumas SHA-256 publicadas para verificar la integridad del archivo.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Y2K-Street-Cel-3D
- Descarga directa del peso: https://huggingface.co/Rupert-Griffin12/Naidan-Y2K-Street-Cel-3D/blob/main/y2kstreetcelmale--v3391558.safetensors
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Y2K-Street-Cel-3D/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Y2K-Street-Cel-3D/blob/main/SHA256SUMS.txt
- Pagina original en Civitai: https://civitai.com/models/2990914
- Version en Civitai: https://civitai.com/models/2990914?modelVersionId=3391558
- Ejemplos en Civitai: https://civitai.com/images/145021903 , https://civitai.com/images/145021906 , https://civitai.com/images/145021905 , https://civitai.com/images/145021907 , https://civitai.com/images/145021908
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2990914
- Ficha de version: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3391558
- Trabajo relacionado (creador de personajes): https://huggingface.co/Rupert-Griffin12/Naidan-Male-Character-Creator
- Trabajo relacionado (panel de captura): https://huggingface.co/Rupert-Griffin12/Naidan-Male-Capture-Pokemon-Panel
- Coleccion del autor: https://huggingface.co/collections/Rupert-Griffin12/naidan-06-games-6b339d23f07f7c529304ba7d
