# Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8

## Resumen

Gemma 4 26B-A4B es un modelo multimodal de Google (familia Gemma 4) distribuido en este repositorio por Xylolabs como una version cuantizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un transformer con mezcla de expertos (MoE) de 26.544.133.710 parametros totales y, segun el sufijo A4B, aproximadamente 4.000 millones de parametros activos por token, disenado para generacion de texto e imagen-texto. Esta ficha describe la variante cuantizada, no el modelo original de Google.

La relevancia de este repositorio radica en que traslada un modelo MoE multimodal de gran tamano al ecosistema de aceleradores Tensix mediante cuantizacion en bloque de punto flotante (block floating point, formatos bfloat4_b y bfloat8_b) compatible con las librerias tt-metal, ttnn y tt-forge. Xylolabs publica dos carpetas de pesos (bfp4 y bfp8) con metricas de divergencia KL frente a BF16 y frente a una cuantizacion Q4_K_M de llama.cpp, lo que permite evaluar el coste de calidad de cada formato.

El repositorio ocupa 102,1 GB e incluye los pesos en safetensors, scripts de empaquetado y verificacion (pack_tensix.py, verify_grid.py) y ficheros de configuracion de formato (quant4.json). La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto |
| Parametros totales | 26.544.133.710 |
| Parametros activos | aproximadamente 4.000 millones (sufijo A4B del modelo base; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (bfp4) y bfloat8_b (bfp8) en attention, MLP y expertos enrutados; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL usa texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4 y bfp8), mas scripts Python de empaquetado |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B es un transformer con mezcla de expertos de 26.544 millones de parametros totales y unos 4.000 millones activos por token, con capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo original; esos datos corresponden a la model card de Google y a su informe tecnico (arXiv:2607.02770), no a este repositorio.

La innovacion de esta variante es la cuantizacion en bloque de punto flotante (block floating point) orientada al hardware Tensix: se aplican formatos bfloat4_b y bfloat8_b a las matrices de attention, a las capas MLP y a los expertos enrutados, mientras el resto de pesos permanece en bf16. Cada carpeta incluye un fichero quant4.json que mapea capa y modulo al formato asignado, y el repositorio incorpora scripts para empaquetar las matrices en tensores ttnn (TILE_LAYOUT, DRAM_MEMORY_CONFIG) y verificar el round-trip en dispositivo. La calidad se mide con divergencia KL sobre 8.184 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano).

## Capacidades

- Generacion de texto autoregresiva; el repositorio contiene el modelo preentrenado, sin plantilla de chat.
- Entrada multimodal imagen-texto (pipeline image-text-to-text del modelo base).
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4 (sin evaluacion especifica en esta variante).
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no documentadas; la evaluacion KL cubre ingles y coreano.
- Ejecucion en aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal, ttnn y tt-forge.
- Dos niveles de precision seleccionables por carpeta (bfp4 mas compacto, bfp8 mas fiel).

## Casos de uso

- Despliegue en infraestructura Tenstorrent: cargar la carpeta bfp8 en una NPU Wormhole o Blackhole para servir inferencia de un MoE de 26B sin GPU, usando el mapeo de formatos de quant4.json y las utilidades de empaquetado del repositorio.
- Prototipado de pipelines multimodales imagen-texto en hardware Tensix: aprovechar la entrada de imagen del modelo base para tareas de descripcion o extraccion de informacion, validando primero la calidad con la metrica KL publicada.
- Evaluacion comparativa de cuantizacion: usar las dos carpetas (bfp4 y bfp8) para medir el compromiso entre tamano (15,271 GB frente a 27,513 GB empaquetados) y fidelidad (KL 0,04541 frente a 0,00268) en un mismo hardware.
- Generacion de texto a gran escala en ingles o coreano: el modelo preentrenado sirve para continuacion de texto y tareas de completado; es adecuado cuando se busca un MoE de 26B con huella de memoria reducida.
- Investigacion en formatos block floating point: el codigo pack_tensix.py y verify_grid.py permite reproducir el empaquetado y verificar la equivalencia numerica en dispositivo, util para estudiar el impacto de bfloat4_b y bfloat8_b.
- Base para ajuste fino o evaluacion posterior: al ser pesos safetensors cargables con transformers, se puede usar como punto de partida en experimentos que luego se reempaqueten para Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| bfp4 | 15,271 | 0,04541 |
| bfp8 | 27,513 | 0,00268 |
| BF16 (modelo base) | 50,47 | 0 |
| Q4_K_M (llama.cpp) | 16,796 | 0,05678 |

La KL se calcula sobre 8.184 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M.

## Requisitos de hardware

- VRAM o memoria de dispositivo: bfp4 requiere unos 15,3 GB empaquetados y bfp8 unos 27,5 GB; BF16 completo ocupa 50,47 GB. El repositorio completo son 102,1 GB en disco.
- GPU: no aplica como destino principal; el modelo esta cuantizado para NPU Tensix de Tenstorrent (Wormhole, Blackhole). La carga con transformers en bfloat16 es posible en GPU con suficiente memoria (mas de 50 GB, por ejemplo A100 80 GB o H100).
- GPU de consumo: no cabe en tarjetas de 24 GB en BF16; la variante bfp4 podria caber en GPUs de 24-32 GB solo si se convierte a un formato compatible con CUDA, lo que no es el proposito del repositorio.
- Despliegue: tt-metal, ttnn y tt-forge para Tensix; transformers para carga de referencia; llama.cpp aparece solo como referencia de cuantizacion (Q4_K_M), no como formato incluido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (gemma-4-26B-A4B Tenstorrent BFP8) | 26,5B totales, ~4B activos | no disponible | bfp8/bfp4 para Tensix | Apache 2.0 | Hugging Face, 246 descargas |
| google/gemma-4-26B-A4B (BF16) | 26,5B totales, ~4B activos | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Q4_K_M del mismo modelo (llama.cpp) | 26,5B totales, ~4B activos | no disponible | GGUF Q4_K_M | Apache 2.0 | derivado, 16,796 GB |

No se dispone de datos de rendimiento en tareas para comparar con otras familias de modelos; la comparativa se limita a formatos y tamanos del mismo modelo base.

## Limitaciones y advertencias

- Es un modelo preentrenado sin plantilla de chat: no esta ajustado para instrucciones ni dialogos; requiere ajuste o prompting especifico.
- La cuantizacion introduce perdida de calidad medible: KL de 0,04541 en bfp4 y 0,00268 en bfp8 frente a BF16; bfp4 queda cerca del limite de 1,5 veces la KL de Q4_K_M.
- La evaluacion de calidad solo cubre ingles y coreano; el comportamiento en castellano no esta verificado.
- Dependencia de hardware: los pesos estan pensados para NPU Tensix; su uso en GPU exige conversion y no se garantiza la equivalencia numerica.
- Sesgos y alucinaciones del modelo base no documentados en esta informacion; se heredan los del modelo original de Google.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y el fichero NOTICE con los cambios realizados.
- No se dispone de informacion sobre longitud de contexto, idiomas oficiales ni tool calling; conviene consultar la model card de google/gemma-4-26B-A4B antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico de Gemma 4: https://arxiv.org/abs/2607.02770
