# ThalisAI/solstice-yae-miko-lora

## Resumen

Solstice Yae Miko LoRA es un adaptador LoRA de bajo rango para generacion de imagenes de pixel art, disenado para el modelo base Solstice 62M (`ThalisAI/solstice-62m-pixel-art`). Lo desarrolla ThalisAI y se distribuye bajo licencia Apache 2.0 en Hugging Face. Su proposito es especializar el modelo base en la generacion de sprites y retratos de 32x32 del personaje Yae Miko, cubriendo cinco conjuntos de ropa distintos y multiples vistas (cuerpo completo frontal, trasera, proporciones de juego y de pelicula, y retrato).

El adaptador es relevante por su reducido coste de almacenamiento (el repositorio ocupa 0,1 GB) y por su compatibilidad cruzada: funciona con las variantes Regular y Turbo del modelo base y con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B). Esto permite desplegarlo tanto en entornos de baja capacidad como en configuraciones de mayor calidad sin reentrenar.

No se trata de un modelo de lenguaje sino de un adaptador text-to-image: su "contexto" y sus especificaciones se refieren a resolucion de salida y al rango del adaptador, no a ventanas de tokens. La version publicada es la v2 (d62-1224), entrenada hasta 5.000 pasos y validada frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | No disponible (adaptador; el modelo base tiene 62M) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (generacion de imagenes; resolucion de salida 32x32) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha 16 aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M (`ThalisAI/solstice-62m-pixel-art`). Se publica a su rango completo de entrenamiento y se entrega en dos ficheros safetensors: `yae-miko.safetensors` en fp32 y `yae-miko.bf16.safetensors` en bf16 (la mitad de tamano).

El entrenamiento de la version 1.0 (d62-1224) uso sprites sinteticos generados con Krea 2, reservando aproximadamente una octava parte para validacion. Se aplico un 50% de preservacion previa (*prior preservation*) con sprites ordinarios generados por el modelo base sin el nombre del personaje, para limitar el olvido catastrofico. El optimizador fue AdamW con tasa 2e-4 (100 pasos de calentamiento y luego constante), batch de 16 y espejado activado. Cada leyenda de entrenamiento se codifico con uno de tres codificadores de texto elegido al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para un cuarto y Prism 140M para el otro cuarto. Esta mezcla de codificadores es la que habilita la compatibilidad del adaptador con los tres modelos de texto.

Se alcanzo el paso 5.000 de 5.000. La perdida de validacion descendio de 0,1509 a 0,0891 (minimo de 0,0851 en el paso 4.500). En sprites ordinarios retenidos generados por el modelo base sin el nombre, la perdida cambio un +1,0% respecto al base, lo que indica una deriva baja (el criterio de referencia era mantenerse por debajo del 3%). Esta metrica mide deriva, no parecido con el personaje. Existe tambien una version beta (d62-1211) entrenada hasta el paso 2.000 de 2.000.

## Capacidades

- Generacion de sprites pixel art de 32x32 y retratos de Yae Miko a partir de texto en ingles.
- Cobertura de cinco conjuntos de ropa: tunica de sacerdotisa blanca y carmesi, kimono lila floral, blazer negro con blusa blanca, vestido de noche burdeos con cuello dorado y bikini de sacerdotisa rosa y blanco.
- Multiples vistas: cuerpo completo frontal, cuerpo completo trasero, proporciones de juego (cabeza mas grande), proporciones de pelicula (figura mas alta) y retrato de cabeza y hombros.
- Compatibilidad con variantes Regular y Turbo del modelo base.
- Compatibilidad con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Disparo mediante la cadena "Yae Miko" al inicio del prompt; a fuerza 0.9 el pelo rosa puede tomar el color de la ropa.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, razonamiento multi-paso ni capacidades de audio o video.

## Casos de uso

