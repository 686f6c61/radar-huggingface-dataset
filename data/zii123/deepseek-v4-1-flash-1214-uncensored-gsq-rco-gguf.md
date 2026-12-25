# zii123/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen
DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantizacion en formato GGUF del modelo DeepSeek-V4.1-Flash-1214 (deepseek-ai), redistribuida por el usuario zii123 y construida por AtomicChat. El paquete aplica una edicion de tipo "abliteration" (eliminacion de la direccion de rechazo, RCO, y cuantizacion GSQ) sobre los pesos base para reducir las negativas del modelo a peticiones filtradas, manteniendo la licencia MIT.

El repositorio incluye seis builds completos en shards de siete ficheros, con tamanos que van de 222,88 GB (IQ2_XXS con tabla Engram Q3_K) a 303,70 GB (Q2_K-Fast con tabla Engram IQ4_NL). La edicion se ha integrado mediante la fusion de un adaptador de rango uno (LoRAGGUF) a escala 2.0, aplicado a 82 de los 122 pares de tensores en los 40 bloques del modelo (40 `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`), con aritmetica FP32 y reconversion de las filas editadas a Q5_K.

La relevancia actual es limitada y de nicho: el repo tiene 0 descargas y 0 likes, se publico el 25 de diciembre de 2026 y el propio autor documenta que solo una de las seis builds (IQ2_XXS) ha sido probada en generacion de texto, con resultados parciales (identifico correctamente Paris pero respondio en ingles a un prompt inicial en ruso y se repitio). No hay datos de arquitectura, parametros, contexto ni idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los pesos derivan de deepseek-ai/DeepSeek-V4.1-Flash-1214; la model card no detalla la arquitectura) |
| Parametros totales | no disponible (la model card advierte que el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 8192`, pero no es la longitud maxima del modelo) |
| Tipos de cuantizacion | GGUF: IQ2_XXS (tabla Engram Q3_K o IQ4_NL), IQ1_M (Engram IQ4_NL), IQ2_XS (Engram Q2_K o IQ4_NL), Q2_K-Fast (Engram IQ4_NL); filas editadas reconvertidas a Q5_K |
| Idiomas soportados | no disponible (en la prueba de generacion, el modelo respondio en ingles a un prompt en ruso) |
| Licencia | MIT (la misma que el modelo base) |
| Formato de pesos | GGUF, dividido en 7 shards por build; incluye LoRA GGUF opcional (`lora/DeepSeek-V4.1-Flash-1214-Uncensored-LoRA.gguf`) y fichero `SHA256SUMS` |

## Arquitectura y entrenamiento
No se dispone de informacion sobre la arquitectura del modelo base DeepSeek-V4.1-Flash-1214 en la documentacion proporcionada: no se indican tipo de transformer, mecanismos de atencion, numero de capas, dimensiones ni datos de entrenamiento (tokens, composicion del dataset, RLHF, DPO). La model card solo menciona elementos estructurales derivados de los tensores: 40 bloques, proyecciones `attn_output_b`, `ffn_down_shexp`, `engram_kv` y tensores de expertos enrutados, lo que sugiere un modelo MoE con modulos Engram, pero no se confirma ni se cuantifica.

La innovacion tecnica documentada es el proceso de fusion de pesos: se aplica un adaptador de rango uno a escala 2.0 sobre 82 de los 122 pares de tensores del adaptador, en los 40 bloques, usando aritmetica FP32 y reconvirtiendo las filas editadas a Q5_K, mientras que los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales. Los shards 1 a 3 son identicos a la base; los shards 4 a 7 contienen los cambios. El autor advierte que cargar el adaptador completo sobre el modelo original tambien modifica esos expertos, por lo que no debe volver a aplicarse. Ademas, se ofrecen componentes opcionales no incluidos en los tamanos indicados: un proyector de vision y un modelo borrador DSpark (decodificacion especulativa).

## Capacidades
- Generacion de texto en el formato GGUF, con soporte para inferencia via llama.cpp (el ejemplo usa `llama-server` con `-ngl 99 --jinja -c 8192`).
- Capacidad multimodal declarada: la model card indica "text and images" y menciona un proyector de vision opcional que no forma parte de los tamanos de build listados.
- Variante "uncensored": se ha eliminado la direccion de rechazo mediante abliteration/RCO, por lo que el modelo acepta peticiones que la version base rechazaria.
- Tablas Engram configurables por build (Q2_K, Q3_K o IQ4_NL), con compatibilidad de ejecucion dependiente del motor.
- No hay informacion disponible sobre tool calling, razonamiento multi-paso, capacidades de agente, matemáticas, codigo o idiomas soportados.

## Casos de uso
- Experimentacion de seguridad de modelos: el paquete permite comparar las respuestas de la version base frente a la ablacionada en el mismo prompt, util para estudiar el efecto de eliminar la direccion de rechazo y medir falsos positivos de filtros.
- Investigacion academica sobre abliteration: la documentacion detalla exactamente que tensores se editan (82 de 122 pares, 40 bloques) y a que escala (2.0), lo que permite reproducir o extender el metodo sobre el modelo base.
- Redaccion creativa sin filtros en entornos cerrados: para escritura de ficcion con tematicas sensibles en un despliegue local controlado, dado que el modelo no aplica negativas por parte del alineamiento.
- Periodismo y analisis de comunicacion politica: el modelo puede generar y analizar contenidos controvertidos sin rechazos, util para estudio de discurso en consola de investigacion.
- Evaluacion de robustez de motores de inferencia: las seis builds con distintas cuantizaciones permiten medir el impacto de IQ1_M, IQ2_XS, IQ2_XXS y Q2_K-Fast en la calidad de generacion, aunque el autor solo ha probado IQ2_XXS.
- Pruebas de decodificacion especulativa: el borrador DSpark y la integracion con llama.cpp permiten comparar latencias con y sin draft model en un entorno GPU de 80 GB con offload a CPU.
- Base para fine-tuning comunitario sin censura: al ser una distribucion de solo inferencia, sirve como punto de partida para crear adaptadores de dominio en entornos offline con requisitos de contenido permisivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion documentada es una prueba de generacion con IQ2_XXS en Atomic Engine atomic-v0.1.66-r7 (Linux CUDA 13, Maya DS4 1.2.16) sobre una A100 80 GB con offload de CPU: el modelo acerto Paris como respuesta, respondio en ingles a un prompt inicial en ruso y se repitio. Las otras cinco builds no tienen prueba de generacion en esta revision.

## Requisitos de hardware
- Tamano en disco de cada build: 222,88 GB (IQ2_XXS con Engram Q3_K), 231,47 GB (IQ1_M), 246,09 GB (IQ2_XS con Engram Q2_K), 248,99 GB (IQ2_XXS), 292,17 GB (IQ2_XS) y 303,70 GB (Q2_K-Fast). No incluyen el proyector de vision ni el modelo borrador DSpark.
- Los tamanos de estos ficheros son del repo, no de la VRAM de inferencia; la model card no proporciona cifras de VRAM.
- GPU recomendada segun la unica prueba documentada: A100 80 GB con offload a CPU, ejecutando IQ2_XXS. Los demas builds no tienen prueba publicada.
- No cabe en GPU de consumo: ningun build de los listados entra en una RTX 4090 (24 GB) ni en tarjetas de 48 GB sin offload masivo a CPU, dado que los ficheros GGUF superan los 200 GB.
- Motores de despliegue: llama.cpp (`llama-server`), Atomic Engine atomic-v0.1.66-r7 y la aplicacion Atomic Chat. Maya DS4 1.2.16 en esa version solo soporta tablas Engram IQ4_NL, por lo que las dos builds compactas con tabla Q2_K o Q3_K requieren llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de verificacion |
|---|---|---|---|---|
| zii123/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | MIT | 0 descargas, 0 likes, una build probada |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | MIT | referenciado en la model card como base de la edicion |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | MIT | version anterior del mismo autor, referenciada |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MIT | modelo base original |

No se dispone de datos de benchmarks para comparar rendimiento con modelos de la misma categoria.

## Limitaciones y advertencias
- La model card advierte que el recuento de parametros no esta verificado y que no deben inferirse tamanos de pesos ni VRAM a partir de el.
- Solo IQ2_XXS tiene prueba de generacion en esta revision; las otras cinco builds no estan validadas en generacion y pueden presentar degradacion adicional.
- La prueba registrada muestra fallos evidentes: respuesta en el idioma equivocado (ingles ante un prompt en ruso) y repeticion de texto. No conviene usar estos pesos en produccion sin evaluacion propia.
- Los shards 1 a 3 son identicos a la base y los cambios solo afectan a los shards 4 a 7; descargar un subconjunto incompleto produce un modelo inconsistente.
- No debe cargarse el LoRA incluido en el repo: los pesos ya incorporan la fusion. Cargar el adaptador completo sobre el modelo original tambien modifica los expertos enrutados, a diferencia de la fusion aplicada.
- El modelo esta deliberadamente sin censura (abliteration/RCO), por lo que puede generar contenido sensible o dañino y presenta riesgo de alucinacion sin las salvaguardas de alineamiento del modelo base.
- Licencia MIT heredada del modelo base: permite uso comercial, pero el autor no ofrece ninguna garantia ni soberania sobre los datos de entrenamiento subyacentes.
- No hay informacion sobre sesgos, idiomas soportados, contexto maximo, restricciones de uso ni compatibilidad con sistemas de agentes o tool calling.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zii123/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Guia de ejecucion local (Atomic Chat): https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_deepseek_v4_1_flash_1214_uncensored_gsq_rco&utm_content=h1_guide
- Sitio de Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Motor Atomic Engine: https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta X de Atomic Chat: https://x.com/atomic_chat_hq
- Build GSQ-RCO sin ablacionar (AtomicChat): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Version anterior (Flash 1017 Uncensored): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Revision base de los pesos de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/tree/b2a70d8f89091a067b597504f0c937904c83813a
- Resultados previos de generacion (revision anterior del README): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/4f0023f5b4b80535cbcd73b75e12c07b648fca89/README.md
- Checksums SHA-256: https://huggingface.co/zii123/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/SHA256SUMS
- Detalles de fusion de builds: https://huggingface.co/zii123/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/cards/merge.json
- LoRA GGUF del autor: https://huggingface.co/zii123/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/lora/DeepSeek-V4.1-Flash-1214-Uncensored-LoRA.gguf
- API sin censura de AIMLAPI: https://aimlapi.com/uncensored-ai-api
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
