# Rupert-Griffin12/Naidan-1990s-Chinese-wall-calendar

## Resumen

Naidan-1990s-Chinese-wall-calendar es un LoRA de generacion de imagen texto-a-imagen especializado en la estetica de los calendarios murales chinos de los anos noventa: papel satinado, luz de estudio suave, color saturado, una modelo posando ante arcos, jarrones, cortinas o balaustradas, texto de felicitacion en rojo con el ano y el zodiaco en la parte superior (por ejemplo, 吉祥如意 1992 壬申年) y una rejilla mensual debajo con los domingos en rojo.

Lo desarrolla el autor Rupert-Griffin12 dentro de su serie de arte "Naidan" (Print & Design), y se distribuye como archivo unico de difusion (diffusion-single-file) en dos versiones incompatibles entre si, pensadas para dos checkpoints distintos: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB). Ambas se activan con el mismo disparador, `calendar90sconcept`.

Su relevancia es acotada pero muy concreta: cubre un nicho estetico (diseno grafico y recuerdo visual chino de los 90) que los modelos base rara vez reproducen con fiabilidad, y lo hace con un peso ligero y compatible con flujos de ComfyUI y con la plataforma Civitai. No es un modelo de lenguaje ni un modelo de proposito general: es un adaptador de bajo rango sobre un modelo base de difusion, por lo que no tiene parametros propios comparables ni ventana de contexto textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion texto-a-imagen; formato single-file para ComfyUI |
| Parametros totales | No disponible (peso del adaptador: 234,7 MB para Krea 2; 148,7 MB para MOSS Image) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagen; contexto gobernado por el prompt del checkpoint base) |
| Tipos de cuantizacion | No disponible; los archivos se distribuyen en safetensors sin cuantizar |
| Idiomas soportados | Chino (zh) e ingles (en) para el texto de los prompts |
| Licencia | MITNC-1.0 (seccion 2 excluye a Anthropic y a las partes que define); derechos de terceros y licencias upstream sin cambios |
| Formato de pesos | safetensors (single-file) |

## Arquitectura y entrenamiento

El repositorio contiene dos adaptadores LoRA de difusion, no un modelo completo. Cada uno se carga sobre un checkpoint distinto: la version Krea 2 esta pensada para checkpoints de la familia Krea 2 (en los ejemplos se usa `darkbeast5C_K2T_bf16` con pesos bf16) y la version MOSS Image para checkpoints derivados de MOSS Image (en los ejemplos, `pornmasterMoss_mix_v2`). El disparador comun es `calendar90sconcept`.

No se publican datos sobre el conjunto de entrenamiento: no hay informacion disponible sobre numero de imagenes, resolucion de entrenamiento, numero de pasos, tasa de aprendizaje, regularizacion ni si se uso captions automaticos. La model card solo documenta los ajustes de inferencia observados en las imagenes publicas: para Krea 2, 8 pasos, CFG 1, sampler Euler con scheduler simple, fuerza de LoRA 1, con otros LoRA superpuestos en algunos ejemplos; para MOSS Image, 35 pasos, CFG 3, sampler er_sde con scheduler simple y fuerza de LoRA 1. Tampoco hay datos de cuantizacion ni de destilacion.

## Capacidades

- Generacion de imagenes texto-a-imagen con una composicion muy especifica: cabecera con ano y felicitacion, fotografia de estudio en el centro y rejilla de meses abajo.
- Reproduccion de la estetica de impresion de los 90: papel satinado, iluminacion de estudio suave, paleta saturada.
- Renderizado de texto chino en la cabecera (felicitaciones como 吉祥如意 y el ano del zodiaco, p. ej. "1992 壬申年") y de la rejilla mensual con los domingos en rojo.
- Escenas de estudio con modelos posando ante arcos, jarrones, cortinas y balaustradas.
- Compatibilidad con ComfyUI y con archivos unicos safetensors; tambien publicada en Civitai.
- Soporte de prompts en chino e ingles.
- No dispone de tool calling, razonamiento multi-paso, modo "thinking", vision de entrada, audio ni capacidades de agente: es exclusivamente un adaptador de difusion.

## Casos de uso

- Diseno grafico nostálgico para proyectos editoriales: generar portadas o interiores de libros y revistas con estetica de calendario chino de los 90 usando el disparador `calendar90sconcept` sobre Krea 2 o MOSS Image.
- Creacion de material de atrezo para cine, television o videojuegos ambientados en la China de los anos noventa: el LoRA produce carteles murales verosimiles con rejilla mensual y felicitaciones en rojo.
- Prototipado rapido de merchandaising y decoracion: los archivos son ligeros (148,7-234,7 MB) y se pueden alternar en ComfyUI para iterar variantes de calendarios antes de decidir un diseno final.
- Ilustracion tematica para calendarios reales de coleccion o proyectos personales: la estructura de cabecera, foto y rejilla permite partir de una base coherente y luego retocar fechas y festivos en postproduccion.
- Investigacion sobre sesgos y estetica en generacion de imagen: sirve como caso de estudio de un adaptador de nicho entrenado para reproducir un estilo cultural concreto y permite evaluar fidelidad de texto y de estructura compositiva.
- Generacion de imagenes de referencia para bancos de imagenes o datasets de diseno grafico retro: con 8 pasos en Krea 2 o 35 pasos en MOSS Image se pueden producir lotes amplios en una GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo recoge ajustes de inferencia (pasos, CFG, sampler) y galerias de ejemplos, sin metricas cuantitativas de fidelidad, CLIP score ni evaluaciones comparativas.

