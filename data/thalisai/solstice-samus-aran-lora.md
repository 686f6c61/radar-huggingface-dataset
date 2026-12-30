# ThalisAI/solstice-samus-aran-lora

## Resumen

Solstice Samus Aran LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art, desarrollado por ThalisAI sobre su modelo base Solstice 62M Pixel Art. El adaptador especializa al modelo base en la generacion de sprites de 32×32 pixeles y retratos del personaje Samus Aran en cuatro atuendos distintos (Power Suit, Gravity Suit, Zero Suit y crop top), con vistas frontales, traseras y retratos en tres cuartos.

El modelo resuelve un problema concreto: integrar un personaje concreto en el pipeline de generacion de pixel art de 32×32 sin degradar la generacion de sprites genericos. Para ello emplea preservacion previa del 50% (mitad de cada lote son sprites ordinarios generados por el modelo base) y reporta un incremento de perdida de solo el 0,1% en 156 sprites genericos retenidos, lo que indica un minimo arrastre sobre el dominio no relacionado.

Es relevante porque demuestra un flujo LoRA completo sobre un modelo de generacion de imagenes de tan solo 62 millones de parametros, con reduccion de rango de 16 a 6 para el despliegue, adaptador de 0,1 GB y licencia Apache 2.0, lo que permite ejecutarlo en hardware muy modesto y con fines comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion text-to-image (base: Solstice 62M Pixel Art); capas de atencion y MLP |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 6; el modelo base tiene 62M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (generacion de imagenes; prompts de texto) |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |
| Tamano del repositorio | 0,1 GB |
| Resolucion de salida | 32×32 pixeles (sprites y retratos) |
| Version | v2 (d62-1224); existe una version beta (d62-1211) en el repositorio |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Solstice 62M Pixel Art, un modelo text-to-image de 62 millones de parametros especializado en pixel art. El LoRA se entrena sobre las capas de atencion y MLP con rango y alpha 16, y posteriormente se reduce a rango 6 mediante el comando `reduce` del entrenador de la release (las hojas de comparacion con semilla fija coinciden visualmente con el archivo de rango 16).

El entrenamiento de la version 1.0 (d62-1224) utiliza sprites sinteticos generados con Krea 2, con aproximadamente una octava parte reservada para validacion. Se aplica un 50% de preservacion previa: la mitad de cada lote consiste en sprites ordinarios generados por el propio modelo base 1.0 sin el nombre del personaje, para evitar que el adaptador degrade la generacion de sprites no relacionados. Se usa AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y despues constante), tamano de lote 16 y espejado activado. El punto publicado es el paso 5.000 de 5.000, elegido a ojo sobre hojas con semilla fija. La perdida de validacion baja de 0,1713 a 0,1000 (minimo de 0,0989 en el paso 3.750). Sobre 156 sprites genericos retenidos generados por el modelo base 1.0 sin el nombre, la perdida cambia un +0,1% respecto al modelo base; la propia model card aclara que esta metrica mide arrastre y no parecido del personaje. La version beta (d62-1211) corresponde al paso 1.000 de 2.000.

## Capacidades

- Generacion de sprites de 32×32 pixeles del personaje Samus Aran en cuatro atuendos: Power Suit (naranja y rojo), Gravity Suit (morado con hombreras rojas), Zero Suit (azul) y crop top azul oscuro con pantalon corto negro y coleta rubia.
- Generacion de retratos de cabeza y hombros en vista de tres cuartos.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o ninguna para retratos.
- Vistas frontales y traseras (la vista trasera de la Power Suit naranja es confusa y tiende a mostrarse como frontal).
- Compatibilidad con las modalidades Regular (normal) y Turbo del modelo base; fuerza de LoRA recomendada desde 1.0.
- Activacion mediante el token `Samus Aran` al principio del prompt; sin el nombre, el control de armadura naranja se convierte en la Power Suit de Samus, mientras que otros controles (musico, caballero, manzana) apenas cambian.
- Integracion con Pixel Art Nodes para ComfyUI y con el script `generate.py` del modelo base.
- Generacion de texto, razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponible (el modelo es exclusivamente text-to-image).

## Casos de uso

