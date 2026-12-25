# TheDrummer/Amuse-Glummer-30B-v1

## Resumen

Amuse-Glummer-30B-v1 es un ajuste fino (finetune) del modelo Muse-Glimmer-1.5-30B de Meta, desarrollado por el creador de modelos comunitario TheDrummer. El objetivo declarado es mejorar la escritura creativa (prosa, narrativa y coherencia de personajes) y ampliar la capacidad del modelo para abordar tematicas y temas mas dificiles. No es un modelo entrenado desde cero, sino un derivado de pesos abiertos sobre el que se aplica un posentrenamiento orientado a estilo literario y adherencia a personaje.

El modelo cuenta con 29.776.626.688 parametros (aproximadamente 30B) en formato safetensors, con un repositorio de 59,6 GB, lo que indica pesos en precision alta (probablemente BF16/FP16) sin cuantizar. La arquitectura subyacente corresponde a la de Muse-Glimmer 1.5, un transformer de la familia Meta; la model card no detalla la arquitectura interna, la longitud de contexto ni los datos de entrenamiento.

Su relevancia actual es acotada pero clara: se publico el 20 de diciembre de 2026 y en dos dias acumula 528 descargas y 134 likes, con etiquetas de cuantizaciones y adaptadores QAT ya disponibles en el Hub. Es relevante para la comunidad de escritura creativa y roleplay, que busca modelos de ~30B con licencia permisiva o negociable y soporte de plantilla de chat con modo de razonamiento. El autor indica explicitamente que hay que contactar para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de muse_glimmer; tag `muse_glimmer`) |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la card; existen repositorios cuantizados de terceros bajo la etiqueta `base_model:quantized:TheDrummer/Amuse-Glummer-30B-v1` |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica "Contact me for commercial use") |
| Formato de pesos | safetensors |
| Tamano del repositorio | 59,6 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Plantilla de chat | plantilla Muse (esfuerzo por defecto cambiado a `medium`) |
| Fecha de creacion | 2026-12-20 |
| Descargas / likes | 528 / 134 |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo base Muse-Glimmer 1.5 de Meta. Los metadatos del Hub indican la etiqueta `muse_glimmer`, que corresponden a la familia de arquitectura del modelo base, y el modelo hereda su tokenizador, plantilla de chat y ventana de contexto. El numero de parametros (29.776.626.688) coincide con un transformer denso de ~30B en precision BF16.

El entrenamiento de Amuse-Glummer-30B-v1 consiste en un ajuste fino supervisado sobre Muse-Glimmer-1.5-30B, orientado a escritura creativa: prosa, narrativa y adherencia al personaje, ademas de ampliar el tratamiento de temas dificiles. No se publican detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o similares. La card menciona que el modo de razonamiento funciona, aunque el nivel `xhigh` puede presentar problemas, y que el nivel de esfuerzo por defecto se cambio a `medium`. Se recomienda usar la plantilla de chat de Muse y, en el caso de KoboldCPP, la version v1.127 o posterior.

## Capacidades

- Generacion de texto y escritura creativa: prosa, narrativa y control de estilo.
- Adherencia a personaje en conversaciones multi-turno y roleplay.
- Capacidad de abordar tematicas y temas dificiles con mayor amplitud que el modelo base.
- Modo de razonamiento (reasoning) con niveles de esfuerzo configurables; el nivel `xhigh` puede presentar problemas segun el autor.
- Soporte de plantilla de chat tipo Muse para conversacion estructurada.
- Generacion de codigo, matematicas y vision: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Idiomas soportados: no disponibles.

## Casos de uso

