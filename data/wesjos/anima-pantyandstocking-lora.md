# wesjos/Anima-PantyAndStocking-Lora

## Resumen

Anima-PantyAndStocking-Lora es un adaptador LoRA de estilo para la familia de modelos de difusion Anima, desarrollado por el usuario wesjos y publicado en Hugging Face. Su proposito es aplicar un estilo visual concreto —personajes chibi, cabezas grandes, caras simplificadas, lineart limpio y sombreado cel suave, inspirado en Panty & Stocking y en el estilo visual de Zenless Zone Zero— sobre el modelo base circlestone-labs/Anima. El adaptador se distribuye como pesos LoRA compatibles con la libreria diffusers y ocupa aproximadamente 0,1 GB en el repositorio.

El modelo resuelve un problema acotado pero frecuente en flujos de generacion text-to-image: fijar una estetica consistente sin reentrenar el modelo base. Se aplica sobre Anima-Base-v1.0 y permite ajustar la fuerza del estilo entre 0,8 y 1,0, con muestreadores como er_sde y simple, CFG 4 y entre 30 y 40 pasos. El repositorio incluye una galeria de demostracion con prompts, resoluciones (832x1216, 1024x1024, 1920x1280), semillas y fuerzas de LoRA.

Aunque el ID del repositorio menciona PantyAndStocking, la galeria y la model card describen un estilo chibi / Zenless-Zone-Zero. El modelo cuenta con 203 descargas y 0 likes en el momento de la consulta, y no se publican datos sobre entrenamiento, parametros ni evaluaciones cuantitativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Anima |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de la galeria estan en ingles) |
| Licencia | other |
| Formato de pesos | safetensors (compatible con diffusers; tamano del repo 0,1 GB) |
| Modelo base | circlestone-labs/Anima (Anima-Base-v1.0) |
| Pipeline | text-to-image |
| Libreria | diffusers |
| Region | us |

## Arquitectura y entrenamiento

El adaptador es un LoRA de estilo aplicado sobre el modelo de difusion Anima de CircleStone Labs y Comfy Org. No se dispone de informacion sobre el numero de parametros del adaptador, el rango configurado, las capas objetivo ni los hiperparametros de entrenamiento. Tampoco se documentan el dataset de entrenamiento, el numero de imagenes, el numero de pasos ni si se aplicaron tecnicas de regularizacion o captions especificos.

La model card indica que el estilo buscado se caracteriza por cabezas grandes, caras simplificadas, lineart limpio y sombreado cel suave, y que las imagenes de demostracion se generaron con Anima-Base-v1.0 usando er_sde / simple, CFG 4, entre 30 y 40 pasos y una fuerza de LoRA de 0,8 a 1. No se menciona ninguna innovacion tecnica adicional en el adaptador.

## Capacidades

- Generacion de imagenes text-to-image en estilo chibi con proporciones de cabeza grandes y rasgos simplificados.
- Transferencia de estilo sobre personajes conocidos de videojuegos (Genshin Impact, Honkai, Zenless Zone Zero) manteniendo el estilo del adaptador.
- Control de intensidad del estilo mediante el parametro de fuerza de LoRA (valores documentados entre 0,8 y 1,0).
- Generacion en multiples relaciones de aspecto: retrato (832x1216), cuadrado (1024x1024) y apaisado (1920x1280).
- Compatibilidad con el ecosistema diffusers y con el modelo base Anima.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas (es un modelo de imagen, no de lenguaje).

## Casos de uso

