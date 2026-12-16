# ThalisAI/solstice-art-nouveau-lora

## Resumen

Solstice Art Nouveau LoRA es un adaptador de estilo (LoRA) de rango 16 desarrollado por ThalisAI (thalismind) para el modelo de generacion de imagenes Solstice 62M, un modelo de difusion de 62 millones de parametros especializado en pixel art. El adaptador transforma cualquier sprite generado por el modelo base en una pequena postal de estilo Art Nouveau: el sujeto conserva sus colores y forma originales, pero se enmarca sobre una tarjeta cuadrada de color crema con un borde ornamental en tonos pastel y un halo o arco detras.

El LoRA se activa anteponiendo la etiqueta `art nouveau, ` al pie de foto (caption) original. Es un adaptador ligero de 2,5 millones de parametros en fp32 (o la mitad en bf16) que se suma a los pesos del modelo base sin modificarlos, y funciona tanto sobre la version Regular como sobre las versiones Turbo de Solstice 62M. Su relevancia practica es que demuestra un caso de uso muy concreto y reproducible de personalizacion de estilo en modelos de difusion pequenos, ejecutables en GPU de consumo.

La version publicada es d62-1211 (16 de diciembre de 2026), distribuida bajo licencia Apache 2.0 y en formato safetensors, compatible con el nodo LoRA de Pixel Art Nodes para ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Solstice 62M |
| Parametros totales | 2,5 M (rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no aplica en el sentido de LLM) |
| Tipos de cuantizacion | fp32 y bf16 |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`art-nouveau.safetensors`, `art-nouveau.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base, Solstice 62M, es un modelo de difusion text-to-image de 62 millones de parametros orientado a sprites de pixel art de 32 px, que utiliza un codificador de texto (por defecto uno con acceso restringido, o alternativamente Solstice Prism 60M, un T5Gemma de 2B). El LoRA se entrena con AdamW a tasa de aprendizaje 2e-4, batch de 16 y 1.500 pasos, con mirroring activado.

El conjunto de entrenamiento consta de 249 sprites generados con Krea 2 y el LoRA de pixel art del propio autor a partir de los pies de foto planos de 239 sujetos corrientes y 28 figuras adultas vestidas, anadiendo terminos de postal Art Nouveau (halo ornamentado, colores pastel, borde decorativo) al prompt de Krea. De 267 sprites dibujados se descartaron 18 por rejilla de pixel no limpia. El LoRA se entreno sobre estos sprites bajo el pie de foto plano con la etiqueta delante. La mitad de cada batch se compone del conjunto previo (prior set): los 249 sprites planos del modelo base sin la etiqueta, para preservar el comportamiento original. Se reservaron 25 sprites para validacion.

La seleccion del checkpoint se hizo por perdida de validacion sobre los sprites reservados: cae de 0,2920 en el modelo base a 0,1667 a los 750 pasos y 0,1602 a los 1.500. Se eligio el guardado de 750 pasos porque dibuja las mismas tarjetas a fuerza 1,0 pero altera menos el modelo base sin la etiqueta (perdida 2,4 % por encima del base en 256 sprites reservados sin etiqueta, frente al 3,5 % del de 1.500 pasos).

## Capacidades

- Generacion de imagenes text-to-image en estilo pixel art con transformacion a poster Art Nouveau mediante la etiqueta `art nouveau, `.
- Conservacion de los colores y la forma del sujeto original dentro de la tarjeta (manzana roja, pez azul, rana verde, pato amarillo).
- Anade marco ornamental crema, teal palido y rosa, con contorno oscuro, borde estampado y halo o arco redondo detras del sujeto.
- Comportamiento de interruptor: a fuerza 1,0 todos los sujetos reciben la tarjeta; a 0,75 aproximadamente la mitad; por debajo de 0,75 casi nada cambia.
- Los prompts sin la etiqueta `art nouveau` permanecen proximos al modelo base.
- Compatible con las versiones Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas fuerte y conviene bajar la fuerza).
- No dibuja texto sobre las tarjetas.
- No dispone de tool calling, agentes ni capacidades multilingues documentadas (es un adaptador de imagen, no un LLM).

## Casos de uso

- Ilustracion de portadas y cabeceras para proyectos indie: anteponiendo `art nouveau, ` a un pie de foto de sprite se obtiene una postal cuadrada lista para usar como portada de juego, banner de tienda o cabecera de redes, con el sujeto original en el centro y marco ornamental.
- Generacion de cartas coleccionables o fichas de personaje: el LoRA dibuja el sujeto dentro de una tarjeta con borde decorativo y halo, adecuado para cartas de juegos de rol o de estrategia con estetica retro.
- Creacion de iconos y avatares tematicos: a fuerza 1,0 y con prompts cortos se obtienen imagenes cuadradas coherentes de estilo Art Nouveau, utiles para avatares de perfil o iconos de aplicacion.
- Prototipado rapido de estilos visuales en pipelines de diseno: al ser un LoRA de 2,5 M y ejecutarse en 1,0-1,4 GB de VRAM con el codificador Prism 60M, permite iterar decenas de variantes en una GPU de consumo antes de producir arte final.
- Integracion en flujos ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar el adaptador con otros nodos de postproceso o con el propio modelo base para generar lotes de sprites estilizados.
- Docencia y demostracion de fine-tuning ligero: el repositorio incluye `train-config.json` y una descripcion completa del recetario (rango, pasos, prior set, seleccion por validacion), lo que lo convierte en un ejemplo reproducible de entrenamiento de LoRA de estilo.
- Generacion de material para juegos de mesa o editorial: postales de sujetos concretos (setas, teteras, magos) con marco Art Nouveau para fichas, marcadores o ilustraciones de manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible. El autor reporta unicamente metricas de perdida de validacion durante el entrenamiento:

| Metrica | Modelo base | LoRA 750 pasos | LoRA 1.500 pasos |
|---|---|---|---|
| Perdida de validacion (25 sprites reservados) | 0,2920 | 0,1667 | 0,1602 |
| Perdida sin etiqueta (256 sprites reservados) | Referencia | +2,4 % | +3,5 % |

Ajustes de muestreo empleados en las imagenes de muestra: 30 pasos Heun, guidance 4,0, semillas 42 y 43.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU usando el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`); con el codificador por defecto (con acceso restringido) el consumo no esta detallado en la informacion disponible.
- GPU recomendadas: cualquier GPU de consumo con al menos 2 GB de VRAM efectiva; el modelo base de 62 M y el LoRA de 2,5 M son muy ligeros. No se especifican modelos concretos (RTX 4090, A100, etc.) en la documentacion.
- Cabe en GPU de consumo: si, con amplio margen, al ejecutarse en 1,0-1,4 GB.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de referencia documentado es el propio modelo base Solstice 62M sin el adaptador, frente al cual el LoRA anade el estilo Art Nouveau a fuerza 1,0 y mantiene el comportamiento casi identico cuando no se usa la etiqueta. Tampoco se detallan otros LoRA de estilo del mismo autor mas alla de la referencia generica a "todos los LoRA para Solstice 62M".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Art Nouveau LoRA | 2,5 M (adaptador) | No aplica | Perdida val. 0,1667 (750 pasos) | Apache 2.0 | Hugging Face, ComfyUI |
| Solstice 62M (base) | 62 M | No aplica | Perdida val. 0,2920 | No disponible en esta ficha | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El sujeto se dibuja mas pequeno para caber en el marco, por lo que se pierden detalles finos (el escudo del caballero, el arco del arquero en las muestras del autor).
- Los sujetos largos y delgados (por ejemplo, una espada) se dibujan en diagonal sobre la tarjeta, tapando parte del ornamento.
- La tarjeta es opaca: el sprite llena el cuadrado con su marco y deja de estar recortado sobre fondo transparente, lo que puede romper flujos que esperen sprites con alfa.
- No se dibuja texto en las tarjetas, por lo que no sirve para generar carteles con tipografia.
- El LoRA solo encaja con los pesos de la version d62-1211 de Solstice 62M; no es portable a otras versiones.
- En las versiones Turbo el efecto puede ser mas intenso y sobrepasarse; hay que reducir la fuerza.
- A fuerza inferior a 0,75 el efecto practicamente desaparece; a 0,75 solo aproximadamente la mitad de los sujetos reciben la tarjeta.
- Riesgo de sesgo y alucinacion: no documentado en la informacion disponible; el conjunto de entrenamiento incluye 28 figuras adultas vestidas, pero no se detallan sesgos conocidos.
- Idiomas: los ejemplos y el entrenamiento usan pies de foto en ingles; el soporte multilingue no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero el codificador de texto por defecto tiene acceso restringido y su licencia debe verificarse por separado; la alternativa Prism 60M evita esa descarga restringida.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0,0 GB (redondeo), por lo que conviene verificar la integridad de los ficheros antes de usarlo en produccion.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-art-nouveau-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio del autor: https://github.com/thalismind
- Nodos ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Configuracion de entrenamiento: `train-config.json` (en el repositorio del LoRA)
- Licencia: `LICENSE` (Apache 2.0, en el repositorio del LoRA)
