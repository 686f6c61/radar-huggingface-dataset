# ThalisAI/solstice-easter-egg-lora

## Resumen

Solstice Easter Egg Pattern LoRA es un adaptador de estilo (LoRA) publicado por ThalisAI para el modelo de generacion de imagenes pixel art Solstice 62M. Se trata de un LoRA de rango 16 con 2,5 millones de parametros que ensena a la red base a pintar cualquier sujeto con el patron de un huevo de Pascua decorado: bandas, zigzags y puntos en tonos pastel (rosa, menta, amarillo y lila) sobre la superficie del objeto, sin alterar su forma.

El adaptador se activa anteponiendo la frase `easter egg pattern` a la descripcion del sujeto, por lo que funciona como una palanca de estilo independiente del contenido. La intensidad del efecto es ajustable entre 0,5 y 1,25, lo que permite desde una cobertura parcial de bandas pastel hasta una capa casi completa.

Su relevancia reside en el enfoque de entrenamiento: al generar las imagenes de destino con un modelo de imagen externo (Krea 2) a partir de los propios sprites del modelo base y filtrar los resultados en los que el sujeto se convertia en huevo, el LoRA aprende la textura de pintura y no la geometria de huevo. Esto es poco habitual en LoRAs de estilo de dominio tan restringido y ofrece un caso de estudio interesante sobre control de sesgo morfologico en fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 sobre atencion, capas MLP y capas de pixel del modelo base Solstice 62M |
| Parametros totales | 2,5 M (LoRA); el modelo base tiene 62 M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 |
| Idiomas soportados | no disponibles (modelo de imagen; las descripciones se escriben en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El LoRA aplica rango 16 sobre todas las capas lineales de atencion y MLP, asi como sobre las capas de pixel del pipeline de Solstice 62M. El fichero principal, `easter-egg-pattern.safetensors`, esta en fp32; existe una variante en bf16, `easter-egg-pattern.bf16.safetensors`, con la mitad de tamano. El adaptador solo es compatible con los pesos de la release d62-1211 del modelo base, y funciona tambien sobre las variantes Turbo, en las que el efecto puede ser mas intenso y conviene reducir la fuerza.

El entrenamiento parte de los propios sprites del modelo base, que se agrandaron y redibujaron con Krea 2 mediante un LoRA de pixel art del propio autor (image-to-image, strength 0,9), solicitando una version del sujeto pintada como huevo de Pascua decorado. Las redibujos en los que el sujeto se convertia en huevo se descartaron. El conjunto final entrena el sprite redibujado con la descripcion original sin trigger y el trigger antepuesto; los sprites planos con la misma descripcion sin trigger actuan como conjunto prior. Un 10 % de los pares se reservo para validacion. La receta usa AdamW con tasa 2e-4, batch de 16 (la mitad correspondiente al conjunto prior), 1.500 pasos y augmentacion de espejo.

La seleccion del checkpoint se hizo manualmente: la perdida de validacion cayo de 0,1638 (modelo base) a 0,1418 en el paso 750 y se mantuvo entre 0,1412 y 0,1423 hasta 1.500. El checkpoint de 1.500 cubre algo mas la superficie pero convierte sujetos redondeados (un pez, una calavera) en huevos, por lo que se eligio el de 750. Sobre sprites de validacion corrientes sin trigger, la perdida queda un 2,1 % por encima de la del modelo base.

## Capacidades

- Generacion de imagenes pixel art de 32x32 px heredada del modelo base Solstice 62M.
- Aplicacion de un estilo de patron festivo de huevo de Pascua (bandas, zigzags y puntos pastel) sobre cualquier sujeto declarado en la descripcion.
- Control de intensidad del estilo mediante el parametro de fuerza del LoRA, con efecto progresivo entre 0,5 y 1,25.
- Preservacion de la forma del sujeto a intensidades moderadas (0,75-1,0); los objetos, animales y personas mantienen su silueta.
- Mantenimiento del comportamiento del modelo base cuando la descripcion no incluye el trigger (`easter egg pattern`).
- Compatibilidad con el nodo LoRA de ComfyUI a traves de Pixel Art Nodes.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni otras modalidades (audio, video).

## Casos de uso

- Generacion de sprites decorativos para juegos con tematica de Pascua: anteponiendo el trigger a descripciones de props (sillas, botas, mascotas) se obtienen sprites de 32x32 con cobertura pastel coherente, directamente usables en un tileset o catalogo de assets.
- Prototipado rapido de variantes de un mismo sujeto: variando solo la fuerza del LoRA (0,5, 0,75, 1,0) se explora el mismo asset con mayor o menor grado de decoracion sin reentrenar.
- Produccion de assets de temporada para un juego existente: el LoRA se carga sobre el modelo base ya integrado, por lo que permite reutilizar el pipeline de generacion sin cambios en el codigo.
- Investigacion sobre LoRA y sesgo morfologico: el caso documentado de checkpoint de 750 frente a 1.500 muestra como la seleccion del checkpoint controla si el estilo convierte o no la forma del sujeto, lo que resulta util en estudios sobre control de forma en adaptadores.
- Educacion y demostraciones de fine-tuning ligero: el repositorio publica configuracion completa (`train-config.json`), receta de datos y curvas de perdida, y un LoRA de 2,5 M de parametros entrenable y cargable en GPU consumer.
- Integracion en ComfyUI para flujos de trabajo artisticos: el nodo de Pixel Art Nodes permite aplicar el estilo de forma interactiva sobre prompts arbitrarios con sliders de fuerza y semilla fija.
- Pruebas de robustez de estilo ante contenido: el LoRA es util para medir cuanto se resisten ciertos sujetos (rojo intenso o blanco) a un estilo impuesto, con vistas a documentar limitaciones en pipelines de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa documentada es la perdida de validacion sobre los pares retenidos:

| Modelo / checkpoint | Perdida de validacion (pares con trigger) | Perdida sobre sprites sin trigger |
|---|---|---|
| Solstice 62M base | 0,1638 | Referencia |
| LoRA paso 750 (seleccionado) | 0,1418 | +2,1 % respecto al base |
| LoRA pasos 1000-1500 | 0,1412-0,1423 | no disponible |

## Requisitos de hardware

- Inferencia con el codificador de texto por defecto (gated): requiere descargar el codificador restringido del modelo base; el coste de VRAM no se detalla en la model card.
- Inferencia con `--text-encoder prism-60m` (Solstice Prism 60M): entre 1,0 y 1,4 GB de memoria GPU, segun la propia model card, y evita la descarga del codificador restringido.
- El LoRA en fp32 ocupa 2,5 M de parametros; la variante bf16 reduce el peso del fichero a la mitad. En ambos casos es despreciable frente al peso del modelo base.
- El modelo base tiene 62 M de parametros, por lo que cabe con holgura en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en GPUs de baja gama con la configuracion de text encoder ligera.
- No se proporcionan cifras de latencia ni throughput.
- Opciones de despliegue citadas: script `generate.py` del repositorio del modelo base y nodo LoRA en ComfyUI via Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion).

