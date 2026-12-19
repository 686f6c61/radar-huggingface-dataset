# WaveCut/ACE-Music-V1-Flash-OrbitQuant-W4A8

## Resumen

ACE-Music-V1-Flash-OrbitQuant-W4A8 es una version cuantizada del modelo de generacion de musica a partir de texto ACE Music v1 Flash, desarrollado originalmente por TimeDomain (ACE Music) y cuantizado por el usuario WaveCut. En concreto, este repositorio contiene unicamente el DiT (Diffusion Transformer) de 2 000 millones de parametros del modelo base, con sus 150 proyecciones del backbone almacenadas en formato OrbitQuant W4A8: pesos de 4 bits con rotacion y cuantizacion Lloyd-Max, redondeo GPTQ y activaciones de 8 bits con absmax, junto con un matmul fusionado en Triton.

La relevancia de esta publicacion radica en la reduccion de memoria: el DiT pasa de 3,51 GiB en BF16 a 1,60 GiB en W4A8, y el pico del proceso DiT baja de 4,30 GiB a 2,40 GiB. En la pipeline completa de generacion de canciones, el pico de memoria en GPU baja de 9,6-10,3 GiB a 7,5-8,2 GiB en una RTX 4090, manteniendo practicamente el mismo tiempo de generacion (33,2 s frente a 34,3 s para una cancion de 234 s con voces), ya que la pipeline esta limitada por el modelo de lenguaje.

