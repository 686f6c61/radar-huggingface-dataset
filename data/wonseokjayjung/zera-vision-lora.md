# WonseokJayJung/ZERA-Vision-LoRA

## Resumen

ZERA-Vision-LoRA es un adaptador LoRA (Low-Rank Adaptation) para generación de imágenes texto-a-imagen, desarrollado por el usuario WonseokJayJung sobre el modelo base Tongyi-MAI/Z-Image-Turbo de Alibaba Tongyi. Su proposito es aplicar un estilo visual de marca propio denominado "zera_style", caracterizado por superficies mate, iluminacion champagne-dorado y geometria biselada industrial, en un unico adaptador de 151 MB activado con un token disparador.

El adaptador se distribuye en formato safetensors compatible con la libreria diffusers y se ha disenado para inferencia local y rapida: la model card reporta generacion en 9 pasos de difusion con un tiempo aproximado de 6,0 segundos, y el ejemplo de codigo emplea el dispositivo MPS de Apple Silicon. Tambien se menciona su uso junto a ComfyUI y, para animacion, con Wan 2.2 TI2V-5B. En el momento de la consulta acumula 2303 descargas y 1 like, lo que indica una traccion moderada dentro de los adaptadores de estilo para Z-Image-Turbo.

Su relevancia radica en que demuestra la aplicacion de un LoRA de bajo rango (rank 16) sobre un modelo turbo destilado para consolidar una identidad visual coherente en produccion, sin necesidad de reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo base de difusion texto-a-imagen (Tongyi-MAI/Z-Image-Turbo) |
| Parametros totales | No disponible (el adaptador ocupa 151 MB en safetensors; el modelo base es Tongyi-MAI/Z-Image-Turbo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada es un prompt de texto; no se especifica longitud maxima) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | zera-sf-1.1 (mencionada como ZERA SF-1.1; uso personal e investigacion gratuito, sin redistribucion comercial) |
| Formato de pesos | Safetensors (pesos LoRA compatibles con diffusers: `zera-brand-v1-lora.safetensors`) |

## Arquitectura y entrenamiento

ZERA-Vision es un LoRA de rank 16 (151 MB) sobre el modelo base Tongyi-MAI/Z-Image-Turbo. El adaptador modifica la representacion visual del modelo base para incorporar un estilo de marca especifico activado mediante el token `zera_style` insertado en el prompt. La model card indica un entrenamiento de 160 pasos con proceso de dedistilacion ("Dedistilled"), aunque no se detallan el dataset, el regimen de optimizacion ni la composicion de imagenes utilizadas.

El adaptador se aplica con un factor de escala de 0,85 y opera con el muestreador del modelo base en 9 pasos de inferencia y `guidance_scale=0.0`, lo que sugiere que hereda el modo turbo/guided-free propio de Z-Image-Turbo. La model card tambien documenta su empleo junto a Wan 2.2 TI2V-5B para generar animacion a 832x480 y 24 fps, aunque no se especifica si el LoRA se reutiliza directamente en el adaptador de video o como referencia de estilo.

## Capacidades

- Generacion de imagenes texto-a-imagen en el estilo de marca `zera_style` sobre el modelo base Tongyi-MAI/Z-Image-Turbo.
- Estilizacion industrial y de producto: emblemas, arquitectura, mobiliario, hardware de escritorio y objetos de lujo minimalista con superficies mate y acentos dorados biselados.
- Inferencia rapida: 9 pasos de difusion por imagen, con tiempo reportado de 6,0 segundos en el ejemplo de la model card.
- Compatibilidad con diffusers: carga mediante `ZImagePipeline` y `load_lora_weights` con `fuse_lora`.
- Soporte de ComfyUI (etiqueta de la model card) y flujo en Apple Silicon (MPS).
- Extension a generacion de video con Wan 2.2 TI2V-5B, segun los ejemplos de la model card (832x480, 24 fps).
- Idiomas de prompt: coreano e ingles.

## Casos de uso

