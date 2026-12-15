# thiefyzheng/Qwen4-35B-A3B-scoria

## Resumen

Qwen4-35B-A3B-scoria es un repositorio de pesos cuantizados en formato propietario `.scoria` del modelo Qwen4-35B-A3B (variante `qwen4exp`), un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token. Lo publica el desarrollador independiente thiefyzheng y su proposito es ejecutar el modelo en una unica GPU AMD RX 7900 XTX (24 GiB, `gfx1100`) mediante el motor de inferencia scoria, escrito en ROCm/HIP puro sin dependencias de CUDA.

El repositorio incluye tres packs de cuantizacion (48 GB, 44 GB y 43 GB) junto con tokenizer y ficheros de configuracion, de modo que no es necesario descargar el checkpoint BF16 original de 110 GB. El pack por defecto (`iqks3-dk20-hcu10-h6-mq4-i8g64`) emplea expertos enrutados en IQ5_KS/IQ5_K con calibracion imatrix y logra un KLD de 0,01408 frente a BF16 en codigo, un 13 % mejor que UD-Q4_K_XL de Unsloth con un tamaño equivalente (5,31 bpw). Es relevante porque demuestra inferencia de un MoE de 35B en hardware AMD de consumo con decodificacion especulativa MTP y un rendimiento medido de 208,9 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, variante `qwen4exp`) con capas GDN, expertos compartidos, hyper-connections, capa MTP y encoder de vision |
| Parametros totales | 35B (aproximado, segun el nombre del modelo) |
| Parametros activos | 3B (aproximado, segun el nombre del modelo) |
| Longitud de contexto | 262K tokens (perfil `iq5` con streaming de KV en INT8) |
| Tipos de cuantizacion | IQ5_KS, IQ5_K, Q4_K, Q8_0, q6g32, i8g64, f16 (formato `.scoria`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.scoria` (packs propietarios del motor scoria); el checkpoint original es BF16 de 110 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas (0-39) y tres proyecciones por experto (gate, up, down), ademas de expertos compartidos, tensores de hyper-connection (`input_mix_weight_up`), una capa MTP para decodificacion especulativa y un encoder de vision en BF16 que se ejecuta de forma perezosa en CPU. La model card menciona tambien una tabla PLE de n-gramas de 20,3 GiB almacenada en Q8_0 en RAM del host. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de este repositorio no esta en el entrenamiento sino en la cuantizacion: los expertos enrutados usan una rejilla no lineal de 5 bits de ik_llama.cpp (IQ5_KS, bloques de 32 pesos) calibrada con una matriz de importancia mixta (codigo, chat y prosa), con la proyeccion down promovida a IQ5_K (5,5 bpw) en las primeras 20 capas, los tensores de hyper-connection en f16 en las primeras 10 capas y el lm_head en q6g32. El resto de matrices en GPU van en int8 con una escala por cada 64 pesos. Los expertos de la capa MTP se cuantizan en Q4_K porque solo generan borradores especulativos.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Procesamiento de vision mediante un encoder BF16 incluido en el pack (ejecucion perezosa en CPU).
- Decodificacion especulativa con capa MTP integrada (MTP 3 en las mediciones).
- Contexto largo de hasta 262K tokens con streaming de KV en INT8 y cache GPU de 2048 grupos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estacion de trabajo AMD: ejecutar un MoE de 35B en una RX 7900 XTX con 48 GiB de RAM del sistema usando el pack por defecto y el perfil `iq5`, sin GPU NVIDIA ni CUDA.
- Analisis de codigo en repositorios grandes: el contexto de 262K tokens permite cargar ficheros completos o varios modulos en una sola pasada para tareas de revision, refactorizacion o explicacion.
- Asistentes conversacionales de contexto largo: el streaming de KV en INT8 mantiene el consumo de VRAM acotado en conversaciones multi-turno extensas sobre una unica GPU de 24 GiB.
- Procesamiento de documentos con imagenes: el encoder de vision BF16 en CPU permite extraer informacion de capturas, diagramas o paginas escaneadas sin ocupar VRAM adicional.
- Servicio de inferencia de baja latencia en LAN: el servidor `tools/serve.py` expone el modelo por HTTP en el puerto 8090 con 208,9 tok/s en decodificacion especulativa, adecuado para uso interno de un equipo.
- Entornos con VRAM limitada: el pack `g4u5d5` (43 GB, 5,0 bpw) con perfil `desktop` ocupa unos 21,5 GiB de VRAM con KV en FP16, pensado para escritorios sin iGPU y con 32 GiB de RAM de host.
- Investigacion en cuantizacion: el repositorio incluye `research/QUANT-RESEARCH.md` y resultados KLD crudos para reproducir comparativas entre familias de cuantizacion (GPTQ, Hadamard, HQQ, MXFP4, NVFP4).

## Benchmarks y rendimiento

Calidad frente a BF16 (24 fragmentos de 512 tokens de codigo y Wikitext retenidos; KLD de la distribucion del siguiente token frente a BF16, con error estandar de ±0,0014 en diferencias pareadas):

| Expertos | bpw | KLD codigo | top-1 codigo | KLD wiki | top-1 wiki |
|---|---:|---:|---:|---:|---:|
| `q5g64` (pack `g5u5d5`) | 5,25 | 0,01689 | 95,96 % | 0,04173 | 92,39 % |
| Unsloth UD-Q4_K_XL | 5,32 | 0,01619 | 95,83 % | 0,03575 | 92,86 % |
| Pack por defecto | 5,31 | 0,01408 | 96,24 % | 0,03244 | 93,07 % |
| Expertos BF16 (resto igual) | no disponible | 0,0122 | no disponible | 0,0218 | no disponible |

Rendimiento medido en RX 7900 XTX con reloj de VRAM de fabrica, perfil `iq5`, MTP 3, 24 prompts variados de 512 tokens: 208,9 tok/s con decodificacion especulativa (frente a 208,5-209,8 de `g5u5d5`), 159 tok/s en decodificacion simple y 1,40 s de prefill para un prompt de 5,6K tokens en fragmentos de 512.

## Requisitos de hardware

- VRAM para inferencia: 22,60 GiB en GPU con el pack por defecto (`iq5`); unos 21,5 GiB con el pack `g4u5d5` y KV en FP16 (perfil `desktop`).
- RAM del host: 22,06 GiB para la tabla PLE en Q8_0; el pack por defecto requiere al menos 48 GiB de RAM del sistema, y `g4u5d5` con perfil `ram32` funciona con 32 GiB.
- GPU objetivo: AMD RX 7900 XTX (24 GiB, `gfx1100`). No se mencionan GPU NVIDIA; el motor scoria es ROCm/HIP puro. Se menciona compatibilidad opcional con descarga de prefill a una RTX 5060M.
- Cabe en GPU de consumo: si, en la RX 7900 XTX; no hay datos para otras GPU de consumo.
- Despliegue: motor scoria (compilado con `-DCMAKE_HIP_ARCHITECTURES=gfx1100`), servidor HTTP via `tools/serve.py`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.scoria`.
- Latencia y throughput: 208,9 tok/s con MTP 3, 159 tok/s en decodificacion simple, prefill de 5,6K tokens en 1,40 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-scoria (pack por defecto) | 35B totales / 3B activos | 262K | Apache 2.0 | `.scoria` | KLD codigo 0,01408; 208,9 tok/s en 7900 XTX |
| Qwen4-35B-A3B cuantizado con Unsloth UD-Q4_K_XL | 35B / 3B | no disponible | Apache 2.0 (modelo base) | GGUF | KLD codigo 0,01619; 5,32 bpw |
| Qwen4-35B-A3B pack `g5u5d5` | 35B / 3B | 262K (perfil `q5-stream`) | Apache 2.0 | `.scoria` | KLD codigo 0,01689; 208,5-209,8 tok/s |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El formato `.scoria` es propietario del motor scoria; no es compatible con llama.cpp, vLLM, Ollama ni TGI, lo que limita la portabilidad.
- El motor requiere compilarse especificamente para `gfx1100` (ROCm/HIP); no hay soporte CUDA declarado.
- Los packs estan optimizados y medidos unicamente para la RX 7900 XTX; el comportamiento en otras GPU AMD no esta documentado.
- El pack por defecto exige al menos 48 GiB de RAM del sistema por la tabla PLE en Q8_0.
- La decodificacion especulativa MTP se ha medido con MTP 3; no hay datos de configuraciones alternativas.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni calidad en tool calling o agentes.
- La licencia Apache 2.0 del repositorio cubre los pesos cuantizados; no se detallan restricciones adicionales del modelo base.
- El modelo tiene solo 27 descargas y 0 likes, por lo que no existe validacion comunitaria extensa del pack.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thiefyzheng/Qwen4-35B-A3B-scoria
- Motor scoria (GitHub): https://github.com/thiefyzheng/scoria
- Estudio de cuantizacion: `research/QUANT-RESEARCH.md` (dentro del repositorio scoria)
- Resultados KLD crudos: `research/kld/` (dentro del repositorio scoria)
