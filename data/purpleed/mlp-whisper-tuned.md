# Purpleed/mlp-whisper-tuned

## Resumen

MLP tuned Whisper es un ajuste fino del modelo de reconocimiento automatico del habla (ASR) Whisper large-v3-turbo, publicado por el usuario Purpleed en Hugging Face. El ajuste se ha realizado mediante LoRA sobre las canciones del propio autor, empleando la funcionalidad "Train on my songs" de la aplicacion MLP, y posteriormente se han fusionado los pesos (merged) y se ha convertido el resultado para su uso con whisper.cpp.

El modelo no es un modelo de lenguaje generativo ni un asistente conversacional: es un modelo especializado en transcripcion de audio, concretamente orientado al dominio musical del autor del ajuste. Su relevancia es acotada y practica: sirve como ejemplo de pipeline de personalizacion de Whisper para un corpus concreto (canciones propias) y de integracion con el ecosistema whisper.cpp para inferencia local.

La informacion publicada es minima: la model card se limita a describir el proceso de ajuste, el formato de publicacion (con un fichero `current.json` que indica el modelo adoptado y un directorio `runs/` con las puntuaciones de cada ejecucion) y el proposito dentro de la aplicacion MLP. No se detallan hiperparametros, composicion del dataset, metricas numericas ni condiciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), variante large-v3-turbo |
| Parametros totales | no disponible (la variante turbo de Whisper large-v3 ronda los 809 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no confirmada en la ficha) |
| Tipos de cuantizacion | no disponible (formato convertido para whisper.cpp, que admite cuantizaciones, pero no se especifican) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | convertido para whisper.cpp (no se indica si se publican safetensors, GGUF u otro formato nativo) |

## Arquitectura y entrenamiento

La arquitectura de partida es Whisper large-v3-turbo, un transformer encoder-decoder disenado para reconocimiento automatico del habla y traduccion de voz. Sobre esta base se ha aplicado un ajuste fino con LoRA (Low-Rank Adaptation) sobre un corpus compuesto por las canciones del propio autor, segun el proceso "Train on my songs" de la aplicacion MLP. Posteriormente, los adaptadores LoRA se han fusionado con los pesos base (merged) y el modelo resultante se ha convertido para su ejecucion con whisper.cpp.

No se especifican en la informacion disponible el numero de tokens de audio empleados, la composicion exacta del dataset, la configuracion de LoRA (rango, alpha, capas objetivo), la tasa de aprendizaje ni si hubo etapas adicionales de alineacion o evaluacion humana. La model card indica que el fichero `current.json` nombra el modelo adoptado porque supero al original en canciones de test, y que el directorio `runs/` contiene las puntuaciones de cada ejecucion, pero no se publican esos valores numericos en la ficha.

## Capacidades

- Transcripcion de audio a texto (ASR) sobre la base de Whisper large-v3-turbo.
- Especializacion en el dominio musical del autor: el ajuste se ha realizado sobre canciones propias, por lo que se espera una mejora en la transcripcion de ese tipo de contenido frente al modelo original.
- Ejecucion local mediante whisper.cpp, lo que permite inferencia en CPU y GPU sin dependencias de servicios en la nube.
- Integracion con la aplicacion MLP: la app descarga el modelo indicado en `current.json`.
- Soporte multilingue: no confirmado en la informacion disponible (Whisper base es multilingue, pero no se detalla el alcance tras el ajuste).
- Tool calling, function calling, agentes y razonamiento multi-paso: no aplica, es un modelo ASR.
- Modo thinking, vision o audio generativo: no aplica.

## Casos de uso

