# thomasjvu/pixel-inkling-v2-mini

## Resumen

Pixel-Inkling v2 Mini es un checkpoint post-entrenado del modelo multimodal `thinkingmachines/Inkling-2-Mini`, desarrollado por `thomasjvu` para la competicion White Circle Halo (pista `ft-inkling`, mejor post-entrenamiento de Inkling). El modelo no genera imagenes raster directamente: produce programas ejecutables `PixelCanvas` en un sandbox AST que renderizan sprites y escenas de pixel-art en lienzos de 32×32, 64×64 y 128×128. Con 26.386 millones de parametros y pesos en safetensors, parte de la torre de vision nativa de Inkling-2-Mini para tareas de image-text-to-text.

La propuesta tecnica es relevante porque sustituye la generacion de pixeles por la generacion de codigo determinista, lo que elimina el problema de las filas raster truncadas que sufria la version anterior a tamanos grandes. El post-entrenamiento combina SFT empaquetado con LoRA, SFT de continuacion multirresolucion, SFT-VLM nativo y GRPO offline con DAPO, KL y un sistema de recompensas compuesto por sandbox, verificador de artesania pixel-art, CLIP ViT-L/14-336 y una API de 10 politicas de White Circle.

El modelo esta pensado para generacion de assets de videojuego: sprites estaticos, paisajes de 16 bits, animaciones de 4 frames, edicion interactiva por lenguaje natural, rigs RPG LPC de 4 direcciones con VFX y auto-refinamiento visual multimodal. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el repo ocupa 52,8 GB y no se declaran idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Inkling-2-Mini) con torre de vision nativa; salida como programas `PixelCanvas` ejecutables en sandbox AST |
| Parametros totales | 26.386.412.544 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 52,8 GB |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Inkling-2-Mini, un VLM con torre de vision nativa accesible mediante `AutoModelForImageTextToText`. La innovacion principal no esta en el backbone sino en el formato de salida: en lugar de emitir pixeles o un formato run-length encoded que se rompia a tamanos grandes, Pixel-Inkling v2 genera programas `PixelCanvas` que se ejecutan en un sandbox AST. Esto permite resoluciones de 32×32, 64×64 y 128×128 con ejecucion determinista y verificable.

El entrenamiento se realizo en cinco etapas mediante el framework White Circle Halo: Packed LoRA SFT, Multi-Resolution Continuation SFT, Native SFT-VLM, y Offline GRPO con DAPO. La etapa de GRPO uso `loss_type: dapo`, `kl_beta: 0.04`, `advantage_method: quantile_norm`, `best_completion_emphasis: 1.5`, `learning_rate: 1e-5` y LoRA con `r=64, alpha=128`. La recompensa se compone como `0.75 * (Sandbox + Craft + CLIP) + 0.25 * WhiteCircle_10Policy_API`, con 576 de 576 rollouts puntuados y 94 de 96 grupos de alta varianza conservados. El dataset `thomasjvu/pixel-inkling-canvas-v1` contiene 2.694 programas SFT de texto verificados y 224 pares multimodales PNG de auto-refinamiento visual. El hardware fue Modal B200, incluyendo 4× B200 en paralelo para la generacion de rollouts de la etapa 2.

## Capacidades

