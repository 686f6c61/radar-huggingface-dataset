# ThalisAI/solstice-cloud-lora

## Resumen

Solstice Cloud LoRA es un adaptador LoRA de bajo rango disenado para el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de generacion de imagenes de pixel art de 62 millones de parametros desarrollado por ThalisAI (thalismind). El adaptador ensena al modelo base a generar representaciones en pixel art de Cloud Strife, el personaje de Final Fantasy VII, con distintos atuendos, proporciones (estilo videojuego o estilo cinematografico) y encuadres (cuerpo entero o retrato de busto).

El LoRA tiene rango 16 y se distribuye en dos formatos: fp32 (cloud.safetensors) y bf16 (cloud.bf16.safetensors), ambos compatibles con el modelo base en sus variantes Regular y Turbo. Su relevancia practica radica en que demuestra un flujo completo de personalizacion de un modelo text-to-image pequeno (62M) mediante LoRA, ejecutable en GPUs de consumo con tan solo 1,0-1,4 GB de memoria cuando se usa el codificador de texto alternativo Solstice Prism 60M en lugar del codificador gated por defecto.

La version del adaptador es d62-1211 (16 de diciembre de 2026), ligada especificamente a los pesos d62-1211 del modelo base. La licencia de los pesos es Apache 2.0, aunque los derechos sobre el personaje representado tienen consideraciones separadas que el autor documenta en la seccion de fuentes y derechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rank 16) sobre modelo base text-to-image Solstice 62M |
| Parametros totales | No disponible (adaptador LoRA rank 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no LLM) |
| Tipos de cuantizacion | fp32 y bf16 (pesos del LoRA); el modelo base soporta ejecucion en 1,0-1,4 GB de VRAM |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (pesos del LoRA; derechos del personaje con consideraciones aparte) |
| Formato de pesos | safetensors (cloud.safetensors en fp32, cloud.bf16.safetensors en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 que modifica los pesos del modelo base Solstice 62M d62-1211, un modelo de generacion de pixel art de 62 millones de parametros. El LoRA funciona tanto con la variante Regular (normal) como con la variante Turbo del modelo base; las imagenes de muestra se generaron con la variante Regular a fuerza 1.0. El autor recomienda reducir la fuerza si la variante Turbo exagera el efecto.

El entrenamiento del adaptador se realizo sobre captions especificos que el autor documenta en la model card, organizados por atuendo (uniforme caracteristico, conjunto negro con cremallera, casual y de invierno) y por tipo de encuadre (cuerpo entero con palabras clave de proporciones, o retrato de busto sin palabra clave de proporciones). No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. El adaptador incluye palabras clave de control como "game proportions" (cabeza grande y cuerpo corto) y "film proportions" (figura esbelta con cabeza pequena) para controlar las proporciones del personaje.

## Capacidades

- Generacion de imagenes en pixel art de un personaje concreto (Cloud Strife) a partir de prompts de texto en ingles.
- Control de proporciones mediante palabras clave: `game proportions` para estilo videojuego y `film proportions` para estilo cinematografico.
- Control de encuadre: sprites de cuerpo entero y retratos de busto (hombros y cabeza).
- Control de vistas y poses: vista frontal, tres cuartos, lateral y trasera; la direccion y la pose varian segun la semilla.
- Generacion de atuendos entrenados (uniforme caracteristico, conjunto negro con cremallera, casual, invierno) y generalizacion a atuendos no vistos en entrenamiento (el autor muestra un ejemplo con chaqueta de chef blanca y pantalones negros).
- Compatible con las variantes Regular y Turbo del modelo base.
- Integracion en ComfyUI mediante el nodo LoRA del paquete Pixel Art Nodes del autor.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes, al ser un adaptador de un modelo text-to-image.

## Casos de uso

- Generacion de sprites para videojuegos indie: el LoRA produce sprites de cuerpo entero en pixel art con proporciones de videojuego (`game proportions`), adecuados para prototipado rapido de personajes en proyectos de rol o aventura.
- Creacion de retratos de personaje para fichas o dialogos: con retratos de busto y vistas de tres cuartos o lateral, se pueden generar avatares consistentes para menus de seleccion o cuadros de dialogo.
- Ilustracion de fan art y contenido de comunidad: el adaptador permite generar escenas del personaje con atuendos variados (casual, invierno) sin necesidad de un pipeline de difusion de gran tamano.
- Prototipado de variaciones de vestuario: el modelo generaliza a atuendos no presentes en el entrenamiento (el autor demuestra una chaqueta de chef), lo que sirve para explorar disenos antes de encargar arte final.
- Pruebas de concepto en entornos con recursos limitados: al ejecutarse en 1,0-1,4 GB de VRAM con el codificador Solstice Prism 60M, es viable en portatiles con GPU de consumo para demostraciones o talleres.
- Integracion en flujos de trabajo de ComfyUI: mediante Pixel Art Nodes, el LoRA se puede encadenar con otros nodos para generar hojas de personaje (turnarounds) o lotes de sprites con semillas fijas.
- Educacion y experimentacion con LoRA: al ser un adaptador rank 16 sobre un modelo de 62M, sirve como ejemplo didactico de personalizacion de modelos text-to-image pequenos con coste computacional bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU cuando se usa el codificador de texto alternativo Solstice Prism 60M (`--text-encoder prism-60m`) en lugar del codificador gated por defecto.
- GPU recomendadas: no disponible. Dado el bajo requisito de memoria, cabe en cualquier GPU de consumo con al menos 2 GB de VRAM, aunque el autor no especifica modelos concretos.
- Cabe en GPU de consumo: si, segun el dato de 1,0-1,4 GB de memoria indicado por el autor.
- Opciones de despliegue: script `generate.py` del modelo base (PyTorch), nodo LoRA de ComfyUI mediante Pixel Art Nodes. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a este text-to-image).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni referencias a otros adaptadores LoRA comparables para el mismo modelo base. Existen otros LoRA del mismo autor para Solstice 62M (enlazados en la model card mediante la consulta `base_model:adapter:ThalisAI/solstice-62m-pixel-art`), pero no se dispone de sus especificaciones en esta ficha.