- Transcripcion de canciones propias: el modelo se ha ajustado especificamente sobre el catalogo del autor, por lo que es adecuado para generar letras sincronizadas o transcripciones de sus propias grabaciones con mayor fidelidad que el Whisper original en ese dominio.
- Generacion de subtitulos para videos musicales: al estar especializado en el estilo y la voz del autor, puede producir subtitulos mas precisos para contenido audiovisual propio.
- Archivado y busqueda de letras: transcripcion por lotes de un catalogo musical para indexar letras y permitir busquedas textuales sobre la discografia.
- Prototipado de pipelines ASR locales: sirve como ejemplo de flujo completo (ajuste LoRA, merge, conversion a whisper.cpp) para equipos que quieran personalizar Whisper con su propio corpus.
- Evaluacion comparativa de ajustes: el esquema de `current.json` y `runs/` permite reproducir la seleccion del mejor modelo segun metricas sobre canciones de test, util como plantilla de evaluacion.
- Integracion en aplicaciones de escritorio o moviles: al estar convertido para whisper.cpp, puede embeberse en apps que requieran transcripcion offline sin enviar audio a terceros.
- Investigacion sobre ASR musical: punto de partida para estudiar como el ajuste fino con LoRA afecta a la transcripcion de voz cantada frente a voz hablada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo adoptado supero al original en canciones de test y que las puntuaciones por ejecucion estan en `runs/`, pero no se incluyen los valores numericos ni las metricas empleadas (WER, CER u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general de la familia Whisper large-v3-turbo, la inferencia en precision completa requiere del orden de varios GB de VRAM, y las versiones cuantizadas para whisper.cpp reducen notablemente ese requisito, pero no se confirman cifras para este ajuste concreto.
- GPU recomendadas: no disponible. Para whisper.cpp se suele emplear aceleracion por GPU cuando esta disponible, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada. El formato whisper.cpp esta pensado para funcionar en hardware modesto, incluido CPU, pero no se detallan requisitos minimos.
- Opciones de despliegue: whisper.cpp es la via indicada por el autor; la aplicacion MLP descarga el modelo desde `current.json`. No se mencionan vLLM, TGI, Ollama ni llama.cpp (este ultimo no aplica a Whisper).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLP tuned Whisper (este modelo) | no disponible | no disponible | supera al original en canciones de test del autor, sin cifras publicadas | no disponible | Hugging Face, repo de 1.6 GB |
| Whisper large-v3-turbo (original) | no disponible en esta ficha | no disponible | referencia base del ajuste | licencia de OpenAI (no confirmada aqui) | ampliamente disponible |
| Whisper large-v3 | no disponible en esta ficha | no disponible | mayor que turbo en calidad, menor velocidad | licencia de OpenAI (no confirmada aqui) | ampliamente disponible |
| Otros ajustes de Whisper para musica | no disponible | no disponible | no disponible | variable | variable |

La comparacion cuantitativa no es posible con la informacion disponible: no se publican metricas del ajuste ni se detallan las condiciones de evaluacion frente a los modelos base.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste se ha realizado sobre las canciones del autor, por lo que el rendimiento fuera de ese corpus (voz hablada, otros generos musicales, otros idiomas) puede degradarse respecto al Whisper original.
- Riesgo de sobreajuste: al entrenar con LoRA sobre un conjunto pequeno y especifico, el modelo puede perder generalidad en tareas ASR estandar.
- Sin datos de evaluacion publicos: no se publican WER, CER ni tamanos de test, lo que impide verificar la mejora declarada de forma independiente.
- Licencia no especificada: no se indica la licencia del ajuste ni las condiciones heredadas de Whisper, lo que impide confirmar el uso comercial.
- Idiomas no confirmados: no se detalla el soporte multilingue tras el ajuste.
- Alucinacion en ASR: como cualquier modelo Whisper, puede generar texto plausible en segmentos de silencio, ruido o musica instrumental, especialmente en pasajes con voz cantada poco clara.
- Formato orientado a whisper.cpp: el uso con otros frameworks (transformers, faster-whisper) puede requerir conversion adicional no documentada.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion externa.
- Fecha de creacion futura en los metadatos (2026-12-06): conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Purpleed/mlp-whisper-tuned
- whisper.cpp (framework de inferencia indicado por el autor): https://github.com/ggerganov/whisper.cpp
- Whisper (repositorio original de OpenAI): https://github.com/openai/whisper
- Aplicacion MLP ("Train on my songs"): no disponible en la informacion proporcionada
- Paper de Whisper: no disponible en la informacion proporcionada
- Demos o blogs adicionales: no disponible en la informacion proporcionada
