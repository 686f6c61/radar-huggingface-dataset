# ZhengYue2026/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es un conjunto de pesos cuantizados del transformer de un modelo de generacion y edicion de imagenes derivado de Qwen/Qwen-Image-2.1, publicado por el usuario ZhengYue2026 bajo la marca ChatR Labs. El modelo base es un difusor de Qwen (familia Qwen-Image) al que se le ha fusionado un adaptador LoRA de rango 128, denominado Omni, con fuerza 1.0, y que posteriormente se ha cuantizado en multiples formatos (GGUF, FP8, INT8, NVFP4, NF4) para su uso en ComfyUI y Diffusers. La variante "uncensored" implica que el adaptador se ha entrenado para reducir los filtros de contenido del modelo original.

El repositorio no incluye el text encoder, el processor ni el VAE: solo distribuye los pesos del transformer cuantizados, por lo que es obligatorio combinar estos archivos con los componentes del repositorio base Qwen/Qwen-Image-2.1. El modelo soporta tanto text-to-image como edicion de imagenes, y se acompania de LoRAs Turbo de 8 y 4 pasos (CFG 1.0) que aceleran la generacion entre 6 y 7 veces respecto a la configuracion estandar de 35 pasos con CFG 5.0.

Su relevancia actual reside en que ofrece una via de despliegue de bajo consumo de VRAM (hasta 3,67 GB en NF4 y 4,20 GB en Q4_0) para un modelo de generacion de imagenes de ~7.100 millones de parametros, con workflows listos para ComfyUI y codigo de evaluacion abierto. No obstante, la licencia qwen-research restringe el uso comercial y el caracter "uncensored" plantea riesgos legales y de contenido que deben evaluarse antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (familia Qwen-Image) con adaptador LoRA de rango 128 fusionado; arquitectura exacta no disponible |
| Parametros totales | 7.115.124.736 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), FP8 E4M3, INT8 ConvRot, NVFP4, FP8 (torchao), NF4 (bitsandbytes), INT8 (bitsandbytes), BF16 |
| Idiomas soportados | no disponible (los prompts se procesan via el text encoder del modelo base) |
| Licencia | qwen-research (etiqueta "other" en el Hub) |
| Formato de pesos | safetensors y GGUF |
| Tamano del repositorio | 93,2 GB |
| Pipeline | text-to-image (con soporte de image-editing) |
| Libreria | diffusers |
| Modelo base | Qwen/Qwen-Image-2.1 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del difusor Qwen-Image-2.1, un transformer de difusion para generacion de imagenes. Sobre ese modelo base se ha entrenado un adaptador LoRA de rango 128 (denominado Omni) que se fusiona con fuerza 1.0 antes de cuantizar. El resultado son unicamente los pesos del transformer; el text encoder, el processor y el VAE deben tomarse del repositorio Qwen/Qwen-Image-2.1. El autor publica resultados de evaluacion para los pasos de entrenamiento 32.000 y 90.000, lo que indica un entrenamiento por etapas con al menos 90.000 pasos, aunque no se detalla el numero de tokens, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO.

La innovacion principal del repositorio no es arquitectonica sino de despliegue: ofrece un abanico amplio de cuantizaciones (desde BF16 de 14,23 GB hasta NF4 de 3,67 GB) con layouts especificos para ComfyUI (265 tensores) y Diffusers (297 tensores), ademas de LoRAs Turbo de 8 pasos y 4 pasos con CFG 1.0 que reducen el coste de inferencia de 35 pasos con CFG 5.0 a 8 o 4 pasos, con una aceleracion declarada de 6 a 7 veces. El autor tambien publica codigo de evaluacion y un estandar de benchmark en github.com/chatrlabs/omni-eval.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con el pipeline de difusion de Qwen-Image-2.1.
- Edicion de imagenes (image-editing), incluyendo edicion guiada por instrucciones segun los benchmarks GEdit-Bench mencionados por el autor.
- Generacion en pocos pasos mediante LoRAs Turbo: 8 pasos con CFG 1.0 y 4 pasos con CFG 1.0, frente a los 35 pasos con CFG 5.0 del modo estandar.
- Variante "uncensored": el adaptador Omni se ha entrenado para reducir los filtros de contenido del modelo base.
- Compatibilidad con ComfyUI (workflows incluidos para Turbo de 8 pasos, 35 pasos text-to-image y edicion) y con Diffusers.
- Soporte de cuantizacion multiple para ajustar el equilibrio calidad/VRAM: GGUF de BF16 a Q4_0, FP8, INT8 ConvRot, NVFP4, NF4 e INT8 bitsandbytes.
- Evaluacion de identidad y de edicion mediante el codigo abierto omni-eval.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de audio; el modelo es exclusivamente de imagen.

## Casos de uso

