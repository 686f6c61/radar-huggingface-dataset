# wybxc/Irodori-TTS-v5-Small-GROTESQQQUE-LoRA

## Resumen

Irodori-TTS-v5-Small-GROTESQQQUE-LoRA es un conjunto de adaptadores LoRA (PEFT) sobre el modelo base de síntesis de voz Aratako/Irodori-TTS-v5-Small, publicado por el usuario wybxc. Proporciona cuatro voces en japones asociadas a personajes de la obra 《GROTESQQQUE》 (shion, ayame, kanna y momo), cada una con su propio adaptador, latentes de referencia y cinco presets de tono. El problema que resuelve es la clonacion y estilizacion de voz expresiva en japones para personajes concretos sin reentrenar el modelo base completo.

El repositorio ocupa 0,5 GB e incluye, ademas de los pesos LoRA en safetensors, un script de inferencia (`speak.py`) y ejemplos de audio WAV mono a 48 kHz. Es un proyecto no oficial de fans, por lo que las voces no cuentan con derechos adicionales sobre el material de origen ni sobre las interpretaciones de los actores de voz originales; el autor pide etiquetar el audio generado como sintetico.

Su relevancia es acotada pero util: demuestra un flujo practico de adaptacion ligera mediante LoRA sobre un modelo TTS open source japones, con control de estilo por preset y una interfaz de linea de comandos que automatiza la carga de caracteristicas de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA sobre Irodori-TTS v5 Small; pipeline text-to-speech) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (ja) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Aratako/Irodori-TTS-v5-Small |
| Libreria | PEFT |
| Tamano del repositorio | 0,5 GB |
| Frecuencia de muestreo de los ejemplos | 48 kHz, WAV mono |
| Codec de audio asociado | Semantic-DACVAE-Japanese-32dim (según la model card) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura del modelo base Irodori-TTS-v5-Small ni sobre la del adaptador LoRA. La model card indica unicamente que se trata de adaptadores PEFT (LoRA) sobre el modelo base Aratako/Irodori-TTS-v5-Small, con relacion `adapter`, y que cada carpeta de personaje incorpora un adaptador independiente, caracteristicas de referencia (latentes) y cinco presets de tono. El modelo base emplea un codec de audio denominado Semantic-DACVAE-Japanese-32dim, descargado bajo demanda en la primera inferencia.

El entrenamiento se realizo sobre el dataset wybxc/Irodori-TTS-v5-Small-GROTESQQQUE, tambien publicado por el autor. No se especifican el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de ajuste adicionales como RLHF o DPO. Los ejemplos del repositorio cubren dialectica conversacional, narracion, reacciones no verbales (risa, suspiro, llanto, carraspeo y sonidos de reflexion) y cinco estilos predefinidos: `daily`, `personal`, `excited`, `comfort` y `nonverbal`.

## Capacidades

- Sintesis de voz (text-to-speech) en japones para cuatro voces de personaje: shion, ayame, kanna y momo.
- Control de estilo mediante presets preentrenados (`daily`, `personal`, `excited`, `comfort`, `nonverbal`) y mediante un parametro `--style` con descripciones en japones.
- Generacion de reacciones no verbales cortas: risa, suspiro, llanto, aspiracion y sonidos de duda.
- Control de semilla (`--seed`) para variar la toma y control de duracion (`--duration-scale`) para ajustar el ritmo.
- Soporte opcional de etiquetas de estilo al inicio de la frase, que se pueden omitir con `--plain`.
- Capacidad multilingue: no disponible (solo japones segun la metadata).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modos de vision o audio de entrada: no disponible.

## Casos de uso

