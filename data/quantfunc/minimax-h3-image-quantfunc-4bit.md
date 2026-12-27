# QuantFunc/Minimax-H3-Image-Quantfunc-4bit

## Resumen

MiniMax-H3-Image-QuantFunc-4bit es una cuantizacion de 4 bits del modelo de generacion y edicion de imagenes MiniMax-H3-Image (20B parametros, 6 pasos de muestreo nativos), publicada por QuantFunc y derivada del checkpoint de Comfy-Org/MiniMax-H3-Image. El modelo base resuelve tareas de text-to-image, edicion de imagen guiada y generacion con multiples referencias de identidad, y esta cuantizacion reduce el peso de los pesos de 19,54 GiB (INT8 ConvRot nativo de ComfyUI) a entre 10,57 y 11,68 GiB, lo que permite ejecutarlo en GPUs de 8-15 GB de VRAM donde la version nativa se queda sin memoria.

La relevancia inmediata de esta ficha es de despliegue: se publican dos variantes de cuantizacion, una INT4 v3 para arquitecturas SM75/SM86/SM89 (Turing, Ampere y Ada) y otra NVFP4 para SM120 (Blackwell y RTX 50), con aceleraciones declaradas de entre 1,41x y 2,76x frente al cargador UNETLoader nativo de ComfyUI en INT8 ConvRot, y un ahorro de hasta 9,3 GiB de VRAM maxima durante generaciones de 1K a 4K. El repositorio ocupa 23,9 GB, usa la libreria diffusers con una pipeline personalizada (MiniMaxH3ImagePipeline) y se distribuye bajo la licencia comunitaria de MiniMax para H3-Image.

Es un modelo destinado a comunidades de difusion y flujos ComfyUI que necesitan inferencia de alta resolucion (hasta 2176x3840, 8,36 MP) en hardware de gama media o de generaciones anteriores, no a un modelo de lenguaje o multimodal conversacional: no hay informacion sobre capacidades de texto, razonamiento o tool calling y la ficha se limita a su dominio de generacion de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de 6 pasos, modelo base MiniMax-H3-Image; pipeline MiniMaxH3ImagePipeline de diffusers |
| Parametros totales | 20B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de contexto; resolucion de salida hasta 2176x3840) |
| Tipos de cuantizacion | INT4 v3 (SM75/SM86/SM89) y NVFP4 (SM120); 4-bit, int4 |
| Idiomas soportados | no disponibles (prompts de texto, sin lista de idiomas publicada) |
| Licencia | minimax-h3-image-community-license-agreement (other) |
| Formato de pesos | no especificado en la informacion disponible; repo de 23,9 GB compatible con diffusers y ComfyUI |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint MiniMax-H3-Image de 20B parametros, que emplea un modelo de difusion de tipo transformer (DiT) con un esquema nativo de 6 pasos de muestreo y CFG=1.0. CuantFunc no reentrena el modelo: transforma los pesos y el runtime del modelo de Comfy-Org para ejecutar la misma pipeline con pesos de 4 bits, generando dos formatos distintos segun la generacion de GPU (INT4 v3 para SM75/86/89 y NVFP4 para SM120). No se detallan datos de entrenamiento, numero de tokens de imagen, composicion del dataset ni uso de RLHF/DPO.

La innovacion tecnica declarada es el runtime: la cuantizacion reduce el peso de 19,54 GiB (INT8 ConvRot) a 10,57-11,68 GiB, con una reduccion del 40,2%-45,9% frente a INT8 y aproximadamente 4x frente a BF16 (40,2 GB). El runtime incluye un interruptor opcional de aceleracion multi-referencia (`refs_speedup`, desactivado por defecto) y funciona con QuantFunc PC Engine >= 0.0.30 sobre ComfyUI, mediante el nodo/extensions ComfyUI-QuantFunc.

## Capacidades

- Generacion de texto a imagen (text-to-image) en resoluciones de 1K, 2K nativo y hasta 4K (ejemplo publicado: 2176x3840, 8,36 MP).
- Edicion de imagen guiada por prompt.
- Generacion con multiples imagenes de referencia (multi-reference) para preservar fidelidad de identidad.
- Generacion fotorrealista con tipografia nitida, segun la model card del autor.
- Muestreo nativo en 6 pasos con CFG=1.0 (sin LoRA de aceleracion externo).
- Integracion con ComfyUI y con la libreria diffusers (pipeline MiniMaxH3ImagePipeline).
- No se declaran capacidades de texto, razonamiento, codigo, tool calling, agentes ni audio.

