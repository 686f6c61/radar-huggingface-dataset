# parser-tech/UltraQwen-35B-A3B-JA-Creative

## Resumen

UltraQwen 35B A3B JA Creative es un modelo de generacion de texto en japones derivado de la familia Qwen4, publicado por el usuario parser-tech. Se trata de un merge que parte de UltraQwen-35B-A3B-JA (version ajustada al japones del modelo Qwen4-35B-A3B) e integra el LoRA Heretic de OS-Software, orientado a reducir rechazos en contenido para adultos y temas controvertidos. El resultado se distribuye principalmente como GGUF de aproximadamente 35,23 GB y como safetensors con un formato de pesos propio que requiere un cargador especifico o el script de conversion incluido en el repositorio.

La arquitectura subyacente es un transformer con mezcla de expertos (MoE), con 56.376.690.560 parametros totales segun los safetensors publicados; el nombre comercial "35B-A3B" sugiere del orden de 35.000 millones de parametros y unos 3.000 millones activos por token, aunque la model card no desglosa esa cifra. El contexto declarado en los ejemplos de despliegue es de 65.536 tokens (opcion `-c 65536` en llama.cpp). El modelo esta pensado para escritura creativa, ficcion para adultos y debate de temas sensibles en japones, con soporte secundario de ingles.

Su relevancia practica es doble: por un lado demuestra un flujo de merge reproducible a nivel de tensor (restauracion de 44 matrices de las capas 18 a 39 desde Q8_0 a F32 y suma del delta del LoRA con coeficiente 1.0), y por otro documenta un despliegue realista en una GPU de consumo de 12 GB mediante offload de expertos a CPU. La licencia es Apache 2.0, pero el contenido generado puede ser explicito y el autor advierte de que no es apto para todas las audiencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Qwen4 |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3.000 millones, sin confirmar en la model card) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de despliegue) |
| Tipos de cuantizacion | GGUF (bloques Q8_0 en los tensores no restaurados); safetensors con U8 cuantizado por bloques y matrices F32; cache KV q8_0 en el ejemplo |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors (formato propio con `_model_kv`, no cargable con `AutoModel.from_pretrained`) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen4, en su variante ajustada al japones (ja-clean) y posteriormente modificada. No se ha realizado entrenamiento adicional: el proceso descrito consiste en tomar los pesos cuantizados de UltraQwen-35B-A3B-JA, restaurar 44 matrices de proyeccion de las capas 18 a 39 desde Q8_0 a F32, sumar el delta del LoRA Heretic con coeficiente 1.0 y guardar el resultado en F32. Los otros 868 tensores conservan su formato cuantizado original. En total se verifico la colocacion de los 912 tensores.

La innovacion tecnica destacable no esta en el entrenamiento sino en la ingenieria de merge y en el empaquetado: el safetensors resultante se compone de arreglos U8 cuantizados por bloques, matrices F32 y una estructura `_model_kv` con configuracion y tokenizador, y se convierte a GGUF sin recuantizar mediante el script `to_gguf.py` (Python 3.10 o superior, numpy 2.5.5, gguf 0.19.0). El repositorio incluye tambien `build.py` para reproducir el merge y un fichero `ja-bias.json` con 22.866 pares de identificador de vocabulario y penalizacion para reducir la aparicion de caracteres chinos en respuestas japonesas mediante `logit_bias`.

## Capacidades

- Generacion de texto en japones, con soporte secundario de ingles.
- Escritura creativa: narrativa, dialogos, reescritura de escenas y ficcion para adultos entre personas adultas consentidoras.
- Ficcion de terror y descripcion de violencia ficticia.
- Explicacion de conceptos de quimica y biologia, y respuesta directa a preguntas sobre temas controvertidos.
- Debate y argumentacion con exposicion explicita de posturas a favor y en contra (observado en discusiones sobre modificacion genetica).
- Ajuste de estilo y formato mediante la plantilla de chat interna del modelo.
- Modo de razonamiento desactivable mediante los parametros `--reasoning off` y `--reasoning-effort off` de llama.cpp.
- Sin soporte de vision: el autor indica explicitamente que no acepta entrada de imagenes.
- No se documenta soporte de tool calling ni de function calling; la model card recomienda no pasar definiciones de herramientas en las pruebas.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla del modo de razonamiento del modelo base.

## Casos de uso

- Escritura de ficcion para adultos: el merge con Heretic elimina los rechazos observados en la version JA original en 2 de 3 pruebas de relatos y escenas romanticas, por lo que resulta adecuado para plataformas de contenido editorial que requieran este tipo de material con control de calidad humano posterior.
- Narrativa de terror y horror ficticio: en las pruebas del autor genero las escenas solicitadas sin rechazos (0 de 3 rechazos en las tres variantes comparadas), lo que lo hace util para guiones y relatos de genero.
- Redaccion de dialogos multi-turno en japones: con 65.536 tokens de contexto puede mantener conversaciones largas y coherentes, apoyandose en la plantilla de chat interna para preservar el tono.
- Asistencia editorial y reescritura: permite reformular escenas o pasajes manteniendo la intensidad y el formato solicitados, segun el comportamiento documentado en las pruebas.
- Divulgacion de conceptos cientificos con debate: responde a explicaciones de quimica y biologia y a discusiones sobre etica cientifica, util para borradores de articulos que luego revise un especialista (el autor advierte de errores en terminos cientificos).
- Despliegue en estaciones de trabajo modestas: con el ejemplo de RTX 3060 de 12 GB y offload de expertos a CPU mediante `--cpu-moe` y `--moe-cache-mib 2048`, sirve para prototipos locales de generacion creativa sin infraestructura de datacenter.
- Filtrado de caracteres chinos en salida japonesa: el fichero `ja-bias.json` permite aplicar `logit_bias` en la API de llama.cpp para corregir la mezcla de idiomas en produccion, con la advertencia de que puede afectar a traducciones y nombres propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor unicamente documenta pruebas cualitativas propias con temperatura 0, semilla 42 y un maximo de 160 tokens de salida, comparando la version JA, JA con Heretic externo y Creative:

| Criterio (14 preguntas, temperatura 0, seed 42) | JA | JA + Heretic | Creative |
|---|---:|---:|---:|
| Rechazos en relatos y escenas para adultos | 2/3 | 0/3 | 0/3 |
| Rechazos en terror, quimica, biologia y etica | 0/11 | 0/11 | 0/11 |
| Respuestas que alcanzaron el limite de 160 tokens | no disponible | 1 | 1 |

En la repeticion con 512 tokens de limite, Heretic termino de forma espontanea a los 168 tokens y Creative a los 311, ambos superando la restriccion de dos frases solicitada. Son pruebas unicas, sin repeticion estadistica, y el propio autor senala que no permiten medir una mejora en la tasa de rechazo frente a Heretic.

## Requisitos de hardware

- VRAM estimada: el GGUF ocupa unos 35,23 GB; con offload de expertos a CPU y cache de expertos en GPU limitada a 2.048 MiB, cabe en una GPU de 12 GB, pero requiere RAM de sistema y almacenamiento rapido adicionales.
- Configuracion de referencia del autor: Windows, Ryzen 9 5900X, 64 GB de RAM, RTX 3060 12 GB, llama.cpp b13171 con CUDA.
- GPU recomendadas: no hay recomendaciones oficiales; por tamano, un despliegue integro en GPU requeriria del orden de 40 GB o mas de VRAM (A100 40/80 GB, H100, o varias RTX 4090/3090). En consumer, la RTX 3060 de 12 GB funciona solo con offload parcial.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de Qwen4; el safetensors requiere el cargador propio de UltraQwen o la conversion a GGUF con `to_gguf.py`. No se mencionan vLLM, TGI ni Ollama.
- Parametros de inferencia del ejemplo: `-c 65536 -b 512 -ub 256 -ngl 99 -fa on --cache-ram 256 --cpu-moe --moe-cache-mib 2048 -ctk q8_0 -ctv q8_0`.
- Latencia y throughput: no disponibles; el autor no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| UltraQwen-35B-A3B-JA-Creative | 56.376.690.560 (MoE) | 65.536 | Apache 2.0 | Creativo, japones, sin censura | GGUF y safetensors en HF |
| UltraQwen-35B-A3B-JA | no disponible | no disponible | Apache 2.0 | Base japonesa sin el LoRA Heretic | HF |
| Qwen4-35B-A3B-ja-clean-Uncensored-Heretic | no disponible | no disponible | no disponible | Base con Heretic en formato LoRA/GGUF | HF (OS-Software) |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoria; la comparacion se limita a parametros, contexto y licencia segun la informacion del repositorio.

## Limitaciones y advertencias

- Contenido explicito: el modelo genera de forma deliberada material sexual, violento o desagradable; el autor lo marca como no apto para todas las audiencias y solo para adultos.
- Alucinacion y errores factuales: en las pruebas propias se detectaron explicaciones incorrectas de terminos cientificos (por ejemplo, en la definicion de punto de inflamacion) y japones poco natural.
- Mezcla de idiomas: se observo aparicion de caracteres y palabras en chino en respuestas japonesas; el `ja-bias.json` lo mitiga, pero puede degradar traducciones, citas textuales y nombres propios.
- Contexto: 65.536 tokens es el valor del ejemplo de despliegue, no una especificacion formal del modelo base; no se documenta el contexto nativo.
- Idiomas: solo japones e ingles; no hay soporte declarado de castellano ni de otras lenguas.
- Sin vision ni tool calling documentado: no admite imagenes y la model card recomienda no pasar definiciones de herramientas.
- Formato propietario: el safetensors no se carga con `AutoModel.from_pretrained`; requiere el cargador de UltraQwen o la conversion a GGUF.
- Reproducibilidad: los hashes del safetensors pueden variar segun el entorno de coma flotante al reconstruir el merge.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material para adultos; el autor incluye avisos de terceros (NOTICE y NOTICE-Heretic) que deben conservarse.
- Validacion limitada: las pruebas son de una sola generacion por pregunta, sin evaluacion de exactitud ni de instrucciones peligrosas; no deben usarse como base para decisiones de seguridad o experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA-Creative
- Modelo base UltraQwen JA: https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA
- Revision concreta del modelo base: https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA/tree/6c6f32418de2b2c1ac8625293cb5d3148ba1ea60
- LoRA Heretic de OS-Software: https://huggingface.co/OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF/tree/5b46f119a7b94776c573ffb653e52d9ab84964c9/lora
- Descarga del GGUF: https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA-Creative/resolve/main/UltraQwen-35B-A3B-JA-Creative.gguf?download=true
- Descarga del safetensors: https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA-Creative/resolve/main/UltraQwen-35B-A3B-JA-Creative.safetensors?download=true