- Generacion de hojas de sprites para un videojuego 2D: el adaptador produce vistas frontales y traseras coherentes de un mismo personaje con semillas controladas, lo que simplifica la creacion de assets de personaje para juegos estilo retro.
- Creacion de retratos para dialogos y menus: con el prompt de retrato y la vista de tres cuartos se obtienen bustos coherentes con el sprite de cuerpo completo del mismo conjunto de ropa.
- Prototipado rapido de vestuario alternativo: los cinco conjuntos de ropa predefinidos permiten comparar variantes de diseno de personaje con los mismos seeds y prompts, util para iterar direccion artistica.
- Despliegue en hardware modesto: al ser un LoRA sobre un modelo de 62M y ocupar 0,1 GB el repositorio, es viable en GPU de consumo e incluso en entornos de CPU, apropiado para demos y entornos de desarrollo sin infraestructura dedicada.
- Integracion en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes puede encadenarse en flujos existentes de generacion de pixel art sin cambiar el modelo base.
- Investigacion sobre adaptadores LoRA y preservacion previa: el repositorio documenta configuracion de entrenamiento, perdidas y pruebas de deriva, por lo que sirve como caso practico reproducible de especializacion de un modelo pequeno.
- Generacion consistente entre codificadores: al estar entrenado con mezcla de tres codificadores, permite migrar entre Prism 60M (rapido) y T5Gemma 2B (mayor calidad) segun los recursos disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un adaptador de generacion de imagenes. La informacion de entrenamiento disponible incluye:

| Metrica | Resultado |
|---|---|
| Perdida de validacion (inicio) | 0,1509 |
| Perdida de validacion (paso 5.000) | 0,0891 |
| Perdida de validacion minima | 0,0851 (paso 4.500) |
| Deriva en sprites retenidos sin nombre | +1,0% respecto al modelo base |
| Pasos de entrenamiento | 5.000 de 5.000 |

La comparacion visual frente al modelo base esta documentada en el repositorio (`images/base-model.png` e `images/untriggered.png`), pero sin numeros adicionales disponibles.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio del adaptador ocupa 0,1 GB y el modelo base tiene 62M parametros, por lo que la inferencia cabe holgadamente en memoria de GPU de consumo.
- GPU recomendadas: no disponibles. Dado el tamano del modelo base (62M), cualquier GPU consumer moderna resulta suficiente; no hay datos que justifiquen modelos de datacenter como A100 o H100.
- Cabe en GPU consumer: si, por el reducido tamano del modelo base y del adaptador.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, y nodo LoRA de ComfyUI (Pixel Art Nodes). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La configuracion Turbo de 20 pasos es la mas rapida documentada; la configuracion Regular con T5Gemma 2B es mas lenta y requiere una descarga con acceso restringido.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. A modo de referencia interna al ecosistema Solstice:

| Modelo | Tipo | Parametros | Contexto o resolucion | Licencia |
|---|---|---|---|---|
| Solstice Yae Miko LoRA (este) | LoRA sobre 62M | 62M (base) | 32x32 | Apache 2.0 |
| Solstice 62M Pixel Art (base) | Text-to-image | 62M | 32x32 | No disponible aqui |
| Prism 60M / Prism 140M | Codificadores de texto | 60M / 140M | No aplica | No disponible aqui |
| T5Gemma 2B | Codificador de texto | 2B | No aplica | No disponible aqui |

No hay alternativas LoRA comparables documentadas en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma explicita. Al especializarse en un unico personaje de un videojuego, el adaptador esta fuertemente sesgado hacia Yae Miko y sus cinco conjuntos de ropa.
- Riesgo de alucinacion: no disponible. En generacion de imagenes el riesgo equivalente es la deriva en prompts no relacionados; el autor reporta un +1,0% de cambio de perdida en sprites ordinarios sin nombre, metrica que mide deriva y no parecido.
- Limitaciones de prompt: las poses de caminar y correr pueden parecer estar de pie y algunas vistas de tres cuartos giran hacia el frente; se recomienda probar otra semilla. Sin el nombre del personaje, una tunica de sacerdotisa adopta igualmente el pelo rosa largo y la forma de orejas de zorro.
- Compatibilidad de fuerza: se recomienda usar fuerza 1.0; a 0.9 el pelo rosa puede tomar el color de la ropa.
- Restricciones de licencia: el adaptador se publica bajo Apache 2.0, pero el uso comercial puede depender de la licencia del modelo base, cuya informacion no esta disponible en los datos proporcionados. El personaje Yae Miko es propiedad intelectual de terceros (HoYoverse), lo que puede restringir el uso comercial de las imagenes generadas.
- Produccion: el adaptador solo ha sido evaluado visualmente y con perdida de validacion; no hay pruebas de estabilidad en produccion ni de cobertura de prompts fuera del dominio entrenado.
- El codificador T5Gemma 2B es una descarga con acceso restringido (*gated*), lo que anade una dependencia de permisos en el flujo de mayor calidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-yae-miko-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=yae-miko
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Fichero de configuracion de entrenamiento: `train-config.json` (en el repositorio del adaptador)
- Prompt de ejemplo: `prompts.txt` (en el repositorio del adaptador)
