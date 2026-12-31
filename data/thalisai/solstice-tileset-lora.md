# ThalisAI/solstice-tileset-lora

## Resumen

Solstice Tileset LoRA es un adaptador de bajo rango (LoRA) de tipo rango 16 con 2,41 millones de parametros, disenado para el modelo de generacion de imagenes pixel art Solstice 62M (version 1.0, release d62-1224) de ThalisAI. Su proposito es convertir dos nombres de material (por ejemplo, "gold coins" y "red velvet fabric") en un tileset Wang completo de 16 tiles de 32x32 píxeles RGBA, con el material superior dibujado en las esquinas codificadas segun el layout de marching squares, de modo que cualquier par de tiles que coincida en sus esquinas compartidas encaje sin costuras en un mapa.

El adaptador es relevante porque automatiza la generacion de tilesets coherentes para videojuegos 2D sin necesidad de artistas ni de edicion manual de sprites, y lo hace sobre un modelo base extremadamente pequeno (62M de parametros) que puede ejecutarse en hardware modesto. Ademas, segun la model card, generaliza a materiales que no vio durante el entrenamiento (monedas de oro, arandanos, miel, limo toxico, lava, nieve, entre otros), lo que sugiere que ha aprendido la estructura combinatoria del layout de 16 tiles y no solo texturas memorizadas.

