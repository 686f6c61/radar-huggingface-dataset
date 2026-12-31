# rootonchair/pi-H3-nunchaku-lite-int4

## Resumen

pi-H3 1.5 Nunchaku Lite INT4 es una cuantizacion INT4 de pi-H3 1.5, un transformer de generacion de video y audio de 20.000 millones de parametros que solo necesita 2 o 4 pasos de muestreo. El modelo base lo desarrolla Lakonik sobre MiniMax-H3, y esta version cuantizada la publica el usuario rootonchair dentro del ecosistema Nunchaku Lite. La ficha corresponde a la variante `rootonchair/pi-H3-nunchaku-lite-int4`, publicada el 28 de diciembre de 2026 y actualizada dos dias despues.

La aportacion principal es reducir el coste de inferencia de un modelo de 20B mediante SVDQuant INT4 sin datos de calibracion: suavizado por rango de pesos, una rama de bajo rango de rango 32 y grupos INT4 de 64 elementos. Incluye tambien un codificador de texto en NF4. El repositorio entrega ocho variantes de transformer (2 o 4 pasos, con o sin rotacion Hadamard, con pixel head integrada o con VAE de video original) y ocupa 110,7 GB.

La relevancia practica esta en la licencia y en el hardware: segun la model card, los pesos son derivados de MiniMax H3 y la licencia comunitaria correspondiente no otorga derechos en la UE, el Reino Unido, Corea del Sur ni Estados Unidos, lo que condiciona su uso en produccion para desarrolladores europeos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer 3D de difusion para video y audio (clase `_MiniMaxH3Transformer3DModelMod`, basada en MiniMax-H3) |
| Parametros totales | 20.000 millones (modelo base pi-H3 1.5 segun la model card); parametros de la version cuantizada no disponibles |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (SVDQuant, grupos de 64, rama de bajo rango de rango 32); codificador de texto en NF4; variante NVFP4 en otro repositorio (`rootonchair/pi-H3-nunchaku-lite-nvfp4`) |
| Idiomas soportados | No disponibles |
| Licencia | MiniMax H3 Community License Agreement (licencia "other"); sin derechos en UE, Reino Unido, Corea del Sur ni Estados Unidos |
| Formato de pesos | safetensors (`diffusion_pytorch_model.safetensors`) con `config.json`; libreria `diffusers` |

Variantes incluidas en el repositorio:

| Carpeta | Modelo | Pasos | Carga con | Salida de video |
|---|---|---|---|---|
| raiz | 4step-dwd, INT4 | 4 | Diffusers o nunchaku-lite | pixel head en el transformer |
| `4step-dwd-hadamard/` | 4step-dwd, INT4 + Hadamard | 4 | solo nunchaku-lite | pixel head en el transformer |
| `2step-dwd/` | 2step-dwd, INT4 | 2 | Diffusers o nunchaku-lite | pixel head en el transformer |
| `2step-dwd-hadamard/` | 2step-dwd, INT4 + Hadamard | 2 | solo nunchaku-lite | pixel head en el transformer |
| `4step/` | 4step, INT4 | 4 | Diffusers o nunchaku-lite | VAE de video original |
| `4step-hadamard/` | 4step, INT4 + Hadamard | 4 | solo nunchaku-lite | VAE de video original |
| `2step/` | 2step, INT4 | 2 | Diffusers o nunchaku-lite | VAE de video original |
| `2step-hadamard/` | 2step, INT4 + Hadamard | 2 | solo nunchaku-lite | VAE de video original |
| `text_encoder/` | codificador de texto, NF4 | | Transformers | |

Otros datos de la model card: el adaptador pi-H3 ya esta fusionado en los pesos, la cuantizacion se hizo sin datos de calibracion, el VAE de video original es una descarga independiente de 9,7 GiB desde `MiniMaxAI/MiniMax-H3` y se recomienda `diffusers==0.40.0`, `nunchaku-lite==0.6.1`, `kernels` y `bitsandbytes`.

