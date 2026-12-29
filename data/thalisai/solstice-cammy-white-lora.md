# ThalisAI/solstice-cammy-white-lora

## Resumen

Solstice Cammy White LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art que permite reproducir al personaje Cammy White, de la saga *Street Fighter*, sobre el modelo base ThalisAI/solstice-62m-pixel-art. Lo desarrolla ThalisAI y se distribuye en formato safetensors con licencia Apache 2.0 sobre los pesos del adaptador. El adaptador no es un modelo autonomo: requiere cargar el modelo base de 62 millones de parametros y funciona tanto con la variante Regular (normal) como con la variante Turbo.

El LoRA esta entrenado para generar sprites y retratos de 32x32 pixeles del personaje con varias combinaciones de vestuario (leotardo verde, gorra roja, guantes rojos, botas negras, top azul, chaqueta azul, mono verde, entre otras) y con dos proporciones de cuerpo distintas: proporciones de videojuego (cabeza mas grande y cuerpo mas corto) y proporciones de pelicula (figura mas alta). La palabra clave de activacion es `Cammy`, que debe colocarse al inicio del prompt, y la fuerza recomendada de partida es 1.0.

El adaptador es relevante porque ilustra el flujo de trabajo de personalizacion de modelos de difusion de pixel art de tamano reducido (62M de parametros) mediante LoRA de rango bajo (rango 6 tras reduccion desde rango 16), con preservacion previa del 50 % para limitar el olvido del modelo base. La deriva medida sin la palabra clave es de +3,3 % en perdida sobre 256 sprites no vistos, por debajo del umbral del 5 % que el autor considera aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo de difusion de pixel art (Solstice 62M); rango 6, capas de atencion y MLP (bloques `all`) |
| Parametros totales | No disponible para el adaptador (el modelo base declara 62M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos del adaptador en fp32 y bf16 (`cammy-white.safetensors`, `cammy-white.bf16.safetensors`) |
| Idiomas soportados | No disponible (los prompts del showcase estan en ingles) |
| Licencia | Apache 2.0 (sobre los pesos del adaptador) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 6 (entrenado en rango 16 con alpha 16 y posteriormente reducido mediante el comando `reduce` del trainer de la release; la hoja de comparacion de semilla fija coincide visualmente con el fichero de rango 16) aplicado sobre las capas de atencion y MLP de todos los bloques del modelo base Solstice 62M, un modelo de difusion text-to-image de pixel art. El entrenamiento uso imagenes sinteticas generadas con Krea 2 y adaptadores de personaje de la comunidad, en vistas de cuerpo completo y retratos, con aproximadamente una de cada diez imagenes reservada para validacion.

La configuracion de entrenamiento fue: AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y despues constante), batch 16, mirroring activado y preservacion previa del 50 % (cada lote incluia un 50 % de dibujos del propio modelo base sobre los captions de entrenamiento sin la palabra clave). Se publico el paso 4.000 de una ejecucion de 5.000, seleccionado visualmente sobre hojas de semilla fija. La perdida de validacion paso de 0,1575 en el modelo base a 0,1150 en el guardado publicado. La deriva sin la palabra clave de activacion se midio en +3,3 % de perdida sobre 256 sprites ordinarios no vistos generados por el modelo base 1.0 (semilla 1234), frente a la perdida del modelo base sobre los mismos sprites y ruido.

## Capacidades

- Generacion de sprites de pixel art de 32x32 pixeles a partir de texto en ingles.
- Generacion de retratos y vistas de cuerpo completo con orientacion frontal y trasera.
- Control de proporciones anatomicas mediante las etiquetas `game proportions` (cabeza mas grande, cuerpo mas corto) y `film proportions` (figura mas alta).
- Generacion de vestuario variado a partir del prompt: leotardo verde con o sin gorra roja y guantes rojos, top azul, chaquetas, mono verde, y vestuario no visto durante el entrenamiento como un impermeable amarillo.
- Fijacion de identidad del personaje mediante la palabra clave `Cammy` al inicio del prompt, con fuerza de LoRA recomendada de 1.0.
- Compatibilidad con las variantes Regular (normal) y Turbo del modelo base.
- No dispone de capacidades de vision, audio, tool calling, razonamiento multi-paso ni agentes; es un adaptador estrictamente text-to-image.
- Idiomas: no disponible; los ejemplos publicados estan en ingles.

## Casos de uso

- Generacion de hojas de sprites para videojuegos 2D: el adaptador permite producir vistas frontales y traseras de cuerpo completo del personaje con proporciones de videojuego (`game proportions`), adecuadas para integrar en un motor de juego de pixel art sin trabajo de dibujo manual.
- Creacion de retratos para dialogos e interfaces: con las proporciones por defecto (sin etiqueta de proporciones) se generan retratos de 32x32 utilizables como avatares en menus de seleccion de personaje o cajas de dialogo.
- Prototipado rapido de variantes de vestuario: cambiar la descripcion de ropa en el prompt (leotardo verde, top azul, mono verde, chaqueta azul) permite explorar alternativas visuales con la identidad del personaje fija y sin reentrenar.
- Pruebas de concepto de modelos de difusion pequenos: con un modelo base de 62M de parametros y un adaptador de rango 6, el conjunto es viable para experimentar en entornos con recursos limitados, por ejemplo en investigacion sobre adaptacion de modelos pequenos.
- Evaluacion de tecnicas de LoRA con preservacion previa: el repositorio documenta la deriva sin activacion (+3,3 %) y la perdida de validacion (0,1575 a 0,1150), lo que lo hace util como referencia reproducible para estudiar el equilibrio entre fidelidad al concepto y olvido del modelo base.
- Material educativo sobre flujos de personalizacion de personajes: los prompts exactos publicados, las hojas de comparacion con y sin la palabra clave y la configuracion de entrenamiento permiten reproducir el proceso completo, incluida la reduccion de rango de 16 a 6.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor publica metricas de entrenamiento y de deriva:

| Metrica | Valor |
|---|---|
| Guardado publicado | Paso 4.000 de una ejecucion de 5.000 |
| Tamano del LoRA | Rango 6 (entrenado en rango 16, alpha 16, y reducido despues) |
| Tasa de aprendizaje y batch | 2e-4, batch 16 |
| Imagenes previas | 0,5 de cada lote (dibujos del modelo base sobre los captions de entrenamiento sin la palabra clave) |
| Perdida de validacion | 0,1575 en el modelo base; 0,1150 con el guardado publicado, sobre sprites no vistos de este conjunto |
| Deriva sin la palabra clave | +3,3 % (aceptable): perdida sobre 256 sprites ordinarios no vistos generados por el modelo base 1.0, sin la palabra clave, frente a la perdida del modelo base sobre los mismos sprites y ruido (semilla 1234) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Al apoyarse en un modelo base de 62M de parametros y un adaptador de rango 6 en fp32 o bf16, la huella es reducida; el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el tamano del modelo base (62M de parametros) sugiere que es ejecutable en GPU de consumo, pero no se indica un listado concreto.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI (repositorio `thalismind/comfyui-pixel-art-nodes`) y el script `generate.py` del checkout del modelo base, invocado con `--lora` y `--prompt`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Cammy White LoRA (este) | Adaptador LoRA de rango 6 sobre base de 62M | No aplica (text-to-image) | Perdida de validacion 0,1150; deriva +3,3 % sin activacion | Apache 2.0 (adaptador) | Hugging Face, 0 descargas, 0 likes en la fecha de consulta |
| Solstice 62M Pixel Art (modelo base) | 62M | No aplica (text-to-image) | Perdida de validacion 0,1575 | No disponible en la informacion | Hugging Face (`ThalisAI/solstice-62m-pixel-art`) |
| Krea 2 Pixel Art LoRAs | No disponible | No aplica | No disponible | No disponible | Hugging Face (`ThalisAI/Krea-2-Pixel-Art-LoRAs`) |
| Adaptadores de personaje de la comunidad para Krea 2 | No disponible | No aplica | No disponible | No disponible | Usados en el entrenamiento; no se enumeran en el repositorio |

No se dispone de datos comparativos de otros adaptadores LoRA de personajes sobre el mismo modelo base.

## Limitaciones y advertencias

- Identidad del personaje sujeta a derechos de terceros: Cammy White es un personaje de *Street Fighter*. El repositorio no esta afiliado ni respaldado por Capcom y la licencia Apache 2.0 sobre los pesos del adaptador no concede derechos sobre el personaje, el nombre ni su imagen. Debe revisarse la normativa aplicable, especialmente en uso comercial.
- Licencias de las herramientas de generacion de datos: las imagenes de entrenamiento son sinteticas generadas con Krea 2 y el LoRA de pixel art de ThalisAI, cuyos avisos de licencia aplican por separado a esas herramientas.
- Resolucion y formato limitados: los sprites son de 32x32 pixeles, pensados para pixel art; no es apto para generacion de imagenes fotorrealistas ni de alta resolucion.
- Dependencia del prompt en ingles y de la palabra clave: el personaje se activa colocando `Cammy` al inicio del prompt. El prompt debe estar en ingles segun los ejemplos publicados; la cobertura de otros idiomas no esta documentada.
- Deriva sobre prompts no relacionados: aunque la deriva sin activacion es de +3,3 % (dentro del umbral del 5 %), el autor documenta cambios en prompts no relacionados, como la perdida de la pluma roja del caballero o de los destellos de una manzana.
- Riesgo de alucinacion: no se documenta; como cualquier modelo de difusion, el resultado depende del prompt y de la semilla, y no garantiza fidelidad exacta al diseño canonico del personaje.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Estado del repositorio: 0 descargas y 0 likes en la fecha de consulta, creado el 29 de diciembre de 2026; no hay evidencia publica de validacion por terceros.
- No incluye imagenes fuente: el repositorio no contiene fotogramas de videojuego, fotogramas de pelicula ni otras imagenes fuente.
- No se fusionan otros adaptadores: los pesos de los adaptadores de personaje usados para generar los datos no estan incluidos ni fusionados en este LoRA.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-cammy-white-lora
- Modelo base Solstice 62M Pixel Art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=cammy-white
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Configuracion de entrenamiento: `train-config.json` (en el repositorio del adaptador)
- Prompts exactos del showcase: `prompts.txt` (en el repositorio del adaptador)
- Licencia: `LICENSE` (Apache 2.0 en el repositorio del adaptador)
