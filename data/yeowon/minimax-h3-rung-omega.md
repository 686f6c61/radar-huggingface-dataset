# yeowon/MiniMax-H3-Rung-Omega

## Resumen

MiniMax-H3-Rung-Omega es un checkpoint cuantizado del modelo MiniMax-H3 FL2VA (First/Last-Frame-to-Video+Audio), un Diffusion Transformer multimodal de 33.100 millones de parametros totales y 20.110 millones activos, orientado a generacion conjunta de video y audio sincronizado. Lo publica el usuario yeowon sobre el modelo base Comfy-Org/MiniMax-H3, con el objetivo de reducir el espacio de almacenamiento y acelerar la inferencia en flujos de trabajo ComfyUI.

La propuesta tecnica combina una cuantizacion ternaria de 4 trits en base 3 balanceada (denominada Rung Omega, con rango [-40, +40], escalas FP16 por grupo de 128 y convrot de 256) aplicada a las 200 capas lineales de los 50 bloques DiT, sin capas de respaldo en NVFP4, junto con un motor de inferencia propio llamado TheoremFlow-Omega. El resultado declarado es un tamano de 14,98 GiB en formato Joint-tANS (16,22 GiB en uint8 crudo), frente a los 37,46 GiB del profesor BF16 y los 19,53 GiB de la cuantizacion int8_convrot recomendada oficialmente.

Su relevancia radica en que demuestra que una cuantizacion agresiva por debajo de 8 bits efectivos puede mantener la fidelidad de trayectoria del modelo original en generacion de video y audio, con una aceleracion declarada de 8,92x en el muestreo de 20 pasos (de 625,4 s a 70,11 s para video 864x480 de 124 fotogramas a 24 fps con audio estereo a 32 kHz).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) multimodal, 50 bloques, 200 capas lineales (attn.qkv_proj, attn.out_proj, mlp.fc1, mlp.fc2) |
| Parametros totales | 33.100 millones (modelo base MiniMax-H3 FL2VA) |
| Parametros activos | 20.110 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Rung Omega: 4 trits en base 3 balanceada (Base-243, 5 en 4 bytes), rango [-40, +40], escalas FP16 con group_size=128 y convrot_groupsize=256; 5,976 BPW efectivos |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | Joint-tANS (14,98 GiB) y uint8 crudo Base-243 (16,22 GiB); libreria comfyui |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Diffusion Transformer MiniMax-H3 FL2VA, disenado para generar video y audio de forma conjunta a partir de un fotograma inicial y uno final (First/Last-Frame-to-Video+Audio). La arquitectura consta de 50 bloques DiT con 200 proyecciones lineales en total, todas ellas cuantizadas en el retículo ternario balanceado de 4 trits (Rung Omega), con escalas FP16 por grupo de 128 elementos y rotacion de convolucion (convrot) de tamano 256. No se utiliza ningun respaldo en NVFP4.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que la model card se centra exclusivamente en el proceso de cuantizacion y en el motor de aceleracion. La innovacion destacable es el motor TheoremFlow-Omega, que acelera el muestreo flow-matching de 20 pasos y reduce el tiempo de generacion de 625,4 s a 70,11 s manteniendo una similitud coseno del latente de video del 99,58 % (20,80 dB de SNR).

## Capacidades

- Generacion de video a partir de imagen (image-to-video) con condicionamiento de primer y ultimo fotograma.
- Generacion conjunta de audio estereo sincronizado a 32 kHz, incluyendo voz hablada.
- Generacion multimodal de video y audio en un unico paso de muestreo flow-matching.
- Soporte multilingue en ingles, coreano, chino y japones (al menos para el contenido de voz generado).
- Integracion nativa con ComfyUI como libreria de despliegue.
- Aceleracion de inferencia mediante el motor TheoremFlow-Omega (8,92x en el caso de referencia).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al tratarse de un modelo generativo de medios y no de un LLM.

## Casos de uso

- Generacion de video publicitario a partir de dos fotogramas clave: el modelo interpola el movimiento entre el primer y el ultimo fotograma y anade audio sincronizado, util para prototipado rapido de anuncios en 864x480 a 24 fps.
- Doblaje y locucion automatizada: la generacion conjunta de video y voz a 32 kHz permite producir clips con dialogo sincronizado en ingles, coreano, chino o japones sin un pipeline separado de TTS.
- Creacion de contenido para redes sociales: la aceleracion de 8,92x (70,11 s para 124 fotogramas) hace viable la generacion iterativa de clips cortos en estaciones de trabajo con GPU de consumo.
- Animacion de retratos y avatares: el condicionamiento por primer y ultimo fotograma permite animar una fotografia fija hacia una pose final concreta, con audio asociado.
- Prototipado de escenas para previsualizacion cinematografica: los 124 fotogramas a 24 fps y el audio estereo permiten generar animaticos con sonido antes de la produccion final.
- Despliegue en ComfyUI para artistas tecnicos: al estar empaquetado como checkpoint de ComfyUI con cuantizacion ternaria, se integra en grafos de nodos existentes sin requerir infraestructura de servidor dedicada.
- Investigacion en cuantizacion de modelos generativos: el checkpoint sirve como referencia reproducible para evaluar tecnicas de cuantizacion ternaria en DiT multimodales frente al BF16 y al int8_convrot oficial.

## Benchmarks y rendimiento