El artefacto no es un modelo autonomo: sustituye al DiT dentro del worker de audio en PyTorch del release original, mientras que el modelo de lenguaje en bucle, los codificadores de texto y el decodificador de audio son los del release de ACE Music v1 Flash. El repositorio ocupa 0,7 GB y la licencia es la ace-music-v1-flash-community-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 2B con proyecciones GDN y atencion; cuantizacion OrbitQuant W4A8 (GPTQ) |
| Parametros totales | 2 000 millones (DiT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8: pesos de 4 bits (rotacion + Lloyd-Max + redondeo GPTQ), activaciones de 8 bits absmax |
| Idiomas soportados | no disponible |
| Licencia | ace-music-v1-flash-community-license (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente cuantizado es un Diffusion Transformer de 2 000 millones de parametros que forma parte de la pipeline de generacion de musica de ACE Music v1 Flash. El DiT original se entrena en BF16 y aqui se ha cuantizado a W4A8 mediante OrbitQuant: los pesos se reducen a 4 bits aplicando una rotacion previa y cuantizacion vectorial Lloyd-Max, con redondeo GPTQ para minimizar el error de reconstruccion por proyeccion, mientras que las activaciones se cuantizan a 8 bits con escala absmax. Las 150 proyecciones del backbone se almacenan en 4 bits; el matmul se ejecuta con un kernel fusionado en Triton.

El redondeo GPTQ reduce el error medio de reconstruccion por proyeccion de 0,0042 (round-to-nearest) a 0,00076. El error residual se concentra principalmente en las proyecciones `out_proj` del bloque GDN y `o_proj` de la atencion, pero mantenerlas en BF16 solo aportaba una mejora marginal, por lo que las 150 proyecciones quedan en 4 bits. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de musica a partir de texto (text-to-audio / text-to-music) dentro de la pipeline de ACE Music v1 Flash.
- Generacion de canciones completas con voces, letras y acompanamiento instrumental (se muestran ejemplos de indie pop ruso con voz femenina, synthwave en ingles con baritono masculino y neurofunk instrumental).
- Generacion instrumental sin voces.
- Renderizado por ventanas de audio con condiciones y ruido controlados, lo que permite reproducibilidad por semilla.
- El artefacto no incluye capacidades de texto, codigo, vision ni tool calling: es exclusivamente el DiT de audio.
- No se dispone de informacion sobre capacidades multilingues del modelo (idiomas: no disponibles).

## Casos de uso

- Generacion de canciones completas con voces en produccion musical asistida: el DiT renderiza las ventanas de audio a partir de los tokens musicales generados por el modelo de lenguaje, con un pico de 7,5-8,2 GiB en GPU y ~33 s para una cancion de 234 s en una RTX 4090.
- Despliegue en GPUs de consumo con VRAM limitada: en una RTX 4060 Ti de 16 GB la pipeline completa cabe con 7,5 GiB de pico (5,3 GiB en modo low-VRAM), lo que permite generar canciones de ~234 s en ~73 s.
- Prototipado de bandas sonoras instrumentales: el modo instrumental de 120 s se renderiza en 17 s en RTX 4090, adecuado para iterar rapidamente sobre estilos como neurofunk o electronica.
- Servicios de generacion musical bajo demanda con restricciones de memoria: el ahorro de ~2 GiB respecto al DiT en BF16 permite co-alojar el modelo de lenguaje y el DiT en la misma GPU sin recurrir al modo low-VRAM.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica metricas de fidelidad (log-mel L1 y SNR de latentes) frente al DiT BF16, util para investigar cuantizacion W4A8 en modelos de difusion.
- Fine-tuning o investigacion sobre el DiT cuantizado: al ser safetensors y sustituir directamente al DiT del release, se puede integrar en el codigo de ACE Music v1 Flash en el commit indicado para experimentar con variantes de cuantizacion.

## Benchmarks y rendimiento

Metricas de fidelidad del DiT frente al release BF16 (distancia log-mel L1 multi-resolucion, menor es mejor; SNR de latentes del DiT, mayor es mejor; tres canciones):

| Variante | Log-mel L1 (dB) | SNR de latentes (dB) |
|---|---:|---:|
| Release por defecto (DiT BF16, codificadores de texto 4 bits) | 0,24-0,29 | 30-34 |
| Este DiT, W4A8 GPTQ | 0,74-0,91 | 20,5-23 |
| W4A8 con pesos round-to-nearest (no publicado) | 1,7-2,2 | 13-16 |
| DiT del release, otra semilla (escala de referencia) | 3,6-5,5 | 3,7-6,3 |

Rendimiento y memoria en RTX 4090 (pipeline completa, modelo de lenguaje INT4 en vLLM con 1 GiB de cache KV):

| Configuracion | Pico de memoria GPU | Cancion 234 s | Instrumental 120 s |
|---|---:|---:|---:|
| DiT del release | 9,6-10,3 GiB | 34,3 s | 17,0 s |
| DiT del release, modo low-VRAM | 7,2-7,3 GiB | 38,4 s | 18,3 s |
| Este DiT | 7,5-8,2 GiB | 33,2 s | 17,0 s |
| Este DiT, modo low-VRAM | 6,0 GiB | 36,9 s | 18,4 s |

Rendimiento y memoria en RTX 4060 Ti 16 GB:

| Configuracion | Pico de memoria GPU | Cancion 234 s | Instrumental 119 s |
|---|---:|---:|---:|
| DiT del release | 9,6 GiB | 73,4 s | 36,4 s |
| DiT del release, modo low-VRAM | 6,5 GiB | 88,1 s | 43,2 s |
| Este DiT | 7,5 GiB | 72,7 s | 36,3 s |
| Este DiT, modo low-VRAM | 5,3 GiB | 78,4 s | 38,8 s |

En RTX 4060 Ti, la primera ventana de audio estuvo lista 10-15 s tras la peticion, y el arranque de los dos procesos de modelo tardo 35-37 s con caches de compilacion calientes.

## Requisitos de hardware

- VRAM estimada para el DiT: 1,60 GiB de pesos en GPU (frente a 3,51 GiB en BF16); pico del proceso DiT de 2,40 GiB (frente a 4,30 GiB).
- VRAM estimada para la pipeline completa: 7,5-8,2 GiB en RTX 4090; 6,0 GiB con `ACEMUSIC_LOW_VRAM=1`; 7,5 GiB en RTX 4060 Ti 16 GB; 5,3 GiB con modo low-VRAM.
- GPU recomendadas: RTX 4090 (probada), RTX 4060 Ti 16 GB (probada). No se dispone de datos para A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 4060 Ti 16 GB con la pipeline completa; el DiT aislado cabe en GPUs con ~2,5 GiB libres.
- Opciones de despliegue: codigo de ACE Music v1 Flash (PyTorch + vLLM para el modelo de lenguaje INT4) con el paquete `orbitquant==0.19.1`; el script `run_ace_oq.py` del repositorio lanza el worker de audio con este DiT. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: cancion de 234 s en 33,2 s (RTX 4090) y 72,7 s (RTX 4060 Ti); instrumental de 120 s en 17,0 s (RTX 4090) y 36,3 s (RTX 4060 Ti); primera ventana de audio en 10-15 s tras la peticion.
- Variables de entorno relevantes: `ACEMUSIC_LOW_VRAM=1` (codificadores de texto en RAM del host, DiT y decodificador se turnan en la GPU, pausa del modelo de lenguaje durante el renderizado); `ACEMUSIC_DECODER_HALF=1` no redujo mas el pico; `ACEMUSIC_SPLIT_VOCAB=1` en el ejemplo de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros (DiT) | Contexto | Pico GPU pipeline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music v1 Flash (DiT BF16, release) | 2B | no disponible | 9,6-10,3 GiB (RTX 4090) | ace-music-v1-flash-community-license | Hugging Face (ACE-Music/ACE-Music-V1-Flash) |
| Este modelo (DiT W4A8 GPTQ) | 2B | no disponible | 7,5-8,2 GiB (RTX 4090) | ace-music-v1-flash-community-license | Hugging Face (WaveCut) |
| W4A8 round-to-nearest (no publicado) | 2B | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de generacion de musica a partir de texto en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: log-mel L1 de 0,74-0,91 dB y SNR de latentes de 20,5-23 dB frente a 0,24-0,29 dB y 30-34 dB del release BF16.
- El artefacto no es autonomo: requiere descargar los pesos del release ACE Music v1 Flash (`config.json`, `dit/`, `decoder/`, `lm-int4/`) y el codigo en el commit `54cc0996633b726a1d01c7cec9e05816ef9b758e`, ademas de `orbitquant==0.19.1`.
- Licencia `ace-music-v1-flash-community-license` (license: other): deben revisarse las restricciones de uso comercial en el archivo LICENSE antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- El rendimiento esta limitado por el modelo de lenguaje: la cuantizacion del DiT no reduce el tiempo de generacion, solo la memoria.
- El modo low-VRAM reduce la memoria pero aumenta la latencia (36,9 s frente a 33,2 s en RTX 4090 para la cancion de 234 s).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es una publicacion reciente (creada el 2026-12-11) sin validacion comunitaria extensa.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de texto.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/ACE-Music-V1-Flash-OrbitQuant-W4A8
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Codigo de ACE Music v1 Flash: https://github.com/ACE-Music/ACE-Music-V1-Flash (commit 54cc0996633b726a1d01c7cec9e05816ef9b758e)
- Paper de OrbitQuant: https://arxiv.org/abs/2607.02461 (referencia arxiv:2607.02461)
- Sitio de ACE Music: https://acemusic.ai
- Muestras de audio: https://huggingface.co/WaveCut/ACE-Music-V1-Flash-OrbitQuant-W4A8/resolve/main/samples/ru-indie-bf16.mp3, https://huggingface.co/WaveCut/ACE-Music-V1-Flash-OrbitQuant-W4A8/resolve/main/samples/ru-indie-orbitquant.mp3, https://huggingface.co/WaveCut/ACE-Music-V1-Flash-OrbitQuant-W4A8/resolve/main/samples/en-synthwave-bf16.mp3, https://huggingface.co/WaveCut/ACE-Music-V1-Flash-OrbitQuant-W4A8/resolve/main/samples/en-synthwave-orbitquant.mp3, https://huggingface.co/WaveCut/ACE-Music-V1-Flash-OrbitQuant-W4A8/resolve/main/samples/instr-neurofunk-bf16.mp3, https://huggingface.co/WaveCut/ACE-Music-V1-Flash-OrbitQuant-W4A8/resolve/main/samples/instr-neurofunk-orbitquant.mp3