- Ilustracion de personajes en estilo chibi para proyectos de fan art: el adaptador fuerza proporciones de cabeza grandes y lineart limpio sobre prompts de personajes existentes, manteniendo coherencia estetica entre distintas generaciones.
- Creacion de avatares y retratos para comunidades de videojuegos: con resoluciones de 1024x1024 y fuerza de LoRA 0,8 se obtienen retratos consistentes de personajes como Furina, Nahida o Sparkle.
- Generacion de fondos y escenas apaisadas para contenido editorial o streaming: con 1920x1280 y 30 pasos se producen escenas como personajes sentados en un engawa de madera o en un jardin, utiles como overlays o banners.
- Prototipado rapido de estetica para estudios de diseno: permite evaluar la direccion visual de un proyecto antes de invertir en arte final, ajustando la fuerza del LoRA para modular cuanto estilo chibi se aplica.
- Produccion de material promocional o merchandising con estetica anime simplificada: la combinacion de lineart limpio y cel shading suave reduce la necesidad de retoque posterior en ilustraciones de tipo sticker o llavero.
- Experimentacion en investigacion sobre adaptadores de estilo: el repositorio sirve como caso practico de LoRA de bajo tamano (0,1 GB) aplicado a un modelo de difusion, con galeria de parametros reproducibles (semillas, pasos, CFG y fuerza).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB, por lo que el requisito real de VRAM lo determina el modelo base circlestone-labs/Anima, para el que no se proporcionan datos de tamano ni de VRAM.
- No se dispone de estimaciones de VRAM para inferencia del modelo base en la informacion disponible.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 u otras) en la documentacion.
- No se confirma si el modelo base cabe en GPU de consumo; el dato no esta disponible.
- Opciones de despliegue: el repositorio declara compatibilidad con la libreria diffusers. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables o no documentados para este tipo de modelo).
- No se publican datos de latencia ni throughput. La galeria indica configuraciones de 30 a 40 pasos con CFG 4 y muestreadores er_sde / simple, pero sin tiempos de ejecucion.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El repositorio menciona dos adaptadores hermanos del mismo autor, que se incluyen como referencia de familia:

| Modelo | Tipo | Modelo base | Licencia | Disponibilidad |
|---|---|---|---|---|
| wesjos/Anima-PantyAndStocking-Lora | LoRA de estilo chibi / ZZZ | circlestone-labs/Anima | other | Hugging Face (203 descargas) |
| wesjos/Anima-Genshin-TCG-Lora | LoRA de estilo | circlestone-labs/Anima | no disponible | Hugging Face |
| wesjos/Anima-SexyFeet-Lora | LoRA de estilo | circlestone-labs/Anima | no disponible | Hugging Face |

No se dispone de datos de parametros, contexto ni rendimiento de estas alternativas para una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero el adaptador esta entrenado para un estilo anime concreto y puede sesgar la generacion hacia proporciones chibi incluso cuando el prompt pide realismo.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero si en terminos de fidelidad de personajes; no hay evaluacion publicada sobre cuanto respeta la identidad de los personajes del prompt.
- Limitaciones de idioma: no se documentan idiomas soportados; todos los ejemplos de la galeria usan prompts en ingles.
- Restricciones de licencia: la licencia es "other" y no se detallan sus terminos en la informacion disponible; es necesario consultar el archivo de licencia del repositorio antes de un uso comercial.
- La model card advierte de que algunas demos de la galeria incluyen encuadres con ropa de bano o pies descalzos, publicadas sin retoques; esto puede ser relevante para filtros de contenido en entornos de produccion.
- El ID del repositorio referencia PantyAndStocking mientras la descripcion habla de estilo chibi / Zenless Zone Zero, lo que puede generar confusion sobre el estilo real del adaptador.
- No se publican datos sobre el proceso de entrenamiento, lo que dificulta evaluar sesgos, sobreajuste o calidad frente a otros adaptadores.
- El adaptador depende del modelo base circlestone-labs/Anima; cualquier limitacion de ese modelo (licencia, requisitos de hardware, calidad) se hereda.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wesjos/Anima-PantyAndStocking-Lora
- Modelo base: circlestone-labs/Anima (referenciado en la model card, sin URL directa proporcionada)
- Adaptador hermano: https://huggingface.co/wesjos/Anima-Genshin-TCG-Lora
- Adaptador hermano: https://huggingface.co/wesjos/Anima-SexyFeet-Lora
- Galeria de demos: archivos demo/zzz_chibi_01.png a demo/zzz_chibi_11.png dentro del repositorio
