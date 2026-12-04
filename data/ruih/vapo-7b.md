# RUIH/VAPO-7B

## Resumen

VAPO-7B es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el grupo de investigacion RUIH, presentado junto al articulo "VAPO: End-to-end Slide-Enhanced Speech Recognition with Omni-modal Large Language Models". Se trata de un ajuste fino (fine-tune) del modelo omni-modal Qwen2.5-Omni-7B, orientado a la transcripcion de audio en escenarios donde existe material de apoyo visual (diapositivas), de ahi el termino "slide-enhanced".

El modelo aborda un problema concreto: la transcripcion de presentaciones y charlas en las que el ponente habla mientras se proyectan diapositivas que contienen terminos tecnicos, nombres propios o jerga especializada. Al ser un modelo omni-modal, puede procesar conjuntamente audio e imagen para mejorar la precision del reconocimiento frente a un ASR puramente acustico. La relevancia actual reside en la creciente demanda de transcripcion automatica fiable de contenido academico y divulgativo multilingue.

El repositorio ocupa 17,9 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Los idiomas declarados son ingles y chino. No se dispone de informacion publica sobre el numero exacto de parametros del modelo completo mas alla de los datos de safetensors del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer omni-modal (derivada de Qwen2.5-Omni-7B, componente thinker) |
| Parametros totales | no disponible (repo de 17,9 GB; safetensors reporta 1.356.288 tensores/elementos) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

VAPO-7B parte de Qwen2.5-Omni-7B, un modelo omni-modal que integra procesamiento de texto, audio y vision. El ajuste fino se realiza sobre el componente "thinker" del modelo base (tag `qwen2_5_omni_thinker`), lo que sugiere que el entrenamiento se centra en la rama de razonamiento multimodal que consume la entrada de audio y, presumiblemente, las imagenes de diapositivas. El objetivo declarado es el reconocimiento del habla de extremo a extremo enriquecido con diapositivas.

El entrenamiento se apoya en el conjunto de datos RUIH/SlideASR-Bench, un benchmark especifico de ASR con diapositivas publicado por el mismo grupo. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas adicionales mas alla del planteamiento end-to-end con informacion visual de apoyo.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles y chino.
- Transcripcion asistida por diapositivas: aprovecha el contenido visual proyectado para mejorar la precision en terminos tecnicos y nombres propios.
- Procesamiento omni-modal (audio, imagen y texto) heredado del modelo base Qwen2.5-Omni-7B.
- Generacion de texto derivada del componente thinker del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de clases magistrales y seminarios: el modelo puede procesar el audio del ponente junto con las diapositivas proyectadas para generar actas o apuntes precisos, aprovechando el contexto visual para resolver terminos especializados.
- Generacion de subtitulos para charlas tecnicas: integrado en un pipeline de postproduccion, transcribe conferencias con vocabulario tecnico denso donde un ASR convencional fallaria en siglas y nombres de tecnologias.
- Accesibilidad de contenido academico: conversion de grabaciones de presentaciones en texto buscable para personas con discapacidad auditiva, con la ventaja de que las diapositivas aportan contexto que mejora la fidelidad.
- Archivado y busqueda de webinars corporativos: transcripcion masiva de sesiones grabadas para indexacion y busqueda interna, usando las diapositivas como senal adicional de desambiguacion.
- Investigacion en ASR multimodal: el modelo sirve como referencia reproducible para experimentos que evaluen el impacto de la informacion visual en la transcripcion, gracias a su benchmark asociado SlideASR-Bench.
- Evaluacion comparativa de sistemas ASR: util como baseline en estudios academicos que comparen ASR acustico puro frente a ASR asistido por diapositivas en ingles y chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 17,9 GB en safetensors, por lo que en precision completa se requiere una GPU con al menos 24-40 GB de VRAM; en cuantizacion a 8 bits podria reducirse a ~18-20 GB y a 4 bits a ~10-12 GB (estimaciones orientativas, no confirmadas en la informacion).
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia en precision completa; RTX 4090 (24 GB) viable en cuantizacion 8 bits.
- Cabe en GPU de consumo: probablemente en RTX 4090 o RTX 3090 con cuantizacion, aunque no se confirma soporte de cuantizacion en la informacion disponible.
- Opciones de despliegue: no disponible en la informacion proporcionada; al derivar de Qwen2.5-Omni-7B, cabria esperar compatibilidad con frameworks que soporten dicho modelo base, pero no se confirma.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VAPO-7B | no disponible (base 7B) | no disponible | Audio + imagen + texto | Apache 2.0 | Hugging Face |
| Qwen2.5-Omni-7B (base) | 7B | no disponible | Audio + imagen + texto | Apache 2.0 | Hugging Face |
| Whisper large-v3 | 1.55B | no disponible | Audio | MIT | Hugging Face / OpenAI |
| Qwen2-Audio-7B | 7B | no disponible | Audio + texto | Apache 2.0 | Hugging Face |

VAPO-7B se diferencia de los ASR puramente acusticos como Whisper por su capacidad de incorporar informacion visual de diapositivas, aunque no se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura linguistica limitada a ingles y chino; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- El modelo esta especializado en ASR con diapositivas; su rendimiento en transcripcion de audio sin material visual de apoyo no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos multimodales, especialmente en segmentos de audio con ruido o solapamiento de hablantes.
- Sesgos potenciales heredados de los datos de entrenamiento del modelo base y del dataset SlideASR-Bench, no documentados en la informacion disponible.
- No se han publicado resultados de benchmarks ni metricas de error (WER/CER) en la informacion disponible, lo que dificulta validar su calidad frente a alternativas.
- El numero de descargas (17) y la ausencia de likes sugieren una adopcion muy limitada; conviene tratar el modelo como experimental.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen2.5-Omni-7B.
- La model card es muy escueta y no detalla hiperparametros, datos de entrenamiento ni limitaciones conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RUIH/VAPO-7B
- Codigo y benchmark: https://github.com/isruihu/SlideASR-Bench
- Dataset: https://huggingface.co/datasets/RUIH/SlideASR-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
