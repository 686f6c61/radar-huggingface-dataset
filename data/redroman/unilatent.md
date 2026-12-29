# RedRoman/UniLatent

## Resumen

UniLatent es un modelo de adaptacion de espacios latentes desarrollado por Zihao He y Songhua Liu, del School of Artificial Intelligence de la Shanghai Jiao Tong University, y distribuido bajo el identificador RedRoman/UniLatent en Hugging Face. No es un modelo generativo en el sentido habitual, sino un "hub" latente en espacio canonico que permite la interoperabilidad sin pixeles entre 13 VAE heterogeneos de imagen 2D y video 3D: 6 preentrenados y 7 no vistos durante el entrenamiento.

Tecnicamente, el sistema se apoya en un sustrato espaciotemporal congelado y compartido de 53,98M de parametros al que se conectan adaptadores por VAE (DW-LoRA fusionables) que mapean cada espacio latente propietario al espacio canonico comun. El resultado es una arquitectura de coste O(N) en lugar de O(N²), con 144 rutas dirigidas componibles y 116 evaluadas, lo que evita tener que entrenar una pareja de traduccion por cada combinacion de VAE.

Su relevancia actual radica en que los pipelines de difusion (FLUX, SDXL, Wan, HunyuanVideo, CogVideoX, LTX, Mochi) usan latentes incompatibles entre si, lo que bloquea el intercambio de latentes, LoRAs y resultados intermedios. UniLatent propone un estandar de facto ligero (2,8 GB de repo, licencia MIT) para saltar entre esos espacios sin pasar por el dominio de pixeles, lo que abre la puerta a composicion de modelos y a LoRA cruzada entre familias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sustrato espaciotemporal dual-half congelado (f_enc, f_dec) mas adaptadores DW-LoRA fusionables por VAE |
| Parametros totales | 53,98M en el sustrato compartido + 38,72M en el estado anchor/plugins conocidos + 18,39M a 51,37M de parametros de E/S por adaptador |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (no aplica en el sentido de contexto textual; perfiles temporales con T = 17, 31, 33, 49, 65, 81) |
| Tipos de cuantizacion | No disponible (checkpoints en FP32; el repositorio no documenta cuantizaciones GGUF, INT8 ni FP16/BF16) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | PyTorch puro en estado EMA (.pt), mas perfiles temporales en .npz; no se distribuyen pesos base de terceros |
| Rango de LoRA | r = 48 y r = 64 segun adaptador (11,52M a 15,51M de parametros LoRA) |
| Tamano del repositorio | 2,8 GB |
| Pipeline en Hugging Face | any-to-any |

## Arquitectura y entrenamiento

UniLatent define un espacio latente canonico compartido al que se proyectan 13 VAE distintos mediante adaptadores ligeros. La pieza central es un sustrato espaciotemporal congelado de 53,98M de parametros (FP32, 206,2 MiB) que actua como sustrato comun B_theta = (f_enc, f_dec). Sobre el se ancla el estado de identidad de Wan 2.1 (38,72M de parametros, 148,0 MiB) y se montan adaptadores por VAE que combinan una interfaz de entrada/salida (entre 18,39M y 51,37M de parametros) con un DW-LoRA de rango 48 o 64. El modo de injerto (graft mode) varia por codec: factorizaciones 2x, 4x, 8x, ViT-18 o Pure-IO segun la rejilla latente del VAE de origen.

Los 13 VAE cubiertos son MiniMax-H3 (3D ViT, 17 fotogramas, 32 canales), Wan 2.2 (que sirve tambien de base para MAGI-2 y TurboVAED), CogVideoX, HunyuanVideo, LTX-2.3 y LTX-2.5, LTX-2, LTX-Video, Mochi-1, FLUX.1, SD 2.1, SDXL 1.0 y DC-AE 32x. El sistema soporta strides temporales heterogeneos (4f, 6f, 8f, 17f) mediante 27 perfiles de soporte temporal causal en .npz con T = 17, 31, 33, 49, 65 y 81, que alimentan nucleos de base de fase continua analiticos. La innovacion clave es el coste de incorporacion O(N) con "anchor-only onboarding", frente al O(N²) de entrenar una traduccion por par de VAE, con 144 rutas dirigidas componibles y 116 evaluadas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, algo por otro lado esperable en un sistema de alineamiento latente y no de modelado de lenguaje.

## Capacidades

- Traduccion entre espacios latentes de 13 VAE de imagen y video sin reconstruccion en pixeles.
- Composición de rutas latentes: 144 rutas dirigidas componibles (116 evaluadas), lo que permite encadenar A hacia B hacia C dentro del espacio canonico.
- Incorporacion de nuevos VAE no vistos mediante onboarding anclado, con 7 codecs no vistos ya soportados (MiniMax-H3, HunyuanVideo, LTX-2/2.3/2.5, LTX-Video, Mochi-1, FLUX.1).
- Compatibilidad con adaptadores LoRA y con el ecosistema diffusers para integrar las proyecciones en pipelines existentes.
- Soporte de modos 3D (video) y 2D (imagen) con manejo explicito de rejillas temporales heterogeneas.
- Perfiles de soporte temporal causal para strides de 4, 6, 8 y 17 fotogramas.
- No es un modelo de lenguaje: no hay generacion de texto, tool calling, razonamiento multi-paso ni capacidades multilingues documentadas.

## Casos de uso

