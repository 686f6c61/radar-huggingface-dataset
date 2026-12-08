# sanabada/data266-team26-p2-naruto-run2-dora-r16

## Resumen

El modelo `sanabada/data266-team26-p2-naruto-run2-dora-r16` es un adaptador LoRA en variante DoRA (Weight-Decomposed Low-Rank Adaptation) entrenado sobre Stable Diffusion 1.5 para la generacion de imagenes en estilo anime inspirado en la franquicia Naruto. Lo desarrolla el usuario sanabada en el contexto del laboratorio DATA 266 (equipo 26, segunda ejecucion), y se distribuye como pesos de adaptador que se cargan sobre el modelo base mediante la libreria diffusers.

El adaptador modifica unicamente las proyecciones de atencion del UNet (`to_k`, `to_q`, `to_v`, `to_out.0`) con rango 16 y alpha 16, lo que supone 3.288.576 parametros entrenables, apenas el 0,381% del UNet. Se entreno sobre el dataset `lambdalabs/naruto-blip-captions` (1221 imagenes, 1099 de entrenamiento y 122 de validacion) durante 3000 pasos con batch 4, equivalentes a 10,92 epocas, en una sola Tesla T4 con un consumo maximo de 3,31 GiB.

Su relevancia es acotada y de caracter academico: sirve como ejemplo reproducible de ajuste fino con DoRA sobre difusion, con metricas de validacion publicadas (KID in-domain de 0,0053 frente a 0,1117 del modelo base) y un conjunto de limitaciones declaradas explicitamente por el autor. No es un modelo de proposito general ni esta pensado para produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA en variante DoRA sobre UNet de Stable Diffusion 1.5 (adaptadores en atencion) |
| Parametros totales | 3.288.576 parametros entrenables (0,381% del UNet); el modelo base SD 1.5 no se incluye en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion texto-a-imagen; no aplica ventana de contexto de tokens en el sentido de los LLM) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en fp16; el modelo base admite fp16 y fp32) |
| Idiomas soportados | no disponible (los prompts de entrenamiento son captions BLIP en ingles) |
| Licencia | CreativeML OpenRAIL-M (heredada de SD 1.5); uso declarado solo para investigacion academica no comercial |
| Formato de pesos | safetensors de diffusers (carpeta `step_1000`), cargables con `load_lora_weights` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Stable Diffusion 1.5 (revision `451f4fe161`) e inyecta matrices de bajo rango unicamente en las proyecciones de atencion del UNet (`to_k`, `to_q`, `to_v`, `to_out.0`). Emplea DoRA con rango 16 y alpha 16, que descompone el peso en magnitud y direccion para estabilizar el ajuste fino con pocos parametros. No se entrena el VAE ni el text encoder; solo el UNet.

El entrenamiento uso el dataset `lambdalabs/naruto-blip-captions`: 1221 imagenes, sin corruptas ni duplicadas, divididas en 1099 de entrenamiento y 122 de test (90/10, semilla 266), recortadas al centro a 512x512 y con captions BLIP como prompts. Se realizaron 3000 pasos con batch 4 (10,92 epocas), dropout de caption del 10% (sustitucion por prompt vacio), optimizador AdamW con lr 0,0001, scheduler coseno, 100 pasos de warm-up, Min-SNR con gamma 5,0 y precision fp16. El coste fue de 1,225 GPU-horas en una Tesla T4 con pico de 3,31 GiB. El checkpoint seleccionado fue el paso 1000 con fuerza 1,0, elegido por puntuacion de estilo en validacion (0,762 con CLIP de validacion 25,78, dentro del margen de 1,5 respecto al base 25,87).

## Capacidades

- Generacion de imagenes texto-a-imagen en estilo anime inspirado en Naruto, a partir de prompts descriptivos en ingles.
- Transferencia de estilo: reproduce paleta, trazos y estetica de la franquicia incluso con prompts genericos.
- Composicion de escenas con el modelo base SD 1.5 (personajes, objetos, fondos) modulada por el adaptador.
- Ajuste de intensidad del adaptador mediante `set_adapters` con pesos entre 0 y 1 (el autor valida 1,0).
- Compatibilidad con prompt negativo (el ejemplo oficial usa `nsfw, nudity, naked`).
- Integracion con el ecosistema diffusers: carga con `load_lora_weights` sobre el pipeline `StableDiffusionPipeline`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada.

## Casos de uso

