# ThalisAI/solstice-yae-miko-lora

## Resumen

Solstice Yae Miko LoRA es un adaptador LoRA de bajo rango entrenado sobre el modelo de generacion texto-a-imagen ThalisAI/solstice-62m-pixel-art (62 millones de parametros), orientado a la generacion de sprites y retratos en pixel art de 32x32 del personaje Yae Miko (Genshin Impact) en cinco conjuntos de ropa distintos. Lo publica el usuario ThalisAI el 16 de diciembre de 2026 y se distribuye en formato safetensors con licencia Apache 2.0 para los pesos del adaptador.

El adaptador resuelve un problema muy acotado: fijar la identidad visual de un personaje concreto en una salida de pixel art pequena y controlada, sin reentrenar el modelo base de 62M. Al ser un LoRA de rango 16 y ~0.0 GB de repositorio, la sobrecarga de almacenamiento e inferencia es despreciable frente al modelo base. Es relevante como ejemplo de cadena de herramientas completa (modelo base diminuto + LoRA + nodo de ComfyUI + atlas de pesos) para prototipado de assets 2D de videojuego en local.

La ficha documenta exclusivamente los datos presentes en la informacion proporcionada; los campos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen base de 62M (ThalisAI/solstice-62m-pixel-art); rank y alpha 16, aplicado a capas de atencion y MLP |
| Parametros totales | No disponible de forma aislada; el adaptador es de rango 16 y el repositorio ocupa 0.0 GB. El modelo base tiene 62M parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible (modelo de generacion de imagen) |
| Tipos de cuantizacion | Pesos del adaptador en fp32 (yae-miko.safetensors) y bf16 (yae-miko.bf16.safetensors); el base admite modo Regular y modo Turbo segun la model card |
| Idiomas soportados | No disponible (las indicas en la ficha de Hugging Face figuran como no disponibles; las prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 para los pesos del adaptador (el personaje Yae Miko pertenece a HoYoverse y no queda cubierto por la licencia) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 y alpha 16 aplicado sobre las capas de atencion y MLP del modelo base ThalisAI/solstice-62m-pixel-art. El repositorio incluye el archivo de configuracion de entrenamiento (train-config.json), aunque en la informacion disponible no se detallan los hiperparametros completos. El entrenamiento empleo un 50% de preservacion previa (prior preservation) para reducir el olvido del modelo base.

El conjunto de datos consta de 246 sprites sinteticos generados con Krea 2, de los cuales 218 se usaron para entrenamiento (incluidos 68 retratos) y 28 quedaron reservados como validacion. Se completo el paso 2.000 de 2.000; la perdida de validacion descendio de 0.1666 a 0.0937. Sobre 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +3.73% respecto al modelo base, metrica que la propia model card califica como medida de deriva y no de fidelidad al personaje. No se mencionan etapas de RLHF ni DPO.

## Capacidades

- Generacion de sprites pixel art de 32x32 del personaje Yae Miko en vistas de cuerpo completo y retratos.
- Cinco conjuntos de ropa predefinidos: túnica de miko blanca y carmesi, kimono lila con obi morado, blazer negro con blusa blanca, vestido de noche granate con collar dorado y top de bikini miko rosa y blanco.
- Control de proporciones mediante palabras clave: "game proportions" (cabeza mas grande, cuerpo mas corto), "film proportions" (figura mas alta) o ninguna de las dos para retratos.
- Control de encuadre y pose: cuerpo completo, retrato de cabeza y hombros, vistas de frente, traseras y tres cuartos.
- Convivencia con los modos Regular (normal) y Turbo del modelo base.
- Soporte de prompts en ingles con el nombre del personaje al inicio.
- Integracion con el nodo LoRA de ComfyUI (Pixel Art Nodes) y con el script generate.py del modelo base.
- No dispone de tool calling, razonamiento multi-paso, vision de entrada, audio ni agentes: es un generador de imagen puro.

## Casos de uso

- Generacion de sprites para prototipado de videojuego 2D: el LoRA produce sprites de 32x32 de un personaje consistente en cinco atuendos, util para montar hojas de personaje de prueba antes de encargar pixel art manual.
- Creacion de retratos y dialogos de personaje: los prompts de retrato (cabeza y hombros, tres cuartos) generan avatares pequenos que encajan en cuadros de dialogo de resolucion reducida.
- Produccion de assets para mods o proyectos fan: la combinacion de cinco outfits permite poblar menus de seleccion de traje sin reentrenar nada, siempre respetando la titularidad del personaje.
- Linea base de comparacion en investigacion de LoRA: el repositorio documenta perdida de validacion, deriva (+3.73%) y comparativas base vs adaptador, por lo que sirve como caso de estudio reproducible de control de deriva con prior preservation.
- Evaluacion de flux de trabajo local en ComfyUI: al combinarse con Pixel Art Nodes y un modelo base de 62M, permite validar pipelines de generacion de imagen en hardware muy modesto.
- Generacion de variantes de vestuario para documentacion o merchandising interno: las cinco plantillas de prompt de la model card se pueden adaptar para explorar combinaciones de color sin tocar pesos.
- Pruebas de cuantizacion y formato: al ofrecer fp32 y bf16 del mismo adaptador, resulta util para medir el efecto del formato de pesos en la fidelidad de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP o similares) en la informacion disponible. Los unicos datos cuantitativos aportados son de entrenamiento y deriva:

