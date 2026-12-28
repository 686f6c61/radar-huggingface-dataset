# X-Humanoid/Pelican-Unify-2.0-Base

## Resumen

Pelican-Unify 2.0 Base es una familia de modelos fundacionales de generacion de video a partir de una unica imagen (image-to-video) desarrollada por X-Humanoid, orientada especificamente a manipulacion robotica e inteligencia encarnada (embodied AI). El repositorio publica dos variantes: una de 2B y otra de 8B (esta ultima en dos versiones, 8B SFT y 8B Base), construidas sobre un Diffusion Transformer (DiT) emparejado con un codificador de vision-lenguaje (VLM) afinado.

El modelo resuelve el problema de generar trayectorias visuales plausibles condicionadas a una primera imagen y a una instruccion en texto plano o estructurado, lo que permite simular tareas de manipulacion como "coger la botella azul y dejarla en el contenedor blanco". Es relevante ahora porque se libera bajo licencia Apache 2.0 con pesos en safetensors y un repositorio de inferencia abierto, lo que facilita su uso en investigacion de world models y planificacion robotica sin dependencias propietarias.

La variante 2B emplea un DiT de 28 capas con dimension oculta 2048 y un Qwen3.5-2B afinado como codificador; la 8B usa un DiT de 36 capas con dimension oculta 4096 y un Qwen3-VL-8B afinado. Ambas comparten un VAE de 48 canales (`Wan2.2_VAE.pth`) que no se distribuye en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) + codificador VLM afinado (Qwen3.5-2B en 2B; Qwen3-VL-8B en 8B) con VAE compartido de 48 canales |
| Parametros totales | 2B (variante 2B); 8B (variantes 8B SFT y 8B Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 segun requisitos de inferencia) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (DiT, proyeccion y view adapter) mas encoder VLM con tokenizer y processor; VAE externo en `.pth` (`Wan2.2_VAE.pth`) |

## Arquitectura y entrenamiento

Pelican-Unify 2.0 Base es un modelo de difusion para video basado en un Diffusion Transformer. El DiT de la variante 2B tiene 28 capas y dimension oculta 2048; el de la 8B tiene 36 capas y dimension oculta 4096. La generacion se condiciona por dos vias: la primera imagen introducida por el usuario (a traves de un view adapter y proyeccion) y un prompt de texto procesado por un VLM afinado. En 2B el codificador es un Qwen3.5-2B con atencion lineal, para el que se recomienda instalar `causal-conv1d` y `fla-core`; en 8B es un Qwen3-VL-8B. El VAE compartido (`Wan2.2_VAE.pth`, 48 canales) no se incluye en el repositorio y debe descargarse de Wan-AI/Wan2.2-TI2V-5B.

El repositorio distingue entre 8B SFT (version por defecto, pesos `dit/8b/` y `vlm/8b/`) y 8B Base (`dit/8b_base/` y `vlm/8b_base/`), lo que indica una etapa de ajuste supervisado (SFT) sobre la version base. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. La inferencia usa muestreo UniPC con valores por defecto de CFG y shift distintos por variante: 20 pasos, CFG 6.0 y shift 12.0 para 2B; 40 pasos, CFG 5.0 y shift 10.0 para 8B. Se soporta atencion SDPA o FlashAttention 2.

## Capacidades

- Generacion de video a partir de una unica imagen (image-to-video) condicionada a un prompt de texto plano o estructurado.
- Generacion orientada a manipulacion robotica: tareas de pick-and-place, agarre, colocacion y liberacion de objetos descritos en lenguaje natural.
- World modeling para inteligencia encarnada: simulacion visual de la evolucion de una escena desde un primer fotograma.
- Soporte de prompt estructurado mediante `--prompt-file`, ademas de texto plano con `--prompt`.
- Salidas con resolucion y longitud configurables: en 2B, 848 x 480, 121 frames a 24 fps con recorte central; en 8B, borde corto de 480 px alineado a multiplo de 16, 161 frames a 20 fps, preservando la relacion de aspecto.
- Reproducibilidad mediante semilla (`--seed`).
- Control de atencion seleccionable (`--attention sdpa` o FlashAttention 2).
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explicito.

## Casos de uso

