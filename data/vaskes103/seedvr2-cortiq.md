# vaskes103/SeedVR2-cortiq

## Resumen

SeedVR2 en formato CMF v2 es una conversion de los modelos de restauracion y superresolucion de video SeedVR2 (ByteDance Seed, 2025) realizadas por el usuario vaskes103 para el runtime cortiq. El repositorio empaqueta dos variantes —la 7B y la 3B— junto con el VAE causal 3-D `ema_vae_fp16` en sendos contenedores `.cmf` autocontenidos, de modo que `cortiq upscale` puede ejecutarlas sin Python, sin PyTorch y sin ficheros separados de VAE o DiT.

SeedVR2 es un modelo de difusion de un solo paso basado en NaDiT (window-attention Diffusion Transformer): recibe un latente degradado con ruido a `t = 1000` y predice el latente restaurado en un unico paso, tras destilacion y post-entrenamiento adversario. La conversion es exclusivamente de formato: cada tensor conserva su dtype de origen (F16 o BF16) y no se aplica cuantizacion, por lo que los contenedores son bit-exactos respecto a los checkpoints fp16 de Comfy-Org de los que proceden.

La relevancia practica de este repositorio es acotada: tiene 0 descargas y 0 likes, se publico el 26 de diciembre de 2026 y su unico proposito es servirlo al runtime cortiq. Los pesos originales, mantenidos por ByteDance Seed, son Apache-2.0 y estan disponibles por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NaDiT (window-attention Diffusion Transformer) con VAE causal 3-D; difusion de un solo paso |
| Parametros totales | DOS variantes: 7B (36 bloques `mmdit_sr`, `vid_dim` 3072) y 3B (32 bloques `mmdit_sr`, `vid_dim` 2560) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen/video, no de texto); atencion por ventana de 4x3x3 con atencion variable-length sobre `[ventana de video ; texto]` |
| Tipos de cuantizacion | El packer soporta `raw` (por defecto), `q8` y `q4tp` solo para tensores 2-D; los ficheros publicados usan `raw`, sin cuantizacion |
| Idiomas soportados | no disponible (el prompt de restauracion va embebido como dos embeddings BF16; no hay codificador de texto en inferencia) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.cmf` (contenedor CMF v2 de cortiq); empaquetados a partir de `safetensors` fp16 de Comfy-Org |
| Tamano del repositorio | 24,3 GB |
| Tamano por fichero | `seedvr2-7b.cmf`: 16.986.066.944 bytes (15,82 GiB); `seedvr2-3b.cmf`: 7.289.409.536 bytes (6,79 GiB) |
| Modelos base | ByteDance-Seed/SeedVR2-3B y ByteDance-Seed/SeedVR2-7B |
| Pipeline | image-to-image |
| Libreria | cortiq |

Detalle arquitectonico de cada DiT:

| Componente | 7B | 3B |
|---|---|---|
| Bloques | 36 `mmdit_sr` | 32 `mmdit_sr` |
| `vid_dim` | 3072 | 2560 |
| Cabezas | 24 x 128 | 20 x 128 |
| MLP | tanh-GELU (hidden 12288) | SwiGLU (hidden 6912) |
| Flujos video/texto | Separados | Separados en bloques 0-9 (`.vid`/`.txt`), compartidos en 10-31 (`.all`), `mm_layers = 10` |
| RoPE | `rope3d` sobre q/k | `mmrope3d` con la longitud de texto como offset temporal |
| Normas y modulacion | RMS norm por cabeza en q/k; sin modulacion de salida | Normas por cabeza en q/k; norm y modulacion en salida (`vid_out_ada`) |
| Ventana de atencion | 720p, ventanas alternas planas y desplazadas | Ventana 4x3x3 |

Elementos comunes: patch `(1, 2, 2)`, 33 canales de entrada de video (latente con ruido + mascara), 16 canales de latente de salida. VAE: `video_vae_v3` causal 3-D, downsample espacial 8x, downsample temporal 4x, 16 canales latentes, factor de escala **0,9152**; incluye codificador y decodificador. Con un solo fotograma, las convoluciones causales 3-D colapsan a 2-D.

## Arquitectura y entrenamiento

El modelo insignia subyacente es SeedVR2 (ByteDance Seed, 2025), un restaurador de video de difusion de un solo paso. El NaDiT procesa un latente degradado con ruido a `t = 1000` y predice directamente el latente restaurado en un unico paso, capacidad obtenida mediante destilacion y post-entrenamiento adversario. El prompt de restauracion esta integrado en el checkpoint como dos embeddings de condicionamiento BF16 (`positive_conditioning`, `negative_conditioning`), de modo que en inferencia no se ejecuta ningun codificador de texto.

En cuanto a los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), la informacion disponible no los detalla. La innovacion tecnica documentada es doble: la atencion por ventana 3-D variable-length (4x3x3 en el 3B, ventanas de 720p planas y desplazadas en el 7B) sobre la concatenacion `[ventana de video ; texto]`, y la inferencia en un paso que evita los bucles de muestreo iterativos habituales en difusion.

Sobre la conversion a CMF v2: se realizo con la herramienta `cortiq seedvr2-pack` (rama `seedvr2-pack` de `vaskes/cmf`, commit `c8471651`; issue infosave2007/cmf#317 y PR #318), el 25 de diciembre de 2026 en Linux x86-64. El packer usa por defecto el codec `raw`: los safetensors se mapean en memoria y se escriben tensor a tensor, de forma que el DiT de 16,5 GB del 7B nunca reside completo en RAM. Los bytes de cada dtype se copian tal cual —F16 se queda en F16, los dos embeddings de condicionamiento BF16 se quedan en BF16, y los tensores no bidimensionales (stacks conv3d, normas, sesgos) conservan su dtype original—. El empaquetado del 7B tardo 6 min 01 s con ~15 GB de RSS pico; el del 3B, 18 s. La variante 3B empaquetada corresponde a `seedvr2_3b_fp16` (la version "nueva", mas nitida que la antigua 3B en la nomenclatura de Comfy-Org); la variante `sharp` del 7B y todas las variantes cuantizadas upstream quedan fuera de este repositorio.

## Capacidades

- Superresolucion de imagen y video en un unico paso de difusion (one-step restoration).
- Restauracion de video degradado mediante el VAE causal 3-D (`video_vae_v3`).
- Upscaling espacial con patch `(1, 2, 2)` y downsample VAE de 8x espacial y 4x temporal, con 16 canales latentes y factor de escala 0,9152.
- Funcionamiento sobre fotograma unico: con una sola imagen, el VAE causal 3-D colapsa a 2-D, lo que permite usarlo tambien como conversor de imagen a imagen.
- Condicionamiento de prompt embebido (embeddings BF16 `positive_conditioning` y `negative_conditioning`); no requiere codificador de texto en tiempo de inferencia.
- Ejecucion sin Python, sin PyTorch y con un solo fichero por modelo, mediante `cortiq upscale`.
- No disponible: compatibilidad con tool calling, function calling, agentes, modo thinking, vision de alto nivel o audio. El modelo no es un LLM.

## Casos de uso

- Restauracion de archivo de video analogico: el 7B, con su atencion por ventanas de 720p, procesa lotes de metraje en un solo paso de difusion, lo que reduce el coste de una pasada completa de restauracion frente a los muestreos iterativos.
- Superresolucion de video en produccion para streaming: el 3B (6,79 GiB de fichero) permite reescalar material SD o 720p a resoluciones superiores en un unico paso, adecuado para pipelines donde la latencia por fotograma es critica.
- Limpieza de imagenes fijas: al colapsar el VAE causal 3-D a 2-D con un solo fotograma, el modelo sirve directamente como pipeline image-to-image para upscaling y restauracion de fotografias.
- Integracion en herramientas sin entorno Python: los contenedores `.cmf` se ejecutan con `cortiq upscale` sin Python ni PyTorch, lo que facilita el despliegue en sistemas embebidos, estaciones de edicion o entornos aislados.
- Reproduccion bit-exacta de resultados: al conservar los dtype originales (F16/BF16) sin cuantizacion, el modelo es adecuado para pipelines donde se exige que la salida sea reproducible respecto a los checkpoints fp16 de Comfy-Org.
- Uso como punto de partida para fine-tuning o empaquetado derivado: los sha256 de origen (`seedvr2_7b_fp16.safetensors`, `seedvr2_3b_fp16.safetensors`, `ema_vae_fp16.safetensors`) y los del contenedor resultante estan documentados, lo que permite verificar la trazabilidad de pesos.
- Banco de pruebas de herramientas de conversion CMF: el packer (`cortiq seedvr2-pack`) admite codecs opcionales `q8` y `q4tp` para tensores 2-D, por lo que este repositorio sirve tambien como referencia de la ruta de empaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas (PSNR, SSIM, LPIPS, VBench ni similares) ni comparaciones frente a otros modelos de restauracion. El paper de SeedVR2 (arxiv:2506.05301) podria contener dichos datos, pero no se reproducen aqui.

## Requisitos de hardware

- VRAM para el 7B: el fichero `.cmf` ocupa 15,82 GiB. En F16, los pesos del DiT son 16.480.583.960 bytes; sumado el VAE (501.324.814 bytes) y las activaciones, se necesita una GPU con 24 GB o mas para ejecucion sin offload.
- VRAM para el 3B: el `.cmf` ocupa 6,79 GiB; los pesos del DiT suponen 6.784.268.336 bytes. Cabe en GPU consumer de 12 GB con activaciones reducidas, y previsiblemente en 16 GB sin problemas.
- GPU recomendadas: para el 7B, H100, A100 80 GB o RTX 4090 (24 GB); para el 3B, RTX 4090, RTX 4080, RTX 3090 o superiores.
- GPU consumer: el 3B cabe en GPU consumer de 12 GB o mas; el 7B exige GPU consumer de gama alta (24 GB).
- Despliegue: la unica ruta documentada es `cortiq upscale` con contenedores CMF v2. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de difusion de imagen/video).
- Proceso de empaquetado (no inferencia): el 7B tardo 6 min 01 s con ~15 GB de RSS pico en Linux x86-64; el 3B, 18 s.
- Latencia y throughput de inferencia: no disponibles en la informacion proporcionada; el modelo es de un solo paso, lo que en principio elimina el coste de multiples pasos de muestreo, pero no se han publicado cifras.

## Comparativa con modelos similares

| Aspecto | SeedVR2-7B (CMF v2, este repo) | SeedVR2-3B (CMF v2, este repo) | SeedVR2-7B fp16 (Comfy-Org) | SeedVR2-3B fp16 (Comfy-Org) |
|---|---|---|---|---|
| Parametros | ~7B | ~3B | ~7B | ~3B |
| Bloques NaDiT | 36 | 32 | 36 | 32 |
| Ventana de atencion | 720p, alterna plana y desplazada | 4x3x3 | Igual que el original | Igual que el original |
| VAE incluido | Si, en el mismo `.cmf` | Si, en el mismo `.cmf` | No, fichero separado | No, fichero separado |
| Tamano del fichero | 15,82 GiB | 6,79 GiB | 16.480.583.960 bytes (solo DiT) | 6.784.268.336 bytes (solo DiT) |
| Cuantizacion | Ninguna (`raw`) | Ninguna (`raw`) | fp16 | fp16 |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Runtime | cortiq (sin Python ni PyTorch) | cortiq (sin Python ni PyTorch) | ComfyUI (Python, PyTorch) | ComfyUI (Python, PyTorch) |
| Descargas / likes | 0 / 0 | (comparten repo) | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos de rendimiento para comparar frente a otras familias de superresolucion, por lo que la comparativa se limita a variantes del mismo modelo y al repackaging de origen. Tampoco se incluye la variante `sharp` del 7B ni las versiones cuantizadas upstream.

## Limitaciones y advertencias

- Repositorio sin traccion: 0 descargas y 0 likes; es un empaquetado alternativo de un tercero, no el lanzamiento oficial de ByteDance Seed.
- Es una conversion de formato, no un modelo nuevo: no aporta mejoras de calidad respecto a los checkpoints fp16 de Comfy-Org de los que procede. La trazabilidad depende de los sha256 documentados.
- El packer admite `q8` y `q4tp` solo para tensores 2-D, pero los ficheros publicados usan `raw`; cualquier variante cuantizada habria que generarla por cuenta propia.
- La variante 3B corresponde a `seedvr2_3b_fp16` (la "nueva"); quien necesite la version antigua debe acudir a los repositorios upstream.
- No incluye la variante `sharp` del 7B, que puede ser relevante para escenarios que prioricen nitidez.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene verificar los terminos del VAE (`ema_vae_fp16`) y de las dependencias del runtime cortiq.
- Al no haber codificador de texto en inferencia, el prompt de restauracion es fijo (embebido en el checkpoint); no es posible guiar la restauracion mediante texto libre.
- No se han publicado benchmarks ni evaluaciones de sesgos o alucinaciones visuales en la informacion disponible.
- La ejecucion requerira una GPU con suficiente VRAM (24 GB para el 7B) y una version de cortiq compatible con CMF v2.
- Datos ausentes que conviene confirmar antes de produccion: idiomas, contexto, latencia y throughput.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vaskes103/SeedVR2-cortiq
- Modelo base 3B: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Modelo base 7B: https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- Paper: https://arxiv.org/abs/2506.05301
- Repackaging Comfy-Org (safetensors fp16): https://huggingface.co/Comfy-Org/SeedVR2
- Herramientas de conversion de Comfy-Org: https://github.com/Comfy-Org/comfy-model-tools
- Repositorio cortiq (CMF): https://github.com/infosave2007/cmf
- Issue del packer: https://github.com/infosave2007/cmf/issues/317
- PR del packer: https://github.com/infosave2007/cmf/pull/318