## Limitaciones y advertencias

- El adaptador solo es compatible con los pesos d62-1211 del modelo base Solstice 62M; no funciona con otras versiones.
- Los prompts de la model card estan en ingles; no hay informacion sobre soporte de otros idiomas.
- La direccion y la pose del personaje varian segun la semilla, por lo que no hay control determinista de la orientacion sin fijar la semilla.
- Con la variante Turbo del modelo base el efecto del LoRA puede exagerarse; el autor recomienda reducir la fuerza.
- El personaje representado (Cloud Strife, de Final Fantasy VII) esta sujeto a derechos de propiedad intelectual de terceros; la licencia Apache 2.0 cubre los pesos del adaptador, pero el autor remite a una seccion de fuentes y derechos para el personaje. Es necesario revisar esas consideraciones antes de un uso comercial del contenido generado.
- Al ser un modelo de 62M de parametros, la fidelidad de los detalles y la variabilidad de las salidas estan limitadas por la capacidad del modelo base; no se dispone de datos cuantitativos de calidad.
- No hay datos publicados sobre sesgos, tasa de alucinacion visual ni evaluaciones cuantitativas.
- El codificador de texto por defecto del modelo base esta gated; para evitar la descarga restringida hay que usar el codificador alternativo Solstice Prism 60M.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-cloud-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=cloud
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Pesos del LoRA (fp32): https://huggingface.co/ThalisAI/solstice-cloud-strife-lora/resolve/main/cloud.safetensors
- Pesos del LoRA (bf16): https://huggingface.co/ThalisAI/solstice-cloud-strife-lora/resolve/main/cloud.bf16.safetensors