- Reutilizacion de LoRAs entre familias de modelos: un LoRA entrenado sobre SDXL puede aplicarse indirectamente sobre FLUX.1 traduciendo a traves del espacio canonico de UniLatent, evitando reentrenar la adaptacion.
- Composición de pipelines hibridos: usar el VAE de FLUX.1 para codificar una imagen y el de Wan 2.2 para inicializar un fotograma de video, sin pasar por pixeles y sin perdida de la estructura latente.
- Inicializacion cruzada de video a partir de imagen: codificar con un VAE 2D (SDXL o FLUX) y decodificar en el espacio latente de un VAE 3D (CogVideoX o HunyuanVideo) para arrancar generacion temporal con coherencia de contenido.
- Aceleracion de investigacion en difusion: comparar el comportamiento de distintos VAE 3D sobre un mismo latente canonico sin reentrenar cada pareja, reduciendo el coste O(N²) a O(N).
- Estandarizacion de latentes en almacenamiento intermedio: guardar representaciones en el espacio canonico (53,98M de sustrato frente a cientos de millones por VAE completo) y decodificar bajo demanda con el adaptador correspondiente.
- Mezcla de modelos por partes: combinar un modelo de generacion de imagen con un VAE de video de distinta casa comercial dentro de una misma tuberia de edicion o restyling, aprovechando las rutas componibles.
- Integracion en herramientas de interoperabilidad tipo diffusers: exponer un unico punto de entrada latente para herramientas que hoy deben soportar N codecs distintos por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona 116 rutas evaluadas de las 144 composibles, pero no aporta tablas numericas con FID, PSNR, LPIPS ni metricas comparables, ni referencias a benchmark de lenguaje.

## Requisitos de hardware

- El sustrato congelado y los adaptadores son pequenos en comparacion con un VAE completo: 206,2 MiB (sustrato) + 148,0 MiB (estado anchor) + entre 114,5 MiB y 248,5 MiB por adaptador. El conjunto completo de codificador, descodificador y adaptador cabe holgadamente en cualquier GPU consumer actual.
- Para inferencia con un solo adaptador son suficientes 8 GB de VRAM; con el conjunto completo de 13 adaptadores mas sustrato, el estado residente se situa por debajo de 5 GB en FP32.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100 y cualquier GPU con >= 8 GB de VRAM; tambien se documenta ejecucion en acceleradores NPU (torch.device("npu:0")).
- Opciones de despliegue: carga nativa en PyTorch con el codigo oficial (scripts.train_fm_gate.load_fm_foundation y _load_merged_adapter_bundle); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- La fusion de DW-LoRA por capa tiene un sobrecoste declarado de 0,0 ms tras el merge, por lo que la latencia en inferencia se limita basicamente a la del VAE subyacente sobre el que se integre, no al propio hub.
- No se publican cifras de throughput ni latencia end-to-end en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| UniLatent | 53,98M sustrato + adaptadores de 18,39M a 51,37M | No aplica | MIT | Hugging Face (RedRoman/UniLatent) | Hub latente entre 13 VAE 2D/3D, onboarding O(N) |
| Wan 2.2 | No disponible en esta ficha | No disponible | No disponible | Hugging Face, codigo abierto | Generacion de video 3D; usado aqui como ancla de identidad |
| FLUX.1 | No disponible en esta ficha | No disponible | No disponible | Hugging Face, codigo abierto | Generacion de imagen 2D, VAE 8x 16ch |
| SDXL 1.0 | No disponible en esta ficha | No disponible | No disponible | Hugging Face, codigo abierto | Generacion de imagen 2D, VAE 8x 4ch |

No se identifican en la informacion disponible competidores directos que propongan un espacio latente canonico multi-VAE; los modelos listados son codecs que UniLatent usa como destino u origen de las traducciones, no alternativas funcionales al hub.

## Limitaciones y advertencias

- Cobertura cerrada a los 13 VAE listados: incorporar un VAE nuevo requiere ejecutar el onboarding anclado (etiquetas de rejilla, stride temporal, LoRA, modo de injerto), no es automatico.
- La transformacion latente no es exenta de perdida: no se publican metricas de reconstruccion (PSNR, LPIPS) que cuantifiquen la fidelidad de la ruta traducida frente a trabajar en el espacio nativo.
- Ausencia total de benchmarks publicados en la informacion disponible, lo que impide evaluar objetivamente el rendimiento frente a alternativas.
- No hay documentacion sobre cuantizaciones: los checkpoints son FP32 y no se ofrece version BF16/FP16 ni GGUF; el despliegue en entornos con poca memoria puede requerir conversion manual.
- El repositorio tiene solo 2 descargas y 2 "likes" en Hugging Face y fue creado el 25 de diciembre de 2026: es un lanzamiento muy reciente, con poca validacion comunitaria.
- El codigo depende del paquete scripts del repositorio oficial (scripts.train_fm_gate); la API publica con la que se integrara en diffusers no esta documentada en la model card.
- No es un modelo de proposito general: no genera texto, no soporta tool calling ni agentes, y no se ha disenado para tareas de lenguaje.
- Riesgo de alucinacion no aplicable en el sentido habitual del termino; el riesgo equivalente seria la deriva latente acumulada al encadenar muchas rutas componibles, algo que la model card no cuantifica.
- No se describen sesgos conocidos ni restricciones de uso comercial; la licencia MIT permite uso comercial, pero conviene verificar que los VAE base de terceros (FLUX, SDXL, Wan, etc.) imponen sus propias condiciones cuando se usan sus pesos reales.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/RedRoman/UniLatent
- Paper (arXiv): https://arxiv.org/abs/2612.40750
- Repositorio GitHub del proyecto: https://github.com/RedRoman/unilatent
- Licencia MIT en el repositorio: https://huggingface.co/RedRoman/UniLatent/blob/main/LICENSE
- Comprobacion de checksums: https://huggingface.co/RedRoman/UniLatent/blob/main/SHA256SUMS.txt
- Manifiesto de pesos: https://huggingface.co/RedRoman/UniLatent/blob/main/manifest.json
