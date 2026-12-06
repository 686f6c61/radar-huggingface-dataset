# sunnyJane/data266-lab2-naruto-run2-lora-r32

## Resumen

`sunnyJane/data266-lab2-naruto-run2-lora-r32` es un adaptador LoRA de rango 32 entrenado sobre Stable Diffusion 1.5 para generar imagenes con el estilo visual de la serie Naruto. Lo publica el usuario sunnyJane como entregable del curso DATA 266 (Lab 2), y no es un modelo fundacional sino un ajuste fino ligero: solo 6.377.472 parametros entrenables sobre el UNet de SD 1.5, con un repositorio de 0,1 GB.

El problema que aborda es la especializacion estilistica de un modelo text-to-image generico: el LoRA desplaza la distribucion de salida hacia el estilo anime/Naruto a costa de la fidelidad al prompt. Segun la model card, evaluadores humanos prefirieron su estilo frente al modelo base en el 78,7 % de las valoraciones, pero solo el 38,7 % prefirio su ajuste al prompt, con una caida de unos 1,5 puntos en CLIP score.

Es relevante como ejemplo reproducible de fine-tuning eficiente (1,004 GPU-horas en una Tesla T4, pico de 4,39 GB) y como caso de estudio de los compromisos entre estilo y adherencia al texto. No esta pensado para produccion: su licencia y el dataset de entrenamiento lo restringen a uso academico no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre UNet de Stable Diffusion 1.5; difusion latente text-to-image |
| Parametros totales | No disponible (adaptador de 6.377.472 parametros entrenables; el modelo base SD 1.5 ronda los 860 M en el UNet) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el prompt de texto se trunca a la ventana del text encoder CLIP de SD 1.5, 77 tokens) |
| Tipos de cuantizacion | No disponible en la model card; el entrenamiento uso fp16 y Adam de 8 bits |
| Idiomas soportados | No disponible (los prompts de entrenamiento son captions BLIP en ingles) |
| Licencia | CreativeML OpenRAIL-M (heredada de SD 1.5), con restricciones de uso |
| Formato de pesos | Pesos de adaptador compatibles con `diffusers` (formato exacto no especificado en la model card) |
| Rango LoRA | 32 |
| Modelo base | stable-diffusion-v1-5/stable-diffusion-v1-5 |
| Tamano del repositorio | 0,1 GB |
| Resolucion de entrenamiento | 512x512 |

## Arquitectura y entrenamiento

El adaptador se inyecta en el UNet de Stable Diffusion 1.5 mediante LoRA de rango 32, que congela los pesos originales y aprende matrices de baja descomposicion. El entrenamiento uso 2000 pasos, batch de 4, learning rate 1e-4 con schedule coseno, precision fp16 y optimizador Adam de 8 bits, sobre una unica Tesla T4 durante 1,004 GPU-horas con un pico de memoria de 4,39 GB.

Los datos son `lambdalabs/naruto-blip-captions`, divididos 90/10 con semilla 266: 1098 imagenes de entrenamiento a 512x512. Las captions son generadas por BLIP y son cortas y genericas (8,9 palabras de media), y la mayoria de las imagenes son retratos de personajes en primer plano. Esta composicion explica tanto la fuerza del estilo aprendido como la debilidad en escenas complejas y detalles finos. No se documenta uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion text-to-image de imagenes de personajes en estilo Naruto/anime a partir de prompts en ingles.
- Transferencia de estilo marcada: los evaluadores humanos prefirieron el estilo del LoRA frente al base en el 78,7 % de las valoraciones.
- Diversidad de salida medida: LPIPS de 0,8106 sobre 20 prompts fijos con semillas 0 y 1.
- Compatible con el pipeline `text-to-image` de `diffusers` y combinable con el ecosistema de SD 1.5 (samplers, schedulers, ControlNet, etc., segun compatibilidad estandar del adaptador).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking: es un modelo puramente generativo de imagenes.
- Capacidad multilingue: no disponible; los prompts de entrenamiento estan en ingles.

## Casos de uso