## Arquitectura y entrenamiento

El modelo es un transformer de difusion tridimensional que genera video y audio de forma conjunta, con variantes destiladas de 2 y 4 pasos ("2step", "4step") y una familia "dwd" que incorpora la pixel head directamente en el transformer, evitando el VAE de video. Sobre el modelo base pi-H3 1.5 de Lakonik, esta version aplica SVDQuant INT4: suavizado de rangos de pesos, una rama de bajo rango de rango 32 que absorbe los valores atipicos y cuantizacion INT4 en grupos de 64. El proceso no uso datos de calibracion.

La mitad "Hadamard" de las variantes anade una rotacion Hadamard aplicada en tiempo de carga solo por nunchaku-lite; Diffusers no la aplica y produciria ruido. El repo no indica el numero de tokens de entrenamiento del modelo original ni los detalles del dataset, y la model card no describe metodos de alineacion como RLHF o DPO. El codificador de texto esta en NF4 y se carga con Transformers, presumiblemente un Qwen3-VL segun las clases usadas en el ejemplo de codigo.

## Capacidades

- Generacion de texto a video con audio asociado, con prompts estructurados que describen planos, paisaje sonoro y musica no diegetica.
- Generacion en muy pocos pasos: 2 o 4 pasos de denoising mediante variantes destiladas.
- Dos modos de salida: con pixel head integrada en el transformer o con el VAE de video original (descarga adicional de 9,7 GiB).
- Ejecucion con dos cargadores: Diffusers (variantes sin Hadamard) o nunchaku-lite (todas las variantes, incluida la rotacion Hadamard).
- Cuantizacion INT4 con SVDQuant y codificador de texto NF4 para reducir huella de memoria.
- Soporte de prompts multimodales detallados siguiendo la guia de prompting de MiniMax H3.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del ingles de los ejemplos.

## Casos de uso

- Prototipado rapido de clips de video con audio en estaciones de trabajo de un solo equipo: las variantes de 2 y 4 pasos permiten generar en pocas iteraciones y el pico de memoria indicado es de unos 21 GiB, adecuado para una GPU de gama alta.
- Investigacion sobre cuantizacion de modelos de difusion: el repositorio ofrece una comparativa controlada INT4 con y sin rotacion Hadamard y con y sin rama `dwd`, util para medir degradacion de calidad. Solo si la licencia lo permite en la jurisdiccion del investigador.
- Evaluacion de toolchains open source (Diffusers, nunchaku-lite, LakonLab): sirve como caso real de integracion de pesos SVDQuant con hooks de contiguidad y carga en `init_empty_weights`.
- Generacion de video publicitario o de stock de corta duracion con control fino de planos y paisaje sonoro mediante prompts estructurados.
- Benchmarking de inferencia en GPU: los distintos subfolders y la variante NVFP4 en otro repo permiten medir latencias de 2 frente a 4 pasos y de pixel head frente a VAE.
- Uso academico no comercial: con la licencia comunitaria, en regiones donde la licencia otorgue derechos y respetando la politica de uso aceptable.
- Integracion en pipelines de investigacion sobre video-audio generativo con el VAE original de MiniMax-H3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se proporcionan metricas de calidad (FVD, CLIP-score, metricas de audio) ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: la model card indica un pico de aproximadamente 21 GiB de VRAM ejecutando primero el codificador de texto y liberandolo antes de cargar el transformer (`del text`, `gc.collect()`, `torch.cuda.empty_cache()`).
- Descarga: el repositorio ocupa 110,7 GB en total; el VAE original suma 9,7 GiB adicionales.
- GPU recomendadas: no hay lista oficial; por el pico de 21 GiB encaja en GPUs de 24 GB o mas (por ejemplo RTX 3090/4090, A5000, A6000, A100). Las GPUs de la serie RTX 50 o superiores tienen ademas la variante NVFP4 en `rootonchair/pi-H3-nunchaku-lite-nvfp4`.
- No cabe en GPUs de consumo de 8, 12 o 16 GB segun el dato de pico indicado.
- Opciones de despliegue: `diffusers==0.40.0` con LakonLab y `nunchaku-lite==0.6.1`; las variantes `-hadamard` solo con nunchaku-lite. Requiere instalar `kernels` y `bitsandbytes` y activar `DIFFUSERS_TRUST_REMOTE_KERNELS=true`. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM, no para este pipeline de difusion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi-H3 1.5 Nunchaku Lite INT4 (este) | 20B (base) | 2 o 4 | No disponible | MiniMax H3 Community License (sin derechos en UE, RU, Corea del Sur ni EE. UU.) | Hugging Face, 885 descargas, 0 likes |
| pi-H3 1.5 Nunchaku Lite NVFP4 (`rootonchair/pi-H3-nunchaku-lite-nvfp4`) | 20B (base) | No disponible | No disponible | MiniMax H3 Community License | Hugging Face; pensado para RTX 50 o superiores |
| Lakonik/pi-H3 (modelo base) | 20B | No disponible | No disponible | MiniMax H3 Community License | Hugging Face |
| MiniMaxAI/MiniMax-H3 (modelo original) | No disponible | No disponible | No disponible | MiniMax H3 Community License | Hugging Face; VAE de 9,7 GiB |