| Metrica | Valor |
|---|---|
| Pasos de entrenamiento | 2.000 de 2.000 |
| Perdida de validacion (inicio -> final) | 0.1666 -> 0.0937 |
| Deriva sobre 256 sprites sin nombre | +3.73% frente al modelo base |
| Sprites de entrenamiento / validacion | 218 (68 retratos) / 28 |
| Rank / alpha | 16 / 16 |
| Prior preservation | 50% |

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 0.0 GB, por lo que la VRAM depende casi por completo del modelo base de 62M en modo Regular o Turbo; no se publica la VRAM exacta necesaria.
- Al tratarse de un modelo base de 62M, es esperable que quepa en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en equipos con poca memoria, aunque la model card no ofrece cifras oficiales de VRAM ni de latencia.
- Opciones de despliegue documentadas: script generate.py del modelo base y nodo LoRA de Pixel Art Nodes para ComfyUI.
- No se documenta soporte de vLLM, Ollama ni TGI (no son aplicables a un modelo de difusion de imagen de este tamano).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada. A modo de referencia estructural, los unicos elementos citados son el propio modelo base y otro adaptador del mismo autor:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Yae Miko LoRA (este) | LoRA sobre difusion 62M | Adaptador rango 16; base 62M | No aplica | Apache 2.0 (personaje no incluido) | Hugging Face, 0 descargas |
| ThalisAI/solstice-62m-pixel-art | Modelo base texto-a-imagen | 62M | No aplica | No disponible en la informacion | Hugging Face |
| ThalisAI/Krea-2-Pixel-Art-LoRAs | Adaptadores de pixel art | No disponible | No aplica | No disponible en la informacion | Hugging Face |

Rendimiento comparado (FID, CLIP, fidelidad de personaje): no disponible.

## Limitaciones y advertencias

- El personaje Yae Miko pertenece a HoYoverse. La licencia Apache 2.0 cubre unicamente los pesos del adaptador y no concede derechos sobre el personaje, su nombre ni su imagen; el repositorio declara no estar afiliado ni respaldado por HoYoverse.
- Para uso comercial hay que revisar adicionalmente las condiciones de Krea 2 y del LoRA de pixel art de ThalisAI/Krea-2-Pixel-Art-LoRAs, que aplican por separado.
- Resolucion fija de 32x32 y estetica pixel art: no es apto para imagenes de alta resolucion ni fotorrealismo.
- Las poses de caminar o correr pueden confundirse con estar de pie y algunas vistas de tres cuartos salen de frente; la model card sugiere cambiar la semilla o usar el prompt de retrato.
- Sin el nombre del personaje en el prompt, utiles parecidos pueden adoptar los colores de la tunica de miko, lo que indica cierta propagacion del concepto.
- La fidelidad del personaje no esta medida con benchmarks publicos; la cifra del +3.73% mide deriva sobre prompts ajenos, no parecido.
- El dato de perdida de validacion proviene de sprites sinteticos generados con Krea 2, lo que puede introducir sesgos estilisticos heredados del generador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- Idiomas soportados no declarados en la ficha de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-yae-miko-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA de pixel art Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=yae-miko
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Licencia dentro del repositorio: LICENSE (Apache 2.0)
- Configuracion de entrenamiento: train-config.json
- Prompts de ejemplo: prompts.txt
