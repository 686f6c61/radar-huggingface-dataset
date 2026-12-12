# Xeiron/krea2-turbo-xeiron

## Resumen

Krea 2 Turbo · XEIRON es una cuantización del transformer de difusión Krea 2 Turbo (modelo base `krea/Krea-2-Turbo`) realizada por Axel Rocholl Gullón bajo el sello Xeiron. Se trata de un trabajo derivado no oficial que aplica una técnica propia de cuantización polar sobre la variedad de Clifford torus y almacena los pesos en el formato binario `.xeiron`, no compatible de forma nativa con `diffusers`. El objetivo es reducir el peso del transformer para que quepa en GPUs de consumo manteniendo una fidelidad medible frente al modelo sin cuantizar.

El repositorio contiene nueve variantes del transformer con distintos bits por peso (de 4,48 a 8,23 bpw), cada una con su tamaño en disco, pico de VRAM y métricas de fidelidad (PSNR, SSIM, LPIPS, FID) medidas sobre 100 prompts en una RTX 5090 a 1024×1024, 8 pasos y CFG 0. La variante más ligera ocupa 7,18 GB y requiere unos 8,91 GB de VRAM pico, mientras que la más pesada llega a 13,19 GB de pesos y 14,39 GB de VRAM pico.

Es relevante para quien quiera ejecutar Krea 2 Turbo en hardware de consumo (RTX 5090, 5070 Ti) sin renunciar por completo a la calidad del modelo original, aceptando a cambio una dependencia estricta del código XEIRON, GPU NVIDIA y un ecosistema experimental. El repo completo pesa 108,7 GB, pero solo es necesario descargar el archivo `.xeiron` correspondiente más los componentes del modelo base (text encoder, tokenizer, VAE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (modelo base Krea 2 Turbo), cuantizado con XEIRON (cuantizacion polar sobre Clifford torus); detalles de capas del base no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image) |
| Tipos de cuantizacion | Nueve variantes `.xeiron`: A4-S (4,48 bpw), A4-L (4,82), A5-S (5,31), A5-L (5,80), A6-S (6,28), A6-L (6,77), A7-S (7,26), A7-L (7,75), A8-S (8,23) |
| Idiomas soportados | Ingles y espanol (segun tags del repo) |
| Licencia | krea-2-community-license (license: other) |
| Formato de pesos | `.xeiron` (formato binario propio); requiere codigo XEIRON y GPU NVIDIA; no compatible con diffusers por si solo |

## Arquitectura y entrenamiento

El modelo subyacente es Krea 2 Turbo, un transformer de difusion para generacion texto-a-imagen. XEIRON no reentrena el modelo: aplica una cuantizacion post-entrenamiento en espacio transformado, descrita en el preprint del autor como "cuantizacion polar con geometria de Clifford torus". Cada tensor se representa en coordenadas polares sobre una variedad toroidal, y los pesos resultantes se serializan en el formato `.xeiron`.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si hubo etapas de RLHF o ajuste fino preferencial; esos datos corresponden a la model card de `krea/Krea-2-Turbo`, no incluida aqui. La innovacion tecnica destacable de este repo es el propio esquema de cuantizacion y el formato binario, junto con la publicacion de un paper (DOI 10.5281/zenodo.24864290) y un plugin para ComfyUI. Las metricas de fidelidad se midieron con y sin kernels fusionados; las cifras de la tabla corresponden a la ejecucion sin kernels fusionados.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (pipeline text-to-image), en resolucion de al menos 1024×1024 segun la evaluacion publicada.
- Inferencia con pocos pasos: la evaluacion usa 8 pasos y CFG 0, coherente con el caracter "Turbo" del modelo base.
- Ajuste de calidad frente a coste mediante seleccion de variante: desde 4,48 bpw (mas ligera, menor fidelidad) hasta 8,23 bpw (mas pesada, mayor fidelidad).
- Integracion con ComfyUI a traves del plugin oficial del proyecto XEIRON (`Xeiron_Krea2_t2i.json`).
- Uso de embeddings de texto precalculados incluidos en el repo (`embeddings-krea2-turbo/`), lo que permite reproducir la evaluacion sin GPU.
- Soporte de idiomas de prompt: ingles y espanol segun los tags del repositorio.

