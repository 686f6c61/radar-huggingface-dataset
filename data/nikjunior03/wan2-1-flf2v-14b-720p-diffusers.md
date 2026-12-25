# nikjunior03/Wan2.1-FLF2V-14B-720P-diffusers

## Resumen

Wan2.1 es una familia de modelos generativos de video de codigo abierto presentada por Wan-AI (liga ligada al ecosistema de Alibaba) en febrero-marzo de 2025. Este repositorio concreto, publicado por el usuario nikjunior03, contiene una conversion al formato Diffusers del checkpoint Wan2.1-FLF2V-14B-720P, la variante First-Last-Frame-to-Video (FLF2V) de 14B de parametros y resolucion 720p. El modelo genera una secuencia de video intermedia a partir de una imagen de primer fotograma y otra de ultimo fotograma, interpolarizando contenido coherente entre ambos extremos.

La arquitectura combina un transformer de difusion con el codificador de video VAE propio (Wan-VAE), que maneja videos 1080p de cualquier duracion preservando informacion temporal. Es relevante porque FLF2V fue la tercera tarea en incorporarse a la suite Wan2.1 (tras text-to-video e image-to-video) y la integracion en Diffusers mediante `WanImageToVideoPipeline` facilita su uso en pipelines en Python.

El checkpoint publicado pesa aproximadamente 16.395 millones de parametros (metadata del Hub) y el repositorio ocupa 90,1 GB. La model card del autor es una copia parcial de la documentacion original de Wan2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con video VAE (Wan-VAE) y codificador de imagen CLIPVisionModel |
| Parametros totales | 16.395.536.704 (~16,4B segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de video, no de texto; ventana temporal limitada por resolucion y numero de fotogramas) |
| Tipos de cuantizacion | No disponible en el repo; FP8 mencionado por la comunidad (DiffSynth-Studio) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato Diffusers) |

## Arquitectura y entrenamiento

Wan2.1 es un transformer de difusion (DiT) de gran escala entrenado sobre video. La variante FLF2V condiciona la generacion sobre dos imagenes (primer y ultimo fotograma) que se codifican mediante un codificador visual (CLIPVisionModel) y se inyectan en el proceso de difusion. El decoder VAE (AutoencoderKLWan / Wan-VAE) codifica y decodifica video hasta 1080p preservando informacion temporal, lo que permite manejar secuencias de cualquier duracion.

La model card original menciona que Wan2.1 soporta T2V, I2V, edicion de video, T2I y video-a-audio, y destaca como primera innovacion la generacion de texto visual en chino e ingles dentro del video. No se da en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset, ni si hubo RLHF/DPO. Tampoco se especifica en este repo la innovacion concreta de decodificacion especulativa o atencion lineal. El technical report (arXiv:2503.20314) contiene mas detalles pero no esta incluido en la informacion proporcionada.

## Capacidades

- First-last-frame-to-video (FLF2V): genera un video intermedio a partir de dos fotogramas extremos.
- Generacion de video a resolucion 720p en la variante 14B.
- Integracion con Diffusers via `WanImageToVideoPipeline`.
- Generacion de texto visual en chino e ingles dentro del video (destacada por la model card para la familia Wan2.1).
- Compatible con aceleradores comunitarios como TeaCache y CFG-Zero.
- Soporte de cuantizacion FP8 y optimizaciones de VRAM via DiffSynth-Studio.
- No se documentan en este repo capacidades de tool calling, agentes ni multi-step reasoning (es un modelo de generacion de video, no de lenguaje).

## Casos de uso