Evaluacion de fidelidad de velocidad de extremo a extremo en 50 bloques frente al profesor BF16 no cuantizado (37,46 GiB), sobre trayectorias de difusion multimodal retenidas (video, audio, texto y fotograma de condicionamiento) con niveles de ruido sigma en [0,08, 0,92]:

| Modelo / Formato | Capas lineales activas | BPW efectivos | Tamano total (GiB) | Compresion vs. BF16 | Video Spatial Top-1 | Audio Patch Top-1 | Video Velocity Cosine | Audio Velocity Cosine | Video R2 | Audio R2 |
|---|---|---|---|---|---|---|---|---|---|---|
| BF16 Teacher (minimax_h3_fl2va_pruned_bf16) | 200 x BF16 | 16,000 | 37,46 | 1,00x | 100,00 % | 100,00 % | 1,000000 | 1,000000 | 100,00 % | 100,00 % |
| Official #1 int8_convrot | 200 x INT8 | 8,003 | 19,53 | 1,92x | 72,92 % | 77,60 % | 0,980832 | 0,985771 | 96,16 % | 97,10 % |
| Rung Omega + TheoremFlow-Omega | 200 x 4-Trit | 5,976 | 14,98 (Joint-tANS) / 16,22 (uint8 crudo) | 2,50x | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

La model card afirma que Rung Omega supera a int8_convrot en Audio y Spatial-Temporal Top-1 Velocity Agreement, pero la tabla comparativa completa no aparece en el extracto disponible. Respecto al rendimiento de muestreo: 20 pasos de generacion de video 864x480 con 124 fotogramas a 24 fps y audio estereo a 32 kHz pasan de 625,4 s a 70,11 s con TheoremFlow-Omega, con una similitud coseno del latente de video del 99,58 % y 20,80 dB de SNR.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 14,98 GiB en Joint-tANS o 16,22 GiB en uint8 crudo; a ello hay que sumar el estado de activaciones y latentes del DiT de 33,1B parametros totales, por lo que se recomienda al menos 24 GB de VRAM para el checkpoint en si, y previsiblemente 32-48 GB para el pipeline completo de video y audio.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano de pesos, encajan A100 40/80 GB, H100 80 GB y, en el limite, RTX 4090 de 24 GB con cuantizacion adicional o descarga por capas.
- Cabe en GPU de consumo: si para el checkpoint puro (16,22 GiB en uint8 crudo cabe en una RTX 4090 de 24 GB), pero el margen para activaciones es ajustado; no se confirma en la documentacion.
- Opciones de despliegue: ComfyUI (libreria declarada), con el motor TheoremFlow-Omega para la aceleracion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un DiT de difusion.
- Latencia y throughput: 70,11 s por clip de 124 fotogramas a 24 fps con 20 pasos (video 864x480 mas audio estereo 32 kHz) usando TheoremFlow-Omega; 625,4 s con el muestreo baseline de 20 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Rung-Omega | 33,1B totales / 20,11B activos | no disponible | Joint-tANS 14,98 GiB / uint8 16,22 GiB | other | Hugging Face (yeowon) |
| MiniMax-H3 BF16 Teacher | 33,1B totales / 20,11B activos | no disponible | BF16 37,46 GiB | other (heredada) | Comfy-Org/MiniMax-H3 |
| MiniMax-H3 int8_convrot (oficial #1) | 33,1B totales / 20,11B activos | no disponible | INT8 19,53 GiB | other (heredada) | Comfy-Org/MiniMax-H3 |
| Otros modelos de video-audio DiT | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion disponible no incluye referencias a modelos competidores de generacion conjunta de video y audio.

## Limitaciones y advertencias

- Licencia "other": las condiciones exactas de uso comercial no estan detalladas en el extracto; es necesario consultar la licencia del modelo base Comfy-Org/MiniMax-H3 antes de cualquier despliegue productivo.
- La cuantizacion ternaria de 4 trits introduce perdida de fidelidad respecto al BF16 Teacher; aunque la model card declara que supera a int8_convrot en algunas metricas, los valores completos de Rung Omega no aparecen en el extracto y no pueden verificarse.
- Riesgo de artefactos generativos propios de los modelos de difusion: incoherencias temporales, desincronizacion labial o distorsiones en el audio en escenas complejas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto del DiT; los idiomas de voz documentados son en, ko, zh y ja, sin garantia para otros.
- El motor TheoremFlow-Omega es una implementacion propia del autor; su correctitud y reproducibilidad no estan avaladas por un tercero ni por un paper revisado por pares.
- El modelo tiene 0 descargas y 8 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- El repositorio ocupa 17,4 GB, por encima del tamano del checkpoint, debido a los assets de demostracion (videos, imagenes y audio).
- No se documentan garantias de seguridad, filtros de contenido ni evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeowon/MiniMax-H3-Rung-Omega
- Modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3
- Discusiones de la comunidad: https://huggingface.co/yeowon/MiniMax-H3-Rung-Omega/discussions
- Documentacion en coreano: ./README_ko.md
- Documentacion en chino: ./README_zh.md
- Documentacion en japones: ./README_ja.md
- Video de demostracion: https://huggingface.co/yeowon/MiniMax-H3-Rung-Omega/resolve/main/assets/minimax_h3_viral_16x9.mp4
- Pagina de apoyo del autor: https://buymeacoffee.com/tripleyoung
