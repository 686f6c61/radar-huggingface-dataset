# Rupert-Griffin12/Naidan-Y2K-Street-Cel-3D

## Resumen

Naidan Y2K Street Cel 3D es un LoRA de difusion para generacion de imagenes (text-to-image) orientado a un estilo visual muy concreto: personajes masculinos adultos renderizados con la estetica de los videojuegos callejeros y deportivos de principios de los anos 2000. Lo publica el autor Rupert-Griffin12 dentro de su proyecto artistico Naidan, y se distribuye como archivo unico de safetensors compatible con ComfyUI y con el ecosistema de difusion estandar.

El modelo resuelve un problema de consistencia estilistica: en lugar de describir en cada prompt mallas low-poly, sombreado cel con bordes duros y contornos negros, el LoRA fija ese lenguaje visual mediante un unico token disparador, `y2kstreetcelmale`. Esta entrenado sobre una coleccion de 15 escenarios urbanos con 10 imagenes cada uno (plazas de skate, grafitis en azoteas, pistas de baloncesto, estaciones de metro, muelles, mercados nocturnos de neon, etc.), lo que permite tanto escenas de accion como narrativas cotidianas de calle.

Es relevante ahora por su nicho: los LoRA de estilo para checkpoints concretos (en este caso Krea 2, con una version etiquetada como Krea 2 y ejemplos generados sobre el checkpoint `darkbeast3_krea2_fp8`) permiten a ilustradores y estudios de videojuegos reproducir una direccion de arte retro de forma reproducible, con pesos de apenas 234,7 MB y sin necesidad de reentrenar el modelo base. El repo ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusion (adaptador de bajo rango) sobre modelo base de text-to-image; libreria `diffusion-single-file` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors; los ejemplos usan un checkpoint base en fp8) |
| Idiomas soportados | zh, en (prompts en chino e ingles) |
| Licencia | no disponible (se remite a los terminos de uso en Civitai) |
| Formato de pesos | safetensors (archivo unico, 234,7 MB) |
| Tamano del repositorio | 0,2 GB |
| Version disponible | Krea 2 (`y2kstreetcelmale--v3391558.safetensors`) |
| Token disparador | `y2kstreetcelmale` |
| Ajustes de ejemplo | LoRA 0.85, 30 pasos, CFG 1.35, sampler Euler, schedule simple, sobre `darkbeast3_krea2_fp8` |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo: se carga sobre un checkpoint de difusion compatible con Krea 2 y modula las capas de atencion del modelo base para inducir el estilo. La model card no detalla el rango del adaptador, las capas objetivo ni el hiperparametro alpha, por lo que esos datos figuran como no disponibles.

El entrenamiento se basa en un dataset descrito por el autor: 15 categorias de escenario con 10 imagenes cada una (150 imagenes en total segun la descripcion), cubriendo plazas de skate, azoteas con grafiti, canchas de baloncesto, rutas de patinaje en linea, carriles de bicicleta, estaciones de metro, parques de skate subterraneos, plazas de musica y baile, tiendas de calle, paseos junto al rio, puentes elevados, talleres de reparacion, zonas portuarias, mercados nocturnos de neon y areas de descanso deportivo. No se especifica el numero de pasos de entrenamiento, la resolucion de las imagenes ni si hubo tecnicas de regularizacion o captions estructurados.

La innovacion tecnica es estrictamente estilistica: el LoRA codifica mallas angulosas de baja poligonizacion, sombreado cel de bordes duros con division en bloques de color, planos faciales poligonales con contornos negros y pliegues de ropa triangulares. No hay decodificacion especulativa, atencion lineal ni componentes SSM; es un modelo de difusion puro con adaptador.

## Capacidades

- Generacion de imagenes text-to-image con estetica de videojuego callejero 3D de principios de los 2000.
- Control de estilo mediante el token disparador `y2kstreetcelmale`, que fija mallas low-poly, cel shading por bloques y contorno negro.
- Representacion de personajes masculinos adultos en poses de accion (skate, patinaje, bicicleta, llevar sprays) y de descanso (sentado, en cuclillas, con bebida).
- Generacion de escenarios urbanos: 15 categorias descritas en el dataset de referencia, desde plazas de skate hasta mercados nocturnos de neon.
- Prompts bilingues en chino e ingles, segun los idiomas declarados.
- Compatibilidad con ComfyUI y flujos de difusion de archivo unico.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo de lenguaje.
- No se declaran capacidades de vision, audio ni thinking mode.

## Casos de uso