## Casos de uso

- Generacion de imagenes fotorrealistas en ComfyUI: el modelo ejecuta text-to-image en 6 pasos con un pico de VRAM de 12,7-13,8 GiB segun arquitectura, por lo que puede montarse en flujos de trabajo graficos en GPUs consumer de 12-16 GB o en A10/L40S.
- Edicion de imagenes con multiples referencias para identidad de personaje: la capacidad multi-reference permite fijar rostros o productos a partir de 1-3 imagenes; la variante INT4 v3 lo ejecuta en 1,60-15,91 s segun resolucion y arquitectura, frente a OOM en T4 15 GB con el modelo nativo.
- Generacion a resolucion 2K y 4K en tarjetas de 16 GB: la reduccion de 9,0-9,3 GiB de pico de VRAM frente a INT8 permite instancias de 2K/4K donde la version nativa no cabe.
- Despliegue en GPUs antiguas (Turing, RTX 20 / Tesla T4 15 GB): la variante INT4 v3 hace viable la inferencia alli donde el cargador UNETLoader nativo se queda sin memoria (más de 14,6 GiB), con tiempos de 3,93 s a 1K y 51,82 s a 2K.
- Prototipado y pruebas en RTX 5060 Ti 8 GB: la variante NVFP4 reduce el consumo a 5,91-6,13 GiB y acelera la generacion 2,76x frente a la nativa (119,48 s -> 43,22 s en 1K).
- Produccion de contenido visual a granel (avatares, banners, imagenes de catalogo) en servidores modestos: el runtime de 4 bits reduce el peso de pesos de 40,2 GB BF16 a ~11 GiB, lo que abarata el coste por imagen en despliegues con A10 o L40S mediante QuantFunc PC Engine y el SDK de Python.
- Investigacion sobre cuantizacion de difusion: el repo ofrece como referencia las dos variantes y los comparativos de throughput/VRAM por arquitectura SM, utiles para evaluar tecnicas de cuantizacion 4-bit en DiT de 20B.

## Benchmarks y rendimiento

La informacion disponible incluye comparativas de rendimiento y VRAM frente al ComfyUI UNETLoader nativo en INT8 ConvRot (19,54 GiB de pesos), todas con 6 pasos y CFG=1.0:

| Arquitectura GPU | Formato 4-bit | t2i_1k | t2i_2k | edit_1ref_1k | edit_3ref_2k | Pico VRAM (nativo -> 4-bit) |
|---|---|---|---|---|---|---|
| Turing SM75 (RTX 20 / T4 15 GB) | INT4 v3 | OOM -> 3,93 s | OOM -> 15,30 s | OOM -> 15,91 s / 13,28 s | OOM -> 51,82 s / 39,30 s | >14,6 GiB (OOM) -> 12,9-13,2 GiB |
| Ampere SM86 (RTX 30 / A10 24 GB) | INT4 v3 | 1,66x (2,50 -> 1,51 s) | 1,78x (10,65 -> 5,97 s) | 1,74x / 2,09x (5,13 s) | 1,67x / 2,23x (15,24 s) | 21,8 -> 12,7-13,1 GiB (-9,1 GiB) |
| Ada SM89 (RTX 40 / L40S 48 GB) | INT4 v3 | 1,61x (0,82 -> 0,51 s) | 1,65x (3,04 -> 1,84 s) | 1,63x / 1,93x (1,60 s) | 1,58x / 2,12x (4,61 s) | 22,2 -> 12,9-13,3 GiB (-9,3 GiB) |
| Blackwell SM120 (RTX 50 / RTX PRO 6000) | NVFP4 | 1,41x (0,53 -> 0,38 s) | 1,53x (1,83 -> 1,20 s) | 1,52x / 1,78x (1,04 s) | 1,49x / 2,00x (2,96 s) | 22,4 -> 13,4-13,8 GiB (-9,0 GiB) |
| Windows consumer SM120 (RTX 5060 Ti 8 GB) | NVFP4 | 2,76x (119,48 -> 43,22 s) | no disponible | 2,57x (49,01 s) / 2,74x (45,91 s) | no disponible | 6,13 -> 5,91 GiB |

Los valores de la columna "edit" se presentan como sin perdida (`refs_speedup` desactivado) / con `refs_speedup` activado. Mediciones con QuantFunc PC Engine >= 0.0.30.

## Requisitos de hardware

