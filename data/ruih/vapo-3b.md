# RUIH/VAPO-3B

## Resumen

VAPO-3B es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el grupo RUIH, presentado en el articulo "VAPO: End-to-end Slide-Enhanced Speech Recognition with Omni-modal Large Language Models". Se trata de un ajuste fino (finetune) del modelo multimodal Qwen/Qwen2.5-Omni-3B, orientado especificamente a la transcripcion de presentaciones acompanadas de diapositivas, donde el modelo combina la senal de audio con el contenido visual de las slides para mejorar la precision de la transcripcion.

El modelo hereda la arquitectura omni-modal de Qwen2.5-Omni, capaz de procesar audio, vision y texto de forma conjunta, y la especializa en una tarea concreta: ASR asistido por diapositivas. Frente al ASR convencional, que solo dispone de audio, VAPO aprovecha el texto presente en las slides como contexto para desambiguar terminos tecnicos, nombres propios y vocabulario de dominio, lo que resulta especialmente util en entornos academicos y profesionales.

Es relevante por su enfoque end-to-end: en lugar de encadenar un sistema OCR con un ASR clasico, el modelo integra ambas senales en un unico paso mediante el LLM omni-modal. El repositorio incluye el benchmark asociado SlideASR-Bench. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino. El numero de descargas y likes es todavia bajo, lo que sugiere un modelo de reciente publicacion o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer omni-modal (Qwen2.5-Omni thinker), audio + vision + texto |
| Parametros totales | 3B (modelo base Qwen2.5-Omni-3B); el recuento safetensors del repo indica 1.258.496 tensores/entradas de pesos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en la informacion disponible) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

VAPO-3B parte de Qwen2.5-Omni-3B, un modelo omni-modal que integra un encoder de audio, un encoder de vision y un decoder de lenguaje (componente "thinker") en una unica arquitectura transformer. Sobre esta base, el ajuste fino especializa el modelo para la tarea de ASR asistido por diapositivas: el modelo recibe simultaneamente la pista de audio de la presentacion y las imagenes de las slides, y genera la transcripcion aprovechando el texto visible en las diapositivas como contexto.

El entrenamiento se apoya en el dataset y benchmark SlideASR-Bench, publicado por el mismo grupo, que contiene presentaciones con audio y slides alineadas. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni sobre el uso de RLHF o DPO. La innovacion principal es el planteamiento end-to-end slide-enhanced: fusionar modalidades en el propio LLM en lugar de concatenar etapas OCR y ASR.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles y chino.
- Transcripcion asistida por diapositivas: uso del contenido visual de las slides como contexto para mejorar la precision.
- Procesamiento multimodal conjunto de audio, vision y texto (heredado de Qwen2.5-Omni).
- Generacion de texto a partir de entradas multimodales.
- No se documenta en la informacion disponible soporte de tool calling, function calling ni modos de agente.
- No se documenta thinking mode, audio generation ni otras capacidades especiales mas alla del ASR multimodal.

## Casos de uso

- Transcripcion de clases y seminarios grabados: el modelo recibe el audio de la ponencia junto con las diapositivas proyectadas y genera una transcripcion que incorpora correctamente terminos tecnicos y nombres que aparecen escritos en las slides, reduciendo errores de reconocimiento en vocabulario especializado.
- Generacion de actas de reuniones con presentacion: en reuniones donde se comparte pantalla con slides, VAPO puede transcribir la intervencion apoyandose en el material visual para desambiguar acronimos y cifras.
- Subtitulado de charlas tecnicas: util para producir subtitulos en ingles o chino de conferencias donde el ponente sigue un deck, aprovechando el contexto visual para mejorar la fidelidad terminologica.
- Accesibilidad de contenido academico: transcripcion de material docente grabado con slides para generar apuntes o documentos de texto accesibles.
- Archivado y busqueda de presentaciones: convertir presentaciones audiovisuales en texto indexable, combinando audio y slides para una transcripcion mas precisa que un ASR puro.
- Investigacion en ASR multimodal: servir como linea base reproducible para experimentos de reconocimiento del habla asistido por contexto visual, dado que se publica junto al benchmark SlideASR-Bench.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente remite al articulo y al repositorio SlideASR-Bench, sin incluir cifras de WER ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 3B parametros; en precision completa (fp16/bf16) requiere aproximadamente 6-7 GB solo para pesos, mas el overhead de los encoders de audio y vision y del contexto. En cuantizacion de 8 bits se situaria en torno a 4 GB y en 4 bits alrededor de 2-3 GB, estimaciones orientativas no confirmadas en la informacion disponible.
- GPU recomendadas: para fp16, una GPU con 16 GB o mas (RTX 4090, A10, L4, A100). Para cuantizaciones bajas, GPU consumer con 8-12 GB podrian ser suficientes.
- Cabe en GPU consumer: previsiblemente si en modelos como RTX 3090, RTX 4090 o superiores, especialmente con cuantizacion; no confirmado en la informacion disponible.
- Opciones de despliegue: al ser un modelo basado en Qwen2.5-Omni, seria desplegable con frameworks compatibles con dicha familia (por ejemplo transformers y, potencialmente, vLLM/TGI si soportan la arquitectura omni). No se documenta soporte explicito de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VAPO-3B | 3B | no disponible | audio + vision + texto (ASR asistido por slides) | Apache 2.0 | Hugging Face |
| Qwen2.5-Omni-3B | 3B | no disponible en la informacion | audio + vision + texto | Apache 2.0 | Hugging Face |
| Whisper (large-v3) | ~1.5B | no aplica (ASR) | audio | MIT | Hugging Face / OpenAI |

VAPO-3B se distingue de Qwen2.5-Omni-3B por su especializacion en ASR slide-enhanced, y de sistemas ASR clasicos como Whisper por incorporar la senal visual de las diapositivas. No se dispone de datos numericos de rendimiento para una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo se declaran los idiomas ingles y chino; el rendimiento en otros idiomas no esta garantizado.
- El modelo esta especializado en ASR asistido por slides; su comportamiento en tareas generales de texto o vision puede degradarse respecto al modelo base.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de robustez.
- Riesgo de que el modelo "lea" contenido de las slides no pronunciado o de que mezcle informacion visual y auditiva de forma incorrecta; no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Omni-3B tiene sus propias condiciones que conviene verificar.
- El bajo numero de descargas (13) y la ausencia de likes sugieren escasa validacion por parte de la comunidad; conviene evaluar en el dominio propio antes de usar en produccion.
- No se documentan requisitos de contexto, cuantizaciones oficiales ni soporte de despliegue, lo que anade incertidumbre operativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RUIH/VAPO-3B
- Repositorio de codigo y benchmark: https://github.com/isruihu/SlideASR-Bench
- Dataset de benchmark: https://huggingface.co/datasets/RUIH/SlideASR-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
