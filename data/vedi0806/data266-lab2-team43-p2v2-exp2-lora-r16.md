# vedi0806/data266-lab2-team43-p2v2-exp2-lora-r16

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un adaptador LoRA de rango 16 para el modelo de difusion Stable Diffusion 1.5, orientado a la generacion de imagenes de tipo text-to-image. Lo publica el usuario vedi0806 como parte de la practica de laboratorio DATA 266 (Parte 2, experimento exp2), y su funcion es especializar el UNet de Stable Diffusion 1.5 en el estilo visual de un conjunto de datos concreto: `reach-vb/pokemon-blip-captions`, compuesto por 822 imagenes de criaturas de estilo Pokemon con leyendas BLIP cortas.

Tecnicamente es un adaptador pequeno y ligero: solo 3.188.736 parametros entrenables, inyectados en las proyecciones de atencion del UNet (to_k, to_q, to_v y to_out.0), con rango 16 y alpha 16. Se entreno en 1500 pasos con batch 4 y AdamW a una tasa de aprendizaje de 0.0001 con decaimiento coseno, en una unica GPU Tesla T4, con un pico de memoria de 4,29 GB y un tiempo total de 34,1 minutos (0,568 GPU-horas). El peso resultante no ocupa practicamente espacio en el repositorio (0,0 GB reportados), lo que confirma que se distribuye solo el delta LoRA y no los pesos completos.

Su relevancia es acotada y de caracter docente: sirve como ejemplo reproducible de ajuste fino eficiente en parametros (PEFT) sobre difusion, y como demostracion de evaluacion con metricas objetivas (KID, CLIP score, LPIPS) y comparacion humana ciega frente al modelo base. No es un modelo para produccion: la licencia es research-only, el dataset subyacente es CC-BY-NC-SA-4.0 y las imagenes representan personajes con copyright.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre UNet de Stable Diffusion 1.5 (difusion latente, text-to-image) |
| Parametros totales | 3.188.736 parametros entrenables en el adaptador; el modelo base SD 1.5 no se redistribuye |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en el formato de diffusers; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (las leyendas de entrenamiento son BLIP en ingles; el prompting efectivo se espera en ingles) |
| Licencia | research-only (licencia `other`, uso exclusivo de investigacion y docencia no comercial) |
| Formato de pesos | pesos de adaptador LoRA cargables con `diffusers` (`load_lora_weights`) |
| Rango LoRA / alpha | 16 / 16 |
| Modulos adaptados | to_k, to_q, to_v, to_out.0 del UNet |
| Modelo base | stable-diffusion-v1-5/stable-diffusion-v1-5 |
| Resolucion de entrenamiento | 512x512 (recorte cuadrado) |
| Dataset | reach-vb/pokemon-blip-captions: 822 imagenes tras limpieza (11 casi duplicados eliminados), 740 train / 82 test |
| Pasos de entrenamiento | 1500, batch 4, AdamW lr 1e-4 con decaimiento coseno, fp16 autocast, seed 266 |
| Coste de entrenamiento | 34,1 minutos, 0,568 GPU-horas en Tesla T4; pico 4,29 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Stable Diffusion 1.5, un modelo de difusion latente con un autoencoder VAE, un text encoder CLIP y un UNet que predice el ruido. La intervencion LoRA modifica unicamente las proyecciones lineales de atencion del UNet, dejando intactos el VAE, el text encoder y el resto de pesos. Con rango 16 y alpha 16, la escala efectiva del delta es 1, lo que simplifica el ajuste y mantiene el adaptador muy compacto (3,19 M de parametros).

El entrenamiento usa el objetivo clasico de prediccion de ruido (MSE puro), sin dropout de leyendas (0 %) y sin fases de RLHF ni DPO, algo esperable en un ajuste de difusion de este tipo. Los datos provienen de `pokemon-blip-captions`: 822 imagenes tras eliminar 0 corruptas, 0 duplicados exactos y 11 casi duplicados, divididas en 740 de entrenamiento y 82 de prueba (90/10, semilla 266), redimensionadas y rellenadas a 512x512. Las leyendas son cortas y generadas automaticamente por BLIP, lo que limita la precision descriptiva de colores, recuentos y relaciones espaciales. No se documentan innovaciones como decodificacion especulativa ni atencion lineal; la contribucion tecnica es la aplicacion estandar de LoRA con una evaluacion cuantitativa cuidadosa.

## Capacidades

- Generacion de imagenes text-to-image en el estilo visual del dataset de entrenamiento (criaturas tipo Pokemon, un unico estilo artistico dominante).
- Especializacion de estilo sobre el modelo base: la comparacion humana ciega indica preferencia por el adaptador en el 68 % de los pares para el estilo del dominio.
- Ajuste fino eficiente en parametros: el adaptador se combina con SD 1.5 sin reentrenar el modelo completo.
- Carga sencilla mediante `diffusers` con `load_lora_weights`, compatible con el ecosistema de pipelines de Stable Diffusion.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de imagen, no de lenguaje.
- Capacidades multilingues: no documentadas; el prompting efectivo se espera en ingles por las leyendas BLIP.
- No dispone de modo thinking, vision de entrada, audio ni otras capacidades multimodales mas alla del text-to-image.

## Casos de uso

