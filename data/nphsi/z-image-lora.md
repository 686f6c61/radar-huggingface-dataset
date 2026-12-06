# nphSi/Z-Image-Lora

## Resumen

Z-Image-Lora es una coleccion de adaptadores LoRA (Low-Rank Adaptation) para el modelo de difusion texto-a-imagen Z-Image, desarrollado por el usuario nphSi. No se trata de un modelo base autonomo, sino de un conjunto de pesos adaptadores que se montan sobre Tongyi-MAI/Z-Image y Tongyi-MAI/Z-Image-Turbo para dotar al modelo de capacidad de generar retratos fotorrealistas de personas concretas (principalmente celebridades y personajes publicos) mediante disparadores textuales del tipo "vrtlxxxx".

El repositorio acumula un volumen notable de descargas (mas de 423.000) y un indice de LoRAs con previsualizaciones y descarga directa, lo que lo convierte en uno de los recursos comunitarios mas consultados para el ecosistema Z-Image. La licencia declarada es Apache 2.0 y los pesos se distribuyen en formato safetensors compatibles con la libreria diffusers.

La relevancia actual del proyecto radica en que demuestra un flujo de trabajo estandarizado para la personalizacion de modelos de difusion de ultima generacion: captions con disparadores unicos, combinacion de multiples LoRAs mediante un trigger maestro ("vrtlMain") y ajustes de inferencia documentados (Euler, beta, 9 pasos, CFG 1, scheduler auraflow 6 sobre ZI Turbo Q8). Es, por tanto, un caso practico de fine-tuning ligero orientado a la generacion de retratos con identidad consistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion texto-a-imagen (Z-Image) |
| Parametros totales | no disponible (pesos adaptadores de bajo rango; el tamano del repo, 129,9 GB, incluye multiples LoRAs y previsualizaciones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | no disponible como dato del adaptador; las previsualizaciones usan ZI Turbo en Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El adaptador se basa en la tecnica LoRA aplicada sobre el modelo de difusion Z-Image de Tongyi-MAI, tanto en su variante estandar como en la variante Turbo (destilada para pocos pasos). No se dispone de informacion sobre el rango de las matrices de bajo rango, las capas objetivo ni el numero de pasos de entrenamiento empleados. El autor documenta implicitamente su metodologia de captioning: cada identidad recibe un disparador unico con prefijo "vrtl" seguido del nombre normalizado (por ejemplo, "vrtlalbabaptista"), y las captions estan construidas de tal forma que terminos genericos como "woman" o "1girl" no activan la identidad, lo que sugiere un entrenamiento centrado en el rostro y en la asociacion estricta disparador-identidad.

El proyecto tambien soporta composicion de multiples LoRAs: cuando un adaptador contiene varios disparadores, el trigger "vrtlMain" combina todos ellos, lo que permite generar variantes o fusiones de identidades. Las previsualizaciones oficiales se generaron con ZI Turbo cuantizado a Q8, sampler Euler, scheduler beta, 9 pasos, CFG 1 y auraflow 6, lo que indica que el adaptador esta calibrado para el regimen de inferencia rapida de la variante Turbo. No se han publicado detalles sobre datos de entrenamiento (numero de imagenes por identidad, resolucion, composicion del dataset) ni sobre el uso de tecnicas adicionales como regularizacion o DreamBooth.

## Capacidades

- Generacion de retratos fotorrealistas de identidades concretas mediante disparadores textuales unicos.
- Control fino de encuadre y composicion a traves del prompt (primer plano, cuerpo entero, plano centrado, contacto visual, fondos degradados).
- Composicion de multiples LoRAs en una sola generacion mediante el trigger maestro "vrtlMain".
- Transferencia de atributos de vestuario y accesorios descritos en el prompt (patrones, tejidos, badges con texto).
- Compatibilidad con el pipeline text-to-image de diffusers y con la variante Turbo de pocos pasos.
- Soporte de inferencia rapida (9 pasos, CFG 1) sobre ZI Turbo cuantizado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un adaptador puramente generativo visual.
- Capacidades multilingues: no disponible; el prompt de previsualizacion esta en ingles.

## Casos de uso

- Generacion de retratos de identidad consistente para proyectos creativos: el adaptador permite obtener la misma persona en distintos encuadres y vestuarios simplemente variando el prompt, gracias a la asociacion estricta entre disparador e identidad.
- Prototipado de personajes para narrativa visual: guionistas y artistas pueden generar bocetos de reparto con rostros reconocibles antes de contratar fotografia o ilustracion final.
- Pruebas de vestuario y estilismo virtual: el prompt de previsualizacion demuestra que el modelo respeta descripciones detalladas de prendas (camisa anudada, patron de trebol, badge con texto), util para previsualizar looks.
- Investigacion sobre personalizacion de modelos de difusion: el repositorio sirve como referencia metodologica para estudiar captioning con disparadores unicos y composicion de LoRAs.
- Generacion de material para maquetas y presentaciones: retratos de figuras publicas en contextos ficticios para pitch decks o demos de producto.
- Benchmarking de pipelines de inferencia: al estar calibrado para ZI Turbo Q8 con 9 pasos y CFG 1, es util para medir latencia y calidad en configuraciones de baja computacion.
- Educacion y divulgacion: ejemplos claros de como funciona un trigger word y por que los terminos genericos no activan una identidad entrenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como dato especifico del adaptador; depende del modelo base Z-Image y de su cuantizacion. Las previsualizaciones oficiales usan ZI Turbo en Q8, lo que sugiere que el conjunto es viable en GPUs de consumo con cuantizacion.
- GPU recomendadas: no disponibles de forma explicita; por el regimen Turbo de 9 pasos y CFG 1, es razonable esperar buen rendimiento en RTX 4090 y GPUs de gama alta, aunque el dato no esta confirmado en la informacion proporcionada.
- Cabe en GPU de consumo: probable con cuantizacion Q8 del modelo base Turbo, segun la configuracion de previsualizacion del autor; no confirmado para todas las variantes.
- Opciones de despliegue: diffusers (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponibles; el uso de 9 pasos con CFG 1 en Turbo apunta a inferencia de pocos segundos por imagen en hardware adecuado, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nphSi/Z-Image-Lora | LoRA sobre Z-Image | no disponible | no aplica | Apache 2.0 | Hugging Face, diffusers |
| Tongyi-MAI/Z-Image | Modelo base texto-a-imagen | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| Tongyi-MAI/Z-Image-Turbo | Modelo base destilado | no disponible | no aplica | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos base en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El adaptador no funciona con terminos genericos ("woman", "1girl"); requiere el disparador exacto con prefijo "vrtl", lo que limita su uso a prompts construidos especificamente para el.
- Nombres ambiguos o confundibles requieren anadir el genero en el prompt para evitar mezclas de identidad.
- Cuando el conocimiento interno del modelo base sobre una persona es deficiente, censurado o confuso, el autor recomienda eliminar el nombre real y usar solo el disparador.
- Con LoRAs de multiples disparadores, no debe usarse el nombre real del personaje, solo los triggers o su combinacion.
- Riesgo elevado de suplantacion de identidad y de generacion de deepfakes de personas reales; el uso comercial o publico de retratos de celebridades puede infringir derechos de imagen y normativa aplicable, independientemente de la licencia Apache 2.0 del adaptador.
- La licencia Apache 2.0 cubre los pesos del adaptador, pero no exime del cumplimiento de las condiciones del modelo base ni de la legislacion sobre imagen y datos personales.
- No hay informacion sobre sesgos demograficos del adaptador ni sobre la diversidad del dataset de entrenamiento.
- El repositorio es muy grande (129,9 GB) porque agrupa numerosas LoRAs y previsualizaciones; la descarga completa no es necesaria para usar una identidad concreta.
- No se documentan garantias de calidad, mantenimiento ni soporte; es un proyecto comunitario de un autor individual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nphSi/Z-Image-Lora
- Indice de LoRAs con descarga directa, previsualizacion e informacion: https://huggingface.co/spaces/nphSi/Lookalike-LoRA-Index
- Discusiones y feedback de la comunidad: https://huggingface.co/nphSi/Z-Image-Lora/discussions
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