- Investigacion academica sobre ajuste fino eficiente: sirve como referencia reproducible de DoRA con rango 16 sobre difusion, con hiperparametros y metricas documentados, para comparar con LoRA clasico.
- Generacion de ilustraciones de fan art en estilo Naruto: el adaptador reproduce la estetica de la franquicia con prompts descriptivos, util en entornos de prototipado creativo no comercial.
- Pruebas de pipelines de texto-a-imagen en diffusers: permite validar la carga de adaptadores, el cambio de pesos con `set_adapters` y la integracion con DPM-Solver++ a 30 pasos y CFG 7,5.
- Docencia y demos de fine-tuning: el bajo coste (1,225 GPU-horas en T4) y el tamano reducido (0,9 GB de repo) lo hacen adecuado para talleres y laboratorios.
- Experimentos de transferencia de estilo: util para estudiar como un adaptador de 3,3 M de parametros desplaza la distribucion de salida del modelo base y afecta al KID.
- Evaluacion de metricas de generacion: sirve para reproducir comparativas de KID, CLIP score y LPIPS frente a SD 1.5 en un dominio acotado.
- Base para experimentos de composicion: aunque limitado, permite analizar fallos en prompts de color, conteo y posicion y disenar mejoras posteriores.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 20 prompts fijos y semillas 0 y 1, con DPM-Solver++ a 30 pasos y CFG 7,5:

| Metrica | Adaptador (paso 1000, fuerza 1,0) | SD 1.5 base |
|---|---|---|
| KID in-domain | 0,0053 ± 0,0041 | 0,1117 |
| CLIP score | 25,32 | 25,28 |
| LPIPS diversity | 0,751 | 0,751 |
| Style score (validacion) | 0,762 | no disponible |
| CLIP validacion | 25,78 | 25,87 |

El autor advierte que el KID calculado sobre 20 imagenes es ruidoso y que la evaluacion humana se detalla en el informe del laboratorio, no incluido en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un coste despreciable; el grueso corresponde a SD 1.5 en fp16, aproximadamente 4-6 GB en resolucion 512x512.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; el entrenamiento se realizo en una Tesla T4 con pico de 3,31 GiB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien en GPUs con 8 GB o mas.
- Opciones de despliegue: diffusers con `StableDiffusionPipeline` y `load_lora_weights`; tambien es convertible a otros runners compatibles con LoRA de SD 1.5 (por ejemplo, interfaces basadas en diffusers). No se documenta soporte nativo en llama.cpp, Ollama ni vLLM, que no aplican a difusion.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo reporta el coste de entrenamiento (1,225 GPU-horas en T4).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (DoRA r16) | Adaptador DoRA sobre SD 1.5 | 3,29 M entrenables | 512x512 | KID 0,0053; CLIP 25,32 | CreativeML OpenRAIL-M (uso academico no comercial) | Hugging Face, 50 descargas |
| LoRA equivalente sobre SD 1.5 | Adaptador LoRA | no disponible | 512x512 | no disponible | CreativeML OpenRAIL-M | no disponible |
| Stable Diffusion 1.5 base | Modelo de difusion completo | ~860 M (UNet) | 512x512 | KID 0,1117; CLIP 25,28 | CreativeML OpenRAIL-M | Hugging Face, ampliamente disponible |
| Stable Diffusion XL | Modelo de difusion completo | ~2,6 B (UNet) | 1024x1024 | no disponible en esta ficha | CreativeML OpenRAIL++-M | Hugging Face |

No se dispone de comparativas publicadas frente a otros adaptadores de estilo anime en la informacion proporcionada.

## Limitaciones y advertencias

- Aprende el estilo de una unica franquicia a partir de unas 1099 imagenes con captions automaticos; los personajes no pueden solicitarse por nombre porque los captions son genericos.
- Deriva hacia el estilo anime con prompts fuera de dominio, lo que reduce el control sobre la composicion.
- Los prompts composicionales (colores, conteos, posiciones) suelen fallar.
- El KID medido sobre 20 imagenes es ruidoso y no debe interpretarse como una evaluacion robusta.
- Las imagenes de entrenamiento representan personajes con derechos de autor, por lo que el autor restringe el uso a investigacion academica no comercial.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso; conviene revisar sus clausulas antes de cualquier despliegue.
- Riesgo de sesgos heredados de SD 1.5 y del dataset de captions BLIP; no se documenta mitigacion.
- Riesgo de alucinacion visual: el adaptador puede generar detalles incoherentes o anatomia incorrecta, como el modelo base.
- Debe mantenerse activo el safety checker de SD y no usarse para imitar o representar a personas reales.
- No soporta instrucciones complejas ni razonamiento; solo responde a prompts descriptivos en ingles.
- El repo no incluye el modelo base; es necesario descargar SD 1.5 por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanabada/data266-team26-p2-naruto-run2-dora-r16
- Modelo base Stable Diffusion 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/lambdalabs/naruto-blip-captions
- Libreria diffusers: https://github.com/huggingface/diffusers
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
