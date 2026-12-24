# QuantFunc/Minimax-H3-Quantfunc-4bit

## Resumen

QuantFunc/Minimax-H3-Quantfunc-4bit es un conjunto de pesos cuantizados a 4 bits del modelo MiniMax-H3 (MiniMaxAI/MiniMax-H3), un modelo generativo de audio y video de 33.000 millones de parametros que produce video sincronizado con audio nativo en modo texto-a-video (T2V), imagen-a-video (I2V) y referencia-a-video (Ref2VA). Lo publica QuantFunc, un proyecto especializado en cuantizacion de modelos generativos para GPUs NVIDIA de consumo y estaciones de trabajo, y se distribuye bajo la licencia comunitaria MiniMax-H3.

La aportacion principal es reducir el peso del modelo aproximadamente 4 veces respecto a 16 bits (de 19,53 GiB en INT8 a 10,57 GiB en INT4 v3, o 11,67 GiB en NVFP4), lo que permite inferencia local completa del modelo de audio-video en 13,8-14,6 GiB de VRAM. El repositorio incluye variantes INT4 v3 para Turing/Ampere/Ada (SM75/SM86/SM89), NVFP4 para Blackwell (SM120), INT8 ConvRot y un VAE de video de 4 bits de 1,12-1,63 GiB. Con 19.025 descargas y actualizacion el 24 de diciembre de 2026, el repositorio ocupa 195,3 GB e incluye pesos safetensors compatibles con diffusers y con la extension ComfyUI-QuantFunc.

Es relevante ahora porque la aceleracion (4 pasos y 6 pasos destilados) esta fusionada en los propios pesos cuantizados, sin necesidad de LoRAs de aceleracion externos, y porque el modelo mantiene fidelidad visual y de audio cercana a la perdida segun las mediciones del autor frente a su propia linea base INT8 ConvRot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo generativo de audio-video; el autor lo describe como DiT con bloques DiT y VAE de video; familia MiniMax-H3) |
| Parametros totales | 33 000 millones (33B), segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generacion de ~124 fotogramas a 24 FPS, ~5 s de video) |
| Tipos de cuantizacion | INT4 v3 (SM75/SM86/SM89), NVFP4 (SM120 Blackwell), INT8 ConvRot, VAE de video 4 bits |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (licencia comunitaria; etiqueta `license:other`) |
| Formato de pesos | safetensors (`_int4.safetensors`, `_nvfp4.safetensors`, variantes INT8 ConvRot) |
| Repositorio | QuantFunc/Minimax-H3-Quantfunc-4bit (195,3 GB) |
| Libreria / pipeline | diffusers (`MiniMaxH3Pipeline`), pipeline_tag `text-to-video` |
| Integraciones | ComfyUI (ComfyUI-QuantFunc), Python SDK de QuantFunc |
| GPUs soportadas | NVIDIA SM75, SM86, SM89, SM120 |

## Arquitectura y entrenamiento

El modelo subyacente, MiniMax-H3, es un generador de audio-video de 33.000 millones de parametros que combina un backbone de difusion (descrito por el autor como bloques DiT) con un VAE de video rapido. MiniMax-H3 soporta dos variantes funcionales mencionadas en la model card: `FL2VA` (primer y ultimo fotograma a video y audio) y `Ref2VA` (imagen de referencia a video y audio). QuantFunc no modifica la arquitectura del modelo base: cuantiza los pesos a 4 bits mediante su esquema INT4 v3 o NVFP4, y aplica una cuantizacion INT8 con rotacion de convoluciones (`INT8 ConvRot`) como linea base, ademas de un VAE de video de 4 bits.

