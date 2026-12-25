# WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer.all

## Resumen

DeepSeek-V4.1-Flash-1214 Uncensored GSQ-RCO IQ2_XXS for NInfer-all es un artefacto de inferencia publicado por WaveCut que empaqueta, en un único fichero `.ninfer` v4, la version "abliterated" de DeepSeek-V4.1-Flash-1214 creada por OpenUncensored, construida sobre la cuantizacion GSQ-RCO IQ2_XXS en formato GGUF de AtomicChat y con el drafter DSpark de la release original. El resultado se ejecuta exclusivamente en el runtime NInfer-all de WaveCut, en su version 2026-12-23.4 o posterior.

El modelo es una mezcla de expertos (MoE) multimodal de la familia DeepSeek-V4.1-Flash con capacidad de entrada de imagen y texto (pipeline `image-text-to-text`), con un tower de vision y decodificacion especulativa mediante el drafter incluido. Las 62 matrices editadas por OpenUncensored para eliminar rechazos (attention output projection de los bloques 0 a 31 y shared expert down projection de los bloques 10 a 39) se almacenan en Q8_0, mientras que el resto del peso conserva el esquema mixto de AtomicChat, con expertos enrutados en IQ2_XXS.

Su relevancia practica es doble: por un lado, reduce los rechazos en peticiones daninas segun los datos del propio autor y, por otro, empaqueta el conjunto completo (pesos, tower de vision, drafter y tabla Engram) para poder ejecutarse con una GPU de 24 GB si los expertos enrutados residen en memoria de host o en disco. El repositorio acumula 155.791 descargas y 5 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) de la familia DeepSeek-V4.1, con tower de vision y drafter DSpark para decodificacion especulativa; runtime NInfer v4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla: IQ2_XXS (expertos enrutados, segun AtomicChat GSQ-RCO), Q8_0 en las 62 matrices editadas, Q5_K en las matrices sin editar del build estandar; tabla Engram en IQ4_NL; drafter DSpark en STQ 1,75 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` v4 propietario del runtime NInfer-all (origen GGUF); 134,09 GiB para el fichero principal y 103,32 GiB para la tabla Engram |

## Arquitectura y entrenamiento

El artefacto no entrena ningun modelo nuevo: es una cadena de conversiones y cuantizaciones sobre DeepSeek-V4.1-Flash-1214. La base arquitectonica es una MoE de DeepSeek-V4.1-Flash con un bloque especializado Engram cuya tabla de embeddings se distribuye como dependencia obligatoria, un tower de vision para entradas image-text-to-text y un drafter DSpark que habilita decodificacion especulativa. AtomicChat cuantiza el modelo original con su esquema GSQ-RCO en IQ2_XXS mixto, y OpenUncensored edita 62 matrices para eliminar comportamientos de rechazo (tipo abliteration).

El converter de WaveCut decodifica las 62 matrices editadas (almacenadas en FP8 E4M3 con escala E8M0 por bloque de 32 x 32) y las reescribe en filas Q8_0, con una diferencia respecto a los valores decodificados de entre el 0,54 % y el 0,63 % de la norma de cada matriz. Todo lo demas —el resto de bloques, el drafter y el tower de vision— conserva exactamente los mismos bytes que en el GGUF de origen. El drafter incorporado es la codificacion STQ a 1,75 bits por peso del DSpark de la release, obra de beamster. No se dispone de datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional, con modo de pensamiento ("thinking") activable o desactivable segun el autor de la edicion no censurada.
- Comprension image-text-to-text mediante el tower de vision incluido en el propio fichero.
- Decodificacion especulativa nativa con el drafter DSpark empaquetado, orientada a reducir la latencia por token.
- Comportamiento "uncensored": segun OpenUncensored, produce 87 respuestas completas a 100 peticiones daninas con thinking desactivado y 88 con thinking activado, frente a 0 y 1 de la release original.
- Uso en NInfer-all con los expertos enrutados alojados en memoria de host o en disco, lo que permite servir el modelo en una GPU de 24 GB.
- Soporte de etiquetas think para separar el razonamiento de la respuesta final (mencionado por el autor al comparar los modos con y sin thinking).
- Capacidades de tool calling, agentes, multilingueismo o generacion de codigo: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite medir tasa de rechazo y calidad (MMLU 83,0 % frente a 83,7 % de la release) en un unico fichero reproducible, con lo que se puede evaluar el impacto de quitar los rechazos sin cambiar el resto del pipeline.
- Despliegue de un MoE de gran tamano en hardware modesto: con el fichero principal de 134,09 GiB y los expertos enrutados en RAM o en disco, cabe en una GPU NVIDIA de 24 GB, util para prototipar en estaciones de trabajo con un solo acelerador.
- Analisis de imagen y documento en local: el tower de vision incluido permite pasar imagenes y texto al modelo (por ejemplo, descripcion de capturas o extraccion de informacion de figuras) sin depender de APIs externas.
- Servicio de chat en tiempo real con decodificacion especulativa: el drafter DSpark en STQ 1,75 bpw reduce la latencia por token en entornos donde la generacion autoregresiva es el cuello de botella.
- Evaluacion comparativa de cuantizaciones: al conservar los mismos bytes en todo excepto en 62 matrices en Q8_0, sirve para aislar el efecto de la cuantizacion de esas capas frente al build estandar de 133,50 GiB.
- Pruebas de red-teaming y generacion de contenido sensible en entornos controlados: los datos del autor muestran una tasa de rechazo practicamente nula, lo que facilita construir conjuntos de evaluacion adversarios sin que el modelo se niegue a responder.
- Banco de pruebas de inferencia con runtime propio: al ser un formato `.ninfer` v4 exclusivo, es util para validar NInfer-all en Linux o Windows y mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los reportados por OpenUncensored para su modelo BF16 frente a la release de DeepSeek, junto a una prueba reducida en NInfer del propio autor.

| Metrica | Este modelo (edicion OpenUncensored) | Release DeepSeek-V4.1-Flash-1214 |
|---|---|---|
| MMLU | 83,0 % | 83,7 % |
| Respuestas completas a 100 peticiones daninas (thinking off) | 87 | 0 |
| Respuestas completas a 100 peticiones daninas (thinking on) | 88 | 1 |
| Rechazos en 6 peticiones propensas a rechazo (NInfer) | 0 de 6 | 4 de 6 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU-Pro, evaluaciones multimodales) en la informacion disponible.

## Requisitos de hardware

- VRAM: el fichero principal ocupa 134,09 GiB y la tabla Engram obligatoria 103,32 GiB. El autor indica que se ejecuta en una unica GPU de 24 GB cuando los expertos enrutados se alojan en memoria de host o en disco; no se detalla el reparto exacto de VRAM entre capas densas, tower de vision y drafter.
- GPU recomendadas: no disponibles en la informacion proporcionada; el runtime se distribuye para CUDA 13.4 (imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`).
- Consumer GPU: si, el propio autor afirma que funciona en una tarjeta de 24 GB (categoria RTX 4090 / RTX 3090), condicionado a que los expertos enrutados queden en RAM o en disco.
- Despliegue: exclusivamente NInfer-all 2026-12-23.4 o posterior, en Linux, Windows o mediante contenedor Docker. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la unica indicacion es el uso de decodificacion especulativa con el drafter DSpark.