- Generacion de ilustraciones y concept art en local: con la cuantizacion Q4_K_M (4,47 GB) o NF4 (3,67 GB) el transformer cabe en GPUs de consumo de 8-12 GB, permitiendo generar imagenes en equipos sin acceso a la nube y con el LoRA Turbo de 8 pasos para reducir el tiempo por imagen.
- Edicion de imagenes por instrucciones en flujos de diseno: el modelo soporta image-editing y el autor publica resultados en GEdit-Bench, por lo que puede integrarse en pipelines de retoque (cambio de fondo, estilo, objetos) usando los workflows de ComfyUI incluidos.
- Prototipado rapido de assets para videojuegos o publicidad: la combinacion de text-to-image con el LoRA Turbo de 4 pasos (671 MB, FP32) permite iterar decenas de variaciones en pocos minutos sobre una RTX 4090, antes de seleccionar las candidatas para render final en BF16.
- Investigacion sobre cuantizacion de difusores: el repositorio ofrece el mismo modelo en 12 formatos distintos (GGUF Q4_0 a BF16, FP8, INT8 ConvRot, NVFP4, NF4, INT8 bitsandbytes), lo que permite comparar calidad percibida y metricas objetivas entre esquemas de cuantizacion con el codigo omni-eval.
- Despliegue en entornos con VRAM limitada: la version NVFP4 (4,20 GB) o Q4_0 (4,20 GB) habilita inferencia en GPUs de 6-8 GB, aunque el autor advierte de una menor calidad en NVFP4; es adecuada para demos o generacion de baja resolucion.
- Generacion de contenido sin filtros en contextos creativos controlados: la variante "uncensored" esta pensada para autores que necesitan evitar los rechazos del modelo base en temas artisticos sensibles, siempre que el uso cumpla la licencia qwen-research y la legislacion aplicable.
- Reproduccion de benchmarks de generacion y edicion: el estandar publico en github.com/chatrlabs/omni-eval/STANDARD.md permite ejecutar los mismos jueces sobre prompts propios y comparar con la leaderboard del autor.

## Benchmarks y rendimiento

El autor menciona resultados publicados para los pasos de entrenamiento 32.000 y 90.000, una leaderboard comparativa con otros modelos abiertos que hacen text-to-image e image-editing, y puntuaciones en General SFW, GEdit-Bench e identidad. Sin embargo, en la informacion proporcionada no se incluyen las cifras concretas de esos benchmarks.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el transformer (sin contar text encoder, VAE ni overhead de runtime): BF16 14,23 GB; FP8/INT8 7,12-7,26 GB; GGUF Q8_0 7,69 GB; Q6_K 6,00 GB; Q5_K_M 5,21 GB; Q4_K_M 4,47 GB; Q4_0 y NVFP4 4,20 GB; NF4 3,67 GB. A esto hay que sumar la VRAM del text encoder y del VAE del modelo base Qwen/Qwen-Image-2.1, no cuantizados en este repositorio.
- GPU recomendadas: para BF16, A100 40/80 GB o H100; para FP8/INT8, RTX 4090 (24 GB) o L40S; para Q4_K_M y Q4_0, RTX 4070 Ti/4080 (12-16 GB); para NF4 y NVFP4, GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Cabe en GPU de consumo: si, en todas las cuantizaciones de 4 bits (Q4_0, Q4_K_M, NF4, NVFP4) y en Q5_K_M/Q6_K con GPUs de 12 GB o mas, siempre que el text encoder y el VAE se carguen en RAM o se descarguen entre etapas.
- Opciones de despliegue: ComfyUI (GGUF, FP8 E4M3, INT8 ConvRot, NVFP4 y BF16 con workflow especifico); Diffusers (GGUF, FP8 torchao, NF4 bitsandbytes, INT8 bitsandbytes y BF16). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un difusor de imagen.
- Latencia y throughput: el autor declara que el LoRA Turbo de 8 pasos con CFG 1.0 es aproximadamente 6-7 veces mas rapido que 35 pasos con CFG 5.0; no se proporcionan tiempos absolutos por imagen ni throughput en imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7.115.124.736 | no disponible | Leaderboard propio del autor; cifras no disponibles | qwen-research | Hugging Face, ComfyUI, Diffusers |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | Referencia del modelo derivado; cifras no disponibles | qwen-research (segun el derivado) | Hugging Face |
| Otros modelos abiertos de text-to-image + editing de la leaderboard del autor | no disponible | no disponible | Comparados en LEADERBOARD.md; cifras no disponibles | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas; la unica referencia es la leaderboard publicada por el autor en el repositorio, cuyos valores no se incluyen aqui.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial. Cualquier despliegue en producto o servicio requiere revisar los terminos de la licencia del modelo base Qwen/Qwen-Image-2.1 y obtener autorizacion si corresponde.
- Variante "uncensored": el adaptador Omni reduce los filtros de contenido, lo que puede producir imagenes no aptas para todos los publicos y exponer al operador a responsabilidades legales segun la jurisdiccion. No es adecuada para entornos infantiles ni para servicios publicos sin moderacion adicional.
- El repositorio no incluye text encoder, processor ni VAE: es imprescindible descargarlos del modelo base y emparejarlos correctamente; una version incompatible del text encoder degrada la calidad o rompe la generacion.
- Calidad desigual entre cuantizaciones: el autor advierte explicitamente de menor calidad en NVFP4 y de que INT8 bitsandbytes solo es valido para edicion de imagenes, no para text-to-image.
- Riesgo de alucinacion visual y sesgos: como todo difusor entrenado con datos web, puede reproducir estereotipos de genero, etnia o profesion y generar atributos inexistentes en prompts ambiguos; no se documentan mitigaciones.
- Idiomas: no se especifican los idiomas soportados por el text encoder; los prompts en castellano pueden requerir el text encoder multilingue del modelo base, cuyo comportamiento no esta documentado en esta ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion independiente de los resultados declarados.
- Los benchmarks citados (General SFW, GEdit-Bench, identidad) son disenados y ejecutados por el propio autor; deben interpretarse con cautela hasta que exista replicacion externa.
- El modelo es de diciembre de 2026 y su model card menciona actualizaciones frecuentes; conviene fijar una version concreta de los archivos y verificar SHA256SUMS antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZhengYue2026/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Codigo de evaluacion: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- Playground del autor: https://thechatr.ai/playground
- Sitio del autor: https://thechatr.ai