## Casos de uso

- Generacion de imagenes en estaciones de trabajo con RTX 5090: la variante A8-S (14,39 GB de VRAM pico) cabe en una GPU de 24-32 GB y ofrece la mayor fidelidad del conjunto (PSNR 27,06 dB, SSIM 0,900).
- Prototipado en GPUs de gama media-alta: la variante A4-S (8,91 GB de VRAM pico, 7,18 GB en disco) permite iterar en tarjetas con 12 GB o mas, aceptando un FID de 71,2 frente al modelo sin cuantizar.
- Flujos de trabajo en ComfyUI: el plugin y el grafo `Xeiron_Krea2_t2i.json` permiten integrar el modelo en pipelines nodales existentes sin reescribir la logica de muestreo.
- Investigacion sobre cuantizacion: el repo incluye mapas de diferencia, galerias por configuracion y los prompts usados, lo que facilita reproducir y comparar tecnicas de cuantizacion sobre el mismo modelo base.
- Evaluacion sin GPU: descargando solo `evaluation-5090/index.html` y las graficas (unos 12 MB) se puede revisar el informe completo y las metricas sin hardware NVIDIA.
- Despliegue en entornos con VRAM limitada y requisitos de calidad moderados: la variante A5-S (10,11 GB de VRAM pico, FID 53,4) ofrece un equilibrio intermedio entre tamano y fidelidad.
- Reproduccion de resultados academicos: los embeddings precalculados y la lista de prompts permiten replicar las cifras publicadas con semilla fija (4386) y configuracion conocida.

## Benchmarks y rendimiento

Metricas de fidelidad frente al modelo sin cuantizar, medidas en RTX 5090 (Runpod) con 100 prompts, 1024×1024, 8 pasos, CFG 0, semilla 4386, sin kernels fusionados:

| Variante | Tamano (GB) | Bits/peso | VRAM pico (GB) | Latencia (s) | PSNR (dB) | SSIM | LPIPS | FID |
|---|---|---|---|---|---|---|---|---|
| A4-S | 7,18 | 4,48 | 8,91 | 5,21 | 19,86 | 0,704 | 0,260 | 71,2 |
| A4-L | 7,73 | 4,82 | 9,38 | 5,22 | 21,36 | 0,753 | 0,221 | 62,7 |
| A5-S | 8,51 | 5,31 | 10,11 | 5,25 | 22,52 | 0,802 | 0,184 | 53,4 |
| A5-L | 9,29 | 5,80 | 10,76 | 5,30 | 23,56 | 0,828 | 0,162 | 47,9 |
| A6-S | 10,07 | 6,28 | 11,52 | 5,41 | 24,58 | 0,850 | 0,142 | 41,9 |
| A6-L | 10,85 | 6,77 | 12,16 | 5,84 | 25,65 | 0,875 | 0,123 | 35,2 |
| A7-S | 11,63 | 7,26 | 13,01 | 6,40 | 26,36 | 0,891 | 0,110 | 33,9 |
| A7-L | 12,41 | 7,75 | 13,73 | 6,58 | 26,68 | 0,889 | 0,110 | 35,0 |
| A8-S | 13,19 | 8,23 | 14,39 | 6,68 | 27,06 | 0,900 | 0,102 | 31,3 |

Nota: PSNR, SSIM, LPIPS y FID miden similitud con las imagenes del modelo sin cuantizar, no calidad estetica. La latencia depende del hardware y de la implementacion del cargador. Tambien existe un informe con 10 prompts en RTX 5070 Ti, pero sus cifras no se detallan en la informacion disponible. No hay resultados de MMLU, HumanEval ni GSM8K porque no es un modelo de lenguaje.

