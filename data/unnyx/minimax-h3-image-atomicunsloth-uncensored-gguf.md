# unNyx/minimax-h3-image-atomicunsloth-uncensored-gguf

## Resumen

unNyx MiniMax H3-Image — ac-Uncensored es una reconstruccion no oficial del modelo de generacion de imagenes MiniMax-H3-Image (MiniMaxAI), publicada por el usuario unNyx en formato GGUF y safetensors. El modelo original es un DiT (diffusion transformer) de texto a imagen de gran escala con capacidad de edicion de imagenes; esta variante toma un repack podado en BF16 de Comfy-Org y le fusiona cuatro LoRAs de anatomia NSFW de la comunidad a fuerza 1.0, generando un maestro BF16 sin censura del que derivan todas las cuantizaciones GGUF.

El paquete incluye el modelo principal en varios niveles de cuantizacion (IQ1_M, IQ3_M, Q3_K_XL y Q5_K_XL), un text encoder Qwen3-VL-32B sin censura (build Sakura con ablacion Heretic de llmfan46) y el VAE oficial. El repo pesa 99,8 GB y los metadatos del Hub indican 20,1 mil millones de parametros almacenados, aunque el autor describe el diseno completo como 33B incluyendo parametros AdaLN plegados en la tabla de curva podada.

Su relevancia es acotada: es una variante de Nicho orientada a usuarios que quieren generacion de imagenes sin filtros de contenido en GPUs AMD (ROCm) o Apple Silicon (Metal), empaquetada para Unsloth Studio y stable-diffusion.cpp. La ficha debe leerse con el contexto de que el autor no publica benchmarks y de que la licencia es restrictiva (MiniMax-H3-Image Community License Agreement, solo para adultos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) para texto a imagen y edicion; el paquete incluye text encoder Qwen3-VL-32B (50 capas) y VAE oficial |
| Parametros totales | 33B segun el autor (tamano de diseno completo); 20.113.670.232 parametros almacenados segun metadatos del Hub |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ3_M, Q3_K_XL, Q5_K_XL (layouts dinamicos estilo Unsloth-Dynamic, con tensores sensibles protegidos); maestro BF16 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-image-community-license-agreement (licencia "other", see LICENSE) |
| Formato de pesos | safetensors (BF16 maestro y VAE) y GGUF (modelo principal y text encoder) |

## Arquitectura y entrenamiento

El modelo base es un diffusion transformer de MiniMax para generacion de imagenes y edicion a partir de texto. La model card no detalla la arquitectura interna por capas, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; indica una configuracion de muestreo de 6 pasos con "6-step PDD", guidance 1.0, sampler euler y un schedule de sigmas especifico `minimax-h3-image`.

Esta variante concreta parte del repack podado en BF16 de Comfy-Org y le fusiona cuatro LoRAs NSFW de la comunidad (h3i_female_anatomy_v2, h3i_real_pussy_v2, h3i_amateur_nudes_v1 y h3i_natural_breasts_v2) a fuerza 1.0, con pesos obtenidos de `fdfsde/h3-image-lora-mirror` sin modificar. Sobre ese maestro se aplican cuantizaciones GGUF usando una matriz de importancia de AtomicChat (`imatrix-bf16.dat`), con layouts dinamicos AD/UD y proteccion de tensores sensibles para evitar el colapso del condicionamiento que produce la cuantizacion uniforme. El text encoder es una ablacion sin censura de Qwen3-VL-32B-Instruct realizada por llmfan46 (Heretic) y empaquetada por webmp3 (Sakura) en Q4_K_M.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con prompts largos y descriptivos, que segun el autor funcionan mejor que los breves.
- Edicion de imagenes, ya que el modelo base soporta esa tarea.
- Muestreo rapido en 6 pasos con guidance 1.0, sampler euler y schedule de sigmas especifico.
- Ejecucion en GPUs AMD via ROCm/HIP (verificado en RX 6800 XT con flash-attention y GPU VAE activados) y en CPU.
- Compatibilidad con Apple Silicon (Metal) a traves de Unsloth/stable-diffusion.cpp usando los mismos ficheros GGUF.
- Integracion con Unsloth Studio (pagina Images) y con stable-diffusion.cpp.
- Generacion sin filtros de contenido NSFW gracias a los LoRAs fusionados y al text encoder sin censura.

## Casos de uso

