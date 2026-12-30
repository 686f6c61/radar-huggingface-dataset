# omegaschwyz/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantización en formato GGUF del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario omegaschwyz a partir del trabajo de AtomicChat. Se trata de una variante "uncensored" obtenida mediante abliteración de la dirección de rechazo (refusal-direction), fusionando un adaptador de rango uno (LoRA) sobre los pesos cuantizados GSQ-RCO del modelo original.

El paquete ofrece seis builds GGUF distintos, todos ellos de gran tamaño (entre 222,88 GB y 303,70 GB), repartidos en siete shards cada uno, y cuantizados con esquemas IQ1_M, IQ2_XXS, IQ2_XS, Q2_K y Q3_K en la tabla Engram. El modelo está orientado a inferencia local con llama.cpp o Atomic Chat, e incluye también componentes opcionales como un proyector de visión y un modelo borrador (draft model) DSpark.

Su relevancia radica en que permite ejecutar una versión sin filtros de seguridad de un modelo de gran escala en hardware propio (o con offload a CPU), a costa de requisitos de memoria muy elevados y de un proceso de cuantización agresivo que puede degradar la calidad. La licencia declarada es MIT, la misma que el modelo base. No se dispone de información sobre la arquitectura interna, número de parámetros, longitud de contexto o idiomas soportados más allá de lo que refleja la model card. El recuento de parámetros aparece sin verificar y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (recuento sin verificar; no inferir de él) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ2_XXS, IQ2_XS, Q2_K, Q3_K, IQ4_NL (tabla Engram); builds IQ2_XXS-Engram-Q3_K, IQ1_M, IQ2_XS-Engram-Q2_K, IQ2_XXS, IQ2_XS, Q2_K-Fast |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards por build; safetensors no disponible en esta derivacion) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base DeepSeek-V4.1-Flash-1214, por lo que no se puede confirmar si se trata de un transformer denso, un Mixture of Experts o una arquitectura híbrida. Tampoco hay información sobre los datos de entrenamiento del modelo base, el número de tokens, la composición del dataset ni el uso de RLHF o DPO.

La derivación sí detalla el proceso de modificación: se fusionó un adaptador de rango uno (LoRA, `DeepSeek-V4.1-Flash-1214-Uncensored-LoRA.gguf`) sobre los pesos cuantizados GSQ-RCO de AtomicChat con un factor de escala de 2.0. Se aplicaron 82 de los 122 pares de tensores del adaptador en los 40 bloques del modelo, cubriendo 40 proyecciones `attn_output_b`, 40 proyecciones `ffn_down_shexp` y dos proyecciones `engram_kv`. La fusión se realizó en aritmética FP32 y las filas editadas se reconvirtieron a Q5_K. Los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales. Los shards 1–3 no se modificaron respecto al base; los shards 4–7 contienen las ediciones. La build incluye componentes opcionales: un proyector de visión y un modelo borrador DSpark, no incluidos en los tamaños indicados.

## Capacidades

- Generación de texto en formato GGUF, con inferencia mediante llama.cpp o Atomic Engine.
- Variante "uncensored": el modelo original se ha editado para eliminar la dirección de rechazo, lo que reduce el comportamiento de negativa ante ciertas peticiones.
- Capacidades multimodales parciales: la model card menciona un proyector de visión opcional para "text and images", aunque no se detallan funciones concretas de visión.
- Razonamiento de varios pasos y uso de etiquetas think, según se desprende de la existencia de un modelo borrador DSpark (sugiere decodificación especulativa en despliegues con Atomic Engine).
- El prompt de ejemplo (`--jinja`) indica soporte de plantillas de chat para turnos y tool calling, aunque no se especifica explícitamente.
- Idiomas: no disponible.

## Casos de uso