- Direccion de arte para videojuegos retro: generar conceptos de personajes y entornos con un lenguaje visual coherente de low-poly Y2K, acelerando la exploracion de estilo antes de modelar en 3D.
- Creacion de key art y portadas: usar el token disparador junto a descripciones de pose y escenario para producir ilustraciones promocionales de un juego de deportes de calle.
- Prototipado de escenarios: generar variaciones de las 15 categorias documentadas (azoteas con grafiti, muelles, mercados de neon) para validar paletas y composiciones.
- Ilustracion editorial y merchandising: series de imagenes de personajes con estetica cel shading para camisetas, posters o fanzines.
- Moodboards para estudios de animacion: producir rapidamente referencias de pliegues triangulares y planos faciales poligonales que guien al equipo de modelado y shading.
- Narrativa visual de estilo de vida callejero: escenas cotidianas (descanso en banco, bebida en mano, ajuste de skate) que complementan las escenas de accion.
- Integracion en pipelines de ComfyUI: encadenar el LoRA con otros adaptadores (los ejemplos publicados marcan casos con LoRA adicionales) y con checkpoints en fp8 para generar lotes con ajustes fijos de 30 pasos, CFG 1.35 y sampler Euler simple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Para un LoRA de difusion estilistico no se reportan metricas cuantitativas (FID, CLIP score ni evaluaciones humanas); la unica evidencia de funcionamiento son las imagenes de ejemplo enlazadas en Civitai y los ajustes de generacion documentados en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del checkpoint base sobre el que se aplique el LoRA; los ejemplos usan `darkbeast3_krea2_fp8`, que por su prefijo indica pesos en fp8.
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la ficha del autor.
- Cabe en GPU de consumo: no se confirma. Con pesos base en fp8 y un adaptador de 234,7 MB es plausible en tarjetas de gama alta de consumo, pero no hay dato verificado.
- Opciones de despliegue: ComfyUI (etiqueta explicita), y cualquier runtime de difusion que cargue safetensors de archivo unico e implemente LoRA; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput estimados: no disponibles. Los ejemplos se generaron con 30 pasos, CFG 1.35, sampler Euler y schedule simple.
- Tamano en disco del adaptador: 234,7 MB (repositorio total de 0,2 GB).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan Y2K Street Cel 3D | LoRA de difusion (text-to-image) | no disponible | no aplica | sin benchmarks publicados | no disponible | Hugging Face y Civitai |
| Naidan Male Character Creator | Artefacto del mismo autor (mismo proyecto Naidan) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Naidan Male Capture Pokemon Panel | Artefacto del mismo autor | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros LoRA de estilo para Krea 2 | LoRA de difusion | no disponible | no aplica | no disponible | varian por autor | Civitai y Hugging Face |

No se dispone de datos cuantitativos para establecer una comparativa de rendimiento con alternativas de la misma categoria; los dos primeros artefactos relacionados solo se conocen por los enlaces que el propio autor incluye en la model card.

## Limitaciones y advertencias

- Sesgos: el dataset se centra en personajes masculinos adultos; no se documenta cobertura de genero, etnia, edad ni diversidad corporal en las 150 imagenes descritas.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede producir anatomias, manos y objetos incoherentes, especialmente con poses complejas de skate o bicicleta.
- Dependencia del checkpoint base: el estilo se demostro sobre Krea 2 (`darkbeast3_krea2_fp8`); su comportamiento con otros checkpoints no esta verificado.
- Idioma: los prompts estan documentados en chino e ingles; no hay evidencia de funcionamiento con prompts en castellano.
- Licencia: no disponible en la ficha de Hugging Face; el autor remite a los terminos de uso de Civitai, por lo que el uso comercial debe verificarse alli antes de produccion.
- Ajustes sensibles: un CFG de 1.35 y 30 pasos es un rango estrecho; desviarse puede degradar el estilo o producir artefactos, y los ejemplos marcados con LoRA adicionales dependen de combinaciones no documentadas en detalle.
- Traccion nula: 0 descargas y 0 likes en el momento de la consulta; no existe comunidad que haya validado el adaptador.
- Sin metadatos de cuantizacion ni de hardware: no se puede planificar un despliegue en produccion solo con la informacion de la ficha.
- Fecha de creacion y actualizacion muy recientes (29 de diciembre de 2026), sin historial de versiones mas alla de `v3391558`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Y2K-Street-Cel-3D
- Descarga directa del safetensors: https://huggingface.co/Rupert-Griffin12/Naidan-Y2K-Street-Cel-3D/resolve/main/y2kstreetcelmale--v3391558.safetensors?download=true
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Series Games: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Pagina de Krea 2 en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3391558
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2990914
- Coleccion Naidan Games: https://huggingface.co/collections/Rupert-Griffin12/naidan-06-games-6b339d23f07f7c529304ba7d
- Modelo en Civitai: https://civitai.com/models/2990914?modelVersionId=3391558
- Terminos de uso en Civitai: https://civitai.com/models/2990914
- Imagen de ejemplo: https://civitai.com/images/145021903
- Modelo relacionado (Male Character Creator): https://huggingface.co/Rupert-Griffin12/Naidan-Male-Character-Creator
- Modelo relacionado (Male Capture Pokemon Panel): https://huggingface.co/Rupert-Griffin12/Naidan-Male-Capture-Pokemon-Panel
