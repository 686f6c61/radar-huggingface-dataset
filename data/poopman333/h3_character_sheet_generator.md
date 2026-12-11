# PoopMan333/H3_Character_Sheet_Generator

## Resumen

H3 Character Sheet Generator es un workflow para ComfyUI, no un modelo de pesos en sentido estricto: el repositorio contiene ficheros JSON de flujo de trabajo (variantes de 6 y 4 paneles) que orquestan el modelo de vídeo MiniMax-H3 para generar hojas de personaje consistentes a partir de imágenes de referencia. Lo desarrolla el usuario PoopMan333 sobre la infraestructura de MiniMax-H3 y resuelve un problema concreto: obtener vistas coherentes de un mismo personaje (frontal, laterales, espalda y primeros planos de cara) sin las derivas de identidad típicas de generar cada imagen por separado.

La idea técnica central es aprovechar la consistencia temporal de un modelo de vídeo: en lugar de pedir seis imágenes independientes, se genera una órbita lenta de cámara de 360 grados sin cortes y se extraen fotogramas de esa única pasada. El modelo subyacente acepta hasta 9 imágenes de referencia, lo que permite componer un personaje a partir de fragmentos (cara de una imagen, armadura de otra, accesorios de una tercera) y mantenerlos cohesionados.

Es relevante ahora porque el ecosistema de generación de personajes consistentes para producción (videojuegos, cómics, previsualización) depende de material de referencia fiable, y este workflow convierte un modelo de vídeo generalista en una herramienta de preproducción reutilizable. El repositorio no incluye pesos: solo flujos de trabajo y ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | workflow de ComfyUI sobre el modelo de video MiniMax-H3 (image-to-video con referencia multi-imagen); arquitectura del modelo base no disponible en la informacion |
| Parametros totales | no disponible (corresponde al modelo base MiniMax-H3) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (acepta hasta 9 imagenes de referencia) |
| Tipos de cuantizacion | INT8 (builds de bajo VRAM para difusion, text encoder y VAE de video); FP32 para el VAE de audio; BF16 para el LoRA turbo |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (licencia propia de MiniMax, etiquetada como "other") |
| Formato de pesos | no aplica al repositorio (solo JSON de workflow); los pesos que carga son safetensors |

## Arquitectura y entrenamiento

Este repositorio no entrena ni distribuye un modelo: publica dos flujos de ComfyUI (`H3_CharSheetMaker_6_Panel.json` y `H3_CharSheetMaker_4_Panel__Faster_.json`) que encadenan el modelo de difusion MiniMax-H3 con un text encoder Qwen3-VL de 32B, un VAE de video y un VAE de audio. La generacion es image-to-video con multiples referencias: el modelo recibe las imagenes de entrada descritas en el prompt A, un prompt B que define la orbita, la pose y la iluminacion, y produce una orbita lenta de camara sin cortes duros. Despues, el workflow extrae 6 o 4 fotogramas y los compone en una hoja de personaje.

La innovacion practica no esta en el entrenamiento sino en el uso: la consistencia entre vistas se obtiene por coherencia temporal dentro de una sola generacion, en lugar de por tecnicas de control entre generaciones independientes. El workflow incorpora un LoRA turbo (referenciado como `minimax_h3_turbo_v4_step600_ema` en la actualizacion de septiembre de 2026, y como `minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors` en la tabla de modelos) que permite bajar a 8 pasos en lugar de 25 cuando se activan los nodos de aceleracion. La version de 4 paneles genera 73 fotogramas frente a los 124 de la de 6 paneles, con una reduccion de aproximadamente el 40 %. Datos de entrenamiento del modelo base no disponibles.

## Capacidades

- Generacion de hojas de personaje con vistas frontal, laterales, trasera y primeros planos de cara, a partir de una unica generacion de video.
- Composicion de personajes a partir de hasta 9 imagenes de referencia, combinando rasgos de distintas fuentes.
- Control fino de que tomar y que ignorar de cada imagen de referencia mediante el prompt A, linea por linea.
- Orbita de camara de 360 grados (o 180 en la version de 4 paneles) sin cortes duros.
- Salidas opcionales: video de la orbita completa y fotogramas individuales para elegir angulos manualmente.
- Modo experimental de hoja de expresiones faciales, pensado para reforzar el detalle del rostro con una segunda hoja de primeros planos.
- Prompt de proposito general para simplificar la creacion de hojas en la mayoria de casos.
- Conversion anime2real mediante una seccion de prompt especifica (requiere ajustes adicionales segun el autor).
- No se documentan capacidades de tool calling, agentes ni audio en el workflow.

## Casos de uso