La innovacion tecnica mas destacable es la fusion de la aceleracion de inferencia (pasos de destilacion nativos de 4 y 6 pasos) dentro de los pesos cuantizados, de modo que se obtiene generacion rapida sin apilar LoRAs de aceleracion externos. Segun las mediciones del autor realizadas sobre silicio real (T4, A10G, L40S, RTX PRO 6000 Blackwell, con QuantFunc PC Engine >= 0.0.28), los bloques DiT cuantizados son entre 1,41 y 2,12 veces mas rapidos que la linea base INT8 ConvRot segun la generacion de GPU, con reducciones de peso del 45,9 % (INT4 v3) y del 40,2 % (NVFP4). Tambien se reporta escalado multi-GPU: 1,85 veces mas rapido en configuracion de 2x L40S (9,01 s a 4,87 s). No hay informacion disponible sobre el numero de tokens, la composicion del dataset ni el proceso de entrenamiento (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video), con variante de primer y ultimo fotograma (`FL2VA`) y de imagen de referencia (`Ref2VA`).
- Generacion de audio sincronizado nativamente con el video (audio-video generation), conservada tras la cuantizacion.
- Generacion acelerada con destilacion nativa de 4 y 6 pasos, integrada en los pesos cuantizados.
- Decodificacion de video rapida mediante VAE de video de 4 bits (1,12-1,63 GiB).
- Compatibilidad con ComfyUI (extension ComfyUI-QuantFunc) y con la API de diffusers (`MiniMaxH3Pipeline`).
- Ejecucion multi-GPU con escalado reportado de 1,85 veces en 2x L40S.
- Capacidades conversacionales, tool calling, agentes, razonamiento o multilingues: no disponibles (es un modelo generativo de medios, no de texto).

## Casos de uso

- Generacion de clips publicitarios cortos: el modelo produce clips de ~5 s (124 fotogramas a 24 FPS, 896 x 1184) con audio sincronizado; la cuantizacion a 4 bits permite iterar localmente sobre el material sin depender de infraestructura de nube.
- Preproduccion y animaticos: la variante `FL2VA` permite interpolar entre un primer y un ultimo fotograma para visualizar transiciones de escena, util en flujos de animacion y storyboards.
- Prototipado de contenido para redes sociales: la generacion en 4 o 6 pasos con destilacion integrada reduce el tiempo por iteracion, adecuado para pruebas rapidas de conceptos visuales.
- Integracion en estudios de animacion con ComfyUI: la extension ComfyUI-QuantFunc y los pesos safetensors permiten montar nodos de generacion de audio-video dentro de grafos de ComfyUI ya existentes.
- Creacion de personajes y avatares estilizados: la variante `Ref2VA` usa una imagen de referencia para mantener la identidad visual del personaje a lo largo del clip.
- Despliegue en estaciones de trabajo con RTX 40 o L40S: gracias a los 13,8-14,6 GiB de VRAM necesarios, un equipo con una RTX 4090 o una L40S puede ejecutar el pipeline completo en local con bienes de memoria limitados.
- Generacion en batch con multiples GPU: el escalado reportado de 1,85 veces en 2x L40S hace viable procesar lotes de clips en un nodo con dos GPU de gama Ada para flujos automatizados de produccion.
- Evaluacion y pesquisa de tecnicas de cuantizacion: al publicar a la vez INT8 ConvRot, INT4 v3 y NVFP4, el repositorio sirve de base para experimentos comparativos sobre fidelidad y velocidad de inferencia entre generaciones de GPU.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad en silicio real y de tamano de pesos frente a su propia linea base INT8 ConvRot. No se han publicado resultados de benchmarks estandar de calidad (como puntuaciones de FVD, MMLU o HumanEval) en la informacion disponible.

| GPU de referencia | Formato 4 bits | Aceleracion de bloque DiT frente a INT8 ConvRot | Tamano de pesos (INT8 ConvRot a 4 bits) |
|---|---|---:|---:|
| Turing (SM75, RTX 20 / T4) | INT4 v3 (`_int4`) | 1,53x - 2,12x | 19,53 GiB a 10,57 GiB (-45,9 %) |
| Ampere (SM86, RTX 30 / A10) | INT4 v3 (`_int4`) | 1,41x - 1,93x | 19,53 GiB a 10,57 GiB (-45,9 %) |
| Ada (SM89, RTX 40 / L4 / L40S) | INT4 v3 (`_int4`) | 1,47x - 1,80x | 19,53 GiB a 10,57 GiB (-45,9 %) |
| Blackwell (SM120, RTX 50 / PRO 6000) | NVFP4 (`_nvfp4`) | 1,49x - 1,84x | 19,53 GiB a 11,67 GiB (-40,2 %) |

