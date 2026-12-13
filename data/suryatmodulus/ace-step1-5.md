# suryatmodulus/Ace-Step1.5

## Resumen

ACE-Step 1.5 es un modelo fundacional de generación de música a partir de texto desarrollado conjuntamente por ACE Studio y StepFun. Su objetivo es llevar la generación musical de calidad comercial a hardware de consumo, combinando un modelo de lenguaje (LM) que actúa como planificador con un Diffusion Transformer (DiT) que sintetiza el audio final. El modelo se distribuye bajo licencia MIT y está diseñado explícitamente para uso comercial.

La innovación central reside en su arquitectura híbrida: el LM transforma consultas simples en "planos" completos de canción (metadatos, letra, subtítulos y estructura), escalando desde bucles cortos hasta composiciones de 10 minutos, y guía al DiT mediante Chain-of-Thought. La alineación se logra mediante aprendizaje por refuerzo intrínseco, sin depender de modelos de recompensa externos ni de preferencias humanas.

El modelo se publica con una familia de variantes DiT (base, sft, turbo) y una familia de LM auxiliares (0,6B, 1,7B y 4B parámetros, derivados de Qwen3). Destaca por su velocidad: una canción completa en menos de 2 segundos en una A100 y menos de 10 segundos en una RTX 3090, con inferencia por debajo de 4 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: LM planificador (basado en Qwen3) + Diffusion Transformer (DiT) |
| Parametros totales | No disponible (el repo ocupa 10,1 GB; los LM auxiliares van de 0,6B a 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (composiciones de hasta 10 minutos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Más de 50 idiomas |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería transformers/diffusers) |

## Arquitectura y entrenamiento

ACE-Step 1.5 emplea una arquitectura híbrida en la que un modelo de lenguaje funciona como planificador omnicapaz. Este LM convierte la consulta del usuario en un plano estructurado de la canción, sintetizando metadatos, letra y subtítulos mediante Chain-of-Thought, y guía después al Diffusion Transformer encargado de la síntesis de audio. La alineación se consigue mediante aprendizaje por refuerzo intrínseco, apoyado únicamente en mecanismos internos del modelo, lo que evita los sesgos de modelos de recompensa externos o de preferencias humanas.

El entrenamiento se apoya en un conjunto de datos masivo y legalmente conforme, compuesto por pistas musicales con licencia profesional, música libre de regalías y de dominio público, y datos sintéticos de alta calidad generados mediante conversión MIDI-a-audio. La familia incluye variantes DiT con distintos niveles de ajuste (preentrenamiento, SFT y RL) y LM auxiliares derivados de Qwen3-0.6B, Qwen3-1.7B y Qwen3-4B, que aportan capacidades de reescritura de consultas, comprensión de audio y composición.

## Capacidades

- Generación de música a partir de texto (text2music) con adherencia estricta a las indicaciones en más de 50 idiomas.
- Planificación de canciones completas: desde bucles cortos hasta composiciones de 10 minutos.
- Síntesis automática de metadatos, letra y subtítulos mediante Chain-of-Thought.
- Control estilístico preciso y edición: generación de covers, repintado (repainting) y conversión de voz a música de fondo (vocal-to-BGM).
- Comprensión de audio y reescritura de consultas a través de los modelos LM auxiliares.
- Funciones avanzadas en la variante base: extracción (extract), Lego y completado (complete).
- Referencia de audio para guiar la generación.
- Aprendizaje por refuerzo intrínseco para alineación sin recompensas externas.

## Casos de uso

- Producción musical asistida: un compositor describe el estilo, el estado de ánimo y la estructura, y el modelo genera un borrador completo de canción en segundos, adecuado para iterar rápidamente en un DAW.
- Creación de bandas sonoras para vídeo y publicidad: la generación en menos de 2 segundos en A100 permite producir múltiples variaciones de una pista para sincronizar con montajes.
- Generación de covers y remezclas: la capacidad de cover generation permite transformar una referencia de audio en una nueva versión estilística manteniendo la estructura.
- Repintado y edición de secciones: la función de repainting permite regenerar fragmentos concretos de una pista sin rehacer la composición completa, útil en flujos de postproducción.
- Conversión de voz a música de fondo: creadores de contenido pueden generar música de acompañamiento a partir de una pista vocal, agilizando la producción de vídeos y pódcasts.
- Prototipado rápido en hardware de consumo: con menos de 4 GB de VRAM, desarrolladores pueden integrar generación musical local en aplicaciones de escritorio o plugins sin depender de la nube.
- Localización multilingüe de contenido musical: la adherencia a indicaciones en más de 50 idiomas facilita generar letras y estilos adaptados a mercados distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card incluye una imagen de evaluación sin cifras textuales y una tabla comparativa cualitativa de la familia de modelos DiT:

| Modelo DiT | Preentrenamiento | SFT | RL | CFG | Pasos | Calidad | Diversidad | Ajuste fino |
|---|---|---|---|---|---|---|---|---|
| acestep-v15-base | Sí | No | No | Sí | 50 | Media | Alta | Fácil |
| acestep-v15-sft | Sí | Sí | No | Sí | 50 | Alta | Media | Fácil |
| acestep-v15-turbo | Sí | Sí | No | No | 8 | Muy alta | Media | Media |
| acestep-v15-turbo-rl | Sí | Sí | Sí | No | 8 | Muy alta | Media | Media |

Datos de latencia declarados por el autor: canción completa en menos de 2 segundos en A100 y menos de 10 segundos en RTX 3090.

## Requisitos de hardware

- VRAM para inferencia: menos de 4 GB según el autor, lo que permite ejecución local en hardware de consumo.
- GPU recomendadas: A100 para máxima velocidad (menos de 2 s por canción) y RTX 3090 (menos de 10 s por canción).
- Compatibilidad con GPU de consumo: sí, el modelo está diseñado explícitamente para ello con menos de 4 GB de VRAM.
- Opciones de despliegue: librería transformers y diffusers; el repositorio ocupa 10,1 GB en safetensors. No se detallan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: menos de 2 s por canción en A100 y menos de 10 s en RTX 3090; la variante turbo reduce a 8 pasos de difusión.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos cuantitativos de modelos comparables de generación musical open source. La model card no incluye una tabla comparativa con alternativas externas. Los únicos datos comparativos disponibles son internos a la familia ACE-Step 1.5 (variantes base, sft y turbo), recogidos en la sección de benchmarks.

## Limitaciones y advertencias

- No se documentan sesgos específicos en la información disponible; al tratarse de un modelo generativo musical, puede reproducir estilos o patrones presentes en sus datos de entrenamiento.
- Riesgo de alucinación en la planificación del LM (letras o metadatos incoherentes con la consulta), aunque la alineación por RL intrínseco busca mitigarlo.
- La longitud de contexto no está especificada; las composiciones llegan hasta 10 minutos, pero no se detalla el límite técnico.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento y de los modelos LM base (Qwen3) en despliegues comerciales.
- Las variantes turbo prescinden de CFG (classifier-free guidance), lo que puede reducir el control fino sobre el resultado frente a las variantes con CFG.
- No se han publicado cifras de benchmarks verificables en la información disponible, lo que dificulta una evaluación objetiva frente a alternativas.
- El repositorio indica 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es aún inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/suryatmodulus/Ace-Step1.5
- Página del proyecto: https://ace-step.github.io/ace-step-v1.5.github.io/
- Colección en Hugging Face: https://huggingface.co/collections/ACE-Step/ace-step-15
- ModelScope: https://modelscope.cn/models/ACE-Step/Ace-Step1.5
- Demo en Spaces: https://huggingface.co/spaces/ACE-Step/Ace-Step-v1.5
- Discord: https://discord.gg/PeWDxrkdj7
- Informe técnico (arXiv): https://arxiv.org/abs/2602.00744
- Repositorio GitHub: https://github.com/ace-step/ACE-Step-1.5
- Modelo base: https://huggingface.co/ACE-Step/acestep-v15-base
- Modelo SFT: https://huggingface.co/ACE-Step/acestep-v15-sft