- Preproduccion de videojuegos: generar hojas de personaje reutilizables como referencia para modeladores y artistas de texturizado, con vistas ortogonales coherentes obtenidas de una sola pasada de video.
- Creacion de comics e ilustracion seriada: mantener la identidad de un personaje entre entregas usando la hoja como referencia fija en cada nueva generacion.
- Diseno de personajes por collage: construir un personaje combinando cara, vestuario y accesorios de imagenes distintas, aprovechando el limite de 9 referencias y las instrucciones de descarte del prompt A.
- Conversion de estilo anime a realista: adaptar un diseno de personaje de anime a una hoja con acabado fotorrealista mediante la seccion anime2real del prompt.
- Iteracion rapida de conceptos: usar la variante de 4 paneles para exploraciones veloces (73 fotogramas frente a 124) y la de 6 paneles para la version final.
- Generacion de material de referencia para otros flujos: exportar fotogramas individuales de la orbita como referencias de entrada para animacion, modelado 3D o nuevas generaciones.
- Estudio de expresiones faciales: usar el modo experimental para obtener primeros planos con deformaciones faciales que sirvan de guia de expresividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta comparativas cualitativas: la variante de 4 paneles genera aproximadamente un 40 % menos fotogramas y es notablemente mas rapida, y el LoRA turbo permite reducir de 25 a 8 pasos de muestreo con los nodos de aceleracion activados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica. El autor indica que las builds INT8 son las de bajo VRAM y que las versiones de mayor precision ofrecen mejor detalle si hay margen.
- Componentes con impacto en memoria: difusion `minimax_h3_ref2va_pruned_int8_convrot.safetensors`, text encoder `qwen3vl_32b_minimax_h3_int8_convrot.safetensors` (un encoder de 32B, el componente mas pesado), VAE de video INT8 y VAE de audio FP32.
- GPU recomendadas: no disponible. No se especifican modelos concretos (A100, H100, RTX 4090 u otros).
- Cabe en GPU de consumo: no confirmado en la informacion; las builds INT8 sugieren que el objetivo es reducir requisitos, pero no se da cifra de VRAM.
- Despliegue: ComfyUI con los nodos nativos y, opcionalmente, los nodos de terceros del grupo Speed Ups (KJNodes y rgthree, este ultimo solo para el panel de toggles).
- Latencia y throughput: no disponibles. Solo se indica que la variante de 4 paneles es mas rapida y que los nodos de aceleracion con 8 pasos reducen mucho el tiempo frente a 25 pasos.

## Comparativa con modelos similares

| Aspecto | H3 Character Sheet Generator | H3 Cinematic Multishot Coverage (ethanfel) | Generacion de imagenes por lotes (p. ej. SDXL/Flux con IP-Adapter) |
|---|---|---|---|
| Tipo | Workflow ComfyUI sobre MiniMax-H3 | Workflow ComfyUI sobre MiniMax-H3 | Modelo de imagen con adaptadores de identidad |
| Consistencia entre vistas | Alta, por coherencia temporal en una sola generacion | Alta, misma logica aplicada a interiores | Media, depende del adaptador y de la semilla |
| Referencias de entrada | Hasta 9 imagenes | No disponible | Habitualmente 1-3 imagenes |
| Salida | Hoja de 6 o 4 paneles, video de orbita y fotogramas | Cobertura multicamara de una habitacion | Imagenes sueltas |
| Licencia | minimax-h3-community-license | No disponible | Variable segun modelo |
| Pesos incluidos | No (solo JSON) | No | Si |

La comparativa con modelos de imagen tradicionales es aproximada: no se dispone de datos de rendimiento cuantitativos para establecer diferencias objetivas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un workflow que depende de descargar el modelo base MiniMax-H3, el text encoder Qwen3-VL 32B y los VAE por separado.
- La licencia es la minimax-h3-community-license, no una licencia open source estandar; hay que revisar sus terminos antes de cualquier uso comercial.
- El modo de hoja de expresiones faciales esta marcado como experimental y el propio autor indica que el modelo normalmente no lo necesita.
- La conversion anime2real requiere trabajo adicional en el prompt y el autor reconoce que esa seccion aun no esta pulida.
- El prompt A exige indicar explicitamente que ignorar de cada imagen; sin esas reglas de descarte aparecen fondos no deseados y rasgos de personas equivocadas.
- El workflow depende de nodos de terceros (KJNodes, rgthree) para las aceleraciones; eliminarlos afecta al rendimiento pero no a la funcionalidad basica.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base en la documentacion proporcionada.
- El historial de actualizaciones muestra correcciones de errores en el conteo de fotogramas y en secciones del prompt, lo que indica que el workflow esta en evolucion activa y puede cambiar entre versiones.
- Uso de un encoder de texto de 32B: el autor advierte que la adherencia al prompt depende en gran medida de su precision, por lo que usar la build INT8 implica un compromiso de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PoopMan333/H3_Character_Sheet_Generator
- Licencia MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Workflow relacionado de cobertura multicamara (ethanfel): https://huggingface.co/ethanfel/H3_Cinematic_Multishot_Coverage
- Nodos KJNodes: https://github.com/kijai/ComfyUI-KJNodes
- Nodos rgthree: https://github.com/rgthree/rgthree-comfy