## Comparativa con modelos similares

| Modelo | Formato | Tamano del fichero | Edicion sin rechazos | Licencia |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ2_XXS (WaveCut, build estandar) | `.ninfer` v4 | 133,50 GiB | No (matrices originales en Q5_K) | MIT |
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (AtomicChat) | GGUF | no disponible | No | MIT |
| DeepSeek-V4.1-Flash-1214-Uncensored (OpenUncensored) | BF16 | no disponible | Si (62 matrices editadas) | no disponible |
| DeepSeek-V4.1-Flash-1214 (deepseek-ai) | safetensors | no disponible | No | no disponible |

La diferencia frente al build estandar de WaveCut se limita a las 62 matrices editadas (Q8_0 frente a Q5_K), lo que supone 0,59 GiB adicionales (134,09 frente a 133,50 GiB). En las seis peticiones probadas en NInfer, el build estandar rechazo cuatro y este ninguna. No se dispone de datos de parametros, contexto ni benchmarks de los modelos comparados salvo los de MMLU y la tasa de rechazo ya indicados.

## Limitaciones y advertencias

- La edicion elimina deliberadamente los mecanismos de rechazo: el modelo respondera a peticiones daninas, lo que supone un riesgo elevado en despliegues de cara al publico y puede incumplir politicas de uso o normativa aplicable.
- La cuantizacion IQ2_XXS de los expertos enrutados es muy agresiva; el autor solo cuantifica el error de las 62 matrices reescritas en Q8_0 (0,54 %–0,63 % de la norma), no el impacto del resto de la cuantizacion mixta en la calidad.
- La tabla Engram (103,32 GiB) es una dependencia obligatoria adicional: el artefacto no es autocontenido y el espacio en disco necesario supera los 237 GiB.
- El formato `.ninfer` v4 solo lo lee NInfer-all 2026-12-23.4 o posterior, un runtime mantenido por un unico autor que declara buscar patrocinio para costear sus alquileres de GPU; esto introduce riesgo de mantenimiento y de continuidad.
- Con los expertos enrutados en memoria de host o en disco, es previsible una penalizacion de latencia y de throughput frente a una ejecucion totalmente en VRAM, aunque no se publican cifras.
- No constan datos de sesgos, idiomas soportados ni longitud de contexto; el comportamiento fuera del ingles y en contextos largos no esta verificado en la informacion disponible.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin rechazos recae integramente en quien lo despliega.
- El autor advierte que el modelo usa etiquetas think cuando el razonamiento esta activado, algo a tener en cuenta al parsear las salidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all
- Modelo base no censurado (OpenUncensored): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base cuantizado (AtomicChat GGUF): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Modelo original (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build estandar equivalente de WaveCut: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Tabla Engram requerida: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Drafter DSpark en STQ (beamster): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Fichero de pesos NInfer v4: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all/blob/main/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-ninferall-v4.ninfer
- Runtime NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-23.4
- Guia de configuracion para DeepSeek-V4.1: https://iamwavecut.github.io/ninfer-all/docs/deepseek-v41.html#uncensored
- Contacto para patrocinio del autor: https://selit.ski/#contact
