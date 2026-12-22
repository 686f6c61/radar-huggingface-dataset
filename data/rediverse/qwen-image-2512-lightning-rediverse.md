# ReDiverse/Qwen-Image-2512-Lightning-ReDiverse

## Resumen

Qwen-Image-2512-Lightning-ReDiverse es un adaptador LoRA de rango 32 (205,3 millones de parametros en fp32, 821 MB en safetensors) desarrollado por ReDiverse para el modelo de generacion de imagenes Qwen/Qwen-Image-2512, en combinacion con el LoRA de destilacion lightx2v/Qwen-Image-2512-Lightning (8 pasos). Su proposito es corregir el colapso de diversidad que sufre el estudiante destilado: distintas semillas con el mismo prompt producen imagenes casi identicas. El trabajo, firmado por investigadores de UIUC, fal y Johns Hopkins (Horoz, Kara, Oktay, Akan, Kara, Bhattad y Rehg), identifica mediante sondeo de activaciones que el colapso se produce en `transformer_blocks.57` durante el primer paso de muestreo.

La solucion consiste en un LoRA entrenado para igualar las activaciones del bloque 57 del modelo profesor (Qwen-Image-2512 original), activo unicamente en el primer paso de los 8 de muestreo. Los 7 pasos restantes ejecutan el estudiante sin cambios, de modo que se preserva su estetica y su velocidad de inferencia. El resultado es un aumento medible de diversidad (DINO de 42,1 a 47,3 en prompts held-out) con una perdida minima de alineacion prompt-imagen (CLIPScore 31,5 sin cambios, HPSv2.1 33,2 a 33,1). Es relevante porque permite mantener la ventaja de coste de la destilacion (8 pasos frente a 50) sin sacrificar la variabilidad entre semillas, un problema habitual en modelos destilados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de rango 32) sobre el transformer de Qwen-Image-2512, aplicado en `transformer_blocks` 0-57 |
| Parametros totales | 205,3 millones (adaptador LoRA, fp32); el modelo base no esta incluido |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; depende del encoder de texto del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en fp32/safetensors; el modelo base soporta bf16) |
| Idiomas soportados | No disponible (prompts en texto; el modelo base es multimodal texto-imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA, `qwen-image-2512-lightning-rediverse.safetensors`, 821 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con 205,3 millones de parametros en fp32, aplicado sobre los bloques 0 a 57 (`transformer_blocks`) del transformer de Qwen-Image-2512. El entrenamiento tiene como objetivo que las activaciones del bloque 57 del estudiante destilado coincidan con las del profesor Qwen-Image-2512 (50 pasos, CFG real 4 con el prompt negativo de la model card). El adaptador solo interviene en el primer paso de los 8 pasos de muestreo del estudiante Lightning; los pasos 2 a 8 ejecutan el estudiante sin modificaciones. El fichero se publica a la fuerza de escala final (lora_B ya multiplicado por 0,5) y debe cargarse con escala 1, aunque los resultados de la tabla corresponden a "FT ×0,5" en `transformer_blocks.57`, paso 1.

La innovacion tecnica es el diagnostico y la correccion localizada del colapso de diversidad: en lugar de reentrenar el estudiante o ajustar el sampling, se sondean las activaciones para localizar el bloque donde se pierde la variacion (bloque 57, primer paso) y se inyecta la variacion del profesor solo en ese punto. La evaluacion usa 12 prompts held-out × 8 semillas (96 imagenes) y 6 prompts de desarrollo GenEval × 8 semillas (48 imagenes), con la misma semilla de ruido inicial por fila. No se detalla el numero de tokens ni la composicion del dataset de entrenamiento mas alla de los prompts mencionados.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024×1024 en 8 pasos de muestreo (heredada del estudiante Lightning).
- Restauracion de diversidad entre semillas: distintas semillas con el mismo prompt producen variaciones mas cercanas a las del profesor original.
- Preservacion de la estetica y la velocidad del estudiante destilado, ya que solo se modifica el primer paso.
- Compatibilidad con el ecosistema diffusers y peft (carga como adaptador LoRA sobre Qwen-Image-2512).
- Soporte de prompts en lenguaje natural; no se documentan capacidades de edicion, inpainting, tool calling, agentes ni multilingues especificas.
- No dispone de modo de razonamiento ni etiquetas think; es un adaptador de generacion de imagenes, no un modelo de lenguaje.

## Casos de uso

- Generacion de variantes creativas para diseno grafico: con el adaptador activo, un mismo prompt produce 8 imagenes distintas en lugar de casi identicas, lo que permite explorar opciones sin cambiar el prompt ni el modelo.
- Prototipado rapido de conceptos en 8 pasos: mantiene el coste de inferencia del estudiante Lightning (8 pasos frente a 50 del profesor) mientras recupera el 71% de la brecha de diversidad DINO en held-out.
- Generacion de datasets sinteticos con variedad controlada: al aumentar la distancia media entre muestras (Vendi de 1,58 a 1,75 en held-out), es util para aumentar la cobertura de un dataset sin duplicados visuales.
- Produccion de storyboards y moodboards: la combinacion de velocidad (8 pasos) y diversidad permite iterar sobre varias escenas con el mismo estilo del estudiante.
- Integracion en pipelines de difusion existentes: al ser un LoRA compatible con diffusers y peft, se puede anadir a un pipeline de Qwen-Image-2512 + Lightning sin cambiar la arquitectura ni el scheduler.
- Evaluacion comparativa de diversidad en investigacion: el adaptador y el script de generacion (`generate_qwen_image_2512_lightning.py`) permiten reproducir las metricas DINO, Vendi, DreamSim, CLIPScore, HPSv2.1 e ImageReward sobre prompts propios.

## Benchmarks y rendimiento

Resultados en prompts held-out (12 prompts × 8 semillas = 96 imagenes, 1024×1024, mismo ruido inicial por fila). Diversidad: DINO y DreamSim ×100, Vendi sin escala; mayor es mejor. "DINO gap closed" es la fraccion de la brecha estudiante→profesor recuperada.

| Modelo | DINO | Vendi | DreamSim | CLIPScore | HPSv2.1 | ImageReward | DINO gap closed |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen-Image-2512 + Lightning 8-step LoRA (8 pasos) | 42,1 | 1,58 | 12,9 | 31,5 | 33,2 | 1,404 | 0% |
| + ReDiverse (FT ×0,5) | 47,3 | 1,75 | 15,8 | 31,5 | 33,1 | 1,367 | 71% |
| Qwen-Image-2512 (profesor, 50 pasos) | 49,5 | 1,99 | 20,1 | 31,4 | 32,4 | 1,350 | 100% |

Resultados en prompts de desarrollo GenEval (6 prompts × 8 semillas = 48 imagenes; prompts usados tambien para elegir la configuracion, por lo que son optimistas):

| Modelo | DINO | Vendi | DreamSim | CLIPScore | HPSv2.1 | ImageReward | DINO gap closed |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen-Image-2512 + Lightning 8-step LoRA (8 pasos) | 43,3 | 2,51 | 19,4 | 27,9 | 29,5 | 0,500 | 0% |
| + ReDiverse (FT ×0,5) | 52,2 | 3,30 | 27,9 | 28,0 | 29,2 | 0,566 | 82% |
| Qwen-Image-2512 (profesor, 50 pasos) | 54,2 | 3,10 | 30,5 | 27,6 | 27,9 | 0,384 | 100% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. El adaptador pesa 821 MB (205,3 millones de parametros en fp32); el consumo dominante corresponde al modelo base Qwen-Image-2512 y al encoder de texto, no al LoRA.
- GPU recomendadas: no disponible en la informacion proporcionada. El modelo base Qwen-Image-2512 y el LoRA Lightning se ejecutan en bf16 con diffusers (probado con torch 2.9.1+cu128).
- Cabe en GPU consumer: no confirmado en la informacion disponible; depende del modelo base, no del adaptador.
- Opciones de despliegue: diffusers 0.43.0, transformers 5.24.0, peft 0.22.0 y huggingface_hub (versiones probadas por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline text-to-image de difusion).
- Latencia y throughput: no disponible. La inferencia usa 8 pasos de muestreo a 1024×1024, frente a los 50 pasos del profesor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Pasos | Diversidad (DINO held-out) | Alineacion (CLIPScore) | Licencia |
|---|---|---|---|---|---|---|
| Qwen-Image-2512 + Lightning 8-step LoRA | LoRA destilado | No disponible | 8 | 42,1 | 31,5 | No disponible en la informacion |
| Qwen-Image-2512 + Lightning + ReDiverse | LoRA de diversidad | 205,3 M (adaptador) | 8 | 47,3 | 31,5 | Apache 2.0 |
| Qwen-Image-2512 (profesor) | Modelo base | No disponible | 50 | 49,5 | 31,4 | No disponible en la informacion |

No se dispone de datos de otros adaptadores de diversidad comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo actua en el primer paso de los 8 de muestreo y en `transformer_blocks.57`; fuera de esa configuracion (otro numero de pasos, otro scheduler o el modelo base sin Lightning) su efecto no esta documentado.
- El fichero se publica a la fuerza final (lora_B ya ×0,5); cargarlo con una escala distinta de 1 altera el comportamiento reportado.
- Los resultados de desarrollo (GenEval) son optimistas porque esos prompts se usaron para elegir la configuracion; los held-out son la referencia fiable.
- La diversidad recuperada es parcial: 71% de la brecha DINO en held-out y 82% en desarrollo, no el 100% del profesor.
- ImageReward baja ligeramente en held-out (1,404 a 1,367) y HPSv2.1 baja 0,1 puntos; hay un pequeno compromiso de calidad percibida frente al estudiante puro.
- No se documentan sesgos conocidos, riesgos de alucinacion (no aplica a generacion de imagenes), limitaciones de idioma ni restricciones comerciales adicionales mas alla de la licencia Apache 2.0 del adaptador; el modelo base Qwen-Image-2512 tiene su propia licencia que debe verificarse.
- Requiere descargar el modelo base Qwen-Image-2512 y el LoRA lightx2v/Qwen-Image-2512-Lightning para funcionar; el adaptador por si solo no es ejecutable.
- No se proporcionan datos de entrenamiento (tokens, composicion del dataset) ni detalles del procedimiento de sondeo de activaciones mas alla del bloque identificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReDiverse/Qwen-Image-2512-Lightning-ReDiverse
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2512
- LoRA Lightning: https://huggingface.co/lightx2v/Qwen-Image-2512-Lightning
- Pagina del proyecto: https://rediverse-distillation.github.io/rediverse-distillation/
- Paper (arXiv 2611.18550): https://arxiv.org/abs/2611.18550
- Codigo en GitHub: https://github.com/H-furkan/rediverse
- Todos los modelos ReDiverse: https://huggingface.co/ReDiverse