- Peso de los pesos: 10,57-11,68 GiB para las variantes 4-bit, frente a 19,54 GiB en INT8 ConvRot y 40,2 GB en BF16.
- Pico de VRAM observado: 12,7-13,8 GiB en SM86/SM89/SM120 (A10 24 GB, RTX 30/40/50, L40S, RTX PRO 6000) y 5,91-6,13 GiB en RTX 5060 Ti 8 GB; 12,9-13,2 GiB en Tesla T4 15 GB (donde el nativo OOM).
- GPUs recomendadas: NVIDIA A10 24 GB, L40S 48 GB, RTX 30/40/50 (incluidas RTX 5060 Ti 8 GB), RTX PRO 6000 y Tesla T4 15 GB como caso limite.
- GPUs consumer compatibles: RTX 5060 Ti 8 GB verificado; RTX 20, 30 y 40 en las variantes SM75/SM86/SM89.
- Requisito de arquitectura por variante: INT4 v3 para SM75/SM86/SM89; NVFP4 para SM120. Una GPU de arquitectura distinta a la de la variante no esta validada en la informacion disponible.
- Opciones de despliegue: ComfyUI con extensiones ComfyUI-QuantFunc y QuantFunc PC Engine >= 0.0.30; diffusers (pipeline MiniMaxH3ImagePipeline); no se declaran vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion).
- Latencia y throughput: 0,38-0,51 s en t2i_1k en SM120/SM89; 43,22 s en t2i_1k en RTX 5060 Ti 8 GB; hasta 51,82 s en edit_3ref_2k en T4 15 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Resolucion / edicion | Licencia | Notas de disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image-QuantFunc-4bit (este) | 20B | 4-bit INT4 v3 y NVFP4 | Hasta 4K (2176x3840), edicion multi-referencia | Comunitaria de MiniMax H3-Image | Hugging Face, 181 descargas, 2 likes, 23,9 GB |
| Comfy-Org/MiniMax-H3-Image (base) | 20B | INT8 ConvRot (19,54 GiB), BF16 (40,2 GB) | Igual (mismo modelo) | Comunitaria de MiniMax H3-Image | OOM en T4 15 GB; mayor VRAM y menor velocidad segun las mediciones del autor |
| Otros modelos de difusion 20B comparables | no disponible | no disponible | no disponible | no disponible | No se aportan benchmarks en la informacion disponible |

## Limitaciones y advertencias

- La licencia es la `minimax-h3-image-community-license-agreement`, no open source estandar; deben revisarse las condiciones de uso comercial antes de explotar el modelo en produccion.
- La cuantizacion es una modificacion de terceros: la calidad fotorrealista, la tipografia y la fidelidad multi-referencia se declaran preservadas por el autor, pero no se publican metricas objetivas (FID, CLIP, similitud de identidad) que lo respalden.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede producir artefactos, texto mal formado o identidades inconsistentes, especialmente en resoluciones 2K/4K y con multiples referencias.
- Limitaciones de compatibilidad: la variante INT4 v3 esta orientada a SM75/SM86/SM89 y la NVFP4 a SM120; no se garantiza funcionamiento en otras arquitecturas ni en GPUs no NVIDIA.
- Dependencia de runtime: los datos de rendimiento se midieron con QuantFunc PC Engine >= 0.0.30 sobre ComfyUI; sin esas extensiones no se reproducen las aceleraciones ni el ahorro de VRAM mencionados.
- No hay informacion sobre idiomas de prompt, sesgos ni cargas de trabajo fuera del dominio de imagen; el modelo no debe usarse como modelo conversacional.
- Requisitos de hardware: en configuraciones por debajo de 8 GB de VRAM o sin soporte de las arquitecturas citadas, no hay datos que confirmen que el modelo quepa o funcione correctamente.
- El modelo base de referencia es Comfy-Org/MiniMax-H3-Image; cualquier actualizacion de ese checkpoint no queda cubierta por esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QuantFunc/Minimax-H3-Image-Quantfunc-4bit
- Modelo base cuantizado: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Licencia (MiniMax H3-Image community license): https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Extension ComfyUI-QuantFunc: https://github.com/QuantFunc/ComfyUI-QuantFunc
- Python SDK: https://github.com/QuantFunc/Quantfunc-Python-SDK
- Sitio web de QuantFunc: https://www.quantfunc.com/
- Perfil en Hugging Face: https://huggingface.co/QuantFunc
- Perfil en ModelScope: https://www.modelscope.cn/profile/QuantFunc
- Perfil en Civitai: https://civitai.com/user/quantfunc
- Discord: https://discord.gg/jCp9TpFWcn