| Metrica adicional | Valor |
|---|---|
| VRAM total del pipeline audio-video cuantizado | 13,8 - 14,6 GiB |
| VAE de video de 4 bits | 1,12 GiB (INT4 v3) / 1,21 GiB (NVFP4); 1,63 GiB tampoco descartable segun variante; frente a 2,20 GiB en INT8 |
| Escalado multi-GPU | 1,85x en 2x L40S (9,01 s a 4,87 s) |
| Especificacion del showcase | 896 x 1184, 124 fotogramas, 24 FPS, ~5 s |

## Requisitos de hardware

- VRAM estimada para inferencia: 13,8-14,6 GiB para el pipeline completo de audio-video en 4 bits, segun el autor; el VAE de video anade 1,12-1,63 GiB en funcion de la variante.
- GPU recomendadas por arquitectura: INT4 v3 en Turing (RTX 20, T4), Ampere (RTX 30, A10/A10G), Ada (RTX 40, L4, L40S, RTX 6000 Ada); NVFP4 en Blackwell (SM120: RTX 5060 Ti, 5070, 5080, 5090, RTX PRO 6000 Blackwell).
- Cabe en GPU de consumo: si, en las generaciones cubiertas por SM75/SM86/SM89/SM120, con al menos 16 GiB de VRAM para el pipeline completo; no hay datos de ejecucion en GPUs con menos de 16 GiB.
- Opciones de despliegue: diffusers (`MiniMaxH3Pipeline`), extension ComfyUI-QuantFunc, Python SDK de QuantFunc; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no hay tiempos por clip completos publicados; la referencia disponible es el escalado de 9,01 s a 4,87 s en 2x L40S y las aceleraciones relativas por bloque DiT de la tabla anterior.
- Escalado multi-GPU: verificado en 2x L40S con 1,85 veces de aceleracion.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (generacion de audio-video), ni de benchmarks estandar que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato de pesos | Rendimiento comparable |
|---|---|---|---|---|---|
| QuantFunc/Minimax-H3-Quantfunc-4bit | 33B | no disponible | minimax-h3-community-license | safetensors (INT4 v3, NVFP4, INT8 ConvRot) | Aceleracion 1,41x-2,12x frente a INT8 ConvRot |
| MiniMaxAI/MiniMax-H3 (modelo base sin cuantizar) | 33B | no disponible | licencia MiniMax-H3 | no disponible | Linea base del cuantizado |
| Alternativas de generacion de video-audio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card solo documenta mediciones de velocidad y tamano de pesos del autor; no hay datos publicados de calidad perceptual (por ejemplo FVD, MOS de audio o evaluacion humana) frente al modelo base sin cuantizar ni frente a otros modelos.
- La cuantizacion a 4 bits introduce una perdida no cuantificada de fidelidad; el autor la describe como "cercana a la perdida" de grado INT8 ConvRot, pero no aporta cifras comparativas con 16 bits.
- La licencia `minimax-h3-community-license` (etiquetada como `other`) impone restricciones que deben revisarse antes de uso comercial; no se detallan en la informacion disponible los terminos concretos.
- El repositorio ocupa 195,3 GB, lo que exige espacio de disco considerable; elegir la variante `_int4` o `_nvfp4` adecuada a la GPU es imprescindible porque el formato no es portable entre generaciones (SM75/SM86/SM89 frente a SM120).
- La inferencia esta documentada sobre GPUs NVIDIA; no hay informacion de soporte en CPU, AMD u otras aceleradoras.
- No hay datos sobre sesgos del modelo base, idiomas soportados ni limitaciones de contenido.
- La generacion se certifica para clips cortos (~124 fotogramas, 24 FPS, ~5 s) en el showcase; no hay informacion sobre duraciones mayores ni resoluciones superiores.
- Requiere la version de QuantFunc PC Engine >= 0.0.28 para las mediciones publicadas; versiones anteriores no estan garantizadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/QuantFunc/Minimax-H3-Quantfunc-4bit
- Perfil de QuantFunc en Hugging Face: https://huggingface.co/QuantFunc
- Web oficial de QuantFunc: https://www.quantfunc.com/
- Extension ComfyUI-QuantFunc: https://github.com/QuantFunc/ComfyUI-QuantFunc
- SDK de Python de QuantFunc: https://github.com/QuantFunc/Quantfunc-Python-SDK
- Perfil en ModelScope: https://www.modelscope.cn/profile/QuantFunc
- Perfil en Civitai: https://civitai.com/user/quantfunc
- Comunidad en Discord: https://discord.gg/jCp9TpFWcn
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
