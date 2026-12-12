# nikhilkhaneja/sd15-naruto-lora-run2

## Resumen

sd15-naruto-lora-run2 es un adaptador LoRA de rango 16 entrenado sobre Stable Diffusion 1.5 para generar imagenes con el estilo visual del anime Naruto. Lo desarrolla nikhilkhaneja en el contexto de la asignatura DATA 266 Lab 2 (equipo 42), y esta marcado por el autor como la ejecucion final seleccionada entre varias. El repositorio ocupa aproximadamente 0,1 GB y contiene unicamente los pesos del adaptador, no el modelo base completo.

El modelo resuelve un problema de personalizacion estilistica: adaptar un modelo text-to-image generico a un dominio visual concreto (personajes y estetica de Naruto) con un coste de entrenamiento minimo. Segun la model card, el entrenamiento completo consumio 0,362 GPU-horas en una RTX 4090 con un pico de 4,15 GB de VRAM, lo que lo situa en la categoria de fine-tunes asequibles para investigacion y docencia.

Su relevancia es fundamentalmente academica y experimental: demuestra que un LoRA de 3,19 millones de parametros entrenables sobre 1.098 imagenes puede reducir el KID de 0,118 a 0,023 en prompts del dominio. No es un modelo de produccion ni un modelo de lenguaje: es un adaptador de difusion para generacion de imagenes 512x512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion 1.5 (UNet de difusion latente, transformer convolucional) |
| Parametros totales | no disponible (adaptador de 3.188.736 parametros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; prompts de texto, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; al ser LoRA fp16 se puede combinar con el base en fp16/fp32) |
| Idiomas soportados | no disponible (los prompts dependen del codificador de texto CLIP de SD 1.5, predominantemente ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | no disponible en la informacion proporcionada (repositorio de 0,1 GB; tipicamente safetensors o binarios de LoRA, no confirmado) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 sobre Stable Diffusion 1.5, un modelo de difusion latente con un UNet y un codificador de texto CLIP. El entrenamiento se realizo a resolucion 512x512 sobre el dataset lambdalabs/naruto-blip-captions, con 1.098 imagenes de entrenamiento y 123 de test tras eliminar 0 corruptas y 0 duplicadas, con un split 90/10 y semilla 266. Se usaron 1.200 pasos, batch efectivo de 4 (batch 1 con acumulacion de gradientes 4), learning rate constante de 0,0001, precision mixta fp16 y gradient checkpointing.

No se documenta el numero total de tokens de texto ni la composicion detallada del dataset mas alla de las captions BLIP genericas. No consta RLHF ni DPO, algo esperable en un fine-tune de difusion. La innovacion tecnica destacable es la eficiencia: 0,362 GPU-horas y 4,15 GB de pico de memoria en una RTX 4090 para obtener una mejora sustancial de fidelidad al dominio (KID 0,023 frente a 0,118 del base).

## Capacidades

- Generacion de imagenes text-to-image a 512x512 en el estilo visual de Naruto.
- Personalizacion estilistica: reproduce personajes y estetica del anime a partir de prompts en lenguaje natural.
- Mejora de fidelidad al dominio: KID de 0,023 frente a 0,118 del SD 1.5 base en prompts in-domain.
- Mantiene cierta diversidad entre semillas: LPIPS de 0,661 entre las semillas 0 y 1.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; hereda el comportamiento del codificador CLIP de SD 1.5.
- Capacidades especiales: no dispone de modo thinking, vision ni audio; es exclusivamente generativo de imagen.

## Casos de uso

- Investigacion academica sobre fine-tuning eficiente: sirve como referencia reproducible de un LoRA de rango 16 con hiperparametros y metricas documentados, util para comparar tecnicas de adaptacion en cursos y laboratorios.
- Generacion de arte conceptual de fan art: permite crear ilustraciones de personajes con estetica Naruto para prototipos no comerciales, con prompts in-domain y 30 pasos de muestreo a guidance 7.5.
- Experimentos de evaluacion de modelos generativos: su tabla de KID, CLIP score y LPIPS con semillas fijas facilita estudiar la relacion entre fidelidad y diversidad en adaptadores pequenos.
- Docencia en difusion: el bajo coste (0,362 GPU-horas, 4,15 GB de pico) permite que estudiantes reproduzcan el entrenamiento completo en una unica GPU consumer.
- Pruebas de composicion de prompts: los 5 prompts composicionales del conjunto de evaluacion sirven para analizar como un LoRA de dominio estrecho degrada o mantiene la capacidad composicional del modelo base.
- Generacion de assets para prototipos de videojuegos o narrativa visual: util en fases tempranas de diseño donde se necesita volumen de variaciones estilisticas rapidas y sin requisitos de produccion.

## Benchmarks y rendimiento

Evaluacion con 20 prompts fijos (10 in-domain, 5 out-of-domain, 5 composicionales), semillas 0 y 1, 30 pasos y guidance 7.5.

| Metrica | SD 1.5 base | Este LoRA |
|---|---|---|
| KID vs imagenes de test, prompts in-domain (menor es mejor) | 0,118 | 0,023 |
| CLIP score, prompt vs imagen | 0,312 | 0,304 |
| LPIPS entre las dos semillas (diversidad) | 0,686 | 0,661 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es ligero (3,19 M de parametros entrenables); el consumo dominante es el del SD 1.5 base, tipicamente entre 4 y 8 GB en fp16 segun resolucion y pipeline.
- GPU recomendadas: NVIDIA RTX 4090 (usada en el entrenamiento), A100 o H100 para lotes mayores; cualquier GPU con al menos 6-8 GB de VRAM para inferencia a 512x512.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060 y superiores, siempre que se cargue el base en fp16.
- Opciones de despliegue: Diffusers (carga del LoRA sobre el pipeline de SD 1.5), Automatic1111/Forge, ComfyUI; no aplica vLLM, llama.cpp ni Ollama por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo reporta tiempos de entrenamiento (0,362 GPU-horas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sd15-naruto-lora-run2 | 3,19 M entrenables (LoRA r16) | 512x512 | KID 0,023 in-domain | creativeml-openrail-m | Hugging Face, 0 descargas |
| Stable Diffusion 1.5 base | ~860 M (UNet) | 512x512 | KID 0,118 in-domain | creativeml-openrail-m | Ampliamente disponible |
| Otros LoRA de estilo anime sobre SD 1.5 | no disponible | 512x512 | no disponible | variable | no disponible |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con aproximadamente 1.100 imagenes de un unico estilo anime: los prompts fuera de dominio derivan hacia ese estilo o se ignoran parcialmente.
- Las captions BLIP del dataset son genericas, lo que limita el control fino sobre atributos concretos.
- El KID calculado sobre 20 imagenes es ruidoso; las cifras deben interpretarse como indicativas, no como conclusiones robustas.
- Riesgo de memorizacion: en 10 generaciones in-domain, los 3 pares mas cercanos a imagenes de entrenamiento por similitud CLIP puntuaron 0,90-0,92, lo que sugiere cierta reproduccion de contenido del dataset.
- Naruto es una obra con derechos de autor: el dataset y el adaptador son solo para investigacion y educacion no comercial, aunque la licencia del repositorio sea creativeml-openrail-m.
- Las imagenes se generaron con el safety checker de Stable Diffusion activado; no se garantiza un filtrado equivalente en todos los pipelines de terceros.
- No hay documentacion sobre sesgos, idiomas soportados ni comportamiento en produccion; no se recomienda su uso comercial ni en sistemas criticos.

## Enlaces

- Hugging Face: https://huggingface.co/nikhilkhaneja/sd15-naruto-lora-run2
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset: https://huggingface.co/datasets/lambdalabs/naruto-blip-captions
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