No hay mas comparativas disponibles en la informacion proporcionada; en particular, no se dispone de benchmarks que permitan comparar calidad frente a los modelos originales sin cuantizar.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos son derivados de MiniMax H3 y la MiniMax H3 Community License Agreement no otorga derechos en la Union Europea, el Reino Unido, Corea del Sur ni los Estados Unidos, lo que bloquea el uso comercial directo para un publico espanol. Cualquier despliegue debe revisar el `LICENSE.md` y la politica de uso aceptable.
- Las variantes `-hadamard` cargadas con Diffusers producen ruido porque Diffusers no aplica la rotacion; solo cargan con nunchaku-lite.
- LakonLab pasa a algunas capas una vista con stride que `nunchaku-lite 0.6.1` y `diffusers 0.40.0` interpretan mal sin aviso; la model card propone registrar un hook `forward_pre_hook` que llame a `contiguous()` sobre la entrada de `SVDQW4A4Linear`. Sin ese parche el resultado puede ser incorrecto sin lanzar error.
- Dependencia de LakonLab para la clase del modelo, que no existe en Diffusers de serie; tambien hay que fijar `DIFFUSERS_TRUST_REMOTE_KERNELS=true` antes de importar Diffusers.
- La cuantizacion se hizo sin datos de calibracion; no se publican metricas de calidad que cuantifiquen la degradacion frente al modelo original.
- Riesgo de alucinacion en video y audio generados, especialmente en escenas complejas o prompts ambiguos; se recomienda seguir la guia de prompting oficial de MiniMax H3.
- Idiomas soportados y cobertura multilingue no disponibles.
- Las descargas son escasas (885) y no hay likes ni comunidad que valide el repositorio; el modelo se publico dos dias antes de la fecha de referencia.
- El VAE de video original no esta incluido: hay que descargar 9,7 GiB adicionales desde `MiniMaxAI/MiniMax-H3`.
- El recuento de parametros del repositorio no esta verificado; los datos de tamano del modelo provienen de la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rootonchair/pi-H3-nunchaku-lite-int4
- Modelo base pi-H3: https://huggingface.co/Lakonik/pi-H3
- Modelo original MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax H3 Community License Agreement: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Variante NVFP4: https://huggingface.co/rootonchair/pi-H3-nunchaku-lite-nvfp4
- Guia de prompts de MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md
- Repositorio LakonLab: https://github.com/Lakonik/LakonLab#installation
