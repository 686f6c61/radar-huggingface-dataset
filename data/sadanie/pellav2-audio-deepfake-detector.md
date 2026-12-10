# Sadanie/pellav2-audio-deepfake-detector

## Resumen

Pella v2 Audio Deepfake Detector es un modelo de deteccion de audio sintetico (anti-spoofing) publicado por el usuario Sadanie en Hugging Face. Su funcion es clasificar una muestra de audio como genuina o generada artificialmente, un problema creciente con la expansion de voces clonadas mediante TTS neuronal y modelos de conversion de voz. El repositorio ocupa 2,3 GB, lo que sugiere pesos en precision alta (probablemente fp32) de un modelo de tamano medio, aunque la model card no detalla la arquitectura interna.

El modelo esta etiquetado para el idioma ingles y se distribuye bajo la licencia propietaria "pella-community-license", con acceso restringido: es necesario aceptar condiciones en Hugging Face antes de descargarlo. Acumula 2517 descargas y 2 likes desde su creacion el 28 de julio de 2026, con ultima actualizacion el 7 de diciembre de 2026. No se declara pipeline de Hugging Face, por lo que la integracion no es directa a traves de la API `pipeline()` y requiere cargar los pesos manualmente.

La relevancia del modelo reside en su caso de uso: la verificacion de autenticidad de audio en entornos donde el fraude por voz sintetica es un riesgo real (banca telefonica, verificacion de identidad, moderacion de contenido). No obstante, la informacion publica disponible es muy limitada y no permite validar tecnicamente su rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | pella-community-license (propietaria, acceso restringido) |
| Formato de pesos | no disponible (repo de 2,3 GB; probablemente safetensors o checkpoint PyTorch) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la informacion disponible. El tamano del repositorio (2,3 GB) es compatible con un codificador de audio de tamano medio o con un modelo basado en embeddings de hablante, pero no se confirma si emplea un transformer sobre características acusticas, un clasificador sobre embeddings preentrenados (por ejemplo, WavLM o ECAPA-TDNN) o una combinacion. Tampoco se detallan los datos de entrenamiento: numero de horas de audio, composicion del dataset (muestras reales frente a sinteticas), tipos de ataques cubiertos (TTS, voice conversion, clonacion zero-shot) ni si se aplicaron tecnicas de aumento de datos o entrenamiento adversarial.

No hay informacion sobre fases de ajuste fino supervisado, RLHF ni sobre innovaciones tecnicas como atencion lineal o decodificacion especulativa. Cualquier afirmacion al respecto seria especulativa y no se incluye.

## Capacidades

- Clasificacion binaria de audio: distingue entre voz genuina y voz generada artificialmente (deepfake).
- Deteccion de ataques de spoofing en ingles, segun la etiqueta de idioma del repositorio.
- Uso previsto como componente de un sistema anti-spoofing (contramedida) en pipelines de verificacion de hablante.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo de razonamiento (thinking), vision ni audio de entrada mas alla de la clasificacion.
- Capacidad multilingue: no disponible; solo se declara ingles.

## Casos de uso

- Verificacion de identidad en banca telefonica: el modelo se situa como segunda capa tras la autenticacion por voz, evaluando si el audio entrante es sintetico antes de autorizar operaciones sensibles.
- Moderacion de contenido en plataformas: analisis automatizado de audios subidos por usuarios para marcar posibles voces clonadas antes de su publicacion.
- Analisis forense de grabaciones: apoyo a peritos que necesitan un indicador preliminar de manipulacion en una muestra de audio, siempre con revision humana posterior.
- Proteccion de sistemas de autenticacion por voz: integracion como contramedida en un pipeline de reconocimiento de hablante para bloquear ataques de replay o de sintesis.
- Filtrado en centros de contacto: deteccion en tiempo casi real de llamadas generadas por bots de voz para enrutarlas a revision manual o rechazarlas.
- Investigacion en deteccion de deepfakes: uso como linea base o componente de comparacion en experimentos academicos sobre anti-spoofing, dado su caracter abierto (con condiciones) en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se dispone de metricas EER (equal error rate), accuracy ni comparaciones con contramedidas de referencia como AASIST o RawNet2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo de 2,3 GB sugiere que en fp32 cabria en GPUs con 8-12 GB de VRAM, pero es una estimacion no confirmada.
- GPU recomendadas: no disponibles. Por tamano de repositorio, una RTX 3090 o RTX 4090 seria suficiente en la mayoria de escenarios, pero no hay datos oficiales.
- Compatibilidad con GPU de consumo: probablemente si, dado el tamano del checkpoint, aunque no confirmado.
- Opciones de despliegue: al no declararse pipeline de Hugging Face, se requiere carga manual de pesos (PyTorch o safetensors). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que ademas estan orientados a modelos de lenguaje y no a clasificadores de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| Pella v2 Audio Deepfake Detector | Clasificador anti-spoofing | no disponible | no disponible | pella-community-license | Restringido |
| AASIST | Contramedida anti-spoofing | no disponible en esta ficha | no aplica | Codigo abierto (repositorio academico) | Abierto |
| RawNet2 | Contramedida anti-spoofing | no disponible en esta ficha | no aplica | Codigo abierto (repositorio academico) | Abierto |

No se dispone de datos de rendimiento del modelo Pella v2 que permitan una comparacion cuantitativa con AASIST o RawNet2. La comparativa se limita a caracteristicas de disponibilidad y licencia.

## Limitaciones y advertencias

- Informacion tecnica muy escasa: no se publican arquitectura, datos de entrenamiento ni metricas, lo que impide evaluar su fiabilidad antes de desplegarlo.
- Riesgo de falsos positivos y falsos negativos no cuantificado: sin EER publicado, no puede estimarse el umbral operativo adecuado.
- Cobertura limitada a ingles: no se declara soporte de otros idiomas, por lo que su uso en castellano no esta validado.
- Posible degradacion ante ataques no vistos: al desconocerse el dataset de entrenamiento, no puede garantizarse robustez frente a TTS o clonacion de voz recientes.
- Licencia propietaria "pella-community-license": es necesario revisar sus terminos antes de cualquier uso comercial; el acceso esta restringido y requiere aceptar condiciones en Hugging Face.
- Sin pipeline declarado: la integracion requiere trabajo de ingenieria adicional para cargar y preprocesar el audio.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si existe riesgo de clasificaciones erroneas confiadas; debe acompanarse siempre de revision humana en decisiones criticas.
- Fecha de creacion y actualizacion inusuales (2026): conviene verificar la procedencia y el mantenimiento del repositorio antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sadanie/pellav2-audio-deepfake-detector
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
