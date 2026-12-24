# Neurobrix/granite-speech-3.3-8b-nbx

## Resumen

Granite-speech-3.3-8b-nbx es una distribucion reempaquetada del modelo de voz de IBM `ibm-granite/granite-speech-3.3-8b`, publicada por Neurobrix para su ejecucion en local mediante el runtime neurobrix sobre Triton. El modelo original combina un codificador de audio con un decodificador de lenguaje de la familia Granite de 8.000 millones de parametros, orientado a reconocimiento automatico del habla (ASR) y tareas derivadas como transcripcion con formato y traduccion de voz.

El valor de esta variante concreta no esta en un reentrenamiento, sino en el empaquetado: los pesos se distribuyen en un formato propio de Neurobrix (~69,3 GB en el repositorio) optimizado para inferencia local con kernels Triton, lo que permite desplegar el modelo sin depender de infraestructura en la nube. La ficha se publica bajo licencia Apache 2.0 y el repositorio esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Es relevante ahora porque las alternativas de audio-LLM de 8B suelen requerir stacks pesados (PyTorch + CUDA + servidores dedicados); una build centrada en Triton y en ejecucion local reduce la friccion para entornos con GPU consumer y para integraciones on-premise con requisitos de privacidad de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-LLM (codificador de audio + decodificador de lenguaje tipo transformer); arquitectura interna del base no detallada en la informacion disponible |
| Parametros totales | Aproximadamente 8.000 millones (deducido del nombre del modelo base) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo ocupa 69,3 GB, compatible con pesos de alta precision y con cuantizaciones adicionales no listadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario neurobrix (runtime Triton); no se indica safetensors ni GGUF en la informacion disponible |

## Arquitectura y entrenamiento

La informacion disponible no describe en detalle la arquitectura interna de esta variante. Se sabe que deriva directamente de `ibm-granite/granite-speech-3.3-8b` mediante un finetune/empaquetado declarado en las etiquetas del repositorio (`base_model:finetune`), y que el pipeline declarado es `automatic-speech-recognition`. El modelo base de IBM combina un codificador de audio con un decodificador Granite de 8B, pero en esta ficha no se dispone de datos verificados sobre numero de capas, dimensiones, atencion, tokens de entrenamiento ni proceso de alineacion (RLHF/DPO).

La innovacion practica de esta build es el runtime: Neurobrix distribuye el modelo en su propio formato (`nbx`) y lo ejecuta sobre Triton, con la promesa de inferencia local. No se aportan datos sobre tecnicas adicionales como decodificacion especulativa, atencion lineal o cuantizacion propia. Tampoco se especifica el dataset de audio usado en el ajuste ni la composicion del corpus.

## Capacidades

- Reconocimiento automatico del habla (ASR) en audio, tarea principal declarada en el pipeline del repositorio.
- Generacion de texto asociada al decodificador de lenguaje del modelo base.
- Transcripcion de audio a texto en modo local, sin envio de datos a servicios externos.
- Posible soporte de tareas de voz derivadas del base (traduccion de voz, formato de transcripcion): no confirmado en la informacion disponible para esta variante.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio bidireccional): no disponibles; solo se confirma entrada de audio.

## Casos de uso

- Transcripcion on-premise de reuniones y llamadas: el modelo procesa audio localmente con un runtime Triton, lo que evita enviar grabaciones a APIs externas y encaja en entornos con requisitos de privacidad o RGPD.
- Subtitulado y actas de video en pipelines internos: integrado en un script que extrae el audio de un video y llama al runtime neurobrix para obtener texto, sin dependencia de la nube.
- Atencion al cliente con transcripcion de llamadas: el modelo convierte grabaciones de contacto en texto para analitica de calidad, siempre que se valide el rendimiento en el idioma de la operacion (no confirmado).
- Prototipado en estacion de trabajo con GPU consumer: al estar empaquetado para ejecucion local, permite a un investigador probar un audio-LLM de 8B en una sola maquina antes de decidir un despliegue mayor.
- Analitica de audio en entornos air-gapped: al no requerir servicios remotos, es apto para organizaciones con redes aisladas que necesitan indexar o buscar contenido hablado.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas para medir el rendimiento de Triton frente a vLLM o llama.cpp en cargas de ASR, dado que el base es publico y comparable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con ~69,3 GB de repo, los pesos en precision completa rondarian decenas de GB; para caber en GPU consumer seria necesario cuantizar, pero no se listan cuantizaciones soportadas por el runtime.
- GPU recomendadas: no especificadas. Por tamano del modelo base (8B), serian razonables A100/H100 para precision alta y RTX 4090/3090 con cuantizacion, pero es una estimacion no confirmada.
- Cabida en GPU consumer: no confirmada; depende de si el runtime neurobrix admite cuantizacion.
- Opciones de despliegue: runtime neurobrix sobre Triton (libreria `neurobrix`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Neurobrix/granite-speech-3.3-8b-nbx | ~8B (heredado del base) | No disponible | Apache 2.0 | Gated en HF, runtime neurobrix/Triton | Empaquetado local; sin benchmarks propios |
| ibm-granite/granite-speech-3.3-8b | ~8B | No disponible | Apache 2.0 | Publico en HF | Modelo base original, stack estandar |
| Otros audio-LLM de ~8B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparativa cuantitativa con alternativas no puede completarse con los datos suministrados; la unica diferencia verificable frente al base de IBM es el formato de pesos y el runtime de ejecucion.

## Limitaciones y advertencias

- Repositorio gated: es obligatorio aceptar condiciones en Hugging Face antes de la descarga, lo que puede bloquear automatizaciones de CI.
- Sin benchmarks publicados para esta variante: el rendimiento real en ASR (WER) no esta documentado; no debe asumirse que iguale al base sin medirlo.
- Idiomas no declarados: no se puede garantizar calidad en castellano ni en otros idiomas sin evaluacion previa.
- Formato de pesos propietario: la portabilidad a otros runtimes (vLLM, llama.cpp, TGI) no esta garantizada; dependencia del ecosistema neurobrix.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos adicionales del gating y del runtime propietario.
- Riesgo de alucinacion y errores de transcripcion inherente a modelos de voz-lenguaje; no hay datos sobre sesgos del modelo.
- No se confirma soporte de tool calling, agentes ni contexto largo; no apto para flujos agénticos sin validacion.
- El tamano del repositorio (69,3 GB) implica requisitos de almacenamiento y ancho de banda considerables para despliegues locales.

## Enlaces

- Hugging Face (variante Neurobrix): https://huggingface.co/Neurobrix/granite-speech-3.3-8b-nbx
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-speech-3.3-8b
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a esta variante.
