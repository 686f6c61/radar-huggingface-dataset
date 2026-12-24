# SkyWorldAI/Sky-Video-v1

## Resumen

Sky-Video-v1 es un LoRA de estilo para el modelo Wan2.2-TI2V-5B, un modelo de generacion de video texto-a-video de 5.000 millones de parametros desarrollado por Wan-AI. Publicado por SkyWorldAI bajo licencia Apache 2.0, el adaptador introduce un estilo visual concreto (nubes luminosas, cielo nocturno azul marino con estrellas y escenas sonadoras) mediante la palabra clave de activacion `skyvid style`.

El modelo base Wan2.2-TI2V-5B resuelve la generacion de video a partir de texto; este LoRA no anade capacidades nuevas, sino que sesga la salida hacia una estetica determinada. Se distribuye en formato safetensors con rango 32 en formato ComfyUI, ocupando el repositorio completo unos 0,8 GB.

Su relevancia actual es limitada: se trata de un adaptador experimental entrenado en 300 pasos sobre un conjunto privado de clips, en una GPU T4 gratuita de Colab, sin idiomas declarados ni benchmarks publicados. Resulta util para quien quiera explorar la personalizacion de Wan2.2 en ComfyUI, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32) sobre el modelo base Wan2.2-TI2V-5B (texto-a-video) |
| Parametros totales | No disponibles (el LoRA es un adaptador de rango 32; el modelo base tiene 5.000 millones de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (el modulo de audio incluido, MMAudio, es CC-BY-NC-4.0, no comercial) |
| Formato de pesos | safetensors (formato ComfyUI) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 32 sobre el modelo base Wan-AI/Wan2.2-TI2V-5B, un modelo texto-a-video de 5.000 millones de parametros. El LoRA se entreno durante 300 pasos sobre un conjunto privado de clips con el estilo Sky. No se documenta la composicion del dataset, el numero de tokens ni si hubo etapas de RLHF o DPO.

El adaptador se activa con el prefijo `skyvid style` en el prompt y se aplica con una intensidad aproximada de 1,0 en ComfyUI. Los ejemplos incluidos en el repositorio tienen resolucion 512x288 y 25 fotogramas; las versiones `_audio` se repiten en bucle hasta 4 segundos y combinan el video con sonido generado por MMAudio.

## Capacidades

- Generacion de video texto-a-video a partir de prompts de texto, heredando las capacidades del modelo base Wan2.2-TI2V-5B.
- Estilizacion visual: nubes luminosas, cielo nocturno azul marino con estrellas y escenas sonadoras mediante el trigger `skyvid style`.
- Clips cortos de 25 fotogramas a 512x288 (segun los ejemplos del repositorio).
- Anadido de audio opcional mediante el modulo MMAudio incluido en el repositorio (solo uso no comercial).
- Tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no disponible.

## Casos de uso

- Exploracion de personalizacion de modelos de video: cargar Wan2.2-TI2V-5B en ComfyUI, aplicar el LoRA a intensidad 1,0 y generar clips con el trigger `skyvid style` para evaluar la estetica.
- Prototipos de fondos animados: generar clips cortos de cielos estrellados y nubes luminosas para usar como fondos en proyectos creativos o demos.
- Pruebas de pipelines ComfyUI: validar la carga de LoRA en formato ComfyUI y el flujo de texto-a-video con un adaptador ligero antes de escalar a otros estilos.
- Experimentos de video con audio: combinar las salidas con los nodos de MMAudio incluidos para obtener clips con sonido, aceptando la restriccion no comercial.
- Investigacion sobre tecnicas de LoRA en modelos de difusion de video: punto de partida para comparar resultados de adaptadores de rango 32 entrenados en 300 pasos.
- Aprendizaje y formacion: ejemplo de como se publica y documenta un adaptador de estilo sobre un modelo base, util en cursos y talleres sobre difusion de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA en si ocupa alrededor de 0,8 GB (tamano del repositorio), pero requiere cargar el modelo base Wan2.2-TI2V-5B de 5.000 millones de parametros para funcionar.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada; el autor menciono haber entrenado el LoRA en una GPU T4 gratuita de Colab.
- GPU recomendadas: no disponibles. Solo se indica el uso de una T4 en el entrenamiento.
- Despliegue: ComfyUI es el flujo documentado (cargar el modelo base y anadir este LoRA); otros entornos como vLLM, llama.cpp o Ollama no aplican a un modelo de difusion de video y no se mencionan.
- Latencia y throughput: no disponibles. Los clips de ejemplo son de 25 fotogramas a 512x288.

## Comparativa con modelos similares

No disponible. No hay modelos comparables identificados en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor indica que es un LoRA solo de estilo, para clips cortos, y que no esta al nivel de Veo ni de modelos frontera.
- Entrenado en 300 pasos con un conjunto privado de clips de estilo Sky; la generalizacion fuera de esa estetica es limitada.
- Requiere el modelo base Wan2.2-TI2V-5B para funcionar; este repositorio no es autosuficiente.
- El modulo de audio incluido, MMAudio (`mmaudio_small_44k.pth`), tiene licencia CC-BY-NC-4.0, por lo que su uso es no comercial, a diferencia de la licencia Apache 2.0 del LoRA.
- Wan genera video sin audio de forma nativa; el sonido solo se obtiene mediante el modulo externo de MMAudio.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no especificados; el repositorio no declara ninguno.
- Sin benchmarks publicados, por lo que no hay evidencia cuantitativa de calidad.
- Repositorio con 0 descargas y 1 like; proyecto experimental recien publicado (16 de diciembre de 2026), sin comunidad ni soporte verificable.

## Enlaces

- Hugging Face: https://huggingface.co/SkyWorldAI/Sky-Video-v1
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Repositorio de MMAudio (hkchengrex/MMAudio, CC-BY-NC-4.0): https://github.com/hkchengrex/MMAudio