- Docencia y practicas de fine-tuning: sirve como referencia reproducible de un pipeline LoRA completo (dataset publico, hiperparametros, metricas KID/CLIP/LPIPS) para cursos de generacion de imagenes.
- Generacion de retratos de personajes anime para prototipos: al haber sido entrenado con primeros planos, es adecuado para avatares y fichas de personaje de estilo Naruto en entornos academicos.
- Experimentos de compromiso estilo vs. adherencia: util para estudiar como el fine-tuning estilistico degrada el CLIP score y la fidelidad a detalles de prompt.
- Pruebas de evaluacion humana: su model card aporta un protocolo de comparacion por pares que se puede replicar en otros adaptadores.
- Aumento de datos con fines de investigacion: generar variaciones estilisticas controladas para estudiar sesgos de estilo en modelos de difusion.
- Demostraciones no comerciales en clase o articulos: ejemplos visuales de adaptacion de SD 1.5 con recursos minimos (una T4, menos de 4,5 GB de pico).
- Comparacion de estrategias de cuantizacion o schedulers sobre un adaptador pequeno, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| KID (in-domain vs test) | 0,0426 | 20 prompts fijos, semillas 0 y 1 |
| CLIP score | 30,52 | Adherencia prompt-imagen; ~1,5 puntos por debajo del base |
| LPIPS diversity | 0,8106 | Diversidad entre salidas |
| Preferencia de estilo humana | 78,7 % | Frente al modelo base |
| Preferencia de ajuste al prompt | 38,7 % | Frente al modelo base |
| Falsos positivos del safety checker | 2 de 40 | Imagenes inofensivas marcadas |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje en la informacion disponible; no aplican a un modelo de difusion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador es de 0,1 GB y se suma al modelo base SD 1.5, que en fp16 requiere del orden de 4-6 GB en funcion del pipeline y la resolucion.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para SD 1.5 en fp16 a 512x512; el entrenamiento se valido en una Tesla T4 con pico de 4,39 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien en GPUs integradas o CPU con cuantizacion, aunque con mayor latencia.
- Opciones de despliegue: `diffusers` (libreria declarada), y en general el ecosistema de SD 1.5 (AUTOMATIC1111, ComfyUI, InvokeAI) cargando el adaptador LoRA; vLLM, llama.cpp, Ollama y TGI no aplican a modelos de difusion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sunnyJane/data266-lab2-naruto-run2-lora-r32 | LoRA r32 sobre SD 1.5 | 6,38 M entrenables | 77 tokens de prompt (CLIP) | KID 0,0426; CLIP 30,52 | CreativeML OpenRAIL-M (uso academico no comercial) | Hugging Face, 84 descargas |
| Stable Diffusion 1.5 (base) | Difusion latente text-to-image | ~860 M (UNet) | 77 tokens de prompt | Mayor adherencia al prompt, menor estilo Naruto | CreativeML OpenRAIL-M | Ampliamente disponible |
| Otros LoRA de estilo anime sobre SD 1.5 | Adaptadores LoRA | Variable | 77 tokens de prompt | No disponible | Variable | Variable |

No se dispone de datos de benchmarks de terceros para establecer una comparacion cuantitativa con otros adaptadores de estilo; los valores del modelo base no se detallan en la informacion proporcionada mas alla de la diferencia de ~1,5 puntos en CLIP score.

## Limitaciones y advertencias

- Adherencia al prompt reducida: el CLIP score cae unos 1,5 puntos y solo el 38,7 % de las valoraciones humanas prefirio su ajuste al prompt; se pierden detalles como accesorios o colores de ropa.
- Generalizacion limitada: las captions de entrenamiento son cortas y genericas (8,9 palabras de media) y predominan los primeros planos, por lo que las escenas complejas y los prompts detallados funcionan mal.
- Falsos positivos del safety checker: 2 de 40 imagenes inofensivas fueron marcadas, lo que puede bloquear salidas validas en produccion.
- Restricciones de licencia: CreativeML OpenRAIL-M con restricciones de uso; el autor declara uso academico no comercial exclusivamente (curso DATA 266). Esta restriccion no concede permisos de copyright.
- Propiedad intelectual: los personajes de Naruto son copyright de Masashi Kishimoto y Shueisha; el dataset `lambdalabs/naruto-blip-captions` no declara licencia. No se deben presentar las salidas como arte oficial de Naruto.
- No apto para representar personas reales.
- Sesgos conocidos: no documentados de forma explicita mas alla del sesgo estilistico y de composicion del dataset (retratos, personajes de la serie).
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles anatomicos o de vestuario incoherentes, agravado por la perdida de adherencia al prompt.
- Idiomas: no hay evidencia de soporte multilingue; los prompts estan en ingles.
- No es un modelo de lenguaje: no ofrece razonamiento, codigo, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunnyJane/data266-lab2-naruto-run2-lora-r32
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/lambdalabs/naruto-blip-captions
- Libreria diffusers: https://github.com/huggingface/diffusers
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