El repo ocupa unos 0,1 GB e incluye los pesos en `safetensors` (fp32 y bf16), un script `make_tileset.py` y tres modos de muestreo (`sheet`, `compose` y `plain`). La licencia es Apache 2.0. En el momento de la consulta el modelo acumula 0 descargas y 0 likes, y fue creado el 10 de diciembre de 2026 con ultima actualizacion el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre el modelo de difusion(?) Solstice 62M; arquitectura interna del base no disponible |
| Parametros totales | 2,41 millones de parametros en el LoRA (modelo base: 62 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; la entrada es un prompt de texto con dos nombres de material) |
| Tipos de cuantizacion | fp32 (fichero principal) y bf16 (`tileset.bf16.safetensors`); no se documentan otras cuantizaciones GGUF o int8 |
| Idiomas soportados | No disponible (prompts de texto en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (fp32 y bf16), mismo formato que los LoRA propios del release de Solstice 62M |

Otros datos tecnicos: el repo pesa 0,1 GB, la libreria es PyTorch y el pipeline declarado es `text-to-image`. La version actual es d62-1224 (30 de diciembre de 2026) para Solstice 62M 1.0; existe una version beta para d62-1211 en la carpeta `d62-1211/` y una version para l62-1204 en `l62-1204/`. Encoders de texto compatibles: Prism 60M, Prism 140M y T5Gemma 2B (entrenado con los tres).

## Arquitectura y entrenamiento

El modelo base es Solstice 62M, una variante de 62 millones de parametros del modelo Solstice, que segun la model card se distribuye en dos variantes: Turbo 20-step (por defecto, el usado en las imagenes de ejemplo) y Regular con el encoder T5Gemma 2B para calidad maxima. La model card no detalla el tipo de arquitectura del base (se desprende que es un modelo de generacion de text-to-image tipo difusion por el uso de pasos de muestreo y de un text encoder, pero no se documenta explicitamente). El LoRA tiene rango 16 y 2,41 millones de parametros en fp32, que es aproximadamente el 3,9% del tamano del modelo base.

El entrenamiento del LoRA se realizo sobre captions que nombran cada material junto con las esquinas que cubre en el layout de 16 tiles Wang (marching squares). El layout asigna a cada tile N los bits 1, 2, 4 y 8 a las esquinas superior izquierda, superior derecha, inferior derecha e inferior izquierda, respectivamente, de modo que el tile 0 es todo material inferior, el tile 15 es todo material superior, el tile 3 tiene el material superior a lo largo del borde superior y los tiles 5 y 10 son las dos diagonales. La model card indica que el adaptador fue entrenado con Prism 60M, Prism 140M y T5Gemma 2B, y que generaliza a materiales fuera del conjunto de entrenamiento (monedas de oro, arandanos, miel, limo toxico, nieve, lava y tablero de ajedrez, entre los diez materiales mostrados en las imagenes de ejemplo, ninguno presente en los datos de entrenamiento). No se documenta el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO (seria inusual en un modelo de difusion).

La innovacion principal es la representacion del tileset como una hoja de 16 tiles dibujada de forma conjunta en modo `sheet`, de modo que los píxeles junto a las esquinas compartidas son compartidos entre tiles; esto garantiza encaje sin costuras. El modo `compose` dibuja `tile0` y `tile15` para que envuelvan sobre si mismos y reconstruye el resto a partir de sus píxeles, manteniendo exactamente igual el mismo material en todos los tiles. El modo `plain` dibuja cada tile por separado, con maxima variedad pero con posibilidad de que aparezcan cuadrados tenues en el mapa.

## Capacidades

- Generacion de tilesets pixel art de 32x32 píxeles RGBA en layout Wang de 16 tiles (marching squares).
- Generacion de hojas de tiles (`sheet.png`), tiles individuales (`tile0.png` a `tile15.png`) y mapas aleatorios de comprobacion (`map.png`) a partir de dos nombres de material.
- Tres modos de muestreo: `sheet` (tiles que encajan en cualquier mapa), `compose` (materiales identicos en todos los tiles) y `plain` (maxima variedad).
- Generalizacion a materiales no vistos en entrenamiento (monedas de oro, arandanos, miel, limo toxico, nieve, lava, terciopelo rojo, tablero de ajedrez, escalas de dragon, corteza de arbol, entre otros).
- Compatibilidad con multiples text encoders: Prism 60M, Prism 140M y T5Gemma 2B.
- Compatibilidad con las dos variantes de Solstice 62M: Turbo 20-step y Regular.
- Integracion con ComfyUI mediante el nodo Pixel Art Tileset Sampler del repositorio comfyui-pixel-art-nodes, con los mismos tres modos y resultado pixel a pixel identico para la misma semilla.
- Sin soporte documentado de tool calling, razonamiento multietapa, agentes, vision ni audio (es un modelo text-to-image).
- Capacidad multilingue no documentada; los ejemplos de la model card usan prompts en ingles.
- No se documenta un modo de pensamiento ni subsistema de razonamiento.

## Casos de uso

- Generacion de tilesets para prototipos de videojuegos 2D: un desarrollador puede obtener un tileset completo de 16 tiles con dos nombres de material (por ejemplo, "toxic green slime" y "cobblestones") en una sola ejecucion, y construir mapas sin costuras, lo que acelera iteraciones de diseno que normalmente requieren trabajo manual de pixel art.
- Fondos de nivel procedurales: dado que el layout Wang de 16 tiles encaja por construccion, los tiles generados pueden alimentar un generador de mapas por ruido o por autómata celular; el script `make_tileset.py` ya produce un `map.png` aleatorio para validar el encaje.
- Validacion rapida de materiales para direccion artistica: antes de encargar arte final, se pueden explorar combinaciones de materiales (por ejemplo, "gold coins" sobre "red velvet fabric") para decidir paletas y combinaciones de biomas con coste minimo.
- Integracion en pipelines de ComfyUI: el nodo Pixel Art Tileset Sampler permite encadenar la generacion de tilesets con otros nodos de post-procesado o de composicion de mapas, con reproducibilidad por semilla y resultados identicos a los del script.
- Prototipado docente o de investigacion sobre difusion aplicada a pixel art: el modelo base de 62M y el LoRA de 2,41M permiten experimentar con adaptadores de bajo rango sobre un modelo pequeno y ejecutable en hardware modesto, sin necesidad de grandes presupuestos de GPU.
- Generacion de variantes de biomas en un editor de niveles: el modo `compose` mantiene identico el mismo material en todos los tiles, lo que es adecuado cuando el estilo visual debe ser uniforme entre tiles (por ejemplo, suelos de madera con vetas consistentes); el modo `plain` sirve cuando se quiere maxima variedad de textura.
- Comprobacion de encaje antes de exportar a un motor: el script genera los 16 tiles y un mapa aleatorio, de modo que un pipeline de CI puede ejecutar una comprobacion automatica de que el tileset producido es encajable antes de incorporarlo a un recurso del juego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de FID, LPIPS ni evaluaciones cuantitativas de calidad percibida; las unicas evidencias son cualitativas (imagenes de ejemplo de seis tilesets generados con el modelo Turbo 20-step, encoder Prism 60M, fuerza 1.0 y semilla 42).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia del orden de magnitud, un modelo base de 62M de parametros en fp32 ocupa aproximadamente 248 MB solo en pesos, a los que hay que anadir el text encoder (Prism 60M o T5Gemma 2B, este ultimo de aproximadamente 2.000 millones de parametros) y los tensores intermedios de la generacion de 16 tiles. Con el encoder T5Gemma 2B la huella es dominada por el text encoder.
- GPU recomendadas: no se documentan GPU concretas. Por tamano, cualquier GPU con al menos 4-8 GB de VRAM deberia poder ejecutar la configuracion Turbo 20-step con Prism 60M; la configuracion Regular con T5Gemma 2B requiere mas VRAM y es mas lenta segun la model card.
- Encaje en GPU consumer: si, previsiblemente en GPUs consumer con 4 GB o mas de VRAM para la configuracion Turbo con Prism 60M; no hay datos oficiales que lo confirmen. El repo del LoRA ocupa 0,1 GB.
- Opciones de despliegue: script propio `generate.py` y envoltorio `make_tileset.py` del repo de Solstice 62M; nodo Pixel Art Tileset Sampler para ComfyUI (repositorio comfyui-pixel-art-nodes). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje, no aplicables aqui).
- Latencia y throughput estimados: no disponibles. La model card solo indica que la configuracion Regular con T5Gemma 2B es mas lenta que la Turbo 20-step.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de otros LoRA comparables en la informacion proporcionada. La model card menciona que existen otros LoRA para Solstice 62M (enlaza a la busqueda de modelos con `base_model:adapter:ThalisAI/solstice-62m-pixel-art`), pero no da sus nombres ni especificaciones. Por tanto, la comparativa con alternativas de la misma categoria (LoRA para tilesets pixel art sobre modelos de difusion pequenos) queda como no disponible.

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Tileset LoRA | 2,41 M (LoRA rango 16) sobre 62 M | 32x32 px, tileset Wang de 16 tiles | Apache 2.0 | Hugging Face y ComfyUI |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo muy especializado: solo genera tilesets de 32x32 en layout Wang de 16 tiles con dos materiales; no es un generador de imagenes general ni de sprites sueltos.
- La calidad de encaje depende del modo de muestreo: en modo `plain` pueden aparecer cuadrados tenues en los mapas; en modo `sheet` los tiles encajan por construccion; en modo `compose` se fuerza identidad de material a costa de variedad.
- La generacion de mapas de ejemplo se hace a partir de un unico tileset de 16 tiles; no se documenta comportamiento en mapas grandes con multiples biomas simultaneos.
- El modelo base tiene solo 62 millones de parametros, por lo que la fidelidad de textura y la variedad son limitadas en comparacion con modelos de difusion de mayor tamano; no hay metricas que cuantifiquen esta limitacion.
- La generalizacion a materiales no vistos se muestra en seis tilesets de ejemplo, no en una evaluacion sistematica; no se documenta tasa de fallo con materiales abstractos o poco descriptivos.
- El text encoder T5Gemma 2B es una descarga sujeta a gating (control de acceso), lo que anade friccion al despliegue de la configuracion de maxima calidad.
- Los prompts de ejemplo estan en ingles; no hay informacion sobre el rendimiento con prompts en castellano u otros idiomas.
- No se documentan sesgos ni riesgos de alucinacion del modelo base; al ser un modelo generativo de imagenes, produce texturas plausibles que pueden no corresponder a material real en combinaciones inusuales.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Solstice 62M y del text encoder T5Gemma 2B, cuyas licencias no se detallan en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la version actual es reciente (30 de diciembre de 2026); falta validacion por parte de la comunidad.
- No se documentan cuantizaciones GGUF ni int8; el despliegue esta pensado para PyTorch y ComfyUI.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-tileset-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Explorador LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=tileset
- Explorador Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
