# vishalaai/vritta-sd-cpp-models

## Resumen

Vritta SD.cpp Models es una colección de pesos para generación de imágenes en local, distribuida por el usuario `vishalaai` bajo la librería `sd.cpp`. No contiene un único modelo propietario: agrupa checkpoints de SD 1.5 afinados (DreamShaper v8, Counterfeit V3 fp16, Anything V5 fp16 y Anima en GGUF), ControlNets de SD 1.5 (`canny`, `openpose`, `depth`), LoRAs de destilación de pasos (Hyper-SD15 1-step, LCM), embeddings negativos (`EasyNegativeV2`, `FastNegativeV2`, `epiNoiseoffset_v2`) y autoencoders (`sd15_vae`, `taesd`, `sdxl_vae`). El repositorio ocupa 20,3 GB y se presenta como el nivel «k1» de la escalera de modelos de Vritta, orientado a inferencia on-device de bajo coste.

El interés práctico de la colección es que reúne en un solo paquete todos los artefactos auxiliares necesarios para un pipeline completo de difusión en local: checkpoints, adaptadores de control estructural, aceleradores de muestreo y VAEs ligeros. Incluye también directorios en formato `diffusers` (`sdxs-512/`, `sd15-fixed/`, `shared/`) y una carpeta `film/` con salidas creativas de ejemplo. La licencia de la colección es `creativeml-openrail-m`, heredada del modelo base Stable Diffusion v1.5.

Todos los modelos derivan de `stable-diffusion-v1-5/stable-diffusion-v1-5`, de modo que las especificaciones de arquitectura, parámetros y contexto descritas son las del SD 1.5 original; el repositorio no publica fichas técnicas propias ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP ViT-L/14) para los checkpoints; adaptadores ControlNet y LoRA sobre la misma base |
| Parametros totales | No disponible en la informacion proporcionada (los checkpoints SD 1.5 completos se distribuyen tipicamente con ~860M en el UNet; el autor no reporta recuentos) |
| Parametros activos | No aplica (no es una arquitectura MoE) |
| Longitud de contexto | No aplica en el sentido de ventana de tokens; el prompt se procesa con el text encoder CLIP, limitado a 77 tokens en SD 1.5 |
| Tipos de cuantizacion | GGUF (variantes `Q4_K_M` para el modelo Anima); el resto en `safetensors` fp16 |
| Idiomas soportados | No disponibles en la informacion proporcionada; los prompts de texto se introducen en ingles por la naturaleza de CLIP en SD 1.5 |
| Licencia | `creativeml-openrail-m` |
| Formato de pesos | `safetensors` (checkpoints, LoRAs, ControlNets, VAE), GGUF (`anima-fixed.gguf`, `anima-Q4_K_M.gguf`) y directorios en formato `diffusers` |

## Arquitectura y entrenamiento

Los pesos corresponden a la arquitectura de Stable Diffusion 1.5: un UNet de difusión latente que opera sobre representaciones comprimidas por el VAE, condicionado mediante prompt y, opcionalmente, por mapas de control (ControlNet) y adaptadores de bajo rango (LoRA). El repositorio no documenta el entrenamiento de los checkpoints ecosistema por lo que respecta al repo, sino que recopila ajustes comunitarios publicados con anterioridad: DreamShaper v8 como ajuste generalista de SD 1.5, Counterfeit V3 en la línea fotorrealista (el autor indica 1877 ms para el UNet en sus benchmarks), Anything V5 para ilustración y anime, y Anima en versiones GGUF (una «fixed» ajustada y una cuantizada a `Q4_K_M`).

Los LoRAs incluidos (`Hyper-SD15-1step-lora`, `lcm-lora-*`) son destilaciones de pasos que permiten muestreo en muy pocas iteraciones (1 paso con Hyper-SD, 4-8 con LCM). Los ControlNets `control_v11*` aportan condicionamiento estructural por bordes (canny), esqueleto humano (openpose) y profundidad. No hay información en la ficha sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO, ya que estos modelos base no se entrenaron con esos métodos en el repo documentado.