- Investigación sobre seguridad y jailbreaks: el modelo sirve para estudiar los efectos de la abliteración en la calidad de generación y en la supresión de rechazos, comparando contra el modelo base sin editar.
- Evaluación de cuantizaciones: los seis builds (de IQ1_M a Q2_K-Fast y con distintos esquemas en la tabla Engram) permiten medir la degradación de calidad frente al tamaño en disco en entornos controlados.
- Generación de texto local en servidores con mucha memoria: con `llama-server` y `-ngl 99` se puede desplegar en máquinas con varios aceleradores para tareas internas de generación creativa o brainstorming sin restricciones de contenido.
- Pruebas de pipeline con plantillas Jinja: el ejemplo con `--jinja` permite experimentar con formatos de conversación y turnos en procesos de integración continua.
- Generación de código y asistencia técnica offline: si el modelo base tiene esas capacidades, la variante GGUF permite integrarlas en herramientas locales sin enviar datos a la nube (no hay benchmarks que lo confirmen).
- Evaluación multimodal exploratoria: el proyector de visión opcional permite experimentar con entrada de imágenes en entornos locales, aunque la model card no detalla prestaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo informa de una prueba cualitativa de generación con la build IQ2_XXS en un A100 80 GB con offload a CPU (CUDA 13, Atomic Engine atomic-v0.1.66-r7): el modelo identificó correctamente París, pero respondió a un prompt inicial en ruso en inglés y presentó repeticiones. Las otras cinco builds no tienen pruebas de generación en esta revisión.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial. Los tamaños en disco de los builds son 222,88 GB (IQ2_XXS-Engram-Q3_K), 231,47 GB (IQ1_M), 246,09 GB (IQ2_XS-Engram-Q2_K), 248,99 GB (IQ2_XXS), 292,17 GB (IQ2_XS) y 303,70 GB (Q2_K-Fast), sin contar el proyector de visión ni el modelo borrador DSpark. No debe inferirse el tamaño de parámetros ni la VRAM a partir del recuento sin verificar.
- El único despliegue documentado usa un A100 80 GB con offload a CPU y bibliotecas de compatibilidad CUDA 13.
- No hay datos que permitan afirmar que quepa en GPU de consumo (RTX 4090, etc.); dado el tamaño de los ficheros, haría falta offload masivo o múltiples GPU.
- Opciones de despliegue: llama.cpp (`llama-server -m ... -ngl 99 --jinja -c 8192`), Atomic Chat y Atomic Engine (atomic-v0.1.66-r7, Maya DS4 1.2.16). Para las dos builds compactas con tablas Q2_K o Q3_K hay que usar llama.cpp; Maya DS4 de esa versión solo soporta tablas Engram IQ4_NL.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (omegaschwyz) | no disponible | no disponible | MIT | Hugging Face, 6 builds GGUF, 0 descargas / 0 likes en el momento de la ficha |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | MIT | Referenciado como base de los pesos en la model card |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | MIT | Versión anterior referenciada por el autor |

No se dispone de datos de rendimiento ni de especificaciones de arquitectura para comparar con cotas numéricas.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo puede degradar la coherencia: la única prueba documentada muestra repeticiones y cambio de idioma (respondió en inglés a un prompt en ruso).
- Las cuantizaciones agresivas (IQ1_M, IQ2_XXS, IQ2_XS, Q2_K) comprimen los pesos a 1–2 bits por parámetro, lo que puede reducir notablemente la calidad respecto al modelo original.
- No se debe recargar el LoRA standalone: las ediciones ya están fusionadas en los pesos; cargarlo de nuevo modifica también los expertos enrutados.
- Los checksums SHA-256 y los detalles de fusión están en el repositorio; conviene verificarlos antes de usar, dado el volumen de los ficheros.
- La model card no detalla sesgos, riesgos de alucinación, idiomas ni límites de contexto.
- La licencia es MIT (la misma que el modelo base), lo que permite uso comercial, pero los modelos "uncensored" pueden generar contenido inapropiado y requieren evaluación adicional antes de usarlos en producción.
- Tamaño de repo de 902,1 GB: descargar y almacenar los shards tiene un coste significativo de infraestructura.
- Las builds con tablas Engram Q2_K o Q3_K solo funcionales en llama.cpp en la versión de Maya DS4 indicada.

## Enlaces

- Hugging Face: https://huggingface.co/omegaschwyz/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos base GSQ-RCO de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Versión anterior 1017: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Guía de ejecución: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Sitio Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- GitHub atomic-engine (release v0.1.66-r7): https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- X (antes Twitter): https://x.com/atomic_chat_hq
- API: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
