# WonseokJayJung/ZERA-Vision-LoRA

## Resumen

ZERA-Vision-LoRA es un adaptador LoRA de estilo de marca para el modelo de difusion texto-a-imagen Z-Image-Turbo, desarrollado por el autor independiente WonseokJayJung bajo la etiqueta "Guardian AI". No es un modelo de lenguaje ni un modelo fundacional: es un ajuste fino ligero (rank 16, 151 MB) que se carga sobre Z-Image-Turbo para imponer una estetica concreta —superficies mate de metal oscuro, biseles champan, iluminacion de estudio— activada mediante la palabra clave `zera_style`. Su relevancia es acotada: sirve para generar imagenes coherentes de una identidad visual corporativa concreta en flujos locales, no como modelo generalista.

El adaptador esta pensado para ejecucion en hardware de consumo, incluido Apple Silicon via MPS, y se integra con la libreria `diffusers`, ComfyUI y pipelines de generacion de video con Wan 2.2. La model card documenta inferencia en 9 pasos con `guidance_scale=0.0`, lo que lo situa en la categoria de modelos "destilados" de muy baja latencia.

La licencia es Apache-2.0 y el modelo base tambien es Apache-2.0, lo que facilita su uso comercial, aunque la informacion disponible sobre el proceso de entrenamiento es muy limitada y no se han publicado benchmarks cuantitativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Z-Image-Turbo |
| Parametros totales | No disponible (adaptador de 151 MB, rank 16) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base soporta bfloat16) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`zera-brand-v1-lora.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 entrenado sobre Tongyi-MAI/Z-Image-Turbo, un modelo de difusion texto-a-imagen. Segun la model card, el entrenamiento se realizo con 160 pasos y el adaptador se describe como "dedistilled" (destilado), lo que explica que la inferencia funcione con solo 9 pasos y `guidance_scale=0.0`. El autor menciona el uso de `ostris/zimage_turbo_training_adapter` como utilidad de entrenamiento y de Wan 2.2 TI2V-5B para la generacion de video a partir de las imagenes.

No se detalla la composicion del dataset de entrenamiento, el numero de imagenes, el regimen de learning rate ni si hubo etapas de refinamiento. La informacion sobre la arquitectura interna del modelo base (numero de parametros, tipo de backbone, mecanismo de atencion) no esta incluida en la informacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen con un estilo visual de marca especifico, activado por la palabra clave `zera_style`.
- Estilizacion coherente de motivos industriales y de producto: emblemas, monolitos, interiores arquitectonicos, hardware.
- Inferencia rapida: 9 pasos con `guidance_scale=0.0`, documentada en torno a 6 segundos por imagen en el entorno del autor.
- Integracion con `diffusers` mediante `ZImagePipeline` y `load_lora_weights`, con fusion configurable (`lora_scale=0.85` en los ejemplos).
- Compatibilidad declarada con ComfyUI y con Apple Silicon (dispositivo `mps`).
- Generacion de video derivada mediante Wan 2.2 TI2V-5B (832x480, 24 fps) a partir de las imagenes generadas.
- Soporte de prompts en ingles y coreano.
- No soporta tool calling, agentes, razonamiento multi-paso ni modo "thinking": no es un modelo de lenguaje.

## Casos de uso

- Generacion de material de marca coherente: el adaptador impone una paleta y una estetica consistentes (metal mate, biseles champan) en todos los assets, lo que reduce la variabilidad entre imagenes de una misma campana.
- Prototipado rapido de conceptos de producto: con 9 pasos por imagen se pueden iterar decenas de variantes de un dispositivo o emblema en pocos minutos en una estacion de trabajo local.
- Ilustracion de documentacion tecnica y presentaciones: la estetica industrial encaja en materiales de producto de hardware o software de infraestructura.
- Generacion de keyframes para video: combinado con Wan 2.2 TI2V-5B, permite producir clips cortos a partir de las imagenes estilizadas, util para teasers o demos.
- Flujos locales y privados: al ejecutarse en `diffusers` sobre MPS o GPU local, permite generar material sin enviar prompts a servicios en la nube, relevante para equipos con requisitos de confidencialidad.
- Integracion en ComfyUI para pipelines de diseno: el adaptador se puede encadenar con nodos de upscaling, inpainting o composicion dentro de un grafo de ComfyUI.
- Exploracion de identidad visual: util para estudiar como se comporta una estetica de marca concreta antes de invertir en un modelo entrenado desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas operativas: 9 pasos de inferencia, aproximadamente 6 segundos por imagen, adaptador de 151 MB y rank 16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador en si ocupa 151 MB; el consumo dominante corresponde al modelo base Z-Image-Turbo en bfloat16, cuyo requisito no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible. La model card demuestra ejecucion en Apple Silicon mediante el dispositivo `mps`.
- Cabe en GPU de consumo: previsiblemente si, dado el enfoque "local-ai" y "apple-silicon" declarado por el autor, aunque no se confirma con cifras.
- Opciones de despliegue: `diffusers` (ZImagePipeline + `load_lora_weights`), ComfyUI y, para video, Wan 2.2 TI2V-5B con `diffusers`.
- Latencia y throughput: aproximadamente 6 segundos por imagen a 1280x720 con 9 pasos, segun la model card. El throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZERA-Vision-LoRA | LoRA de estilo sobre Z-Image-Turbo | 151 MB (rank 16) | No aplica | Apache-2.0 | Hugging Face |
| Z-Image-Turbo (base) | Difusion texto-a-imagen | No disponible | No aplica | Apache-2.0 | Hugging Face |
| Wan 2.2 TI2V-5B | Difusion texto/imagen-a-video | 5B (aproximado, segun nombre) | No aplica | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un adaptador de estilo, no un modelo generalista: fuera del dominio visual de la marca (`zera_style`) su valor anadido es limitado.
- La informacion sobre el dataset de entrenamiento es practicamente nula, lo que impide evaluar sesgos aprendidos o riesgo de sobreajuste a un conjunto reducido de imagenes.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar geometrias incoherentes, texto ilegible o artefactos en detalles finos, especialmente con prompts alejados del estilo entrenado.
- Idiomas limitados a coreano e ingles; los prompts en castellano no estan declarados como soportados.
- El rendimiento reportado (6 segundos, 9 pasos) corresponde al entorno del autor y puede no reproducirse en otro hardware.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Z-Image-Turbo antes de un uso comercial a gran escala.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/WonseokJayJung/ZERA-Vision-LoRA
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Adaptador de entrenamiento: https://huggingface.co/ostris/zimage_turbo_training_adapter
- Wan 2.2 TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Modelo relacionado del autor (Connect-C1): https://huggingface.co/WonseokJayJung/Connect-C1-0.8B-v0.1-GGUF
- Modelo relacionado del autor (ZERA 35B): https://huggingface.co/WonseokJayJung/ZERA-35B-GGUF
- Sitio del autor: https://www.ezerai.xyz