- Simulacion de tareas de manipulacion en robotica: dado un fotograma inicial de una mesa con objetos y un prompt como "coge la botella azul y dejala en el contenedor blanco", el modelo genera una secuencia de video que sirve para evaluar planes de agarre y trayectorias antes de ejecutarlos en un robot real.
- Generacion de datos sinteticos para entrenamiento de politicas: se pueden producir videos condicionados a instrucciones para aumentar el volumen de datos de demostracion de manipulacion, util en entornos donde la recoleccion real es costosa.
- Evaluacion de world models: el modelo actua como referencia visual para comparar la plausibilidad fisica de trayectorias generadas por otros modelos o por planificadores, usando la misma imagen y prompt con `--seed` fijo.
- Prototipado rapido de escenarios en investigacion de embodied AI: con la variante 2B se pueden generar secuencias cortas (121 frames a 24 fps) en un bucle rapido para validar prompts y condiciones iniciales antes de pasar a la 8B SFT, que produce 161 frames a 20 fps preservando la relacion de aspecto.
- Demostraciones y visualizacion para articulos o presentaciones: generar clips de tareas robotizadas a partir de una sola imagen de la escena, sin necesidad de montar un entorno fisico.
- Integracion en pipelines de investigacion reproducibles: el repositorio de inferencia permite invocar el modelo por linea de comandos con rutas explicitas de DiT, VLM y VAE, lo que facilita versionar configuraciones y comparar variantes 2B, 8B SFT y 8B Base en experimentos controlados.
- Estudio de generalizacion entre variantes: comparar las salidas de 8B SFT y 8B Base con la misma imagen, prompt y semilla para analizar el efecto del ajuste supervisado en la fidelidad de la manipulacion generada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con soporte BF16, Linux y Python 3.10 o superior, segun los requisitos del repositorio de inferencia.
- VRAM estimada: no disponible de forma explicita en la model card. Como referencia por tamano de pesos, la variante 2B requiere del orden de varios GB en BF16 y la 8B del orden de decenas de GB, pero no se han publicado cifras oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada; el unico requisito declarado es BF16-capable NVIDIA GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: script propio `inference.py` del repositorio Open-X-Humanoid/pelican-unify-2.0-base; soporta atencion SDPA y FlashAttention 2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- El VAE `Wan2.2_VAE.pth` debe descargarse por separado; el repositorio ocupa 58.0 GB, por lo que conviene descargar solo las subcarpetas `dit/<modelo>/` y `vlm/<modelo>/` de la variante necesaria.
- Para la variante 2B se recomienda instalar `causal-conv1d` y `fla-core` para acelerar la codificacion con atencion lineal de Qwen3.5-2B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pelican-Unify 2.0 Base (2B) | 2B | no disponible | Image-to-video para manipulacion robotica | Apache 2.0 | Hugging Face y GitHub de Open-X-Humanoid |
| Pelican-Unify 2.0 Base (8B, SFT y Base) | 8B | no disponible | Image-to-video para manipulacion robotica | Apache 2.0 | Hugging Face y GitHub de Open-X-Humanoid |
| Wan2.2-TI2V-5B | 5B (segun nombre) | no disponible | Texto/imagen a video generalista; provee el VAE usado por Pelican | no verificada en la informacion disponible | Hugging Face (Wan-AI/Wan2.2-TI2V-5B) |

No se dispone de datos de benchmark ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion visual: al ser un modelo generativo de difusion, puede producir trayectorias fisicamente implausibles o inconsistencias en objetos y contacto; conviene validar las salidas antes de usarlas como supervision en robotica real.
- Idiomas: no se han declarado idiomas soportados, por lo que no hay garantia de calidad en idiomas distintos del ingles de los ejemplos.
- Limitaciones de contexto: la longitud de contexto del VLM codificador no esta documentada.
- Restriccion de licencia: los pesos se publican bajo Apache 2.0, pero el VAE `Wan2.2_VAE.pth` proviene de Wan-AI/Wan2.2-TI2V-5B y su licencia debe verificarse por separado antes de uso comercial.
- Dependencia externa: el repositorio no incluye el VAE ni `flash-attn`; la inferencia falla si `Wan2.2_VAE.pth` no se coloca en `weights/` o no se pasa por `--vae`.
- Prioridad de variantes: la 8B por defecto es la SFT; para la 8B Base hay que pasar explicitamente `--dit` y `--vlm` con las rutas `8b_base`, por lo que es facil confundirlas en produccion.
- El autor advierte de que se publicaran pesos actualizados de Pelican-Unify 2.0 Base proximamente, lo que puede introducir cambios incompatibles en el repositorio.
- Consumo de almacenamiento elevado: 58.0 GB para el repositorio completo.
- No se documentan metricas de calidad, latencia ni throughput, por lo que no es posible garantizar su idoneidad para despliegues en tiempo real sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/X-Humanoid/Pelican-Unify-2.0-Base
- Repositorio de inferencia: https://github.com/Open-X-Humanoid/pelican-unify-2.0-base
- VAE compartido (Wan-AI/Wan2.2-TI2V-5B): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Prompts de ejemplo: https://huggingface.co/X-Humanoid/Pelican-Unify-2.0-Base/blob/main/examples/prompts.json
- Imagen de ejemplo (botella): https://huggingface.co/X-Humanoid/Pelican-Unify-2.0-Base/resolve/main/examples/bottle.png
- Video de ejemplo 2B: https://huggingface.co/X-Humanoid/Pelican-Unify-2.0-Base/resolve/main/examples/bottle-2b.mp4
- Video de ejemplo 8B SFT: https://huggingface.co/X-Humanoid/Pelican-Unify-2.0-Base/resolve/main/examples/bottle-8b.mp4
