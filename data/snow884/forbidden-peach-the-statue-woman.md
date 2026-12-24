# snow884/forbidden-peach-the-statue-woman

## Resumen

`forbidden-peach-the-statue-woman` es un adaptador LoRA publicado por el usuario `snow884` sobre el modelo base Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion texto-a-video de Wan AI. El adaptador esta disenado para incorporar un personaje concreto, apodado "forbidden peach" o "the statue woman": una mujer palida con venas negras, colmillos, pelo largo oscuro y vestido blanco manchado de sangre, orientado a escenas goticas y de terror.

El repositorio ocupa 0.6 GB y contiene unicamente los pesos del adaptador, no el modelo base. La model card incluye ejemplos de prompts tanto para generacion de imagen fija como de video, y una serie de prompts de "stills" que fuerzan la consistencia del sujeto en distintos angulos (frontal, tres cuartos, perfil, plano medio, cuerpo entero).

Es relevante porque ejemplifica el flujo actual de personalizacion de modelos de generacion de video mediante LoRA de bajo rango, lo que permite a un particular especializar un modelo T2V de 14B parametros en un personaje concreto sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan-AI/Wan2.2-T2V-A14B (modelo base texto-a-video) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 14B segun su nombre) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | no disponible (repositorio de 0.6 GB de adaptador; formato de fichero no especificado) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, segun las etiquetas del repositorio (`lora`, `wan`, `forbidden-peach`), asociado al modelo base `Wan-AI/Wan2.2-T2V-A14B`. Segun la informacion disponible, no se detalla la arquitectura interna del adaptador (rango, modulos objetivo, capas adaptadas) ni del modelo base mas alla de su identificacion. No se aportan datos sobre el conjunto de entrenamiento, numero de tokens, pasos de entrenamiento, ni si se emplearon tecnicas de refinamiento como RLHF o DPO.

La model card incluye ejemplos de "widget" con prompts y salidas (una imagen `portrait.png`, un video `lady-of-the-tombstone.mp4` y varias imagenes en `stills/`), lo que sugiere que el adaptador se ha entrenado con prompts que describen a un personaje concreto en escenas góticas y con instrucciones de preservacion de identidad entre generaciones. No se detalla el proceso de entrenamiento ni la funcion de perdida.

## Capacidades

- Generacion de imagen fija de un personaje concreto a partir de prompts descriptivos.
- Generacion de video texto-a-video (hereda las capacidades de Wan2.2-T2V-A14B) con el personaje aprendido.
- Preservacion de identidad del sujeto entre generaciones, segun los prompts de "stills" de la model card, que exigen mantener rasgos faciales, peinado, proporciones y vestuario.
- Control de encuadre y angulo: los prompts de ejemplo cubren plano frontal, tres cuartos izquierdo/derecho, perfil, plano medio, plano detalle de rostro, cuerpo entero sentado/de pie/caminando y vista trasera.
- Generacion de escenas tematicas góticas (cementerios, luz de luna, atardecer, iluminacion interior calida).
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni multilingues.

## Casos de uso

- Generacion de retratos de personaje en distintos angulos: los prompts de ejemplo producen planos frontales, tres cuartos, perfil y detalles de rostro manteniendo la identidad del sujeto, util para fichas de personaje y material de referencia.
- Creacion de videos narrativos de terror gotico: la model card incluye un ejemplo de escena de cementerio con una estatua que cobra vida, adecuado para prototipos de cortometrajes o teasers.
- Hojas de continuidad para produccion audiovisual: los prompts de "stills" con instrucciones de preservar identidad sirven para generar vistas consistentes de un personaje antes de rodar o animar.
- Prototipado de diseno de personaje: permite iterar vestuario, iluminacion y encuadre sobre un personaje fijo sin reentrenar el modelo base.
- Ilustracion de ficcion gótica: generacion de portadas, ilustraciones interiores y material promocional de relatos o juegos con ambientacion de terror.
- Pruebas de concepto de personalizacion con LoRA: como ejemplo tecnico de adaptacion de un modelo T2V de 14B a un personaje especifico con un adaptador de 0.6 GB.
- Generacion de fondos y planos de ambiente: escenas de cementerio, luz de luna y niebla invernal descritas en los ejemplos del widget.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador ocupa 0.6 GB, pero la inferencia requiere cargar el modelo base Wan2.2-T2V-A14B de 14B parametros; el requisito real de VRAM depende de la precision y del pipeline de video, datos no proporcionados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. No se especifican frameworks (Diffusers, ComfyUI, etc.) ni soporte de cuantizacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forbidden-peach-the-statue-woman | LoRA sobre Wan2.2-T2V-A14B | Adaptador; base 14B (segun nombre) | no disponible | other | Hugging Face (0 descargas, 0 likes) |
| Wan-AI/Wan2.2-T2V-A14B | Modelo base T2V | 14B | no disponible | no disponible | Hugging Face (referenciado como base) |
| Otros LoRA de personaje sobre Wan2.2 | LoRA | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de conjuntos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no tiene descargas ni likes y fue creado el 2026-12-19, por lo que no hay evidencia publica de calidad ni de estabilidad de las generaciones.
- La licencia es `other`: no se especifican los terminos, por lo que el uso comercial requiere revisar la licencia del adaptador y la del modelo base Wan-AI/Wan2.2-T2V-A14B.
- No se indican idiomas soportados; los prompts de ejemplo estan en ingles y no se confirma soporte de otros idiomas.
- No se documenta la arquitectura del LoRA (rango, capas, formato de fichero), lo que dificulta la integracion en pipelines.
- Los prompts de "stills" incluyen instrucciones negativas repetidas para evitar sujetos vacios o personas adicionales; esto indica que el modelo puede fallar en preservar el sujeto sin esas restricciones.
- No hay datos de sesgos, alucinacion ni de calidad en produccion.
- El contenido tematico (venas negras, colmillos, sangre, escenas de terror) puede no ser adecuado para todos los publicos o contextos.

## Enlaces

- Hugging Face: https://huggingface.co/snow884/forbidden-peach-the-statue-woman
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