- Docencia y practicas de PEFT: reproducir el flujo completo de ajuste LoRA sobre difusion (preparacion de dataset, entrenamiento en T4, evaluacion con KID y CLIP) en un laboratorio universitario con recursos limitados.
- Generacion de ilustraciones de criaturas ficticias para prototipos de videojuegos o materiales didacticos no comerciales, aprovechando el estilo aprendido del dominio.
- Experimentos de evaluacion de modelos generativos: usar las metricas reportadas (KID 0,0464, CLIP 27,93, LPIPS 0,732) como referencia para comparar variantes de rango, alpha o pasos de entrenamiento.
- Investigacion sobre sesgos y alineacion prompt-imagen: estudiar la caida de CLIP en prompts fuera de dominio (30,92 frente a 31,9 del base) y en prompts composicionales (28,36 frente a 31,46) como caso de sobreajuste al estilo.
- Pruebas de pipelines de seguridad: analizar el comportamiento del safety checker de Stable Diffusion, que marco 1 de 40 imagenes de dibujos animados inofensivas.
- Generacion de imagenes de referencia para estudios de percepcion humana: el protocolo de comparacion ciega (25 pares, 3 evaluadores) es reutilizable en experimentos de preferencia visual.
- Integracion en demos de bajo coste: al ser un adaptador de 3,19 M de parametros sobre SD 1.5, puede servirse en GPUs modestas junto al modelo base, aunque solo con fines de investigacion.

## Benchmarks y rendimiento

| Metrica | Adaptador LoRA | Modelo base SD 1.5 | Notas |
|---|---|---|---|
| KID (in-domain, vs test) | 0,0464 (std 0,0072) | 0,0569 | 20 imagenes generadas frente a 82 de test; diferencia dentro del ruido |
| CLIP score global | 27,93 | no disponible | 20 prompts fijos x 2 semillas |
| CLIP in-domain | 26,22 | 28,35 | el adaptador empeora la alineacion en dominio |
| CLIP out-of-domain | 30,92 | 31,9 | caida de alineacion fuera de dominio |
| CLIP composicional | 28,36 | 31,46 | caida acusada en prompts composicionales |
| LPIPS entre semillas | 0,732 | no disponible | diversidad entre dos semillas del mismo prompt |
| Preferencia humana (estilo) | 68 % de votos | 32 % | 25 pares, 3 evaluadores, ciego |
| Preferencia humana (ajuste al prompt) | 67 % de votos | 33 % | misma comparacion ciega |

No se han publicado resultados de benchmarks estandar de generacion (FID, CLIP en suites publicas) mas alla de los anteriores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un coste despreciable; el requisito lo marca SD 1.5, en torno a 4-6 GB en fp16 a 512x512 y menos con optimizaciones de atencion o precision reducida.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el entrenamiento se realizo en una Tesla T4 con pico de 4,29 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien en GPUs con 8 GB usando `enable_attention_slicing` o `enable_model_cpu_offload`.
- Opciones de despliegue: `diffusers` con `StableDiffusionPipeline` y `load_lora_weights`; tambien puede convertirse a otros formatos de la comunidad (por ejemplo, para A1111 o ComfyUI) aunque no se documenta en la model card.
- Latencia y throughput: no disponibles; el unico dato temporal es el de entrenamiento (34,1 minutos, 0,568 GPU-horas en T4), no de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| data266-lab2-team43-p2v2-exp2-lora-r16 | LoRA sobre SD 1.5 | 3,19 M (adaptador) | no aplica | research-only | Hugging Face, 41 descargas |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | Difusion latente text-to-image | ~860 M (UNet) + VAE + CLIP | no aplica | CreativeML OpenRAIL-M | Ampliamente disponible |
| Otros LoRA de estilo sobre SD 1.5 (comunidad) | LoRA sobre SD 1.5 | variable (tipicamente 1-10 M) | no aplica | variable | Hugging Face / Civitai |
| Modelos de difusion posteriores (SDXL, SD 3) | Difusion latente | miles de millones | no aplica | variable | Hugging Face |

La comparacion directa con alternativas de la misma categoria se limita a otros adaptadores LoRA de estilo sobre SD 1.5; no se dispone de datos de rendimiento de esos adaptadores en la informacion proporcionada, por lo que la comparativa cuantitativa con ellos queda como no disponible.

## Limitaciones y advertencias

- Licencia research-only: uso exclusivo para investigacion y docencia no comercial; el dataset subyacente es CC-BY-NC-SA-4.0 y los personajes tipo Pokemon estan sujetos a copyright.
- El KID del adaptador (0,0464) esta dentro del ruido del modelo base (0,0569 con 20 imagenes), por lo que no demuestra por si solo una mejora de estilo.
- La alineacion prompt-imagen empeora respecto al base en prompts in-domain (26,22 frente a 28,35), out-of-domain (30,92 frente a 31,9) y composicionales (28,36 frente a 31,46).
- Las leyendas BLIP son cortas y automaticas: colores, recuentos y relaciones espaciales se siguen de forma laxa.
- El dataset tiene un unico estilo artistico y mayoritariamente una criatura por imagen; generaliza mal fuera de ese dominio.
- El safety checker de Stable Diffusion marco 1 de 40 imagenes inofensivas de dibujos animados (0 retenidas), lo que indica falsos positivos ocasionales.
- Riesgo de alucinacion visual y de reproduccion de sesgos del dataset original (personajes, estilos y composiciones limitadas).
- No es un modelo de lenguaje: no admite tool calling, agentes ni razonamiento multi-paso; cualquier expectativa en ese sentido es inadecuada.
- El repositorio reporta 0,0 GB, coherente con un adaptador pequeno; conviene verificar la integridad de los pesos antes de usarlo en experimentos.

## Enlaces

- Hugging Face: https://huggingface.co/vedi0806/data266-lab2-team43-p2v2-exp2-lora-r16
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/reach-vb/pokemon-blip-captions
- Documentacion de diffusers (carga de LoRA): https://huggingface.co/docs/diffusers
- Paper de LoRA (Low-Rank Adaptation): https://arxiv.org/abs/2106.09685
- Paper de Stable Diffusion (Latent Diffusion Models): https://arxiv.org/abs/2112.10752
