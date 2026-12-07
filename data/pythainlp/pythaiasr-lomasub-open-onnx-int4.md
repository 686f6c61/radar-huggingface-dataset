# pythainlp/pythaiasr-lomasub-open-onnx-int4

## Resumen

pythaiasr-lomasub-open-onnx-int4 es una version cuantizada a INT4 y exportada a ONNX del modelo de reconocimiento automatico del habla (ASR) lomasub/lomasub-open, publicada por el equipo de PyThaiNLP. El modelo esta especializado en transcripcion de audio en tailandes (codigo de idioma `th`) y deriva de la familia Whisper, segun indican las etiquetas del repositorio. Su proposito es ofrecer una variante ligera y desplegable en entornos con recursos limitados, manteniendo el pipeline `automatic-speech-recognition` de Hugging Face.

El repositorio ocupa aproximadamente 0,3 GB, lo que refleja el efecto de la cuantizacion INT4 sobre los pesos originales. Esta orientado a inferencia en CPU o en GPUs modestas mediante runtimes ONNX, y se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en productos comerciales. La model card publicada es minima: solo declara licencia, idioma y modelo base, sin detallar arquitectura, datos de entrenamiento ni resultados de evaluacion.

Por su naturaleza derivada, la ficha se apoya en lo que se puede inferir de las etiquetas y del modelo base, marcando explicitamente como "no disponible" cualquier dato que el autor no haya publicado. Es relevante ahora porque cubre el nicho del ASR tailandes con un artefacto ONNX cuantizado listo para produccion, aunque su madurez y validacion son limitadas al no existir benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), segun etiquetas; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper trabaja con ventanas de audio de 30 s; el autor no lo especifica) |
| Tipos de cuantizacion | INT4 (unica variante publicada en este repo) |
| Idiomas soportados | Tailandes (`th`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizado INT4) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento. Las etiquetas del repositorio indican que se trata de un modelo Whisper (`whisper`), lo que implica una arquitectura transformer encoder-decoder con atencion completa y procesamiento de audio en ventanas de 30 segundos, pero el autor no publica el tamano concreto (tiny, base, small, medium o large), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de ajuste fino supervisado o preferencias.

El artefacto es una conversion del modelo base lomasub/lomasub-open a formato ONNX con cuantizacion INT4, presumiblemente orientada a reducir el peso y acelerar la inferencia en CPU y edge. No se documentan innovaciones tecnicas adicionales, ni decodificacion especulativa, ni mecanismos de atencion lineal. Tampoco se especifica la herramienta de exportacion ni el calibrado de la cuantizacion, datos que serian relevantes para valorar la perdida de precision respecto al modelo original.

## Capacidades

- Reconocimiento automatico del habla en tailandes: transcripcion de audio a texto.
- Procesamiento de audio en ventanas de 30 segundos, propio de la familia Whisper, con posible segmentacion para audios mas largos mediante pipelines externos.
- Inferencia en formato ONNX, apta para runtimes como ONNX Runtime en CPU, GPU y entornos edge.
- Cuantizacion INT4 que reduce el tamano del artefacto a unos 0,3 GB, facilitando el despliegue en dispositivos con memoria limitada.
- No se documentan capacidades de traduccion, diarizacion, tool calling, agentes ni modos de razonamiento extendido.
- Capacidad multilingue limitada al tailandes segun la etiqueta de idioma; no se confirma soporte de otros idiomas.

## Casos de uso

- Transcripcion de reuniones y entrevistas en tailandes: el modelo convierte grabaciones de audio en texto para actas o busquedas posteriores, aprovechando su ventana de 30 segundos y la segmentacion externa para audios largos.
- Subtitulado automatico de contenido audiovisual tailandes: integrado en un pipeline que fragmenta el audio y alinea las transcripciones con marcas de tiempo, permite generar subtitulos para videos y podcasts.
- Atencion al cliente por voz: transcripcion de llamadas o mensajes de voz en centros de contacto tailandeses para su analisis, clasificacion y registro en CRM.
- Busqueda y analitica sobre archivos de audio: conversion de grandes volumenes de grabaciones a texto indexable, con la ventaja del bajo peso del modelo para procesamiento por lotes en CPU.
- Despliegue en dispositivos edge o sin GPU: al ser ONNX INT4 de 0,3 GB, puede ejecutarse en mini-PC, Raspberry Pi o navegador mediante ONNX Runtime Web para dictado o notas de voz.
- Accesibilidad: generacion de transcripciones en tiempo real o diferido para personas con discapacidad auditiva en aplicaciones y servicios en tailandes.
- Prototipado rapido en investigacion de PLN tailandes: el equipo de PyThaiNLP lo publica como pieza del ecosistema, util para experimentar con ASR sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con un artefacto de 0,3 GB en INT4, la huella de pesos es inferior a 1 GB, por lo que cabria en GPUs con 2-4 GB de memoria, aunque el autor no lo confirma.
- GPU recomendadas: no disponibles; por el perfil del modelo, GPUs consumer como GTX 1650, RTX 3050 o superiores serian suficientes si se usa ONNX Runtime con ejecucion en GPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM; tambien en CPU.
- Opciones de despliegue: ONNX Runtime (principal), y potencialmente wrappers sobre ONNX como Olive u otros runners compatibles; no se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| pythaiasr-lomasub-open-onnx-int4 | no disponible | no disponible | th | Apache 2.0 | ONNX INT4 | Version cuantizada del base lomasub-open |
| lomasub/lomasub-open | no disponible | no disponible | th | no disponible | no disponible | Modelo base del que deriva esta version |
| Whisper original (OpenAI) | 39M-1.55B segun variante | ventanas de 30 s | multilingue | MIT | PyTorch, ONNX, GGUF | Referencia de la familia; soporte de tailandes entre otros idiomas |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a parametros declarados y disponibilidad.

## Limitaciones y advertencias

- La model card es practicamente vacia: no documenta arquitectura, tamano, datos de entrenamiento ni evaluacion, lo que dificulta validar su calidad antes de usarlo en produccion.
- El modelo esta restringido al tailandes; no se garantiza un comportamiento correcto en otros idiomas.
- La cuantizacion INT4 puede degradar la precision de transcripcion respecto al modelo original; no se publica ninguna comparacion entre ambos.
- Riesgo de alucinacion y errores en audio con ruido, acentos marcados, solapamiento de hablantes o vocabulario tecnico, habitual en modelos ASR; no hay evaluacion publicada que lo cuantifique.
- Sin benchmarks no es posible conocer la tasa de error de palabras (WER) ni comparar con alternativas como Whisper original o modelos ASR especificos para tailandes.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base lomasub/lomasub-open, cuya licencia no se declara en la informacion disponible.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.
- No se documentan sesgos conocidos; al ser un modelo de ASR, puede heredar sesgos de los datos de entrenamiento del modelo base, no publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pythainlp/pythaiasr-lomasub-open-onnx-int4
- Modelo base: https://huggingface.co/lomasub/lomasub-open
- Organizacion PyThaiNLP en Hugging Face: https://huggingface.co/pythainlp
- Repositorio de PyThaiNLP en GitHub: https://github.com/PyThaiNLP/pythainlp
- Whisper (OpenAI), referencia de la familia: https://github.com/openai/whisper
