# ThalisAI/solstice-grace-ashcroft-lora

## Resumen

Solstice Grace Ashcroft LoRA es un adaptador de bajo rango (LoRA) para el modelo de difusion de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI. Su funcion es incorporar un personaje concreto, Grace Ashcroft, al modelo base, de modo que el usuario pueda generar sprites de 32x32 y retratos del personaje en distintas poses, vistas y atuendos mediante un prompt de texto. El adaptador se aplica sobre el modelo base ThalisAI/solstice-62m-pixel-art y el repositorio ocupa aproximadamente 0,1 GB, con pesos en formato safetensors en fp32 y bf16.

El LoRA es relevante porque demuestra un flujo de trabajo de personalizacion ligera sobre un modelo de difusion pequeno de 62 millones de parametros, orientado a la generacion de activos pixel art para videojuegos. El adaptador es compatible con las variantes Regular y Turbo del modelo base, asi como con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B), lo que facilita su integracion en pipelines de generacion de arte con requisitos de hardware modestos. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion; rango y alpha 16 en capas de atencion y MLP |
| Parametros totales | No disponible (adaptador; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32 y bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M, un modelo de difusion para generacion de imagenes pixel art. Se entreno sobre esqueletos y retratos sinteticos de Krea 2, con aproximadamente un octavo del conjunto reservado para validacion, y con un 50 % de preservacion previa (sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje) para mitigar el olvido catastrofico sobre prompts no relacionados. El optimizador fue AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y decaimiento constante), tamano de lote 16 y espejado activado.

Cada pie de imagen de entrenamiento se codifico con uno de tres codificadores de texto elegidos aleatoriamente: T5Gemma 2B para la mitad de las filas, Prism 60M para un cuarto y Prism 140M para el otro cuarto. El entrenamiento se completo en el paso 5.000 de 5.000, con una perdida de validacion que descendio de 0,1188 a 0,0735 (minimo de 0,0711 en el paso 3.250). El adaptador se publica con su rango completo de entrenamiento.

## Capacidades

- Generacion de sprites pixel art de 32x32 y retratos de un personaje concreto, Grace Ashcroft, a partir de prompts de texto.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) y sin ninguna de las dos para retratos.
- Generacion de vistas multiples: frontal, trasera, de lado, tres cuartos y primer plano de hombros a cabeza.
- Seis atuendos predefinidos: blazer negro con camisa blanca, pantalones negros y gafas; blusa blanca de hombros descubiertos con falda negra; sueter crema con vaqueros; gabardina beige sobre traje negro; vestido de coctel negro con tacones rojos; y top rojo con cuello halter y pantalones negros.
- Control de atributos especificos: las gafas aparecen solo cuando el prompt las menciona; la linterna es pequena pero visible en ambas semillas.
- Compatibilidad con las variantes Regular (normal) y Turbo del modelo base, y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Soporte de generacion con semillas fijas para reproducibilidad (seed 0 y seed 1 documentadas en los ejemplos).

## Casos de uso

- Produccion de sprites para videojuegos: el modelo genera sprites de 32x32 coherentes de un personaje en vistas frontal, trasera y lateral, listos para hojas de sprites de juegos 2D con estetica pixel art.
- Creacion de retratos para dialogos: con las mismas palabras clave de atuendo, se generan retratos de hombros a cabeza para cajas de dialogo o pantallas de seleccion de personaje.
- Generacion de variantes de vestuario: los seis atuendos documentados permiten producir un conjunto de disenos coherentes de un mismo personaje sin reentrenar, util para prototipado de arte conceptual.
- Integracion en ComfyUI: el LoRA se carga mediante el nodo LoRA de Pixel Art Nodes, lo que permite incorporarlo a grafos de generacion existentes en un flujo de trabajo de artista tecnico.
- Automatizacion en pipelines de CI/CD de arte: al ser un adaptador ligero de 0,1 GB con pesos en bf16, puede versionarse y desplegarse en scripts de generacion por lotes con prompts y semillas fijas.
- Prototipado rapido con hardware modesto: el modelo base de 62M con el adaptador Turbo de 20 pasos puede ejecutarse en equipos sin GPU de gran capacidad, adecuado para talleres o pruebas locales de diseno.
- Experimentacion con codificadores de texto: la compatibilidad con tres codificadores permite comparar calidad y velocidad en un mismo flujo de generacion sin cambiar el adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta unicamente datos de entrenamiento: perdida de validacion de 0,1188 a 0,0735 (minimo de 0,0711 en el paso 3.250) y evaluacion sobre 156 sprites ordinarios retenidos generados por el modelo base 1.0 sin el nombre del personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62M de parametros y el adaptador pesa aproximadamente 0,1 GB en fp32, por lo que la huella total es muy reducida.
- GPU recomendadas: no disponibles; por el tamano del modelo base (62M) y el uso de Turbo a 20 pasos, es probable que funcione en GPU consumer de gama media o baja, pero no se especifican modelos concretos.
- Cabe en consumer GPU: no se indica de forma explicita, aunque el reducido tamano del modelo base y del adaptador sugiere compatibilidad con GPU consumer; confirmar con pruebas locales.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles. La model card indica que la variante Regular con T5Gemma 2B es mas lenta que la configuracion Turbo de 20 pasos con Prism 60M, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Grace Ashcroft LoRA | Adaptador sobre base de 62M | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas, 15 likes) |
| Solstice 62M pixel art (modelo base) | 62M | No disponible | No disponible | No disponible en la informacion | Hugging Face (ThalisAI) |
| Solstice Prism 60M (codificador de texto) | 60M | No disponible | No disponible | No disponible en la informacion | Hugging Face (ThalisAI) |
| Otros LoRA de personaje pixel art | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de benchmarks ni de otros adaptadores de personaje equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: al ser un modelo de difusion, puede generar detalles inconsistentes con el personaje o el atuendo solicitado; la model card advierte que las gafas solo aparecen cuando el prompt las menciona, lo que implica que otros atributos pueden requerir indicacion explicita.
- Limitaciones de idioma: no se especifican idiomas soportados; los prompts de ejemplo estan en ingles y no hay evidencia de soporte multilingue.
- Limitacion de contexto: no disponible; no aplica en el sentido habitual de modelos de lenguaje, pero se desconoce la longitud maxima de prompt del codificador de texto.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial; verificar las condiciones del modelo base y del codificador de texto T5Gemma 2B, que la model card senala como descarga restringida (gated).
- Caveat de produccion: el adaptador esta entrenado sobre una version concreta del modelo base (1.0, d62-1224); cambios en el modelo base pueden degradar la fidelidad del personaje. El rendimiento con prompts ajenos al personaje se evaluo mediante preservacion previa, pero la model card incluye comparaciones de control sin el nombre que conviene revisar antes de usar el adaptador en prompts genericos.
- El repositorio registra 0 descargas en el momento de la consulta, lo que indica un uso muy limitado y ausencia de validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-grace-ashcroft-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=grace-ashcroft
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