- Identidad visual de marca: usar el LoRA con el token `zera_style` para generar banners, emblemas y piezas graficas coherentes con una paleta mate y dorada, manteniendo la misma estetica entre campanas.
- Render de producto y hardware: generar fotografias de concepto de dispositivos (cubos, monolitos, articulos mecanicos) antes de fabricar prototipos, gracias a la respuesta del adaptador a descripciones de materiales como aluminio anodizado o titanio mate.
- Prototipado de interiorismo y arquitectura: producir visualizaciones de studios y espacios de comando con iluminacion cinematografica en 1280x720 y 9 pasos, utiles para presentaciones de concepto.
- Automatizacion en pipeline de diseno: integrar el LoRA en scripts con diffusers para generar lotes de imagenes de marca desde plantillas de prompt, con inferencia de ~6 s por imagen.
- Demostraciones en ComfyUI: construir grafos reutilizables que combinen Z-Image-Turbo con ZERA-Vision para que disenadores no tecnicos generen variaciones del estilo de marca.
- Generacion de assets para animacion: emplear las imagenes de estilo como fotogramas clave o referencias visuales para clips con Wan 2.2 TI2V-5B en 832x480 y 24 fps.
- Flujos locales en Apple Silicon: ejecutar el adaptador en MPS de Mac para talleres o equipos aislados sin conexion, aprovechando que el adaptador pesa solo 151 MB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas operativas: rank 16, 151 MB de pesos, 160 pasos de entrenamiento con dedistilacion, escala 0,85, 9 pasos de inferencia y 6,0 segundos por imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador en si ocupa 151 MB; el requisito dominante lo marca el modelo base Tongyi-MAI/Z-Image-Turbo, cuyo consumo no se detalla.
- GPU recomendadas: no disponible. La model card muestra un ejemplo en `torch_dtype=torch.bfloat16` sobre `mps`, lo que implica compatibilidad con Apple Silicon; no indica GPUs NVIDIA ni versiones CUDA.
- Encaje en GPU de consumo: no disponible, ligado al consumo del modelo base.
- Opciones de despliegue: diffusers (`ZImagePipeline` + `load_lora_weights`), ComfyUI y flujo local en Apple Silicon con MPS.
- Latencia y throughput: 9 pasos de difusion en aproximadamente 6,0 segundos por imagen de 1280x720, segun la model card. No se detalla hardware de referencia, por lo que la cifra debe tratarse como orientativa.
- Generacion de video: Wan 2.2 TI2V-5B en 832x480 y 24 fps, sin metricas de tiempo publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de fichas de modelos comparables en la informacion proporcionada, por lo que no se puede realizar una comparativa cuantitativa fiable. La unica referencia interna es el propio modelo base sin adaptador, con el que la model card compara visualmente (columna "Base (No LoRA)" frente a "+ ZERA-Vision (0.85)").

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZERA-Vision-LoRA | LoRA sobre difusion texto-a-imagen | No disponible (151 MB de adaptador) | No disponible | zera-sf-1.1 (personal e investigacion; sin uso comercial ni redistribucion) | Hugging Face, 2303 descargas |
| Tongyi-MAI/Z-Image-Turbo | Modelo base de difusion | No disponible | No disponible | No disponible en la informacion | Hugging Face (modelo base) |
| Alternativas de LoRA de estilo para difusion | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la licencia zera-sf-1.1 permite uso personal y de investigacion gratuito, pero prohibe expresamente el uso comercial y la redistribucion. Cualquier despliegue en producto o servicio requiere permiso del autor.
- Ambito estilistico acotado: el adaptador esta entrenado para un unico estilo de marca y depende del token `zera_style`; su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion visual: como todo modelo de difusion texto-a-imagen, puede producir geometrias imposibles, textos deformados o detalles inconsistentes; la model card sugiere incluir "zero text" en prompts para evitar artefactos de texto.
- Idiomas: solo se declaran coreano e ingles; el comportamiento con prompts en otros idiomas no esta verificado.
- Dependencia del modelo base: la calidad y los requisitos de hardware dependen por completo de Tongyi-MAI/Z-Image-Turbo, cuyas especificaciones no se detallan en la ficha.
- Reproducibilidad: no se documentan semillas, composicion del dataset de entrenamiento ni criterios de evaluacion cualitativa, mas alla de las imagenes de ejemplo.
- Cifra de rendimiento sin contexto de hardware: los 6,0 segundos por imagen en 9 pasos no indican la GPU o chip empleados, por lo que no deben extrapolarse a otros equipos.
- Uso de video con Wan 2.2: la model card menciona resultados con Wan 2.2 TI2V-5B, pero no especifica el procedimiento exacto ni si el LoRA se aplica directamente en el modelo de video.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WonseokJayJung/ZERA-Vision-LoRA
- Modelo base Tongyi-MAI/Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Modelo relacionado Connect-C1-0.8B-v0.1-GGUF: https://huggingface.co/WonseokJayJung/Connect-C1-0.8B-v0.1-GGUF
- Modelo relacionado ZERA v2 (35B, GGUF): https://huggingface.co/WonseokJayJung/ZERA-35B-GGUF
- Sitio del proyecto: https://www.ezerai.xyz
- Licencia y avisos incluidos en el repositorio: `LICENSE`, `NOTICE`, `SHA256SUMS.txt`
- Muestras incluidas en el repositorio: `samples/01-baseline.png`, `samples/02-zera-hero.png`, `samples/03-zera-studio.png`, `samples/04-zera-monolith.png`, `samples/05-zera-device.png`, `samples/zera-motion-loop.gif`, `samples/zera-motion-hero.mp4`
