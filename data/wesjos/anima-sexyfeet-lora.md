# wesjos/Anima-SexyFeet-Lora

## Resumen

Anima-SexyFeet-Lora es un adaptador LoRA de difusion para generacion de imagenes (text-to-image) que se aplica sobre la familia de modelos Anima, desarrollada por CircleStone Labs en colaboracion con Comfy Org. Lo publica el usuario wesjos y su funcion es sesgar la composicion de las imagenes generadas hacia planos centrados en los pies de los personajes, manteniendo el resto de la estetica del modelo base. Es, por tanto, un adaptador de estilo/composicion y no un modelo autonomo: requiere cargarse junto a un checkpoint Anima para producir imagenes.

El adaptador es un LoRA exclusivamente DiT (no incluye claves de CLIP), lo que condiciona su integracion: en ComfyUI debe cargarse con `LoraLoaderModelOnly` y no con `LoraLoader`. El repositorio ocupa unos 0,2 GB y el archivo de pesos principal es `super_feet_anima.safetensors`. La model card advierte explicitamente de que el contenido generado es NSFW y que la licencia es no comercial.

Su relevancia es acotada: se trata de un adaptador de nicho, con 53 descargas y sin likes en el momento de la consulta, pensado para usuarios que ya trabajan con Anima y quieren controlar la composicion de planos de cuerpo completo. No aporta capacidades nuevas al modelo base, sino que modula su comportamiento visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion (DiT, familia Anima); adaptador solo DiT, sin claves CLIP |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite los formatos que soporte Anima) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | other (no comercial, segun la model card) |
| Formato de pesos | safetensors (`super_feet_anima.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre la parte DiT (Diffusion Transformer) del modelo Anima. La model card indica que el archivo no contiene claves de CLIP, de modo que solo modifica el denoiser y no el codificador de texto. Se entreno sobre `anima-base-v1.0`, pero la model card afirma que transfiere limpiamente a `anima-aesthetic-v1.1` y `anima-turbo-v1.1` porque ambos derivan del mismo linaje Base.

No se especifican en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el rango del LoRA ni si se aplicaron tecnicas de regularizacion o RLHF (no aplicable en difusion). La unica innovacion destacable documentada es el caracter opcional del trigger word: el efecto se activa por la descripcion del prompt y `sexyfeet_nsfw` solo se usa como interruptor explicito o para apilar con otros adaptadores.

## Capacidades

- Generacion de imagenes text-to-image cuando se combina con un checkpoint Anima (Base, Aesthetic o Turbo).
- Control de composicion orientado a planos de cuerpo completo con los pies en primer plano o extendidos hacia el espectador.
- Funciona sin trigger word obligatorio; el efecto se induce mediante la descripcion textual.
- Compatible con apilado de otros LoRAs de la misma familia (fuerza recomendada 0.6-0.7 al combinar).
- Resoluciones de trabajo entre 512x512 y 1536x1536, con ejemplos a 1920x1280, 1024x1024, 832x1216 y 768x1344.
- Ajuste de muestreo documentado: sampler `er_sde` con scheduler `simple`, 30-40 pasos y CFG 4.0-4.5 (en Turbo, 8-12 pasos y CFG 1.0).
- No soporta tool calling, agentes, vision ni audio: es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion de personajes de cuerpo completo: el adaptador fuerza encuadres donde los pies tienen presencia, util para fichas de personaje o arte conceptual donde la pose completa es relevante.
- Creacion de arte para videojuegos o fan art de personajes con estetica anime: los ejemplos de la model card cubren personajes de Honkai Star Rail, Zenless Zone Zero y Genshin Impact, lo que lo hace adecuado para contenido derivado de esas franquicias.
- Prototipado rapido de composiciones: con 24-30 pasos y CFG 4 se obtienen variaciones en segundos en GPUs de consumo, lo que permite iterar encuadres antes de un render final.
- Apilado con otros LoRAs de la familia (Genshin TCG, PantyAndStocking) para combinar estilos manteniendo el sesgo de composicion a fuerza reducida (0.6-0.7).
- Generacion en pipelines de ComfyUI: al ser un adaptador DiT-only, se integra en flujos existentes con `LoraLoaderModelOnly` sin reentrenar el checkpoint base.
- Experimentacion con control de composicion en difusion: sirve como ejemplo de LoRA que modula encuadre en lugar de estilo global, util para estudiar como se comporta el apilado de adaptadores.
- Uso en `anima-turbo-v1.1` para generacion rapida (8-12 pasos, CFG 1) en escenarios donde prima la velocidad sobre la fidelidad maxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, preferencia humana) ni comparaciones numericas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; depende del checkpoint Anima base y de la resolucion. El adaptador en si ocupa unos 0,2 GB en disco.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al ser un modelo de difusion de la familia Anima, se requiere una GPU con VRAM suficiente para el checkpoint base a la resolucion objetivo; los ejemplos a 1920x1280 sugieren GPUs de gama alta o profesional.
- GPU de consumo: no confirmado. El adaptador es ligero, pero el requisito real lo marca el modelo base, no el LoRA.
- Opciones de despliegue: ComfyUI (via `LoraLoaderModelOnly`), diffusers (`load_lora_weights` sobre `circlestone-labs/Anima-Base-v1.0-Diffusers`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a difusion.
- Latencia y throughput: no disponibles. La model card solo indica configuraciones de muestreo (30-40 pasos en Base, 8-12 en Turbo) sin tiempos medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de adaptadores comparables de la misma categoria, por lo que no es posible establecer una comparacion rigurosa con numeros.

## Limitaciones y advertencias

- Contenido NSFW: la model card advierte explicitamente de que el adaptador genera contenido para adultos; no es apto para entornos sin filtrado ni para audiencias generales.
- Licencia no comercial: la licencia es "other" y la model card indica "Non-commercial". El uso comercial requiere verificar los terminos exactos del autor y del modelo base Anima.
- Adaptador, no modelo autonomo: no funciona sin un checkpoint Anima; hereda todas las limitaciones y sesgos del modelo base.
- Solo DiT: al no incluir claves CLIP, debe cargarse con `LoraLoaderModelOnly` en ComfyUI; usar `LoraLoader` no aplicara el adaptador correctamente.
- Trigger word opcional: el efecto depende de la descripcion del prompt, lo que puede producir activaciones no deseadas en prompts que mencionen pies sin intencion de activar el sesgo.
- Transferencia entre checkpoints: aunque la model card afirma compatibilidad con Base, Aesthetic y Turbo, la fidelidad maxima se da en `anima-base-v1.0`; en Turbo el comportamiento puede diferir.
- Idiomas: no hay informacion sobre soporte multilingue de prompts; los ejemplos estan en ingles.
- Riesgo de alucinacion visual y artefactos: como cualquier LoRA de difusion, puede generar anatomias incorrectas (pies, dedos) en resoluciones o fuerzas no recomendadas.
- Adopcion muy baja (53 descargas, 0 likes): poca validacion comunitaria y escasa documentacion independiente sobre su comportamiento real.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/Anima-SexyFeet-Lora
- Pesos: https://huggingface.co/wesjos/Anima-SexyFeet-Lora/resolve/main/super_feet_anima.safetensors
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Checkpoint diffusers del base: https://huggingface.co/circlestone-labs/Anima-Base-v1.0-Diffusers
- LoRA hermano (Genshin TCG): https://huggingface.co/wesjos/Anima-Genshin-TCG-Lora
- LoRA hermano (PantyAndStocking): https://huggingface.co/wesjos/Anima-PantyAndStocking-Lora
