# Sadanie/pellav3-audio-deepfake-detector

## Resumen

Pellav3-audio-deepfake-detector es un modelo de deteccion de audio sintetico (anti-spoofing) publicado por el usuario Sadanie en Hugging Face. Su proposito es clasificar muestras de audio como reales o generadas artificialmente, un problema creciente con la expansion de los sistemas de sintesis de voz (TTS) y de clonacion de voz basados en redes neuronales. El repositorio tiene 6,2 GB de peso, lo que sugiere un modelo de tamano medio-grande, probablemente basado en un encoder de audio preentrenado con una cabeza de clasificacion binaria.

El modelo esta etiquetado para el idioma ingles y su acceso esta restringido (gated): es necesario aceptar las condiciones de la licencia pella-community-license en Hugging Face antes de poder descargarlo. Acumula 9087 descargas y 9 likes, con creacion en noviembre de 2026 y ultima actualizacion en diciembre de 2026.

La informacion publica disponible es muy limitada: no se especifica la arquitectura concreta, el numero de parametros, la longitud de contexto ni los datos de entrenamiento. Esta ficha recoge unicamente los datos verificables del repositorio y marca explicitamente como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se ha confirmado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | pella-community-license (acceso restringido, requiere aceptacion) |
| Formato de pesos | no disponible (repo de 6,2 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en los metadatos del repositorio. Las etiquetas indican que se trata de un sistema de deteccion de deepfakes de audio y anti-spoofing, pero no se especifica si emplea un transformer sobre representaciones espectrograficas, un encoder convolucional, un modelo tipo wav2vec/HuBERT fine-tuneado o una combinacion. El tamano del repositorio (6,2 GB) es compatible con un encoder de audio de varios cientos de millones de parametros en precision completa, pero este dato es una inferencia y no una confirmacion.

Tampoco se detallan los datos de entrenamiento: numero de horas de audio, composicion del dataset (voces reales frente a sinteticas, algoritmos TTS cubiertos), ni si se aplicaron tecnicas de aumento de datos, entrenamiento adversarial o ajuste fino con RLHF/DPO. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Clasificacion binaria de audio: distingue entre muestras reales y generadas sinteticamente (deepfake).
- Deteccion de anti-spoofing: orientado a identificar intentos de suplantacion de voz.
- Procesamiento de audio en ingles: el modelo esta etiquetado exclusivamente para este idioma.
- No se ha documentado soporte de tool calling, function calling ni capacidades de agente.
- No se ha documentado modo de razonamiento extendido (thinking), vision ni audio de salida.
- No se ha documentado capacidad multilingue mas alla del ingles.

## Casos de uso

- Moderacion de contenido en plataformas de audio: integrado como clasificador previo a la publicacion de clips de voz, permite marcar posibles deepfakes para revision humana. Es adecuado por su especializacion en la tarea, aunque requiere validacion con datos propios.
- Verificacion de identidad en call centers: como capa adicional en sistemas de autenticacion por voz, el modelo puede señalar grabaciones sospechosas de ser sinteticas antes de conceder acceso.
- Analisis forense de medios: en flujos de verificacion periodistica, se puede usar para priorizar que audios requieren analisis manual detallado.
- Filtrado en datasets de entrenamiento: para limpiar corpus de audio y eliminar muestras generadas por TTS antes de reutilizarlos en el entrenamiento de otros modelos.
- Deteccion de fraude en banca telefonica: como señal complementaria en sistemas antifraude que analizan grabaciones de llamadas sospechosas.
- Investigacion en seguridad de modelos de voz: como baseline para evaluar la robustez de nuevos generadores TTS frente a detectores anti-spoofing.
- Monitorizacion de campanas de desinformacion: para rastrear la proliferacion de audios sinteticos en redes sociales y medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el tamano del repositorio (6,2 GB) sugiere que la inferencia en precision completa podria requerir del orden de 8-12 GB de VRAM, aunque es una estimacion no confirmada.
- GPU recomendadas: no disponible. Por tamano de repo, una GPU consumer de gama alta (RTX 3090, RTX 4090) o una A100/H100 serian opciones plausibles, pero sin datos oficiales.
- Compatibilidad con GPU consumer: probablemente si en GPUs con al menos 12-16 GB de VRAM, sujeto a confirmacion.
- Opciones de despliegue: no documentadas (no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de audio, el despliegue tipico seria via PyTorch/Transformers o un servidor de inferencia propio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable con alternativas concretas (parametros, contexto, rendimiento y licencia del modelo no estan publicados). Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar la licencia pella-community-license en Hugging Face antes de descargar los pesos.
- Licencia no estandar: las condiciones de uso comercial deben revisarse en el texto de la licencia; no se garantiza permiso para uso comercial sin consulta previa.
- Idioma limitado al ingles: no hay evidencia de soporte para otros idiomas.
- Riesgo de falsos positivos y negativos: al ser un detector, puede clasificar erroneamente audios reales como sinteticos (o viceversa), especialmente ante codecs, ruido o dominios no vistos en entrenamiento.
- Generalizacion desconocida: no se ha publicado informacion sobre que generadores TTS se usaron en entrenamiento, por lo que el rendimiento frente a modelos nuevos es incierto.
- Sin benchmarks publicados: no es posible evaluar su calidad frente a alternativas sin realizar una evaluacion propia.
- Sesgos: no documentados; podrian existir sesgos por acento, genero, edad o calidad de grabacion.
- No apto como unica prueba forense: cualquier decision de alto impacto debe combinarse con revision humana y otras señales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sadanie/pellav3-audio-deepfake-detector
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