- Doblaje de personajes para proyectos de animacion o videojuegos independientes: cargando el adaptador del personaje correspondiente y usando el preset `personal`, se obtiene una voz consistente con su tono y estilo definidos en el dataset de entrenamiento.
- Prototipado rapido de escenas de audio drama: la CLI permite generar lineas de dialogo individuales con `speak.py "$voice" daily --text '...'`, lo que facilita iterar sobre el texto antes de producir una mezcla final.
- Generacion de reacciones cortas no verbales integradas en un flujo de audio: el preset `nonverbal` permite obtener risas, suspiros o llantos breves que pueden insertarse en una pista principal como interjecciones.
- Contenido para podcast o narracion de ficcion: el preset `personal` en el personaje shion esta etiquetado como narracion, lo que permite generar parrafos descriptivos en off con la voz de ese personaje.
- Investigacion sobre adaptacion ligera en TTS: el repositorio sirve como ejemplo reproducible de entrenamiento de LoRA sobre un modelo TTS japones, con dataset, script de inferencia y sumas SHA-256 para verificar integridad.
- Evaluacion comparativa de voces con una misma frase: el archivo `comparison.wav` y el esquema de carpetas por personaje permiten escuchar la misma locucion en las cuatro voces y entrenar criterios de seleccion automatizada.
- Prototipos de videojuego narrativo: la API de CLI y la carga automatica de latentes de referencia simplifican la integracion de las cuatro voces en un motor de dialogo que invoque el script por linea de comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,5 GB, pero no incluye los pesos del modelo base Irodori-TTS-v5-Small ni del codec Semantic-DACVAE-Japanese-32dim, que se descargan por separado en la primera ejecucion, por lo que el pico de memoria es mayor que el tamano del adaptador.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante el script `speak.py` del repositorio, en un entorno Python del proyecto Irodori-TTS v5. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no son habituales para modelos TTS.
- Modo offline: la model card indica que se puede apuntar `--base-dir` a una carpeta con `model.safetensors`, `tokenizer/` y `codec.pth` para evitar descargas en tiempo de ejecucion.
- Latencia y throughput: no disponible. La model card advierte que las reacciones cortas pueden variar entre ejecuciones y dispositivos.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| Irodori-TTS-v5-Small (base) | TTS | Japones | No disponible | No disponible | No disponible | Modelo base sobre el que se aplican los adaptadores LoRA |
| wybxc/Irodori-TTS-v5-Small-GROTESQQQUE-LoRA | LoRA TTS | Japones | No disponible | No disponible | No disponible | Cuatro voces de personaje con presets de estilo |
| Otras alternativas TTS multilingues | TTS | Variable | Variable | No disponible | Variable | No disponible en la informacion proporcionada |

No se dispone de datos comparativos de benchmarks ni de parametros para modelos de referencia como XTTS, StyleTTS2 o Bark en la informacion proporcionada, por lo que la comparativa se limita al modelo base y al adaptador.

## Limitaciones y advertencias

- Solo sintetiza en japones; no hay soporte documentado para castellano ni otras lenguas.
- El proyecto es no oficial y de fans: la model card advierte que esta publicacion no otorga derechos adicionales sobre el material de origen ni sobre las voces de los interpretes, y pide etiquetar el audio generado como sintetico para no confundirlo con grabaciones originales.
- Las reacciones no verbales y los textos muy cortos (llanto, suspiro, aspiracion) son sensibles al seed y pueden variar entre ejecuciones y dispositivos.
- Si la locucion final suena apretada, la model card recomienda `--duration-scale 1.2`; no se documentan mecanismos automaticos de ajuste de duracion.
- La licencia no esta declarada en la metadata, por lo que no se puede confirmar si se permite el uso comercial del adaptador ni del modelo base.
- Riesgo de alucinacion y sesgos: no disponible (no es un modelo de texto y no hay informacion al respecto).
- No se han publicado resultados de benchmarks objetivos sobre calidad de voz (MOS, WER) en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wybxc/Irodori-TTS-v5-Small-GROTESQQQUE-LoRA
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Codec de audio: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Dataset de entrenamiento: https://huggingface.co/datasets/wybxc/Irodori-TTS-v5-Small-GROTESQQQUE
- Repositorio del proyecto Irodori-TTS v5: https://github.com/Aratako/Irodori-TTS/tree/671c62b078acc6477662488d12da8e5814029e45
- Script de inferencia: https://huggingface.co/wybxc/Irodori-TTS-v5-Small-GROTESQQQUE-LoRA/blob/main/speak.py
- Sumas SHA-256: https://huggingface.co/wybxc/Irodori-TTS-v5-Small-GROTESQQQUE-LoRA/blob/main/SHA256SUMS
- Comparativa de voces: https://huggingface.co/wybxc/Irodori-TTS-v5-Small-GROTESQQQUE-LoRA/resolve/main/comparison.wav
