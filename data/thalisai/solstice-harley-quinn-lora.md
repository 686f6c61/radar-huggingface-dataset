# ThalisAI/solstice-harley-quinn-lora

## Resumen

Solstice Harley Quinn LoRA es un adaptador LoRA de bajo rango para generacion de imagenes de pixel art, disenado para el modelo base ThalisAI/solstice-62m-pixel-art (62 millones de parametros). Lo desarrolla ThalisAI y su proposito es anadir la representacion del personaje Harley Quinn en seis atuendos distintos, con resolucion de sprites de 32×32 y soporte tanto para vistas de juego (cuerpo completo) como para retratos y bustos. La relevancia actual radica en que demuestra un flujo de personalizacion ligero sobre un modelo de difusion pequeno, entrenado con datos sinteticos y con meticas de deriva (drift) medidas de forma rigurosa.

El adaptador se distribuye en formato safetensors (fp32 y bf16) y funciona tanto con el modo Regular como con el modo Turbo del modelo base. Su entrenamiento emplea preservacion previa del 50% para minimizar el olvido catastrofico en prompts no relacionados. El repositorio ocupa aproximadamente 0.1 GB y se publica bajo licencia Apache 2.0, aunque el autor advierte explicitamente que la licencia del adaptador no concede derechos sobre el personaje, el nombre ni la imagen de Harley Quinn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image de pixel art (Solstice 62M) |
| Parametros totales | No disponible (el adaptador tiene rango 6 tras reduccion desde rango 16; el modelo base tiene 62 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se ofrecen pesos fp32 y bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (solo cubre los pesos del adaptador) |
| Formato de pesos | safetensors (`harley-quinn.safetensors` en fp32 y `harley-quinn.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 6, aunque se entreno a rango 16 con alpha 16 sobre las capas de atencion y MLP del modelo base Solstice 62M, y posteriormente se redujo mediante el comando `reduce` del entrenador de la version de publicacion. El entrenamiento uso sprites sinteticos generados con Krea 2, con aproximadamente un octavo reservado para validacion. Se aplico preservacion previa del 50% (es decir, la mitad de cada lote estaba formada por sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje), AdamW con tasa de aprendizaje 2e-4 (100 pasos de warmup, despues constante), tamano de lote 16 y aumento de datos por espejo.

Se publica el paso 5.000 de una ejecucion de 5.000 pasos, seleccionado visualmente sobre hojas de semilla fija. La perdida de validacion bajo de 0.1673 (modelo base) a 0.0972 con el adaptador. En sprites ordinarios no relacionados generados por el modelo base sin el trigger, la perdida cambio solo un +0.3% respecto al base (metrica de deriva, no de parecido). Existe tambien una version beta (d62-1211) en el subdirectorio correspondiente, entrenada hasta el paso 1.750 de 2.000.

## Capacidades

- Generacion de imagenes de pixel art a 32×32 en seis atuendos distintos de Harley Quinn (traje de bufona rojo y negro, chaqueta roja y azul, sudadera roja, corse rojo y negro, bikini rojo y negro, top halter rojo).
- Control de encuadre mediante palabras clave: `portrait` (solo rostro), `bust` (cabeza y hombros), `waist-up` y `full body`.
- Control de proporciones: `game proportions` produce una cabeza mas grande y un cuerpo mas corto; `film proportions` alarga la figura.
- Generacion de multiples vistas: frontal (game front), trasera (game rear), de pelicula (film front y film rear) y bustos.
- Compatible con los modos Regular (normal) y Turbo del modelo base.
- Uso del trigger `Harley Quinn` al inicio del prompt, con fuerza recomendada de inicio de 1.0.
- Integracion mediante el nodo LoRA de Pixel Art Nodes (extensible a ComfyUI) o mediante la CLI `generate.py` del modelo base.
- Capacidad multilingue: no disponible.

## Casos de uso

- Creacion de sprites para videojuegos retro: el modelo genera vistas frontales y traseras a 32×32 con proporciones de juego (`game proportions`), adecuadas para hojas de sprites de personajes en juegos 2D.
- Generacion de hojas de personaje (character sheets): combinando los seis atuendos y las cinco vistas por atuendo se producen hojas comparativas consistentes con semillas fijas (0 y 1), utiles como material de referencia o concept art.
- Retratos y avatares: con las palabras de encuadre `portrait` o `bust` se obtienen bustos y retratos del personaje para foros, sellos o iconos de perfil.
- Prototipado rapido de personalizacion de LoRA: el repo incluye `train-config.json` y metricas de deriva, por lo que sirve como ejemplo reproducible de como entrenar un adaptador pequeno sobre un modelo de difusion de 62M con preservacion previa.
- Evaluacion de deriva (drift) en adaptadores LoRA: el autor documenta la perdida sobre sprites no relacionados (+0.3% frente al base), lo que permite usar este repositorio como caso de estudio para medir cuanto altera un adaptador el comportamiento en prompts ajenos al trigger.
- Integracion en pipelines de generacion por lotes: la CLI `generate.py` acepta `--lora`, `--prompt`, `--seed` y `--output`, lo que permite automatizar la generacion de conjuntos de sprites con semillas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un adaptador text-to-image. El autor si publica metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Checkpoint publicado | Paso 5.000 de 5.000 |
| Tamano del LoRA | Rango 6 (entrenado a rango 16, alpha 16, luego reducido) |
| Tasa de aprendizaje y lote | 2e-4, lote 16 |
| Imagenes previas (prior) | 0.5 de cada lote (sprites ordinarios del mismo modelo base) |
| Perdida de validacion | 0.1673 en el modelo base, 0.0972 con el guardado publicado, sobre sprites retenidos de este conjunto |
| Deriva sin trigger | +0.3% (excelente): perdida en 156 sprites ordinarios generados por el base 1.0 sin el trigger, semilla 1234 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 62M de parametros y un adaptador de rango 6, los pesos en fp32 y bf16 son muy ligeros (el repositorio completo ocupa 0.1 GB).
- GPU recomendadas: no disponible. El modelo base de 62M es lo suficientemente pequeno como para ejecutarse en GPU de consumo, aunque el autor no publica requisitos concretos.
- Cabe en GPU de consumo: si, segun el tamano del modelo base (62M); no se especifica modelo de GPU concreto.
- Opciones de despliegue: el repositorio indica el nodo LoRA de Pixel Art Nodes para ComfyUI y la CLI `generate.py` del modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han facilitado modelos comparables en la informacion disponible. Como referencia interna, el adaptador se compara con su propio modelo base:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Harley Quinn LoRA (este) | Adaptador rango 6 sobre base 62M | No disponible | Perdida val. 0.0972; deriva +0.3% | Apache 2.0 (solo pesos) | Hugging Face |
| Solstice 62M pixel art (base) | 62M | No disponible | Perdida val. 0.1673 | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al tratarse de un personaje concreto pueden reproducirse sesgos de representacion del personaje.
- Riesgo de alucinacion: no aplica en el sentido de texto; en imagenes existe riesgo de artefactos. El autor advierte que algunos prompts laterales o en tres cuartos giran hacia el espectador y que conviene probar otra semilla antes de subir la fuerza.
- Limitaciones de contexto o idioma: no se especifican; el prompt de ejemplo esta en ingles y el trigger es `Harley Quinn`.
- Restricciones de licencia: Apache 2.0 cubre solo los pesos del adaptador. El autor indica explicitamente que la licencia no concede derechos sobre el personaje, el nombre ni la imagen, y que el proyecto independiente no esta respaldado por los titulares de los derechos, lo que limita su uso comercial sin permisos adicionales.
- El adaptador puede afectar prompts no relacionados: segun el autor, el traje de bufona rojo y negro adquiere la cara blanca y la capucha bicolor incluso sin el nombre, el caballero gana una armadura mas completa, mientras que el musico y la manzana apenas cambian. Hay que revisar los resultados en prompts genericos.
- En produccion conviene fijar semillas y comprobar hojas de contacto antes de desplegar, dado que el autor selecciono el checkpoint final de forma visual y no por un criterio automatico.
- La version beta (d62-1211) solo alcanzo el paso 1.750 de 2.000 y no se recomienda como version de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-harley-quinn-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Nodo LoRA de Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
