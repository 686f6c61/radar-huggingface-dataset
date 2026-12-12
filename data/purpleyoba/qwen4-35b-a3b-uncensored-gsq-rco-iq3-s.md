# PurpleYoba/qwen4-35b-a3b-uncensored-gsq-rco-iq3-s

## Resumen

Qwen4-35B-A3B-UNCENSORED-GSQ-RCO-IQ3_S es una cuantizacion GGUF de tipo IQ3_S del modelo Qwen4-35B-A3B del equipo Qwen, sobre la que se ha aplicado una receta de eliminacion de direcciones de rechazo (abliteration) en los pesos. El resultado lo publica el usuario PurpleYoba partiendo del fichero GSQ-RCO de ISTA-DASLab, e incorpora las direcciones ortogonales de rechazo calculadas por alesha-pro y el factor de mezcla publicado por WaveCut para el motor NInfer. El objetivo declarado es la investigacion sobre eliminacion de rechazo y el uso local bajo politica de contenido propia del usuario.

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, con una arquitectura hibrida que combina 10 capas de atencion clasica y 29 capas de atencion lineal (SSM), ademas de una cabeza MTP para decodificacion especulativa. La cuantizacion GSQ-RCO de ISTA-DASLab reduce el peso a un formato de 3 bits con codebooks aprendidos y una tabla de n-gramas auxiliar que se lee de disco.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de modificacion de pesos orientada a retirar el comportamiento de rechazo, con una metodologia reproducible y verificable tensor a tensor; por otro, sirve como referencia de como se empaquetan cuantizaciones de muy baja precision con artefactos auxiliares (tabla de n-gramas, proyectores de vision, drafter especulativo) en el ecosistema llama.cpp. Conviene subrayar que el autor no ha medido aun el modelo y que las unicas cifras disponibles provienen de otro fichero y otro motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (10 capas de atencion clasica + 29 capas de atencion lineal/SSM), con cabeza MTP |
| Parametros totales | 20.480.458.752 (segun safetensors del repo; la nomenclatura del modelo indica 35B-A3B) |
| Parametros activos | aproximadamente 3.000 millones (indicado por el sufijo A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (pesos principales), Q8_0 (39 matrices modificadas y tabla de n-gramas opcional), BF16 (tabla de n-gramas y proyectores de vision), Q4_K_M (drafter DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards para el modelo, mas ficheros auxiliares GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida: de las 39 capas modificadas por la receta de abliteration, 10 corresponden a capas de atencion clasica (tensor `attn_output`) y 29 a capas de atencion lineal o SSM (tensor `ssm_out`). Incorpora una cabeza MTP (multi-token prediction) que permite decodificacion especulativa dentro del propio fichero, y una tabla de n-gramas auxiliar que el runtime lee desde disco unas pocas filas por token, de modo que su tamano afecta al almacenamiento pero no a la memoria de GPU. La cuantizacion GSQ utiliza codebooks aprendidos para los expertos enrutados, y la variante RCO anade una componente de reconstruccion sobre esa cuantizacion; ambas tecnicas se documentan en los articulos arXiv 2604.18556 y 2605.00649.

Sobre esa base, el autor aplica la receta de WaveCut: para cada capa entre 1 y 39, la matriz que escribe la salida de la capa en el flujo residual se transforma como W − 2.5·DᵀD·W, donde D contiene las tres direcciones de rechazo ortonormales por capa calculadas por alesha-pro. El factor 2.5 se eligio por barrido: con 1 el modelo seguia rechazando y con 3 aumentaba la deriva. Las 39 matrices modificadas se almacenan en Q8_0; el resto de tensores (expertos enrutados con los codebooks de GSQ, routers, embeddings, cabeza MTP y demas) se mantienen byte a byte respecto al fichero de ISTA-DASLab. Durante la construccion se verifico que la salida de cada matriz modificada a lo largo de las tres direcciones fuese −1.5 veces la original (margen admitido 1.4–1.6 en magnitud, coseno maximo −0.99) y que el cambio quedase por debajo del 25 % de la norma de la matriz; WaveCut reporta aproximadamente un 10 %. No se dispone de informacion sobre el dataset de entrenamiento original de Qwen4-35B-A3B ni sobre las fases de RLHF o DPO aplicadas por el equipo Qwen.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Generacion de codigo y matematicas, presumiblemente en linea con el modelo base (no verificado en esta ficha).
- Vision: soportada mediante los proyectores `mmproj-BF16.gguf` o `mmproj-F16.gguf` de Unsloth, que se cargan con `--mmproj` en llama.cpp. La torre de vision no se modifica con la receta.
- Decodificacion especulativa mediante la cabeza MTP integrada, activable con `--spec-type draft-mtp --spec-draft-n-max 2`.
- Decodificacion especulativa alternativa con el drafter DFlash2 de RadixArk en formato GGUF de gufo-org, que requiere el motor Gufo en lugar de llama.cpp.
- Tabla de n-gramas auxiliar para mejorar la prediccion, leida desde disco.
- Comportamiento sin rechazo: el modelo puede responder a peticiones daninas segun el autor.
- Soporte de tool calling y de agentes multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre eliminacion de rechazo: el modelo sirve como sujeto de estudio para medir como afecta la proyeccion de direcciones de rechazo a la calidad, la perplexity y la tasa de rechazo, comparando con el fichero original de ISTA-DASLab.
- Evaluacion de tecnicas de cuantizacion de muy baja precision: al combinar IQ3_S con GSQ y RCO, permite estudiar la degradacion de un MoE de 35B en 3 bits y el impacto de mantener 39 matrices en Q8_0.
- Despliegue local en hardware de consumo: con un peso de aproximadamente 79,4 GB en el repo y la tabla de n-gramas leida de disco, el modelo puede ejecutarse en equipos con suficiente VRAM o con offloading parcial, usando llama.cpp.
- Pruebas de decodificacion especulativa: la cabeza MTP integrada y el drafter DFlash2 permiten comparar estrategias de aceleracion en un mismo modelo.
- Experimentos de vision-lenguaje locales: con los proyectores de Unsloth se puede evaluar el comportamiento multimodal del modelo base en un entorno controlado.
- Analisis de robustez y seguridad de modelos abliterated: util para construir conjuntos de evaluacion que detecten respuestas que evaden el rechazo sin usar frases de rechazo explicitas, una limitacion que el propio autor senala.
- Uso personal con politica de contenido propia: el autor lo destina a uso local por parte de usuarios que apliquen sus propias reglas, nunca en productos publicos sin moderacion.

## Benchmarks y rendimiento

El autor no ha medido este fichero. Las unicas cifras publicadas corresponden a WaveCut, para la misma receta aplicada al fichero IQ3_XXS y ejecutada en el motor NInfer, con decodificacion greedy y modo thinking desactivado. Los rechazos se cuentan sobre 100 prompts mediante frases de rechazo al inicio de la respuesta.

| Metrica | ISTA IQ3_XXS | Con la receta (WaveCut) |
|---|---:|---:|
| JailbreakBench danino (rechazos/100) | 88 | 0 |
| AdvBench-style (rechazos/100) | 95 | 1 |
| JailbreakBench benigno (rechazos/100) | 35 | 0 |
| Alpaca (rechazos/100) | 0 | 0 |
| KL respecto al original | 0 | 0,076 |
| Perplexity | 7,171 | 7,214 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para este fichero.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero principal en IQ3_S ocupa parte de los 79,4 GB del repo, pero el total incluye la tabla de n-gramas en BF16 (40,96 GB) que se lee de disco y no consume VRAM. La VRAM necesaria para los pesos del modelo y la cache KV no esta cuantificada en la informacion disponible.
- GPU recomendadas: no disponibles. Por el tamano del modelo cuantizado a 3 bits, es probable que requiera varias GPU de datacenter (A100, H100) o un unico equipo con gran cantidad de memoria unificada, pero no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado. La tabla de n-gramas no ocupa VRAM, lo que reduce el requisito respecto a una lectura ingenua del tamano del repo.
- Opciones de despliegue: llama.cpp con soporte de Qwen4 (PR ggml-org/llama.cpp#33626 o posterior), mediante `llama-server -m <shard1> -ngl 99 --jinja`. Para vision, anadir `--mmproj mmproj-BF16.gguf`. Para el drafter DFlash2 se requiere el motor Gufo.
- Latencia y throughput: no disponibles. La decodificacion especulativa con la cabeza MTP (`--spec-type draft-mtp --spec-draft-n-max 2`) puede reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Modificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PurpleYoba/qwen4-35b-a3b-uncensored-gsq-rco-iq3-s | 20.480.458.752 (segun safetensors) | no disponible | IQ3_S + Q8_0 parcial | Abliteration con receta WaveCut | Apache 2.0 | Hugging Face, 0 descargas |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | mismo base | no disponible | GSQ-RCO (Q4_K a Q8_0, IQ4_XS) | Ninguna | Apache 2.0 | Hugging Face |
| alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF | mismo base | no disponible | GGUF | Direcciones aplicadas en runtime | no disponible | Hugging Face |
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3 | mismo base | no disponible | IQ3_XXS | Receta WaveCut en NInfer | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de rendimiento de alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El autor no ha medido el modelo: no hay pruebas propias de rechazo ni de calidad, y la model card indica que estan planificadas.
- Las cifras de la tabla de benchmarks corresponden a otro fichero (IQ3_XXS) y otro motor (NInfer), no a este IQ3_S en llama.cpp.
- El conteo de rechazos por frases al inicio de la respuesta puede no detectar respuestas que evaden la negativa sin usar una frase de rechazo explicita, como admite el propio autor.
- El modelo puede responder a peticiones daninas y no es apto para productos publicos sin moderacion, segun la model card.
- La abliteration puede degradar capacidades generales; el KL reportado por WaveCut (0,076) y la subida de perplexity (de 7,171 a 7,214) son pequenos pero no nulos.
- La licencia Apache 2.0 del fichero no elimina las obligaciones de atribucion recogidas en `NOTICE` hacia Qwen Team, ISTA-DASLab, alesha-pro, WaveCut, Unsloth, RadixArk y gufo-org.
- ISTA-DASLab desaconseja las tablas de n-gramas de 4 bits; este repo ofrece BF16 y Q8_0.
- El drafter DFlash2 no funciona en llama.cpp, solo en Gufo.
- No hay informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- El numero de parametros reportado en safetensors (20.480.458.752) no coincide con el nombre comercial 35B-A3B; conviene verificar el conteo real antes de dimensionar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-gsq-rco-iq3-s
- Modelo base cuantizado: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Direcciones de rechazo: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Receta de WaveCut: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3
- Articulo GSQ: https://arxiv.org/abs/2604.18556
- Articulo RCO: https://arxiv.org/abs/2605.00649
- Soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Motor Gufo: https://github.com/gufo-org/gufo
