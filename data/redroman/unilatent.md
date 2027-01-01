# RedRoman/UniLatent

## Resumen

UniLatent es un conjunto de pesos publicado por RedRoman (Zihao He y Songhua Liu, School of Artificial Intelligence, Shanghai Jiao Tong University) que implementa un "hub" latente en un espacio canonico de complejidad O(N) para interoperar entre 13 VAE heterogeneos de imagen 2D y video 3D sin pasar por el espacio de pixeles. Sobre un sustrato espaciotemporal congelado de 53,98 M de parametros se injertan adaptadores especificos por codec (Wan 2.2, CogVideoX, HunyuanVideo, LTX-2/LTX-2.3/LTX-Video, Mochi-1, MiniMax-H3, FLUX.1, SD 2.1, SDXL 1.0, DC-AE 32x y MAGI-2/TurboVAED), lo que habilita 144 rutas dirigidas componibles (116 evaluadas) entre codificadores y decodificadores que nunca fueron entrenados conjuntamente.

El interes practico es la interoperabilidad: permite codificar con el VAE de un modelo de difusion y decodificar con el de otro, o reutilizar latentes entre familias de generadores, con un coste de incorporacion (onboarding) de un adaptador nuevo de tipo "anchor-only" O(N) en lugar de reentrenar pares. El repositorio de 2,8 GB redistribuye solo checkpoints EMA en PyTorch (sin estados de optimizador ni pesos base de terceros) y se publica bajo licencia MIT, con pipeline `any-to-any` y soporte declarado de integracion con LoRA y `diffusers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sustrato espaciotemporal dual-half congelado (codificador/decodificador) mas adaptadores por VAE con DW-LoRA fusionable; sin transformer autorregresivo |
| Parametros totales | 53,98 M (sustrato) + 38,72 M (plugins Known-6) + adaptadores por codec de 18,39 M a 51,37 M de parametros de E/S cada uno |
| Parametros activos | No aplica (no es MoE). LoRA por adaptador entre 11,52 M y 15,51 M con rangos r=48 y r=64 |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana temporal de 4, 6, 8 o 17 fotogramas segun codec) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | No disponible (modelo de espacio latente multimodal imagen/video, sin interfaz de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), mas perfiles temporales `.npz`; sin safetensors ni GGUF publicados |

## Arquitectura y entrenamiento

UniLatent no es un modelo generativo de texto ni un difusor completo: es una capa de traduccion entre espacios latentes. El nucleo es un sustrato congelado $\mathcal{B}_\Theta = (f_{enc}, f_{dec})$ de 53,98 M de parametros en FP32 (206,2 MiB) que define un espacio canonico compartido. Sobre el se instalan adaptadores por VAE que proyectan el latente nativo de cada codec (con distintas resoluciones espaciales 8x/32x, canales 4/12/16/32/48/128 y pasos temporales de 4, 6, 8 o 17 fotogramas) hacia y desde ese espacio canonico. Los adaptadores combinan capas de E/S (18,39 M a 51,37 M de parametros) con modulos DW-LoRA fusionables (r=48 o r=64) y distintos modos de injerto ("4x-t2", "2x-t2", "8x", "Wide", "Pure-IO" solo codificador en Mochi-1).

La pieza adicional es un conjunto de 27 perfiles de soporte temporal en `.npz` (T=17/31/33/49/65/81) que alimentan nucleos de base de fase continua analitica para reconciliar pasos temporales heterogeneos entre codecs. El repositorio incluye tambien un estado de interfaz "Known-6" (38,72 M) donde Wan 2.1 actua como identidad de ancla. Todos los ficheros son checkpoints EMA puros, con sumas SHA-256 verificables en `SHA256SUMS.txt` y metadatos en `manifest.json`. La model card no detalla volumen de datos de entrenamiento, composicion del dataset ni uso de RLHF/DPO; el articulo asociado es arXiv:2612.40750.

## Capacidades

- Traduccion latente entre 13 VAE de imagen 2D y video 3D, con 144 rutas dirigidas componibles y 116 evaluadas en la publicacion.
- Incorporacion de codecs no vistos durante el entrenamiento ("Unseen") mediante adaptadores "anchor-only" de coste O(N).
- Soporte de modalidades mixtas 2D y 3D con rejillas espaciales de 8x y 32x y strides temporales de 4, 6, 8 y 17 fotogramas.
- Modulos DW-LoRA fusionables, compatibles con flujos de trabajo de LoRA y con `diffusers` segun las etiquetas del repositorio.
- Integracion declarada con Wan 2.1/2.2, FLUX.1, SD 2.1, SDXL 1.0, HunyuanVideo, LTX-Video/LTX-2/LTX-2.3/LTX-2.5, CogVideoX, Mochi-1, MiniMax-H3, MAGI-2/TurboVAED y DC-AE 32x.
- Perfiles de soporte temporal para alinear fases entre codecs con distintos strides.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades de audio; su funcion es exclusivamente de representacion y traduccion de latentes.

## Casos de uso

- Reutilizacion de latentes entre generadores: codificar una imagen con el VAE de SDXL 1.0 y decodificarla con el de FLUX.1 o SD 2.1 usando los adaptadores de la familia 2D, evitando el ciclo pixel -> latente -> pixel.
- Edicion de video con cambios de codec: tomar latentes producidos por CogVideoX y decodificarlos con HunyuanVideo o LTX-Video para comparar reconstrucciones sin reencodear el video original.
- Pipelines de difusion hibridos: encadenar un difusor que opera en latentes de Wan 2.2 con un decodificador de MiniMax-H3, gracias a las 144 rutas dirigidas disponibles.
- Investigacion en espacios latentes: comparar metricas de reconstruccion y fidelidad entre los 13 VAE bajo un mismo espacio canonico, algo que no es posible sin un hub comun.
- Prototipado de LoRA cruzado: entrenar un LoRA sobre adaptadores fusionables DW-LoRA y reutilizar el resultado con otro codec del catalogo.
- Evaluacion reproducible de interoperabilidad: verificar checksums SHA-256 y reproducir las 116 rutas evaluadas del articulo con el manifiesto del repositorio.
- Integracion en `diffusers`: sustituir el decodificador nativo de un pipeline por el adaptador de UniLatent correspondiente sin modificar el bucle de muestreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona 116 rutas evaluadas y 144 composibles, pero no incluye tablas con metricas cuantitativas (PSNR, SSIM, LPIPS, FID ni equivalentes) ni comparaciones numericas con otros metodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia, el sustrato FP32 ocupa 206,2 MiB y los plugins Known-6 148,0 MiB; cada adaptador ocupa entre 114,5 MiB y 248,5 MiB, por lo que un par sustrato + adaptador ronda 0,4-0,5 GiB de pesos en FP32, a lo que hay que sumar los tensores latentes de imagen o video.
- GPU recomendadas: no especificadas por el autor. El codigo de ejemplo usa `torch.device("cuda:0")` con alternativa `npu:0`.
- GPU de consumo: los pesos caben holgadamente en cualquier GPU consumer con 4-8 GB de VRAM; el cuello de botella sera el VAE de terceros con el que se combine, no UniLatent.
- Opciones de despliegue: el repositorio se distribuye como codigo PyTorch (`scripts.train_fm_gate`, funciones `load_fm_foundation` y `_load_merged_adapter_bundle`). No hay soporte publicado de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de latentes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / marco temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniLatent | Hub de alineacion de latentes entre VAE 2D/3D | 53,98 M de sustrato + 38,72 M de plugins + adaptadores de 18,39-51,37 M | No aplica; 4, 6, 8 o 17 fotogramas segun codec | MIT | PyTorch en Hugging Face y ModelScope |
| Adaptadores nativos por codec (p. ej. VAE de FLUX.1, SDXL, Wan) | VAE individuales | No disponible en esta ficha | No disponible | Variable segun cada codec | Distribuidos por cada proyecto |
| Convertidores entre latentes 2D (p. ej. DC-AE frente a SD) | Traduccion directa entre dos codecs | No disponible en esta ficha | No disponible | Variable | No disponible |

No se han identificado alternativas publicas equivalentes que cubran simultaneamente 13 VAE de imagen y video con un sustrato compartido; los convertidores habituales son especificos de un par de codecs y no tienen una licencia unificada como MIT.

## Limitaciones y advertencias

- No es un modelo generativo de texto ni un difusor: no acepta prompts, no realiza razonamiento ni tool calling. Esperar esas capacidades es un error de uso.
- La fidelidad de la traduccion entre codecs con rejillas muy dispares (4 canales frente a 128 canales, o 8x frente a 32x) no esta cuantificada en la model card.
- Mochi-1 se publica en modo "Pure-IO" solo codificador, lo que limita las rutas de salida disponibles para ese codec.
- Los benchmarks de las 116 rutas evaluadas no se incluyen; cualquier comparacion numerica debe obtenerse del articulo arXiv:2612.40750.
- El codigo de carga mostrado en la model card esta truncado (la funcion `load_fm_foundation` y el fragmento de `weights_root`), por lo que hay que consultar el repositorio GitHub para el flujo completo.
- La model card no documenta sesgos, riesgos de alucinacion ni comportamiento en dominios concretos, ya que el modelo no genera contenido semantico por si mismo.
- Al combinar UniLatent con VAE de terceros, las licencias de esos VAE (no necesariamente MIT) siguen aplicando a su uso; UniLatent no redistribuye esos pesos.
- El repositorio tiene 0 descargas y 4 likes en el momento de la consulta: es un artefacto de investigacion reciente sin validacion independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/RedRoman/UniLatent
- Articulo: https://arxiv.org/abs/2612.40750
- GitHub: https://github.com/RedRoman/unilatent
- Espejo en ModelScope: https://modelscope.cn/models/redroman/UniLatent
