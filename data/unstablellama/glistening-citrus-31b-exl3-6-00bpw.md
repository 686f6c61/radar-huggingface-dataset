# UnstableLlama/Glistening-Citrus-31B-exl3-6.00bpw

## Resumen

Glistening-Citrus-31B-exl3-6.00bpw es una cuantizacion de 6 bits por peso (bpw) del modelo Vortex5/Glistening-Citrus-31B, generada por el usuario UnstableLlama mediante exllamav3 y automatizada con la herramienta ezexl3. No se trata de un modelo entrenado desde cero, sino de una revision cuantizada del checkpoint original en bf16, pensada para reducir el espacio en disco y los requisitos de memoria durante la inferencia sin renunciar en exceso a la fidelidad respecto al modelo de referencia.

El modelo base Vortex5/Glistening-Citrus-31B se distribuye bajo licencia Apache 2.0 y esta etiquetado con la arquitectura gemma4 en los metadatos del Hub. El repositorio cuantizado ocupa 26,4 GB (24,52 GiB para la revision de 6.00bpw, frente a 58,25 GiB del bf16), lo que supone una reduccion de aproximadamente el 58 % del peso en disco. Los parametros de pesos completos reportados por el Hub son 13.162.655.980, un dato que no concuerda con el nombre comercial "31B" del modelo base y que conviene tratar con cautela.

La relevancia de esta ficha es practica: permite evaluar rapidamente si esta cuantizacion exl3 encaja en un despliegue concreto. Al ser una cuantizacion exl3, requiere el motor exllamav3 (y por tanto GPUs NVIDIA) y no es compatible con llama.cpp, Ollama ni vLLM. La model card no incluye informacion sobre capacidades, idiomas, contexto ni benchmarks, por lo que muchos campos de esta ficha quedan marcados como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta del Hub: gemma4) |
| Parametros totales | 13.162.655.980 segun metadatos del Hub; el nombre del modelo base indica 31B (dato no confirmado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exl3 a 6.00 bits por peso (unica revision publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato exl3, requiere exllamav3) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base mas alla de la etiqueta gemma4 en los metadatos del Hub, que sugiere una familia derivada de Gemma. No se detallan el numero de capas, la dimension oculta, el tipo de atencion ni si incorpora componentes MoE o hibridos. Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o similares.

Respecto a esta revision concreta, se trata de una cuantizacion de solo pesos (weight-only) realizada con exllamav3 y el pipeline ezexl3. La model card incluye graficas de divergencia KL media frente a bits por peso, perplejidad frente a bits por peso y distribuciones de divergencia KL por token, lo que permite al usuario evaluar la perdida de fidelidad de la cuantizacion a 6.00 bpw. No se publican los valores numericos de esas graficas en el texto de la model card.

## Capacidades

- No se documentan capacidades especificas del modelo base en la informacion disponible.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se confirma capacidad multilingue ni lista de idiomas.
- No se confirma modo de razonamiento extendido (thinking mode), vision ni audio.
- La unica capacidad verificable es la inferencia de texto generica heredada del modelo base, sujeta a lo que este soporte.

## Casos de uso

- Despliegue en una sola GPU de gran capacidad: la revision de 6.00bpw ocupa 24,52 GiB, por lo que cabe en GPUs como A100 40 GB, L40S 48 GB o H100, y permite servir el modelo con exllamav3 sin recurrir al bf16 de 58,25 GiB.
- Evaluacion comparativa de cuantizaciones: las graficas de KL y perplejidad incluidas permiten contrastar esta revision de 6.00bpw con otras cuantizaciones del mismo modelo base y elegir el punto de equilibrio entre calidad y memoria.
- Prototipado local en estaciones de trabajo con GPU consumer de gama alta: en tarjetas con 24 GB (RTX 3090, RTX 4090) el modelo no cabe completo a 6.00bpw, pero puede encajar con offloading parcial de capas en exllamav3, util para pruebas de calidad antes de escalar a produccion.
- Fine-tuning o destilacion sobre el modelo base: al ser una cuantizacion, no es el artefacto adecuado para reentrenar, pero sirve como referencia de inferencia para comparar la salida del modelo base original frente a la version cuantizada.
- Investigacion sobre robustez de cuantizacion: el repositorio publica histogramas de divergencia KL por token, utiles para estudiar como afecta la cuantizacion a 6 bpw a distintas regiones del vocabulario o del contexto.
- Servicio de inferencia de bajo coste en NVIDIA: al requerir exllamav3, encaja en entornos con GPUs NVIDIA y necesidad de reducir huella de memoria frente al bf16, por ejemplo en despliegues con varias instancias por nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye graficas de divergencia KL y perplejidad frente a bits por peso, sin valores numericos textuales, y no aporta resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24,5 GiB solo para los pesos a 6.00bpw; hay que anadir la cache KV y el overhead del motor exllamav3, por lo que en la practica se recomienda disponer de 32 GB o mas de VRAM.
- GPU recomendadas: A100 40 GB, A100 80 GB, H100 80 GB, L40S 48 GB. En RTX 4090 o RTX 3090 (24 GB) no cabe completo y requeriria offloading parcial.
- Cabe en GPU consumer: solo con offloading parcial en tarjetas de 24 GB; no cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: exclusivamente exllamav3 (formato exl3). No es compatible con llama.cpp, Ollama, vLLM ni TGI sin conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Glistening-Citrus-31B-exl3-6.00bpw | 13,16B segun Hub (nombre indica 31B) | no disponible | exl3 6.00 bpw | Apache 2.0 | exllamav3 |
| Vortex5/Glistening-Citrus-31B (bf16) | mismo modelo base | no disponible | bf16 (58,25 GiB) | Apache 2.0 | transformers, exllamav3 |
| Otras cuantizaciones exl3 del mismo base | mismo modelo base | no disponible | otros bpw | Apache 2.0 | exllamav3 |

No se dispone de informacion sobre modelos alternativos de la misma categoria con la que comparar parametros, contexto o rendimiento de forma fiable.

## Limitaciones y advertencias

- Al ser una cuantizacion a 6.00bpw, existe una perdida de fidelidad respecto al bf16 original; la magnitud debe evaluarse con las graficas de KL y perplejidad del repositorio, que no aportan valores numericos en el texto.
- La discrepancia entre el nombre "31B" y los 13.162.655.980 parametros reportados por el Hub es una senal de alarma: conviene verificar el modelo base antes de asumir tamano, contexto o capacidades.
- La model card no documenta idiomas, contexto, sesgos, riesgo de alucinacion ni comportamiento en produccion; no hay garantias declaradas por el autor de la cuantizacion.
- Requiere exllamav3, lo que limita el despliegue a GPUs NVIDIA y excluye stacks habituales como llama.cpp, Ollama o vLLM.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre la calidad de la cuantizacion.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia y los terminos del modelo base Vortex5/Glistening-Citrus-31B antes de uso comercial.
- El autor de la cuantizacion es un usuario individual (UnstableLlama), no el desarrollador del modelo base; la responsabilidad sobre el comportamiento del modelo recae en el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-6.00bpw
- Modelo base: https://huggingface.co/Vortex5/Glistening-Citrus-31B
- Motor exllamav3: https://github.com/turboderp-org/exllamav3
- Herramienta ezexl3: https://github.com/UnstableLlama/ezexl3