- Escritura creativa asistida: el modelo esta ajustado especificamente a prosa y narrativa, por lo que se puede usar como generador de capitulos, continuaciones y borradores con control de estilo; la ventaja frente al modelo base es la mejora declarada en calidad literaria y coherencia.
- Roleplay y simulacion de personajes: la mejora en adherencia a personaje permite mantener consistencia en conversaciones largas con ficha de personaje y memoria de dialogo, usando la plantilla de chat de Muse.
- Generacion de narrativa ramificada (interactive fiction): integrar el modelo en un entorno de juego de texto o novela interactiva donde el usuario decide acciones y el modelo mantiene el estado narrativo en cada turno.
- Prototipado de asistentes de entretenimiento: construir demos conversacionales con temas maduros o complejos que el modelo base rechaza o trata con menor profundidad.
- Evaluacion de cuantizaciones en escritura creativa: dado que existen repositorios cuantizados bajo la etiqueta del Hub, es util como caso de prueba para comparar calidad de prosa entre cuantizaciones (GGUF/BPW) en KoboldCPP o llama.cpp.
- Ajuste adicional con adaptadores: la existencia de adaptadores QAT (Quantization-Aware Training) bajo la etiqueta del Hub permite reutilizar el modelo como base para ajustes especificos de genero (terror, romance, ciencia ficcion).
- Generacion de fichas de personaje y prompts: el modelo puede redactar biografias, descripciones y prompts de sistema coherentes para usarse en pipelines de roleplay.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, ~60 GB de pesos, por lo que requiere 64 GB o mas de VRAM/VRAM+GTT (2x A100 80GB o 2x H100, o GPU de 80 GB con offload).
- Cuantizacion: en 8 bits (Q8) ~32 GB; en 4 bits (Q4/Q5) ~18-20 GB, viable en una RTX 4090 (24 GB) con contexto modesto.
- GPU recomendadas: H100 80GB o A100 80GB para BF16 sin offload; RTX 4090 24GB con cuantizacion 4-5 bits; en consumer GPU de gama alta (3090/4090) es posible con cuantizacion y reduciendo el contexto.
- Opciones de despliegue: llama.cpp, KoboldCPP (v1.127 o superior segun la card), Ollama y vLLM (para formatos compatibles); no se detalla en la card si el soporte de vLLM esta confirmado para esta familia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / notas |
|---|---|---|---|---|
| TheDrummer/Amuse-Glummer-30B-v1 | ~29,8B | no disponible | no disponible (autor indica contacto para uso comercial) | Hub: 528 descargas, 134 likes; cuantizaciones y adaptadores QAT en el Hub |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~30B (supuesto) | no disponible | no disponible | Modelo base del finetune; no se detallan resultados comparativos |
| Otros finetunes creativos de ~30B (p. ej., familia Muse o similares de la comunidad) | ~30B | no disponible | variable segun autor | No se dispone de datos concretos en la informacion proporcionada |

No hay en la informacion disponible datos de rendimiento ni fichas de modelos comparables que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia: no publicada; el autor pide contactar para uso comercial. No se puede asumir uso comercial libre.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no documentado para este finetune; previsiblemente similar al modelo base.
- Razonamiento: el nivel de esfuerzo `xhigh` puede presentar problemas segun la card; el nivel por defecto es `medium`.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no se indican; no se puede planificar un despliegue multiproductor sin verificar la configuracion real.
- Dependencia del tooling: requiere plantilla de chat Muse y, en KoboldCPP, version v1.127 o superior; el uso con otros servidores puede requerir templates manuales.
- Temas dificiles: el objetivo declarado del modelo es ampliar el tratamiento de temas dificiles; en producción conviene aplicar filtros de contenido segun el caso de uso.
- Pesos en repositorio de 59,6 GB: el despliegue en BF16 exige hardware de gama profesional; en consumer GPU se depende de cuantizaciones de terceros y su calidad no esta validada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheDrummer/Amuse-Glimmer-30B-v1
- Cuantizaciones del modelo: https://huggingface.co/models?other=base_model:quantized:TheDrummer/Amuse-Glummer-30B-v1
- Adaptadores QAT: https://huggingface.co/models?other=base_model:adapter:TheDrummer/Amuse-Glummer-30B-v1
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la card)
- Feedback (Discord BeaverAI): https://discord.com/channels/1238219753324281886/1584180790705520741
- Comunidad BeaverAI: https://discord.gg/BeaverAI
- BeaverNet (prueba online): https://net.beaverai.org/?utm_source=huggingface&utm_medium=badge&utm_campaign=TheDrummer/Amuse-Glummer-30B-v1
- Patreon del autor: https://www.patreon.com/TheDrummer
- Kitani: https://kitani.ai/
- Samplers de la comunidad (hoja de calculo): https://docs.google.com/spreadsheets/d/1wil6YEHTnQP3DO9EF35ImQMY3lbmRt5_ns-LJavUqwQ
- Formulario para compartir samplers: https://docs.google.com/forms/d/e/1FAIpQLSfeiOeLbNt-xc8tr0BopJ4KawMm3YrLGD5mYLjZqg8ehl35BQ/viewform
- KoboldCPP v1.127: https://github.com/LostRuins/koboldcpp/releases/tag/v1.127
- Perfil del autor: https://huggingface.co/TheDrummer
- Enlaces de contacto del autor: https://linktr.ee/thelocaldrummer
