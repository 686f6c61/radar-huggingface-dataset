# ReDiverse/Qwen-Image-2512-Wuli-ReDiverse

## Resumen

Qwen-Image-2512-Wuli-ReDiverse es un adaptador LoRA de rango 32 (208,8 millones de parametros en fp32, 835 MB) desarrollado por ReDiverse (University of Illinois at Urbana-Champaign, fal y Johns Hopkins University) para el modelo de generacion de imagenes Qwen/Qwen-Image-2512. Resuelve un problema concreto de los modelos destilados para inferencia rapida: al combinar Qwen-Image-2512 con el LoRA Turbo de Wuli-art, que genera imagenes de 1024x1024 en solo 4 pasos, distintas semillas del mismo prompt producen imagenes casi identicas. El equipo localiza el colapso de diversidad en las activaciones del bloque 58 del transformer durante el primer paso de muestreo.

La solucion consiste en un LoRA entrenado para igualar las activaciones del bloque 58 del modelo profesor (Qwen-Image-2512 a 50 pasos) y que solo se activa en el primer paso de los 4 de muestreo; los tres pasos restantes ejecutan el estudiante sin cambios, conservando su estetica. En 12 prompts no vistos (96 imagenes), recupera el 95% de la brecha de diversidad DINO entre estudiante y profesor, con una ligera perdida de calidad medida por HPSv2.1 e ImageReward. Es relevante porque permite mantener la velocidad de 4 pasos sin sacrificar la variabilidad entre semillas, un compromiso habitual en la destilacion de modelos de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre el transformer de Qwen-Image-2512, aplicado en bloques 0-58 (transformer_blocks) |
| Parametros totales | 208,8 millones (adaptador LoRA en fp32); modelo base no disponible en la informacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en fp32 (safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (qwen-image-2512-wuli-rediverse.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con 208,8 millones de parametros en fp32 que se inserta en los bloques 0 a 58 del transformer de Qwen-Image-2512. El entrenamiento busca reproducir las activaciones del bloque 58 del modelo profesor (Qwen-Image-2512 con 50 pasos, CFG verdadero de 4 y el prompt negativo de su model card) cuando el estudiante (Qwen-Image-2512 con el LoRA Turbo de Wuli-art, CFG 1) genera su primer paso de muestreo. El diagnostico previo mediante sondeo de activaciones identifico que la perdida de diversidad entre semillas se concentra en ese bloque durante el primer paso.

La innovacion clave es la aplicacion selectiva: el adaptador solo interviene en el primer paso de los 4 de muestreo, de modo que los pasos 2 a 4 ejecutan el estudiante destilado sin modificaciones y el aspecto visual del modelo Turbo se mantiene. El ajuste se selecciono con 6 prompts de GenEval x 8 semillas (48 imagenes) y se evaluo en 12 prompts retenidos x 8 semillas (96 imagenes), ninguno usado en entrenamiento ni en la seleccion de la configuracion publicada. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de imagenes text-to-image a 1024x1024 en 4 pasos de muestreo (hereda la velocidad del LoRA Turbo de Wuli-art).
- Restauracion de diversidad entre semillas: distintas semillas del mismo prompt producen imagenes variadas, aproximando el comportamiento del modelo profesor de 50 pasos.
- Preservacion de la estetica del estudiante destilado en los pasos 2 a 4 del muestreo.
- Compatible con el pipeline text-to-image de la libreria diffusers mediante peft.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto: es un adaptador de generacion de imagenes, no un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking) ni de capacidades de audio o vision de entrada.

## Casos de uso

- Generacion de imagenes en produccion con baja latencia: el modelo permite obtener imagenes de 1024x1024 en 4 pasos con variabilidad real entre semillas, adecuado para pipelines que necesitan rapidez y varias alternativas por prompt.
- Exploracion creativa de conceptos: al recuperar la diversidad DINO (de 42,4 a 49,1 en prompts retenidos), un disenador puede generar 8 variantes por prompt y elegir entre opciones genuinamente distintas en lugar de casi duplicados.
- Prototipado de campanas de marketing: con 8 semillas por prompt y un CLIPScore estable (31,3 frente a 31,5 del estudiante), se pueden producir lotes de imagenes alineadas con el texto para revision humana.
- Investigacion en destilacion de modelos de difusion: el adaptador sirve como referencia reproducible del metodo ReDiverse, con codigo en GitHub y paper en arXiv, para estudiar el colapso de diversidad en modelos destilados.
- Generacion de datasets sinteticos diversos: la mejora en Vendi (de 1,69 a 1,93 en retenidos; de 2,28 a 3,32 en desarrollo) lo hace util para crear conjuntos de imagenes con mayor cobertura de variaciones por prompt.
- Integracion en aplicaciones de escritorio o servidores con GPU de gama media: al ser un adaptador de 835 MB sobre un modelo que genera en 4 pasos, el coste adicional de memoria y computo es minimo frente al modelo profesor de 50 pasos.
- Evaluacion comparativa de adaptadores: la infraestructura del repositorio (script con opciones --seeds, --compare y --adapter) facilita comparar variantes de LoRA sobre el mismo modelo base.

## Benchmarks y rendimiento

Resultados en prompts retenidos (12 prompts x 8 semillas = 96 imagenes, 1024x1024, mismo ruido inicial por fila). Diversidad: distancia media por pares entre las 8 muestras (DINO y DreamSim x100; Vendi en crudo), mayor es mas diverso. "Brecha DINO cerrada" es la proporcion de la brecha estudiante-profesor recuperada.

| Modelo | DINO | Vendi | DreamSim | CLIPScore | HPSv2.1 | ImageReward | Brecha DINO cerrada |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen-Image-2512 + LoRA Turbo Wuli (4 pasos) | 42,4 | 1,69 | 13,4 | 31,5 | 33,2 | 1,372 | 0% |
| + ReDiverse (FT) | 49,1 | 1,93 | 16,6 | 31,3 | 32,4 | 1,294 | 95% |
| Qwen-Image-2512 profesor (50 pasos) | 49,5 | 1,99 | 20,1 | 31,4 | 32,4 | 1,350 | 100% |

Resultados en desarrollo (6 prompts de GenEval x 8 semillas = 48 imagenes; prompts usados tambien para elegir la configuracion, por lo que son optimistas):

| Modelo | DINO | Vendi | DreamSim | CLIPScore | HPSv2.1 | ImageReward | Brecha DINO cerrada |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen-Image-2512 + LoRA Turbo Wuli (4 pasos) | 38,6 | 2,28 | 15,6 | 28,0 | 29,7 | 0,487 | 0% |
| + ReDiverse (FT) | 53,0 | 3,32 | 27,4 | 28,6 | 28,7 | 0,488 | 93% |
| Qwen-Image-2512 profesor (50 pasos) | 54,2 | 3,10 | 30,5 | 27,6 | 27,9 | 0,384 | 100% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen-Image-2512 (no se indica su tamano) mas el LoRA Turbo de Wuli-art y el adaptador ReDiverse (835 MB en disco).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el adaptador anade solo 208,8 millones de parametros en fp32, pero el requisito dominante es el del modelo base.
- Opciones de despliegue: libreria diffusers con peft, transformers y huggingface_hub; probado con torch 2.9.1+cu128, diffusers 0.43.0, transformers 5.24.0 y peft 0.22.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline text-to-image de difusion).
- Latencia y throughput estimados: no disponibles; el modelo genera en 4 pasos de muestreo a 1024x1024, frente a los 50 pasos del profesor, pero no se publican tiempos absolutos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Pasos de muestreo | Diversidad DINO (retenidos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen-Image-2512 + LoRA Turbo Wuli | Estudiante destilado | No disponible | 4 | 42,4 | No disponible | Hugging Face |
| + ReDiverse (este modelo) | Adaptador LoRA sobre el estudiante | 208,8 M (adaptador) | 4 | 49,1 | Apache 2.0 | Hugging Face |
| Qwen-Image-2512 (profesor) | Modelo base | No disponible | 50 | 49,5 | No disponible | Hugging Face |

No se dispone de datos de otros adaptadores de diversidad comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo debe activarse en el primer paso de los 4 de muestreo; su comportamiento fuera de esa configuracion no esta documentado.
- Ligera perdida de calidad respecto al estudiante sin adaptador: HPSv2.1 baja de 33,2 a 32,4 e ImageReward de 1,372 a 1,294 en prompts retenidos.
- Las metricas de desarrollo (GenEval) son optimistas porque esos prompts se usaron para seleccionar la configuracion publicada.
- La diversidad DINO recuperada (95%) no implica recuperacion equivalente en DreamSim (16,6 frente a 20,1 del profesor) ni en Vendi (1,93 frente a 1,99).
- Requiere descargar y cargar tres piezas: Qwen-Image-2512, el LoRA Turbo de Wuli-art (Wuli-Qwen-Image-2512-Turbo-LoRA-4steps-V3.0-bf16.safetensors, strength 1) y este adaptador; un emparejamiento incorrecto de versiones puede invalidar los resultados.
- Licencia Apache 2.0 para el adaptador; las condiciones del modelo base Qwen-Image-2512 y del LoRA Turbo de Wuli-art deben verificarse por separado antes de uso comercial.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; al ser un modelo text-to-image, los riesgos se relacionan con sesgos en las imagenes generadas y con la fidelidad prompt-imagen (CLIPScore de 31,3).
- Idiomas soportados no disponibles: no se especifica si los prompts admiten textos en varios idiomas.
- El repositorio tiene 23 descargas y 0 likes en el momento de la consulta, por lo que la validacion por la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReDiverse/Qwen-Image-2512-Wuli-ReDiverse
- Modelo base Qwen-Image-2512: https://huggingface.co/Qwen/Qwen-Image-2512
- LoRA Turbo de Wuli-art: https://huggingface.co/Wuli-art/Qwen-Image-2512-Turbo-LoRA
- Pagina del proyecto: https://rediverse-distillation.github.io/rediverse-distillation/
- Paper en arXiv: https://arxiv.org/abs/2611.18550
- Codigo en GitHub: https://github.com/H-furkan/rediverse
- Todos los modelos ReDiverse: https://huggingface.co/ReDiverse