## Comparativa con modelos similares

No disponible. La model card no compara este LoRA con otros adaptadores de estilo, y el catalogo de LoRAs para Solstice 62M (enlazado por el autor) corresponde a adaptadores del mismo ecosistema base, no a alternativas externas con datos comparables.

## Limitaciones y advertencias

- El efecto es solo de pintura: no cambia la forma del sujeto. A fuerza 1,25, sujetos redondeados (un pez, una calavera) pueden volverse con forma de huevo; el checkpoint seleccionado (750 pasos) mitiga este problema pero no lo elimina.
- Los sujetos de color rojo intenso o blanco cambian menos: reciben unas pocas bandas pastel en lugar de cobertura completa.
- Los colores propios del sujeto se aclaran hacia rosa, menta y lila alli donde se aplica el patron.
- Aunque el trigger es `easter egg pattern`, sin el LoRA activo el modelo base con la frase puede anadir algunos puntos o flores, pero no el patron pastel completo.
- Funciona sobre las variantes Turbo con efecto mas fuerte; hay que bajar la fuerza si se sobrepasa.
- Solo es compatible con los pesos d62-1211 del modelo base; cargarlo sobre otras releases puede no funcionar.
- El LoRA se entreno con descripciones en ingles; no hay informacion sobre el comportamiento con prompts en castellano.
- Los datos de validacion se limitan a semillas 42 y 43 y a un conjunto reducido; no existen evaluaciones humanas ni metricas FID/CLIP publicadas.
- Los ficheros de imagen del repositorio no constan (`tamano del repo: 0,0 GB`), pero las referencias a `images/showcase.png` y hojas complementarias indican que la documentacion visual existe en el espacio del autor.
- La licencia Apache 2.0 permite uso comercial; sin embargo, el codificador de texto por defecto esta restringido (gated), por lo que conviene revisar sus terminos aparte.

## Enlaces

- Repositorio del LoRA: https://huggingface.co/ThalisAI/solstice-easter-egg-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=easter-egg
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Solstice Prism 60M (codificador de texto ligero): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Krea 2 Pixel Art LoRAs (usados para generar los datos): https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