## Capacidades

- Generación de texto a imagen (text-to-image) mediante SD 1.5 en todas sus variantes incluidas.
- Condicionamiento estructural con ControlNet: canny (bordes), openpose (pose corporal) y depth (mapa de profundidad).
- Aceleración de inferencia con destilación de pasos: Hyper-SD15 1-step (una sola iteración) y LCM (4-8 pasos).
- Estilos especializados: generalista (DreamShaper v8), fotorrealista (Counterfeit V3) y anime/ilustración (Anything V5, Anima).
- Prompting negativo asistido mediante embeddings como `EasyNegativeV2`, `FastNegativeV2` y `epiNoiseoffset_v2`.
- Decodificación rápida de latentes con `taesd` (el autor reporta 120 ms frente a 3,6 s del VAE SD 1.5 completo).
- Ejecución en local con `sd.cpp`, sin dependencias en la nube.
- Salida en formatos `diffusers` para librerías compatibles, además de GGUF para motores basados en este formato.

## Casos de uso

- Generación de ilustraciones para juegos indie: usar `checkpoints/anything-v5-fp16.safetensors` o `anima-Q4_K_M.gguf` para crear sprites, retratos y fondos con estética anime, aprovechando que los pesos cuantizados caben en memoria consumer.
- Ediciones fotográficas con guía de pose: combinar `Counterfeit-V3.0_fix_fp16.safetensors` con el ControlNet `openpose` para generar retratos con posición controlada a partir de un esqueleto, útil en producciones con actores o referencias de composición.
- Generación a 1 paso en dispositivos modestos: aplicar `Hyper-SD15-1step-lora` sobre cualquiera de los checkpoints para producir imágenes con una única iteración, reduciendo latencia en aplicaciones interactivas como lienzos o prototipado.
- Control de bordes y siluetas en diseño gráfico: usar el ControlNet `canny` para mantener la estructura de líneas de un boceto o logotipo mientras se reestiliza el contenido con el prompt.
- Renderizado de profundidad para composición 2D/2,5D: aplicar `depth` sobre ilustraciones existentes para obtener mapas de profundidad y combinar con el VAE `sd15_vae` o `taesd` en pipelines de compositing.
- Reducción de artefactos en generación anime: añadir `EasyNegativeV2` y `FastNegativeV2` como embeddings negativos en el prompt de usuario para suprimir manos y anatomía defectuosas, práctica habitual con Anything V5.
- Prototipado offline y privacidad de datos: toda la colección está diseñada para ejecutarse con `sd.cpp` sin conexión, de modo que estudios con contenido sensible pueden generar material sin enviar prompts a servicios externos.
- Evaluación comparativa de estilos: el repositorio preserva cuatro checkpoints coexistentes (DreamShaper 8, Counterfeit V3, Anything V5, Anima) con la misma base SD 1.5, permitiendo al desarrollador comparar estilos manteniendo el resto del pipeline constante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo menciona un dato puntual en la model card: 1877 ms para el UNet de Counterfeit V3 fp16 en sus pruebas, y 120 ms para la decodificación con `taesd` frente a 3,6 s con el VAE SD 1.5 estándar. No se han publicado cifras de FID, CLIP score, latencia por paso ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para SD 1.5 en fp16: aproximadamente 4-6 GB en inferencia estándar con un lote de una imagen. Con `anima-Q4_K_M.gguf` y el VAE `taesd`, el requisito puede reducirse por debajo de 3 GB.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4070 o superiores para SD 1.5 fp16; las GPUs de datacenter (A100, H100) son sobradamente suficientes pero innecesarias para la categoría SD 1.5. Con cuantización GGUF Q4 es viable en GTX 1660 6 GB o RTX 3050 8 GB.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más si se aplican las cuantizaciones y VAEs rápidos que incluye el repositorio.
- Opciones de despliegue: `sd.cpp` (la librería declarada por el repo), `llama.cpp` no aplica porque no es un LLM pero el formato GGUF sí es compatible con `stable-diffusion.cpp`; los directorios `diffusers` permiten también Diffusers en Python. El autor no documenta soporte explícito para vLLM ni TGI, que no son apropiados para modelos de difusión.
- Latencia y throughput estimados: no publicados salvo los dos valores de la model card mencionados (1877 ms UNet; 120 ms / 3,6 s decodificación). Con `Hyper-SD15-1step-lora` se reduce a una única iteración del UNet, lo que corresponde a un orden de magnitud del tiempo mencionado para Counterfeit V3 por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / prompt | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vritta SD.cpp Models (este repo) | No disponible (base SD 1.5 ~860M UNet) | 77 tokens CLIP | 1877 ms UNet (Counterfeit V3 fp16) | `creativeml-openrail-m` | Hugging Face, repo 20,3 GB |
| Stable Diffusion 1.5 oficial | ~860M UNet | 77 tokens CLIP | No documentado en la ficha | `creativeml-openrail-m` | `stable-diffusion-v1-5/stable-diffusion-v1-5` |
| SDXL | No disponible | 77 tokens (con encoder dual) | Superior a SD 1.5 en calidad según fuentes generales | `creativeml-openrail-m` | `stabilityai/stable-diffusion-xl-base-1.0` |
| DreamShaper v8 (checkpoint individual) | No disponible (~860M UNet) | 77 tokens CLIP | Empaquetado en este repo | `creativeml-openrail-m` | Repositorios comunitarios |

