# ThalisAI/solstice-ada-wong-lora

## Resumen

Solstice Ada Wong LoRA es un adaptador LoRA de bajo rango publicado por ThalisAI (cuenta en Hugging Face: ThalisAI) para el modelo de generacion de imagenes pixel art Solstice 62M (`ThalisAI/solstice-62m-pixel-art`). Su funcion es especializar la generacion de sprites y retratos pixel art en 32x32 del personaje Ada Wong, cubriendo seis atuaciones distintas en vistas frontales (de juego y de pelicula), traseras y retratos. No es un modelo independiente: es una capa de pesos adicionales que se carga sobre el modelo base y modifica su comportamiento solo mediante LoRA.

El adaptador se publica en dos formatos, fp32 (`ada-wong.safetensors`) y bf16 (`ada-wong.bf16.safetensors`), y el repositorio ocupa aproximadamente 0,1 GB. El pipeline declarado es `text-to-image` y la licencia es Apache 2.0. La version del repositorio es la 2 (el archivo se actualizo el 30 de diciembre de 2026 y el commit de creacion data del 16 de diciembre de 2026), con datos de entrenamiento recogidos en la model card y una configuracion de entrenamiento en `train-config.json`.

La relevancia practica del adaptador reside en que funciona con el mismo peso frente a los modos Regular y Turbo del modelo base, y frente a tres codificadores de texto (Prism 60M, Prism 140M y T5Gemma 2B), lo que permite integrarlo tanto en una demo rapida (20 pasos con Prism 60M) como en una tuberia de mayor calidad con el modelo Regular y T5Gemma 2B. Al ser Apache 2.0 y safetensors, su uso comercial no presenta restricciones de licencia relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 sobre capas de atencion y MLP del modelo base Solstice 62M (adaptador, no modelo independiente) |
| Parametros totales | no disponible (adaptador dim: rango 16, alpha 16; el modelo base Solstice 62M tiene 62 millones de parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no se documentan cuantizaciones del adaptador; pesos publicados en fp32 y bf16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (variantes fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha igual a 16 aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M, un generador de texto a imagen pixel art de 62 millones de parametros que se factura en 32x32. La model card indica que se ha entrenado con preservacion previa (*prior preservation*) del 50 % de los datos, es decir, la mitad de los ejemplos son sprites ordinarios generados por el modelo base sin el nombre del personaje; de ese modo se limita el efecto del adaptador sobre prompts ajenos a Ada Wong.

Los datos de entrenamiento de la version 1.0 fueron sprites sinteticos generados con Krea 2, con aproximadamente un octavo retenido para validacion. Cada captura de entrenamiento se codifico mediante uno de tres codificadores de texto, elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para un cuarto y Prism 140M para el otro cuarto. Se entreno con AdamW a 2e-4 (100 pasos de calentamiento y luego constante), tamano de lote 16, *mirroring* activado y 5.000 pasos totales. La perdida de validacion bajo de 0,0986 a 0,0586 (minimo de 0,0575 en el paso 4.000). No se reporta un proceso de RLHF, DPO ni ajuste por preferencias; el entrenamiento es supervisado con pares texto-imagen.

La innovacion tecnica destacable es la compatibilidad multi-codificador del mismo adaptador: un unico archivo de LoRA opera con Prism 60M, Prism 140M y T5Gemma 2B, y tambien con las variantes Regular (normal) y Turbo del modelo base, gracias al mezclado aleatorio de codificadores durante el entrenamiento y a la preservacion previa. La model card indica que se valido el paso 5.000 frente al archivo anterior con T5Gemma 2B y Prism 60M cara a cara.

## Capacidades

- Generacion de sprites y retratos pixel art en 32x32 del personaje Ada Wong en seis atuaciones documentadas (gala roja con abertura, vestido de punto rojo, trenca beige sobre camisa negra, mono de cuero negro con bufanda roja, vestido rojo halter y vestido negro con espalda escotada).
- Soporte de proporciones configurables: «game proportions» (cabeza mayor y cuerpo mas corto), «film proportions» (figura mas alta) y sin modificador para retratos.
- Generacion de vistas especificas: frontal, trasera y retrato a tres cuartos, con control por prompt y semilla.
- Compatibilidad con los modos Regular y Turbo del modelo base, y con tres codificadores (Prism 60M, Prism 140M, T5Gemma 2B).
- Etiquetado de activacion (*triggering*) por nombre: se recomienda colocar «Ada Wong» al inicio del prompt con fuerza 1.0.
- Generacion reproducible mediante semilla y prompts documentados en `prompts.txt`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, audio, vision de entrada ni capacidades multilingues mas alla del seguimiento de prompts de texto.

## Casos de uso

- Generacion de sprites para videojuegos independientes en pixel art: el adaptador permite obtener de forma consistente el personaje Ada Wong en seis atuaciones y varias vistas, con proporciones de juego o de pelicula, para usar directamente como sprites de personajes en prototipos y produccion pequeña.
- Prototipado rapido de escenas de juego: combinando el LoRA con el modo Turbo y el codificador Prism 60M se pueden generar variantes en 20 pasos y semillas distintas para explorar poses y atuaciones antes de modelar assets definitivos.
- Creacion de retratos de personaje y avatares: la model card proporciona prompts especificos para retratos de busto y tres cuartos de cada atuacion, utiles para dialogos, retratos de RPG o avatares de comunidad.
- Generacion de assets en un pipeline de arte automatizado: el LoRA es un archivo safetensors que se carga con el nodo LoRA de Pixel Art Nodes en ComfyUI o con `generate.py`, lo que permite integrar la generacion en un flujo de trabajo por lotes y versionar semillas y prompts.
- Investigacion sobre adaptacion de bajo rango con preservacion previa: el adaptador documenta un experimento controlado con tres codificadores de texto, rango 16 y 50 % de preservacion previa, util para estudiar el equilibrio entre especializacion y deriva del modelo base.
- Evaluacion de deriva del modelo base: la model card compara sprites del modelo base frente a los generados con el adaptador en prompts ajenos al personaje (vestidos rojos, caballeros, musicos, manzanas), un caso de uso metodologico para medir contaminacion de peso.
- Demos interactivas y galerias: el studio LoRA Atlas y Embedding Atlas enlazados en la model card permiten explorar el adaptador y sus embeddings antes de descargarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta metricas de entrenamiento: perdida de validacion de 0,0986 a 0,0586 con minimo de 0,0575 en el paso 4.000, sobre 5.000 pasos de entrenamiento. No se reportan FID, CLIP score ni evaluaciones humanas de calidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador ocupa unos 0,1 GB en disco en fp32 y aproximadamente la mitad en bf16; la VRAM real depende del modelo base Solstice 62M, el codificador de texto escogido (Prism 60M, Prism 140M o T5Gemma 2B) y los pasos de inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no se documenta, pero al tratarse de un modelo base de 62 millones de parametros el conjunto es de tamano reducido y se espera que encaje en GPU de consumo; no se especifican modelos concretos.
- Opciones de despliegue: `generate.py` del repositorio `ThalisAI/solstice-62m-pixel-art` (por ejemplo, `--text-encoder prism-60m --lora path/to/ada-wong.safetensors`), o el nodo LoRA de `comfyui-pixel-art-nodes` en ComfyUI. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que el modo Turbo con semilla y 20 pasos es el ajuste por defecto de la demo y que el modo Regular con T5Gemma 2B es mas lento, sin cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Ada Wong LoRA | LoRA sobre Solstice 62M | rango 16 sobre base de 62M | no disponible | Apache 2.0 | Hugging Face (`ThalisAI/solstice-ada-wong-lora`) |
| Solstice 62M pixel art | Generador texto a imagen pixel art | 62M | no disponible | Apache 2.0 (segun repositorio base) | Hugging Face (`ThalisAI/solstice-62m-pixel-art`) |
| Solstice Prism 60M | Codificador de texto para Solstice | 60M | no disponible | no disponible | Hugging Face (`ThalisAI/solstice-prism-60m-t5gemma2b`) |

No se dispone en la informacion proporcionada de comparativas cuantitativas frente a otros adaptadores de personaje ni frente a otros generadores pixel art, ni de datos de benchmarks que permitan situar el adaptador frente a alternativas.

## Limitaciones y advertencias

- El adaptador hereda todas las limitaciones del modelo base Solstice 62M; no se documentan sesgos especificos del adaptador, pero si los del modelo base.
- Resolucion fija de 32x32: el LoRA no cubre resoluciones superiores ni otros formatos que no sean pixel art.
- No es un modelo independiente: requiere la descarga del modelo base (`ThalisAI/solstice-62m-pixel-art`) y de un codificador de texto compatible (`prism-60m`, `prism-140m` o `t5gemma`). La model card advierte que el codificador T5Gemma 2B es una descarga con control de acceso.
- Se recomienda activar el personaje con «Ada Wong» al principio del prompt y fuerza 1.0; sin la palabra clave el adaptador puede alterar prompts ajenos (deriva documentada en la model card: cambio de color en vestidos rojos, capa roja en un caballero, cambio de abrigo en un musico y perdida de hojas en una manzana).
- Los dos vestidos rojos (atuaciones 1 y 5) producen retratos muy similares; las diferencias solo se aprecian en las vistas de cuerpo completo y en las bajadas del vestido.
- Riesgo de alucinacion visual: no se han publicado evaluaciones de fidelidad ni de coherencia, por lo que la calidad de los sprites generados debe verificarse manualmente.
- La model card no documenta idiomas soportados; los ejemplos de prompt estan en ingles.
- Licencia Apache 2.0: uso comercial permitido sin restricciones adicionales de licencia, aunque conviene revisar si el personaje Ada Wong esta sujeto a derechos de terceros en el contexto de uso comercial (la model card no lo menciona).
- No se documentan resultados de benchmarks ni latencias; para produccion hay que medir el comportamiento en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-ada-wong-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=ada-wong
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
