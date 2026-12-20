# Tiitan/mqxgirl-krea2

## Resumen

mqxgirl-krea2 es un LoRA (Low-Rank Adaptation) de personaje entrenado por el usuario Tiitan sobre el modelo base Krea-2-Turbo, un modelo de generacion de imagenes. El adaptador esta disenado para reproducir de forma consistente a Muse, un personaje ficticio adulto con estetica de animacion 3D, activado mediante la palabra clave `mqxgirl` al inicio del prompt.

El LoRA se entreno sobre Krea-2-Raw con la herramienta ai-toolkit, empleando un rango de 32, 2500 pasos y un dataset sintetico de 27 imagenes. El checkpoint publicado corresponde al paso 2000 y se distribuye en formato safetensors con claves en formato ComfyUI (`diffusion_model.*`), con un peso recomendado de 0.8 a 1.0.

Su relevancia es acotada: no es un modelo fundacional sino un adaptador de personaje para un modelo de difusion concreto. Resulta util para quienes ya trabajan con Krea-2-Turbo y necesitan consistencia de personaje en generacion de imagenes, pero no aporta capacidades de texto, razonamiento ni codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Krea-2-Turbo |
| Parametros totales | no disponible (rango LoRA: 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | safetensors (claves en formato ComfyUI, `diffusion_model.*`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 32 entrenado sobre Krea-2-Raw mediante ai-toolkit, con 2500 pasos de entrenamiento y un dataset sintetico de 27 imagenes. El adaptador se aplica sobre el modelo base Krea-2-Turbo, que es un modelo de difusion para generacion de imagenes. El checkpoint publicado corresponde al paso 2000.

La model card no detalla la composicion del dataset, la resolucion de entrenamiento, el optimizador ni si se aplicaron tecnicas adicionales como regularizacion o data augmentation. El unico dato tecnico adicional es el formato de claves compatible con ComfyUI, lo que facilita su carga en flujos de trabajo de ese ecosistema.

## Capacidades

- Generacion de imagenes de un personaje ficticio concreto (Muse) con consistencia entre generaciones.
- Activacion mediante la palabra clave `mqxgirl` al inicio del prompt.
- Reproduccion de variantes de vestuario y escena (canonica, casual, vestido de gala segun las muestras de la model card).
- Compatible con el ecosistema ComfyUI gracias al formato de claves `diffusion_model.*`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Consistencia de personaje en ilustracion: usar el LoRA con peso 0.8-1.0 y el trigger `mqxgirl` para generar multiples imagenes del mismo personaje manteniendo rasgos faciales y estetica 3D animada.
- Creacion de hojas de personaje: generar vistas canonicas, casuales y de vestuario formal para documentar un personaje ficticio en proyectos de animacion o narrativa.
- Prototipado visual para proyectos creativos: producir bocetos rapidos de escenas con el personaje antes de pasar a modelado o animacion 3D.
- Integracion en pipelines de ComfyUI: cargar el safetensors en un flujo existente de Krea-2-Turbo para anadir el personaje a composiciones ya definidas.
- Generacion de material para storytelling: ilustrar escenas narrativas con un personaje recurrente sin reentrenar en cada uso.
- Experimentacion con LoRAs de personaje: servir como referencia tecnica de un LoRA de rango 32 entrenado con ai-toolkit sobre un dataset sintetico pequeno (27 imagenes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Krea-2-Turbo, no del LoRA (el repo ocupa 0.2 GB).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende de los requisitos del modelo base Krea-2-Turbo.
- Opciones de despliegue: ComfyUI (formato de claves confirmado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRAs de personaje sobre Krea-2-Turbo u otros modelos de difusion).

## Limitaciones y advertencias

- Licencia "other": las condiciones exactas no estan detalladas en la model card, por lo que el uso comercial requiere revisar los terminos del modelo base Krea-2-Turbo y del autor.
- Dependencia estricta del modelo base Krea-2-Turbo; no funciona de forma autonoma.
- Dataset de entrenamiento sintetico y muy pequeno (27 imagenes), lo que puede limitar la generalizacion a poses, angulos o expresiones no cubiertas.
- El checkpoint publicado es el paso 2000 de 2500, no el entrenamiento completo.
- Riesgo de sobreajuste a la estetica de las muestras de la model card.
- Sin datos de sesgos, idiomas ni evaluaciones de calidad objetivas.
- El personaje es ficticio y adulto segun la model card; el uso debe respetar las politicas del modelo base y de la plataforma.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Tiitan/mqxgirl-krea2
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
