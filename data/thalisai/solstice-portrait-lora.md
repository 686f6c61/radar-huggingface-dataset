# ThalisAI/solstice-portrait-lora

## Resumen

Solstice Portrait LoRA es un adaptador de bajo rango (LoRA) para el modelo de difusion text-to-image Solstice 80M, desarrollado por ThalisAI (thalismind). Su proposito es especializar el modelo base en la generacion de retratos de busto en pixel art a 32x32 pixeles, recortados a la altura de los hombros, imitando el estilo de los retratos de dialogo que aparecen en videojuegos. El adaptador permite generar conjuntos coherentes de un mismo personaje con distintas expresiones faciales y orientaciones de cabeza manteniendo una semilla fija.

El modelo base es Solstice 80M, un modelo de difusion de aproximadamente 80 millones de parametros orientado a pixel art, sobre el que este LoRA se aplica como capa adicional. El adaptador tiene rango 16 y 2,4 millones de parametros en precision fp32, y se distribuye en formato safetensors compatible con el propio pipeline de generacion del modelo base y con el nodo de ComfyUI del autor.

La relevancia de este lanzamiento es acotada: se trata de una version piloto publicada el 10 de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta, entrenada sobre unos 120 personajes. Resulta util para quien necesite generar retratos de personajes consistentes en pixel art de baja resolucion, pero no es un modelo de proposito general ni compite con los grandes modelos de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Solstice 80M |
| Parametros totales | 2,4 millones (solo el adaptador LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (rank 16, alpha 16, fp32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base Solstice 80M (release l62-1204, variante Regular). El modelo base es un modelo de difusion text-to-image de aproximadamente 80 millones de parametros especializado en pixel art de 32x32. El LoRA se entrena con el optimizador AdamW a una tasa de aprendizaje de 1e-4, tamano de lote 16 y 6.000 pasos, con espejado horizontal activado y el intercambio de izquierda y derecha reflejado en las leyendas. El entrenamiento completo requirio aproximadamente 40 minutos en una sola GPU.

El conjunto de datos consta de 12.528 retratos de 32x32 recortados a los hombros. De ellos, 5.616 proceden de hojas de expresion de 120 personajes (adultos de diversos tonos de piel, epocas y ambientaciones, ademas de especies de fantasia y ciencia ficcion) dibujadas como rejillas de 8 expresiones y 4 direcciones, redibujadas sobre una rejilla exacta de 32 px a dos intensidades. Los 6.912 restantes son bustos recortados a los hombros generados por el propio proyecto, aproximadamente un tercio de ellos desnudos. Las leyendas se escribieron manualmente para cada sprite, indicando personaje, ropa, expresion, vista y orientacion, y nombrando la direccion realmente dibujada cuando difería de la solicitada. Cuatro personajes se reservaron por completo para evaluacion.

## Capacidades

- Generacion de retratos de busto en pixel art a 32x32 pixeles, recortados a los hombros.
- Control de expresion facial: neutral, sonriente, riendo, enfadado, sorprendido, asustado, triste, llorando, sonrisa de suficiencia, ademas de boca abierta, dientes apretados, severo y preocupado.
- Control de orientacion: vista frontal mirando al espectador, tres cuartos hacia izquierda o derecha, vista lateral hacia izquierda o derecha y vista trasera.
- Consistencia de personaje entre expresiones manteniendo la descripcion y la semilla.
- Fidelidad de color en piel, pelo y ropa segun la descripcion textual.
- Generacion de conjuntos coherentes de un mismo personaje variando solo expresion y direccion.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision, audio ni modo de razonamiento.

## Casos de uso

- Retratos de dialogo para videojuegos: el LoRA genera bustos de 32x32 recortados a los hombros que encajan directamente en cajas de dialogo de juegos con estetica pixel art, con expresiones intercambiables para un mismo personaje.
- Generacion de hojas de expresion de personajes: manteniendo la descripcion y una semilla fija, se obtiene un conjunto de expresiones coherentes del mismo personaje, util para poblar un banco de retratos de un RPG.
- Prototipado rapido de personajes: con 80 millones de parametros en el modelo base y 2,4 millones en el adaptador, la generacion es ligera y permite iterar sobre disenos de personajes con bajo coste computacional.
- Creacion de retratos para narrativa visual o novelas visuales: la consistencia de color en pelo y ropa y el control de orientacion permiten construir elenco de personajes con retratos uniformes.
- Generacion de avatares de baja resolucion: la salida de 32x32 es adecuada para avatares en foros, juegos retro o interfaces con limitaciones de espacio.
- Integracion en pipelines de ComfyUI: mediante el nodo Pixel Art Nodes del autor, el LoRA se puede encadenar en flujos de generacion por lotes para producir bibliotecas de retratos de forma automatizada.
- Experimentacion con modelos de difusion pequenos: sirve como caso de estudio de adaptacion LoRA sobre modelos de menos de 100 millones de parametros para investigadores interesados en eficiencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparaciones cualitativas mediante rejillas de imagenes (con y sin el LoRA, y entre personajes retenidos y nuevos), pero no cifras de metricas como FID, CLIP score ni similitud de personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 80 millones de parametros y el adaptador de 2,4 millones en fp32 ocupan un espacio reducido, por lo que es probable que quepa en GPUs de consumo, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una sola GPU en unos 40 minutos, sin especificar el modelo.
- Compatibilidad con GPU de consumo: probable por el tamano reducido del modelo base, pero no confirmada en la informacion disponible.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 80M y nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles.
- Nota: el codificador de texto por defecto esta restringido (gated) y requiere acceso, segun indica el quickstart del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Portrait LoRA | 2,4 M (adaptador) sobre base de 80 M | no aplica | no disponible | Apache 2.0 | Hugging Face |
| Modelos de pixel art de proposito general (p. ej. Stable Diffusion con LoRAs de pixel art) | cientos de millones a miles de millones | no aplica | no disponible | variable | Hugging Face / Civitai |
| Modelos de difusion pequenos especializados en retratos | no disponible | no aplica | no disponible | variable | variable |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas concretas. La comparacion se limita a tamano, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo genera bustos recortados a los hombros; no dibuja cuerpos completos, grupos ni escenas. Para eso hay que usar el modelo base.
- La direccion "tres cuartos hacia la izquierda" es la mas debil: los datos de entrenamiento tenian unas cuatro veces mas vistas de tres cuartos hacia la derecha, por lo que la izquierda puede salir mas cercana a frontal o lateral.
- La consistencia del diseno del personaje se mantiene bien entre expresiones, pero menos entre orientaciones; una vista lateral puede alterar detalles como la longitud del pelo.
- Datos piloto de unos 120 personajes: las especies y atuendos poco comunes varian mas entre semillas que las personas.
- El contenido de entrenamiento incluye desnudez adulta, por lo que el LoRA puede generar desnudos; todas las figuras del conjunto de datos son adultas. La etiqueta not-for-all-audiences refleja este hecho.
- Riesgo de alucinacion y sesgos: no hay informacion sobre sesgos especificos ni sobre tasas de error; al ser un modelo de difusion, puede producir detalles anatomicos o de vestuario inconsistentes, especialmente en especies no humanas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y del codificador de texto restringido, que puede tener condiciones adicionales.
- La fuerza recomendada es 1.0; a fuerzas menores el resultado deriva hacia los sprites de cuerpo completo del modelo base.
- Version piloto (2026-12-10) con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa.
- El codificador de texto por defecto esta restringido y requiere solicitar acceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-portrait-lora
- Modelo base Solstice 80M: https://huggingface.co/ThalisAI/solstice-80m-pixel-art
- Repositorio del autor: https://github.com/thalismind
- Nodo ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Licencia Apache 2.0: https://huggingface.co/ThalisAI/solstice-portrait-lora/blob/main/LICENSE