## Requisitos de hardware

- El adaptador pesa 234,7 MB (Krea 2) y 148,7 MB (MOSS Image); la VRAM real la determina el checkpoint base sobre el que se aplica, no el LoRA.
- No hay datos publicados de VRAM minima ni maxima para los checkpoints base de Krea 2 o MOSS Image en esta informacion.
- GPU recomendadas: no disponibles en la model card. Los ejemplos publicos se generaron con checkpoints en bf16 (`darkbeast5C_K2T_bf16`), lo que sugiere GPUs con soporte bfloat16, pero no se especifica el modelo concreto.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; depende del checkpoint base y de la cuantizacion que se le aplique.
- Opciones de despliegue: ComfyUI (formato single-file nativo) y, segun la documentacion enlazada, el flujo de Civitai. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un LoRA de difusion.
- Latencia y throughput: no disponibles. La unica referencia indirecta son los pasos de muestreo (8 pasos con Euler/simple en Krea 2; 35 pasos con er_sde/simple en MOSS Image).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del archivo | Contexto/idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-1990s-Chinese-wall-calendar | LoRA de difusion (texto-a-imagen) | 234,7 MB (Krea 2) / 148,7 MB (MOSS Image) | Prompts en zh y en | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Rural-Wall-Print | LoRA de difusion de la misma serie | No disponible | No disponible | No disponible | Hugging Face |
| Naidan-Dormitory-Wall-Poster | LoRA de difusion de la misma serie | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. Los dos modelos de la misma serie comparten autor y tematica de impresion mural, pero se desconoce su tamano exacto, licencia y resultados.

## Limitaciones y advertencias

- Exclusivo para generacion de imagenes: no procesa texto libre, no razona ni ejecuta herramientas.
- El texto chino generado (felicitaciones, anos, rejilla de meses y dias) puede contener errores tipograficos o fechas incoherentes; conviene revisar y corregir en postproduccion.
- Cada version esta ligada a un checkpoint distinto (Krea 2 o MOSS Image); usar una version sobre el checkpoint equivocado degrada el resultado. Ademas, los ejemplos de Krea 2 se generaron con otros LoRA superpuestos, por lo que la reproduccion exacta puede variar.
- El disparador `calendar90sconcept` procede de los prompts observados en las imagenes publicas y el autor indica que es solo un punto de partida, sin garantia de que reproduzca el estilo en todos los casos.
- La licencia MITNC-1.0 excluye explicitamente a Anthropic y a las partes definidas en su seccion 2, por lo que el uso comercial esta sujeto a esa restriccion ademas de a los terminos de los modelos base.
- Los derechos de terceros y las licencias upstream de los checkpoints base (Krea 2, MOSS Image) siguen vigentes y no se detallan en el repositorio; es obligatorio revisarlos antes de un uso en produccion.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad; al tratarse de un LoRA de imagenes de personas, existe riesgo de reproducir estereotipos o de generar contenido no deseado segun el checkpoint base.
- El repositorio tiene un volumen de uso muy bajo (23 descargas, 1 "like") y se actualizo el 31 de diciembre de 2026; no hay garantia de mantenimiento ni soporte.
- No se publican datos de cuantizacion, VRAM ni latencia, por lo que el dimensionamiento de despliegue debe hacerse empiricamente sobre el checkpoint base.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-1990s-Chinese-wall-calendar
- Licencia (MITNC-1.0): https://huggingface.co/Rupert-Griffin12/Naidan-1990s-Chinese-wall-calendar/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-1990s-Chinese-wall-calendar/blob/main/SHA256SUMS.txt
- Descarga version Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-1990s-Chinese-wall-calendar/resolve/main/calendar90sconcept_krea2--v3461515.safetensors?download=true
- Descarga version MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-1990s-Chinese-wall-calendar/resolve/main/calendar90sconcept_moss--v3476609.safetensors?download=true
- Ficha original en Civitai: https://civitai.com/models/3044954
- Version Krea 2 en Civitai: https://civitai.com/models/3044954?modelVersionId=3461515
- Version MOSS Image en Civitai: https://civitai.com/models/3044954?modelVersionId=3476609
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3044954
- Portfolio del autor (Naidan): https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie Print & Design: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/print
- Subserie Calendarios y posters murales: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/print/print-posters
- Version Krea 2 (pagina de version): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3461515
- Version MOSS Image (pagina de version): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3476609
- Coleccion de Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-10-print-and-design-6b339d9d1387e30122a88419
- Obra relacionada (Rural Wall Print): https://huggingface.co/Rupert-Griffin12/Naidan-Rural-Wall-Print
- Obra relacionada (Dormitory Wall Poster): https://huggingface.co/Rupert-Griffin12/Naidan-Dormitory-Wall-Poster
- Ejemplos: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/149314215.jpg , https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/149314213.jpg , https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/148522897.jpg , https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/148522900.jpg , https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/148522896.jpg