## Requisitos de hardware

- GPU NVIDIA obligatoria: el formato `.xeiron` no funciona con `diffusers` por si solo y requiere el codigo XEIRON.
- VRAM pico por variante: entre 8,91 GB (A4-S) y 14,39 GB (A8-S), segun la tabla anterior.
- Espacio en disco por variante: entre 7,18 GB (A4-S) y 13,19 GB (A8-S); el repo completo ocupa 108,7 GB.
- Cabe en GPUs de consumo: RTX 5090 (evaluada), RTX 5070 Ti (evaluada con 10 prompts) y tarjetas con 12 GB o mas para las variantes A4 y A5.
- Despliegue: ComfyUI mediante el plugin oficial de XEIRON; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion con formato propio).
- Latencia observada: entre 5,21 s y 6,68 s por imagen en RTX 5090, 1024×1024, 8 pasos, CFG 0, sin kernels fusionados.
- Ademas del archivo `.xeiron`, hay que descargar del modelo base el text encoder, el tokenizer y el VAE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Turbo · XEIRON (A8-S) | no disponible | no disponible | `.xeiron` | krea-2-community-license | Hugging Face (repo propio) |
| Krea 2 Turbo (original) | no disponible | no disponible | safetensors (presumible, no confirmado) | krea-2-community-license | Hugging Face (`krea/Krea-2-Turbo`) |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es contra el modelo sin cuantizar: la variante A8-S alcanza PSNR 27,06 dB y SSIM 0,900, mientras que A4-S baja a 19,86 dB y 0,704. No se dispone de datos de otros esquemas de cuantizacion (por ejemplo, formatos de 4 u 8 bits de uso comun) sobre este mismo modelo base, por lo que no es posible una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Trabajo derivado no oficial: no es un producto de Krea ni esta respaldado por Krea.
- Primera version experimental: los archivos `.xeiron` no funcionan con `diffusers` sin el codigo XEIRON y exigen GPU NVIDIA.
- Licencia `krea-2-community-license`: hay que revisar el PDF de licencia antes de cualquier uso comercial; las condiciones no se detallan en la informacion disponible.
- Las metricas PSNR, SSIM, LPIPS y FID miden similitud con el modelo sin cuantizar, no calidad estetica subjetiva.
- Las cifras publicadas corresponden a una unica configuracion (RTX 5090, 100 prompts, 8 pasos, CFG 0, semilla 4386) y a la ejecucion sin kernels fusionados; el rendimiento puede variar con otra implementacion del cargador.
- La variante mas ligera presenta perdida notable de fidelidad (FID 71,2, SSIM 0,704): no es adecuada si se busca maxima calidad.
- Descarga masiva de la evaluacion completa (unos 12 GB, ~14.000 archivos) puede toparse con el limite de peticiones de Hugging Face (error 429).
- No se dispone de informacion sobre sesgos del modelo base, riesgo de alucinacion visual ni limitaciones de idioma mas alla de los tags en/es.
- La model card advierte de que el autor no habla ingles y que el texto en ingles es una traduccion; pueden existir imprecisiones en la documentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xeiron/krea2-turbo-xeiron
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Organizacion XEIRON en Hugging Face: https://huggingface.co/xeiron
- Codigo en GitHub: https://github.com/Aishor/xeiron
- Instrucciones del plugin de ComfyUI: https://github.com/Aishor/xeiron/blob/main/Plugin_ComfyUI/README.md
- Web del proyecto: https://xeiron.dev
- Informe RTX 5090: https://krea.xeiron.dev
- Paper (DOI): https://doi.org/10.5281/zenodo.24864290
- Paper en ingles (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-en.pdf
- Paper en espanol (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-es.pdf
- Licencia (PDF): https://huggingface.co/xeiron/krea2-turbo-xeiron/blob/main/LICENSE.pdf