- Generacion de hojas de sprites para videojuegos 2D: el adaptador produce vistas frontales y traseras coherentes del personaje con semillas fijas, lo que permite exportar hojas de personaje listas para motores 2D tipo Godot o Unity sin modelado manual; la resolucion nativa de 32×32 coincide con la de sprites de epoca de 16 bits.
- Quuick prototyping de arte en un juego indie: el desarrollador puede iterar sobre atuendos y proporciones (`game proportions` frente a `film proportions`) cambiando solo el prompt, con un coste de inferencia bajo dado el tamano de 62M del modelo base.
- Creacion de retratos para dialogos o pantallas de seleccion: el LoRA genera retratos de tres cuartos del personaje en cada atuendo, utiles para interfaz de personaje sin necesidad de un ilustrador.
- Fancine o contenido derivado de Metroid: la licencia Apache 2.0 del adaptador permite uso comercial del pipeline, si bien el personaje Samus Aran es propiedad de Nintendo y el uso del personaje queda sujeto a las normas de propiedad intelectual del titular.
- Evaluacion del comportamiento de LoRA con preservacion previa: el repositorio publica la configuracion de entrenamiento, la curva de validacion y las metricas de arrastre, lo que lo convierte en un caso de estudio reproducible para investigar como entrenar adaptadores de personaje sobre modelos text-to-image de menos de 100M de parametros.
- Generacion de assets para prototipos de interfaz o demos tecnicas: al ocupar 0,1 GB y cargarse con un nodo LoRA en ComfyUI o con el script del autor, se puede usar en maquinas sin GPU dedicada para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, FID, etc.) en la informacion disponible. El autor publica unicamente metricas de entrenamiento del adaptador:

| Metrica | Valor |
|---|---|
| Paso publicado | 5.000 de 5.000 |
| Rango LoRA | 6 (entrenado a rango 16 y reducido) |
| Tasa de aprendizaje y lote | 2e-4, lote 16 |
| Imagenes previas en cada lote | 0,5 (sprites ordinarios del mismo modelo base) |
| Perdida de validacion | 0,1713 a 0,1000 (minimo 0,0989 en el paso 3.750) |
| Arrastre en 156 sprites genericos | +0,1% de perdida respecto al modelo base |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 0,1 GB y el modelo base tiene 62M de parametros, por lo que cabe con holgura en cualquier GPU de consumo actual; el archivo bf16 reduce el tamano del adaptador a la mitad.
- GPU recomendadas: el modelo base de 62M puede ejecutarse en GPU de gama baja (GTX 1060 o superior) y probablemente en CPU, aunque el autor no publica requisitos ni tiempos.
- Cabe en GPU de consumo: si, practicamente en cualquier tarjeta con 4 GB de VRAM o mas; no se especifica el minimo exacto.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI, o el script `generate.py` del checkout del modelo base con los argumentos `--lora`, `--prompt`, `--seed` y `--output`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Licencia | Tipo | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Samus Aran LoRA (este) | LoRA de rango 6 sobre base de 62M | 32×32 | Apache 2.0 | LoRA de personaje | Hugging Face, ComfyUI |
| Solstice 62M Pixel Art (modelo base) | 62M | 32×32 | No disponible en la ficha consultada | Text-to-image pixel art | Hugging Face |
| Otros LoRA de personaje sobre modelos text-to-image | No disponible | No disponible | Variable | LoRA de personaje | No disponible |

No se dispone de informacion sobre modelos comparables en la misma categoria (LoRA de personaje sobre modelos text-to-image de escala similar) en el material proporcionado.

## Limitaciones y advertencias

- La vista trasera de la Power Suit naranja es confusa: el pecho y el abdomen se siguen leyendo como frontales, por lo que hay que esperar un traje orientado al frente aunque se pida vista trasera.
- El texto de la model card esta truncado en la linea de metricas de entrenamiento (perdida de validacion); no consta el resto de la tabla.
- El propio autor advierte que la metrica de +0,1% de perdida sobre sprites genericos mide arrastre, no parecido del personaje; no hay evaluacion cuantitativa de la fidelidad de Samus Aran.
- Las palabras clave de control (`game proportions`, `film proportions`) afectan a la proporcion del cuerpo; no esta documentado el efecto de combinarlas con otras palabras clave.
- Riesgo de alucinacion: no disponible; al tratarse de generacion de imagenes, el riesgo relevante es la deriva de estilo o la aparicion de detalles del personaje en prompts no relacionados.
- Sesgos conocidos: no disponibles.
- Idioma: no disponible; los prompts de ejemplo son en ingles.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el personaje Samus Aran es propiedad de Nintendo; el uso comercial del personaje puede quedar sujeto a restricciones de propiedad intelectual ajenas a la licencia del modelo.
- Para produccion: el adaptador requiere cargar el modelo base Solstice 62M Pixel Art y usar su pipeline (ComfyUI o `generate.py`); no se documenta soporte en otros motores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-samus-aran-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Pesos LoRA fp32: https://huggingface.co/ThalisAI/solstice-samus-aran-lora/resolve/main/samus.safetensors
- Pesos LoRA bf16: https://huggingface.co/ThalisAI/solstice-samus-aran-lora/resolve/main/samus.bf16.safetensors
- Nodo LoRA para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=samus
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Configuracion de entrenamiento: https://huggingface.co/ThalisAI/solstice-samus-aran-lora (archivo `train-config.json` citado en la model card)
- Version beta: https://huggingface.co/ThalisAI/solstice-samus-aran-lora (directorio `d62-1211/` citado en la model card)
