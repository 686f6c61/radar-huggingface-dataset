# ThalisAI/solstice-chun-li-lora

## Resumen

Solstice Chun-Li LoRA (v2) es un adaptador LoRA de bajo rango para generacion de imagenes de pixel art, desarrollado por ThalisAI sobre su modelo base Solstice 62M Pixel Art. Su funcion es inyectar en el modelo base la identidad visual del personaje Chun-Li con 32x32 sprites y retratos, incluyendo seis conjuntos de ropa distintos y vistas de frente, espalda y retrato. El adaptador se publica como pesos safetensors (fp32 y bf16) y se aplica mediante nodos de ComfyUI o el script `generate.py` del modelo base.

El modelo resuelve un problema muy concreto: conseguir consistencia de personaje en un modelo de difusion de solo 62 millones de parametros, donde el margen para mantener rasgos es minimo. Para ello combina rangos de atencion y MLP con un 50 % de preservacion previa (prior preservation) y entrenamiento multimotor de texto (T5Gemma 2B, Prism 60M y Prism 140M). Es relevante porque demuestra que un LoRA de ~0,1 GB puede especializar un modelo muy pequeno sin destruir el comportamiento del modelo base en prompts no relacionados.

La licencia Apache 2.0 y el reducido tamano del repositorio (0,1 GB) lo hacen facil de integrar en pipelines de generacion de sprites y prototipado rapido, aunque la ausencia de benchmarks publicados limita la evaluacion cuantitativa de su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M Pixel Art; rango y alpha 16 en capas de atencion y MLP |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en text-to-image; longitud maxima de prompt no disponible |
| Tipos de cuantizacion | fp32 y bf16 publicados; otras cuantizaciones no disponibles |
| Idiomas soportados | No disponibles (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`chun-li.safetensors` en fp32 y `chun-li.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha 16 aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M Pixel Art. Se publica a rango completo entrenado, sin reduccion posterior. La version 1.0 (d62-1224) se entreno con sprites sinteticos de Krea 2, reservando aproximadamente un octavo del conjunto para validacion. Se aplico un 50 % de preservacion previa usando sprites ordinarios generados por el modelo base sin mencion al personaje, con el objetivo de reducir el olvido y el arrastre de la identidad a prompts no relacionados.

El entrenamiento utilizo AdamW con tasa de aprendizaje 2e-4, 100 pasos de calentamiento y decaimiento constante despues, batch de 16 y aumento de datos por espejado. Cada caption de entrenamiento se codifico aleatoriamente con uno de tres codificadores de texto: T5Gemma 2B en la mitad de las filas, Prism 60M en un cuarto y Prism 140M en el otro cuarto. El adaptador alcanzo el paso 5.000 de 5.000, con perdida de validacion descendente de 0,1671 a 0,0965 (minimo de 0,0952 en el paso 4.700). El adaptador funciona con las variantes Regular y Turbo del modelo base y con los codificadores Prism 60M, Prism 140M y T5Gemma 2B.

## Capacidades

- Generacion de sprites pixel art de 32x32 y retratos de Chun-Li condicionados por prompt.
- Seis conjuntos de vestuario predefinidos: qipao azul con ribete dorado, tunica blanca y azul, chaqueta deportiva roja, cheongsam negro ajustado, qipao azul con abertura lateral y top halter blanco y azul con shorts.
- Vistas multiples: cuerpo completo frontal, cuerpo completo trasero, frontal cinematografico, trasero cinematografico y retrato.
- Control de proporciones mediante prompt: `game proportions` (cabeza grande, cuerpo corto), `film proportions` (figura mas alta) o ninguna para retratos.
- Consistencia de personaje interiorizada: un qipao azul descrito sin el nombre del personaje se genera ya como Chun-Li, con moños y cintas.
- Compatibilidad con multiples codificadores de texto y pasos de inferencia (Turbo 20 pasos con Prism 60M o Regular con T5Gemma 2B).
- No soporta tool calling, agentes, vision, audio ni otras capacidades multimodales; es exclusivamente text-to-image.

## Casos de uso

- Generacion de hojas de sprites para videojuegos 2D: el adaptador permite producir de forma consistente las cinco vistas de cada outfit con semillas fijas, lo que simplifica la creacion de assets para prototipos y juegos independientes.
- Retratos de personaje para interfaces y prototipos: con la indicacion de retrato y vista tres cuartos, el modelo genera bustos reconocibles gracias a los moños y cintas que el LoRA interioriza.
- Variantes de vestuario en direccion de arte: el conjunto de seis outfits permite explorar alternativas visuales de un mismo personaje sin reentrenar, util para pitching y revisiones.
- Generacion condicionada en ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador en graficos existentes de pixel art, adecuado para artistas que ya trabajan en ese entorno.
- Prototipado rapido en pipelines locales: al pesar 0,1 GB y tener licencia Apache 2.0, el adaptador se despliega en entornos con VRAM reducida para pruebas de conceptos.
- Pruebas de investigacion sobre especializacion de modelos pequenos: el entrenamiento con preservacion previa y codificadores mixtos sirve como referencia para estudiar el ajuste de LoRA en modelos de difusion de 62 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion durante el entrenamiento (0,1671 a 0,0965, minimo de 0,0952 en el paso 4.700), que no es comparable con metricas estandar como FID, MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona cifra exacta; al tratarse de un modelo base de 62 millones de parametros mas un LoRA de 0,1 GB, la huella es muy reducida.
- GPU recomendadas: no disponibles en la informacion proporcionada; cualquier GPU consumer moderna deberia ser suficiente dado el tamano del modelo.
- Cabe en GPU consumer: si, por el tamano del modelo base (62M) y del adaptador (0,1 GB), aunque no se especifican modelos concretos.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI, script `generate.py` del modelo base y ejecucion directa en PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje).
- Latencia y throughput estimados: no disponibles; el modo Turbo de 20 pasos es mas rapido que Regular con T5Gemma 2B, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Chun-Li LoRA | Adaptador sobre base de 62M | No aplica | Sin benchmarks | Apache 2.0 | Hugging Face (ThalisAI/solstice-chun-li-lora) |
| Solstice 62M Pixel Art (base) | 62M | No aplica | Sin benchmarks en la informacion | No disponible | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Solstice Prism 60M / 140M | 60M / 140M (codificadores de texto) | No aplica | No aplica (codificadores) | No disponible | Hugging Face (ThalisAI) |

No se identifican en la informacion proporcionada otros LoRA de personaje comparables para modelos de pixel art de este tamano.

## Limitaciones y advertencias

- Riesgo de arrastre de identidad: el adaptador altera ligeramente prompts no relacionados (un qipao azul se convierte en el personaje, un caballero gana una capucha marron, la cara de un musico cambia, una manzana gana motas verdes), segun la propia model card.
- Sesgos de configuracion: el qipao de abertura alta mantiene las medias marrones aunque el prompt pida piernas al descubierto; los abrigos de invierno a veces se generan como conjuntos rojos simples.
- Fidelidad dependiente del prompt: la semejanza se apoya fuertemente en los moños dobles y las cintas, y el nombre debe colocarse primero en el prompt con fuerza 1.0.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad ni comparaciones formales con otros adaptadores.
- Idiomas no especificados: los prompts de ejemplo estan en ingles; el comportamiento con prompts en castellano no esta documentado.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero el modelo base y los codificadores (por ejemplo, T5Gemma 2B, descarga con acceso controlado) tienen sus propias condiciones que deben revisarse.
- Entrenamiento con datos sinteticos (Krea 2): la calidad puede heredar artefactos del generador sintetico.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-chun-li-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=chun-li
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