No se dispone de modelos comparables de esta colección con benchmarks publicados; la comparativa se limita a la base y a la generación de difusión contemporánea. Los modelos de la familia Stable Diffusion 2.x/XL difieren en arquitectura y escala y no son directamente sustituibles.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Stable Diffusion 1.5 y de modelos comunitarios afines, es probable la reproducción de sesgos demográficos y estéticos del dataset LAION; el repo no documenta evaluaciones de sesgo.
- Riesgo de alucinación visual: la difusión genera imágenes plausibles pero no veraces; con ControlNet y LoRAs de bajo rango pueden aparecer artefactos en manos, texto y composición.
- Limitaciones de contexto: el text encoder CLIP en SD 1.5 limita los prompts a 77 tokens; no hay ventana larga ni soporte de prompts complejos multi-oración sin técnicas de compresión.
- Idioma: no se han publicado ratings de idiomas; CLIP está entrenado mayoritariamente en inglés y los LoRAs/embeddings incluidos se publican habitualmente con prompts en inglés, por lo que los resultados en castellano pueden degradarse.
- Licencia: `creativeml-openrail-m` permite uso comercial bajo condiciones (no uso indebido, atribución, redistribución con misma licencia); conviene revisar el texto completo antes de desplegar en producción.
- Estado: el autor etiqueta el repositorio como *research preview* y *archival dataset snapshot*. No hay garantía de mantenimiento, ni versión fija de `sd.cpp` compatible, ni tests automatizados.
- Repositorio grande (20,3 GB): la descarga puede ser costosa y el espacio en disco debe planificarse; el repo incluye material audiovisual (`film/`) que no forma parte del flujo de inferencia.
- Reutilización de pesos comunitarios: los checkpoints DreamShaper v8, Counterfeit V3 y Anything V5 tienen sus propias condiciones de uso y atribución además de la licencia OpenRAIL; el repo no consolida los términos de cada componente.

## Enlaces

- Hugging Face: https://huggingface.co/vishalaai/vritta-sd-cpp-models
- Sitio del producto: https://vritta.com
- Código (motor Vengiance): https://github.com/vishalbadmeraa/vengiance
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Repositorios del ecosistema citados en la model card: `vritta-ov-sd15-exports`, `vritta-vision`, `vritta-image-ecosystem-docs`, `vritta-sd15-tweaks` (en la misma cuenta de Hugging Face `vishalaai`); el archivo `ECOSYSTEM-MAP.md` del propio repo documenta la relación entre ellos.
- Paper, blog o demo oficial: no disponible en la información proporcionada.