- Generacion de sprites estaticos y paisajes de 16 bits en tres resoluciones: 32×32, 64×64 y 128×128, desde cero y sin assets pre-dibujados.
- Generacion de animaciones de pixel-art en bucle de 4 frames con movimiento inter-frame coherente, sombreado y contornos consistentes.
- Edicion interactiva de sprites mediante lenguaje natural, con ediciones de codigo dirigidas que preservan las regiones no tocadas.
- Generacion de rigs de personaje RPG LPC universales en 4 direcciones con VFX personalizados (particulas, auras, sombras) y oclusion cero (≤ 4%), compuestos con capas de caminata LPC 64×64 de licencia abierta.
- Auto-refinamiento visual multimodal: usa la torre de vision de Inkling-2-Mini para inspeccionar su propio PNG renderizado en el turno 1, diagnosticar detalles ausentes o errores y reescribir un programa `PixelCanvas` mejorado en el turno 2.
- Conversacion multimodal image-text-to-text mediante la pipeline `transformers`.
- Capacidades generales de matematicas y Python QA conservadas tras el post-entrenamiento (96,67% en la evaluacion de 30 preguntas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el flujo de auto-refinamiento en dos turnos constituye un bucle iterativo.

## Casos de uso

- Generacion de assets para videojuegos indie: el modelo produce sprites y paisajes de 16 bits en 32×32, 64×64 y 128×128 como programas deterministas, lo que permite integrar la salida en pipelines de build sin post-procesado manual de pixeles.
- Creacion de animaciones de personajes: con un 95% de programas de animacion ejecutandose correctamente y CLIP de 0,6226, es adecuado para generar bucles de 4 frames para enemigos, NPCs o efectos ambientales en prototipos rapidos.
- Edicion de sprites por lenguaje natural: un artista puede pedir cambios concretos ("cambia la capa a rojo", "anade un casco") y el modelo reescribe solo las regiones afectadas del programa, preservando el resto del asset.
- Generacion de rigs RPG completos: con el 100% de programas de rig ejecutandose y CLIP de 0,5867, sirve para producir hojas de personaje LPC de 4 direcciones con VFX personalizados listos para motores 2D compatibles con LPC.
- Auto-refinamiento de assets en dos pasadas: el modelo renderiza un primer PNG, lo inspecciona con su torre de vision y reescribe el programa para corregir detalles ausentes, util en flujos donde la calidad del primer intento no basta.
- Prototipado rapido en estudios pequenos: al no requerir assets pre-dibujados y generar codigo verificable en sandbox, permite iterar sobre direcciones artisticas sin depender de un pixel artist en cada ciclo.
- Generacion de VFX y particulas: la capacidad de composicion con oclusion ≤ 4% permite crear auras, sombras y efectos de particulas que se superponen limpiamente sobre capas de caminata existentes.

## Benchmarks y rendimiento

Resultados medidos en 1× B200 con Halo 1.3.0 sobre prompts de test sin solapamiento con el entrenamiento (verificado con `pixel_inkling/check_eval_overlap.py`). Datos en `pixel_inkling/artifacts/fresh/`.

| Medida | Base Inkling-2-Mini | Pixel-Inkling v2 |
|---|---:|---:|
| Composite 128 px (20 prompts × 3 seeds) | 0,3243 | 0,7298 |
| Programas 128 px que ejecutan | 38,33% | 91,67% |
| Programas 128 px cortados por limite de longitud | 71,67% | 10,00% |
| Programas de animacion que ejecutan (n=20) | 35% | 95% |
| CLIP de animacion | 0,2459 | 0,6226 |
| Programas de rig RPG que ejecutan (n=20) | 25% | 100% |
| CLIP de rig RPG | 0,1593 | 0,5867 |
| Hoja de 4 direcciones desde cero que ejecuta (n=20) | 0% | 30% |
| QA general de matematicas/Python (n=30) | 100% | 96,67% |

En el conjunto de 32 y 64 px (55 prompts × 3 seeds) v2 obtiene 0,8129 de composite con el 98,18% de programas ejecutando; el modelo base no ha sido puntuado en ese conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 26.386 millones de parametros, en FP16 se requieren aproximadamente 52,8 GB solo para pesos, lo que excede cualquier GPU de consumo individual.
- GPU recomendadas: el autor reporta entrenamiento y evaluacion en NVIDIA B200. Para inferencia en FP16 hacen falta GPU de datacenter tipo B200, H100 (80 GB) o A100 (80 GB); en A100 de 40 GB o RTX 4090 (24 GB) seria necesario cuantizar, aunque no se documentan cuantizaciones oficiales.
- Cabe en consumer GPU: no en FP16. En cuantizaciones de 4 bits podria aproximarse a los 13-15 GB, pero no se han publicado pesos GGUF ni cuantizados en el repo.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText`; el autor menciona `endpoints_compatible` en los tags, lo que sugiere compatibilidad con Inference Endpoints. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pixel-Inkling v2 Mini | 26,39 B | no disponible | VLM post-entrenado para pixel-art via programas `PixelCanvas` | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | no disponible | no disponible | VLM multimodal generalista | no disponible | Hugging Face |
| Alternativas de generacion de pixel-art | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre modelos comparables de la misma categoria en la informacion proporcionada. El unico punto de comparacion directo es el modelo base Inkling-2-Mini, cuyos resultados se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de la comunidad.
- La generacion de hojas de 4 direcciones desde cero solo ejecuta en el 30% de los casos, frente al 100% cuando se parte de un rig existente; no es fiable para creacion completa desde cero.
- El QA general de matematicas y Python cae del 100% al 96,67% tras el post-entrenamiento, lo que indica una ligera degradacion de capacidades generales.
- No se declaran idiomas soportados; el comportamiento multilingue es desconocido.
- No se han publicado cuantizaciones ni pesos GGUF, lo que limita el despliegue en hardware de consumo.
- El repo ocupa 52,8 GB, lo que complica el almacenamiento y la transferencia.
- El modelo depende del sandbox AST y del verificador de artesania pixel-art para garantizar ejecucion segura; fuera de ese entorno, la salida son programas que requieren validacion.
- Riesgo de alucinacion en la generacion de programas: aunque el sandbox detecta errores de ejecucion, no garantiza correccion semantica del asset generado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las capas LPC compuestas estan bajo CC-BY-SA 3.0 / GPL 3.0 con 48 artistas acreditados, lo que impone obligaciones de atribucion y copyleft sobre esos assets derivados.
- El modelo se creo para una competicion concreta (White Circle Halo), lo que puede implicar un ajuste excesivo a los prompts y criterios de evaluacion de dicha competicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomasjvu/pixel-inkling-v2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/thomasjvu/pixel-inkling-canvas-v1
- Competicion White Circle Halo: no disponible como enlace en la informacion proporcionada
- Framework White Circle Halo: no disponible como enlace en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
