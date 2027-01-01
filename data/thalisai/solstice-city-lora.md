# ThalisAI/solstice-city-lora

## Resumen

Solstice City LoRA es un adaptador de estilo LoRA (Low-Rank Adaptation) desarrollado por ThalisAI para su modelo de generacion de imagenes pixel art Solstice 62M. Su funcion es especifica y acotada: insertar fondos de ciudad completos de 32×32 pixeles detras del sujeto descrito en el caption, variando la arquitectura de los edificios segun una etiqueta de epoca historica incluida en el prompt.

El adaptador tiene rango 4 y 0,63 millones de parametros en fp32 (0,63M), por lo que es un fichero de muy pequeno tamano que se aplica sobre los pesos del modelo base sin modificarlos. La version publicada es d62-1224 (2026-12-29) y esta pensada para los pesos d62-1224 (1.0) de Solstice 62M; existe una version beta en el subdirectorio `d62-1211/` para los pesos d62-1211.

Su relevancia es de nicho pero practica: permite generar escenas de fondo con coherencia estilistica por epoca (desde templos clasicos hasta rascacielos de vidrio azul) en un pipeline text-to-image muy ligero, que puede ejecutarse en 1,0-1,4 GB de VRAM usando el codificador de texto Solstice Prism 60M en lugar del codificador por defecto, que esta restringido (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) de rango 4 sobre el modelo base Solstice 62M (text-to-image) |
| Parametros totales | 0,63 millones de parametros (solo el adaptador; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es un modelo MoE; el adaptador es de rango bajo) |
| Longitud de contexto | No disponible (modelo text-to-image; no se documenta ventana de contexto textual) |
| Tipos de cuantizacion | No disponible para el LoRA; el fichero se distribuye en fp32 y bf16 |
| Idiomas soportados | No disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`city-background.safetensors` en fp32 y `city-background.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 que se inyecta sobre el modelo base Solstice 62M, un modelo text-to-image de pixel art de 62 millones de parametros. El fichero principal, `city-background.safetensors`, ocupa 0,63M de parametros en fp32 y sigue el mismo formato que los LoRAs propios de la release del modelo base; se ofrece tambien una version en bf16 de la mitad de tamano.

La model card indica que las imagenes y notas describen el fichero concreto de este repositorio, que corresponde al guardado en el paso 2.500 sobre un conjunto previo. No se detallan en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de refuerzo o ajuste por preferencias. Como innovacion practica, el adaptador se activa mediante una frase disparadora (`city background`) seguida de una etiqueta de epoca y una escena, y esta condicionado al caption completo: sin la frase disparadora, las salidas se mantienen cercanas al modelo base (sprites con fondo transparente).

## Capacidades

- Generacion de fondos de ciudad pixel art a 32×32 pixeles: skyline de dia, al atardecer o de noche, calle lluviosa, plaza de mercado, puerto, tejados y centro urbano de neon.
- Control estilistico por epoca historica mediante etiquetas en el caption: era clasica antigua, medieval siglo XIII, renacimiento siglo XVI, siglo XVIII, victoriana siglo XIX, anos 1920, anos 1950, moderna siglo XXI y futurista.
- Generacion de escenas de neon downtown a partir de los anos 1920.
- Preservacion del sujeto: el sujeto descrito en el caption se mantiene centrado y con sus propios colores delante del fondo.
- Modulacion del efecto mediante `--lora-strength`: el rango documentado de 0,75 a 1,0 produce una escena completa; a 0,5 el fondo aparece de forma parcial.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Generacion determinista por semilla (`--seed`), con ejemplos documentados en las semillas 42 y 43.
- No se documentan capacidades de edicion de imagen, control por inpainting, tool calling ni capacidades multilingues del prompt.

## Casos de uso

- Generacion de fondos para sprites de videojuego: usar `city background, <era>, <scene>, <caption>` con strength 0,75-1,0 para obtener un tile opaco de escena completa que sirva como fondo detras de un personaje o icono, sin necesidad de componer capas manualmente.
- Creacion de escenas ambientales por epoca para prototipos: introducir la etiqueta de epoca (por ejemplo, `victorian 19th century` frente a `futuristic`) para obtener variaciones de skyline coherentes con un contexto historico concretos en un juego o maqueta.
- Generacion de miniaturas de escena para interfaz de usuario: como el tile es opaco a strength 0,75 o superior, el resultado se usa directamente como scene card o icono con fondo rellenado, evitando trabajo adicional de composicion sobre un fondo plano.
- Prototipado de escenarios urbanos en pipelines text-to-image ligeros: el adaptador se ejecuta sobre un modelo base de 62M en 1,0-1,4 GB de VRAM con Solstice Prism 60M como codificador, lo que permite generar escenas en hardware de consumo.
- Flujos dentro de ComfyUI: cargar `city-background.safetensors` con el nodo LoRA de Pixel Art Nodes para encadenar la generacion con otros nodos de escalado o postproceso en un grafo reutilizable.
- Evaluacion de estilos de pixel art por epoca para direccion artistica: generar una rejilla de skyline con una epoca fija en daylight y comparar columnas por semilla para escoger paleta y densidad de edificios antes de producir arte final.
- Generacion de kits de escenarios reproducibles en investigacion: fijar semilla y un prompt canonico (el ejemplo documentado con el gato naranja de pecho blanco) para obtener muestras comparables entre base model y LoRA, utiles como referencia de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, precision de concepto u otras); unicamente describen cualitativamente el comportamiento por epoca, escena y strength, con imagenes de ejemplo en las semillas 42 y 43.

## Requisitos de hardware

- VRAM para inferencia: la model card indica que, usando `--text-encoder prism-60m` en lugar del codificador por defecto (restringido), el conjunto se ejecuta en 1,0-1,4 GB de memoria GPU, con el modelo base de 62M mas el LoRA de 0,63M de parametros.
- El adaptador por si solo es de 0,63M parametros en fp32; la version bf16 reduce el tamano del fichero a la mitad.
- GPU recomendadas: no se especifican modelos concretos; por el consumo de memoria indicado, cualquier GPU consumer con 2 GB o mas de VRAM es suficiente, pero no se documentan pruebas sobre modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer segun el dato de VRAM (1,0-1,4 GB), siempre que se use el text encoder alternativo Solstice Prism 60M.
- Opciones de despliegue: script propio `generate.py` del repositorio del modelo base (con los ficheros `model.py`, `config.json`, `configs/` y `pytorch/d62-1224/teacher.safetensors`), y ComfyUI mediante Pixel Art Nodes. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (el modelo es text-to-image, no de texto).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de otros adaptadores LoRA de ciudad para Solstice 62M, por lo que no es posible establecer una comparativa cuantitativa con modelos comparables.

| Criterio | Solstice City LoRA (d62-1224) | Version beta (`d62-1211/`) | Modelo base Solstice 62M |
|---|---|---|---|
| Tipo | LoRA de estilo para fondos de ciudad | LoRA equivalente, incompatible con 1.0 | Modelo text-to-image genérico de pixel art |
| Parametros | 0,63M (rango 4) | No disponible | 62M |
| Fichero | `city-background.safetensors` (fp32) y version bf16 | No disponible | `pytorch/d62-1224/teacher.safetensors` |
| Contexto / resolucion | 32×32 pixeles, tile opaco | No disponible | 32×32 pixeles, sprites con fondo transparente |
| Licencia | Apache 2.0 | No disponible | Apache 2.0 |
| Compatibilidad | Solo pesos d62-1224 (1.0) | Solo pesos d62-1211 | — |
| Disponibilidad | Repo ThalisAI/solstice-city-lora | Subdirectorio del mismo repo | ThalisAI/solstice-62m-pixel-art |

## Limitaciones y advertencias

- El tile generado es completamente opaco a strength 0,75 o superior, por lo que el modelo no sirve para producir sprites recortables con fondo transparente mientras el LoRA este activo.
- De noche las distintas epocas se parecen mucho: bloques oscuros con ventanas iluminadas en calido, con solo algo mas de vidrio azul en la era futurista. La diferenciacion por epoca solo es fiable en skyline de dia.
- Sin etiqueta de epoca, el fondo que se genera es un skyline moderno azul y denso, no necesariamente el mas adecuado para el contexto deseado.
- A strength 1,0 los edificios pueden invadir o cruzar el sujeto (se documentan los casos del arquero y la silla); a 0,5 solo algunos sujetos reciben un parche de edificios y la manzana, el arbol y la silla no reciben ninguno; en la semilla 42 el arbol sigue sin fondo a 0,75.
- Los ficheros solo son compatibles con los pesos d62-1224 (1.0); los de `d62-1211/` son para la version beta y no son intercambiables.
- En los modelos Turbo el efecto puede ser mas fuerte, por lo que conviene bajar la fuerza del LoRA si sobreactua.
- Los prompts se documentan en ingles; no hay datos sobre comportamiento con prompts en castellano u otros idiomas.
- El codificador de texto por defecto del modelo base esta restringido (gated); es necesario usar Solstice Prism 60M o gestionar el acceso a dicho codificador.
- Las notas de comportamiento cubren unicamente las semillas 42 y 43; no hay garantia de consistencia con otras semillas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y avisos del fichero de licencia.
- No se han publicado metricas objetivas de calidad, por lo que la evaluacion depende de inspeccion visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-city-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=city
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Fichero de licencia Apache 2.0: https://huggingface.co/ThalisAI/solstice-city-lora/blob/main/LICENSE