- Interpolacion de transiciones en produccion audiovisual: dados un primer y un ultimo fotograma, FLF2V genera el movimiento intermedio, util para spots, transiciones de marca o animaticos.
- VFX y previsualizacion de planos: completar un plano entre dos keyframes definidos por direccion de arte, reduciendo el timepo de render manual.
- Animacion a partir de storyboard: convertir pares de frames clave en secuencias animadas para validar ritmo y encuadre.
- Publicidad generativa: crear transiciones de producto desde una imagen inicial y una imagen final (por ejemplo, de un envase cerrado a uno abierto) con movimiento continuo.
- Recreacion de movimientos de camara: definir fotogramas de inicio y fin con el encuadre deseado y dejar que el modelo sintetice la trayectoria intermedia.
- Generacion de clips para redes sociales a partir de dos referencias visuales, con resolucion 720p y control sobre la duracion del clip.
- Prototipado rapido en pipelines de difusion: usar la pipeline de Diffusers para iterar sobre pares de imagenes y comprobar coherencia temporal antes de pasar a un render final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card original de Wan2.1 aclara que la familia "supera a los modelos open-source existentes y a soluciones comerciales de vanguardia en multiples benchmarks", pero no incluye cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible para este checkpoint concreto. Como referencia, la model card de Wan2.1 indica que el modelo T2V-1.3B requiere 8,19 GB de VRAM; los 14B (como este FLF2V) requieren bastante mas y no se da cifra exacta.
- GPU recomendadas: no disponible. Por el tamano (16,4B parametros) hacen falta GPUs de datacenter (A100, H100) o configuraciones multi-GPU para inferencia en precision completa. La model card menciona inferencia multi-GPU para los modelos 14B.
- GPU consumer: la model card solo confirma compatibilidad consumer para el 1.3B (RTX 4090). Para el 14B no se indica en la informacion disponible.
- Opciones de despliegue: Diffusers (`WanImageToVideoPipeline`), ComfyUI (integracion de Wan2.1), DiffSynth-Studio (cuantizacion FP8 y optimizacion de VRAM), TeaCache (aceleracion ~2x), CFG-Zero.
- Latencia y throughput: no disponibles. Como referencia, la model card indica que un video 480P de 5 segundos en un RTX 4090 se genera en aproximadamente 4 minutos con el modelo 1.3B (sin cuantizacion).

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se incluyen modelos comparables de first-last-frame-to-video con los que contrastar parametros, contexto, rendimiento o licencia. La model card original de Wan2.1 menciona que existen alternativas open-source y comerciales, pero sin nombrarlas ni dar cifras.

## Limitaciones y advertencias

- Este repositorio es una conversion comunitaria (autor nikjunior03, 0 descargas, 0 likes); no es la publicacion oficial de Wan-AI. Conviene referenciar el repo original `Wan-AI/Wan2.1-FLF2V-14B-720P` para pesos y documentacion de referencia.
- La model card del autor esta truncada: se corta a mitad de un ejemplo de codigo, por lo que faltan instrucciones completas de uso.
- No hay informacion sobre sesgos del modelo en la informacion disponible.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar contenido incoherente o inexistente, especialmente con transiciones complejas entre fotogramas extremos.
- Limitaciones de idioma: los idiomas soportados no estan disponibles en este repo.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia original del modelo Wan2.1-FLF2V-14B-720P para confirmar terminos.
- El repo ocupa 90,1 GB y el checkpoint tiene ~16,4B parametros: el despliegue en precision completa exige hardware de datacenter.
- No se documentan en este repositorio capacidades de tool calling ni agentes, por lo que no es un modelo orientado a esas tareas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nikjunior03/Wan2.1-FLF2V-14B-720P-diffusers
- Checkpoint original: https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P
- Technical report (arXiv): https://arxiv.org/abs/2503.20314
- GitHub de Wan2.1: https://github.com/Wan-Video/Wan2.1
- Organizacion Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- ModelScope de Wan-AI: https://modelscope.cn/organization/Wan-AI
- Sitio oficial: https://wan.video
- Blog de lanzamiento: https://wan.video/welcome?spm=a2ty_o02.30011076.0.0.6c9ee41eCcluqg
- Documentacion de Diffusers para Wan: https://huggingface.co/docs/diffusers/main/en/api/pipelines/wan
- Integracion en ComfyUI: https://comfyanonymous.github.io/ComfyUI_examples/wan/
- TeaCache (acelerador): https://github.com/ali-vilab/TeaCache
- CFG-Zero: https://github.com/WeichenFan/CFG-Zero-star
- DiffSynth-Studio (cuantizacion FP8, LoRA, optimizacion de VRAM): https://github.com/modelscope/DiffSynth-Studio
- Discord de Wan: https://discord.gg/AKNgpMK4Yj