- Exploracion artística de desnudo y contenido erótico para adultos: el modelo y el text encoder sin censura eliminan los rechazos de contenido del modelo original, permitiendo prompts explícitos en un contexto personal o legalmente autorizado para adultos.
- Investigacion sobre sesgos y alineacion en modelos generativos: comparar este variant sin censura con MiniMax-H3-Image base facilita estudios sobre como los filtros y LoRAs alteran distribuciones de salida, util para auditorias academicas.
- Prototipado de pipelines de texto a imagen en hardware AMD: al estar verificado en ROCm sobre RX 6800 XT y usar GGUFs estandar de sd.cpp, sirve como referencia para desarrolladores que necesitan correr DiTs grandes fuera de CUDA.
- Despliegue en Apple Silicon sin tarjeta dedicada: los mismos GGUF funcionan en Metal via stable-diffusion.cpp, lo que permite a estudios o creadores en MacBook/Mac Studio generar imagenes de calidad con offload.
- Edicion de imagenes en flujos creativos: aprovechando la capacidad de edicion del modelo base, se puede usar en retoques de fotografias o ilustraciones integrados en herramientas como Unsloth Studio.
- Banco de pruebas de cuantizacion: los cuatro niveles (IQ1_M a Q5_K_XL) permiten medir el impacto de la cuantizacion dinamica y de los tensores protegidos en la fidelidad de un DiT de ~20B, tanto en latencia como en deriva de condicionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que IQ3_M y Q3_K_XL estan pensados para tarjetas de 16 GB; Q5_K_XL requiere offload. No se detallan cifras para IQ1_M ni para el maestro BF16.
- GPUs recomendadas: verificadas AMD ROCm/HIP en RX 6800 XT (RDNA2) con flash-attention y GPU VAE activados; tambien funciona en CPU (mas lento) y en Apple Silicon con Metal.
- Caveat importante: en RDNA2 (RX 6800 series) el backend Vulkan/RADV corrompe actualmente H3 en los kernels de flash-attention y video-VAE de ggml; para esas tarjetas hay que usar ROCm o CPU.
- Opciones de despliegue: Unsloth Studio (pagina Images, seleccionando el quant) y stable-diffusion.cpp (build ROCm de leejet o fork de Unsloth).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos de otros modelos de la misma categoria en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unNyx MiniMax H3-Image ac-Uncensored (este repo) | 33B de diseno / 20,1B almacenados | no disponible | Community License Agreement (adultos) | Hugging Face, GGUF + safetensors |
| MiniMaxAI/MiniMax-H3-Image (base) | 20,1B almacenados | no disponible | MiniMax-H3-Image Community License | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contenido explicito: el modelo esta marcado `not-for-all-audiences` y `uncensored`; genera NSFW sin filtros, y la licencia exigira contexto de adultos.
- Restricciones legales: licencia solo para adultos; no se permiten menores, personas reales sin consentimiento y se exige declarar que el contenido es generado por IA al publicarlo. Los terminos territoriales y comerciales remiten al fichero LICENSE.
- Riesgo de alucinacion visual: no se publican evaluaciones de fidelidad prompt-imagen; el autor no reporta benchmarks ni comparaciones cuantitativas.
- Cuantizacion agresiva: IQ1_M e IQ3_M pueden degradar el condicionamiento, aunque hay tensores sensibles protegidos; solo Q5_K_XL ofrece la maxima fidelidad segun el autor.
- Compatibilidad de backend: Vulkan/RADV en RDNA2 corrompe los kernels de H3, por lo que hay que evitar esa ruta en esos modelos de tarjeta.
- Idiomas: no se especifican idiomas soportados, lo que limita evaluar la calidad de prompts en castellano.
- Origen no oficial: es una reconstruccion de la comunidad, no una publicacion de MiniMax; la fusion de LoRAs a fuerza 1.0 es una decision del autor sin evaluacion publicada.
- Tamano del repo: 99,8 GB en total, lo que exige almacenamiento importante y descarga selectiva de ficheros.

## Enlaces

- Hugging Face: https://huggingface.co/unNyx/minimax-h3-image-atomicunsloth-uncensored-gguf
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Mirror de LoRAs: https://huggingface.co/fdfsde/h3-image-lora-mirror
- Qwen3-VL-32B-Instruct (text encoder base, Apache-2.0): https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- No se han encontrado mas enlaces en la informacion disponibles en esta ficha.
