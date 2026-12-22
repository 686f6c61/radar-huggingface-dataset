# ReDiverse/MOSS-Image-DMD-ReDiverse

## Resumen

ReDiverse/MOSS-Image-DMD-ReDiverse es un adaptador LoRA (rank 32, 72,5 millones de parámetros en fp32, 290 MB) desarrollado por el grupo ReDiverse (University of Illinois at Urbana-Champaign, fal y Johns Hopkins University) para el modelo de generación de imágenes texto-a-imagen OpenMOSS-Team/MOSS-Image-SFT. Resuelve un problema concreto de los modelos destilados: el estudiante de 8 pasos obtenido con el LoRA DMD de lodestones genera, para una misma prompt y distintas semillas, imágenes casi idénticas. El adaptador restaura la diversidad perdida sin reentrenar el estudiante.

La clave técnica es que el colapso se localiza en `layers.40` durante el primer paso de muestreo. ReDiverse entrena el LoRA para que las activaciones del bloque 40 del estudiante coincidan con las del profesor MOSS-Image-SFT (50 pasos, CFG 3), y lo activa únicamente en el primer paso de los 8; los 7 restantes se ejecutan sin cambios, conservando el aspecto visual del estudiante. El resultado es un aumento sustancial de diversidad (DINO de 48,2 a 61,6 en prompts held-out) con una pérdida pequeña de alineación y calidad (CLIPScore de 31,5 a 31,3; HPSv2.1 de 32,8 a 31,9).

Es relevante porque aborda un compromiso habitual en la destilación de difusión (pasos 50 → 8): la pérdida de variabilidad entre semillas. La propuesta es quirúrgica (un solo bloque, un solo paso) y se distribuye como adaptador PEFT de 0,3 GB sobre un modelo base existente, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32) sobre bloques 0–40 de MOSS-Image-SFT (modelo de difusión texto-a-imagen) |
| Parametros totales | 72,5 millones (solo el adaptador; en fp32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; resolución de salida 1024×1024) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en fp32; el modelo base admite las cuantizaciones de diffusers) |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`moss-image-dmd-rediverse.safetensors`, 290 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con 72,5 millones de parámetros en fp32 aplicado sobre los bloques 0–40 (capas) del modelo base MOSS-Image-SFT. Se entrena para igualar las activaciones del bloque 40 del profesor MOSS-Image-SFT cuando el estudiante (MOSS-Image-SFT + LoRA DMD de 8 pasos, fuerza 0,7) ejecuta el primer paso de muestreo. En inferencia, el adaptador se activa solo en el paso 1 de 8; los pasos 2–8 usan el estudiante sin modificar. El pipeline requiere MOSS-Image-SFT, el LoRA DMD de lodestones, y las librerías torch, diffusers, transformers, peft y huggingface_hub (probado con torch 2.9.1+cu128, diffusers 0.42.1, transformers 5.22.2, peft 0.19.1).

La motivación y el método se describen en el artículo arXiv:2611.18550 ("ReDiverse: Restoring Diversity in Distilled Image and Video Generators by Probing Activations"), con código en GitHub. No se detallan en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si hubo RLHF/DPO (no aplica a un adaptador de difusión). La innovación destacable es el diagnóstico por sondeo de activaciones que identifica `layers.40` en el primer paso como punto de colapso, y la corrección localizada mediante un adaptador de un solo bloque y un solo paso.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024×1024 en 8 pasos de muestreo (con el LoRA DMD base).
- Restauración de diversidad entre semillas para una misma prompt, manteniendo el estilo visual del estudiante destilado.
- Control de la fuerza del adaptador (strength 0,7 en la configuración del LoRA DMD base; el adaptador ReDiverse se aplica en el paso 1).
- Compatible con el ecosistema diffusers y PEFT (carga como adaptador sobre el modelo base).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües documentadas (es un generador de imágenes, no un LLM).
- No se documentan capacidades de visión, audio ni modo de pensamiento.

## Casos de uso

- Exploración creativa con múltiples variantes: para una misma prompt, generar 8 imágenes con semillas distintas y obtener composiciones realmente diferentes (DINO 61,6 frente a 48,2 del estudiante sin adaptador), útil en diseño gráfico y moodboards.
- Generación de datasets sintéticos diversos: producir lotes de imágenes variadas por prompt para entrenar clasificadores o modelos de visión, evitando el sesgo de duplicados que introduce el estudiante destilado.
- Prototipado rápido en producción: mantener la ventaja de 8 pasos (frente a 50 del profesor) y recuperar variabilidad sin pagar el coste computacional del profesor.
- Aplicaciones de marketing y contenido editorial: obtener varias propuestas visuales por brief en una sola pasada, con control de la fuerza del adaptador para ajustar el compromiso diversidad/calidad.
- Investigación en destilación de difusión: usar el adaptador como referencia reproducible del método ReDiverse para comparar estrategias de restauración de diversidad en otros modelos destilados.
- Evaluación de pipelines de generación: integrar el adaptador en scripts de benchmark (el repositorio incluye `generate_moss_image_dmd.py` con opción `--compare`) para medir diversidad y alineación antes y después.

## Benchmarks y rendimiento

Resultados en 1024×1024 con los mismos ruidos iniciales en cada fila. Diversidad = distancia media por pares entre 8 muestras de una prompt (DINO y DreamSim ×100; Vendi en bruto); mayor es más diverso. "Gap closed" = porcentaje del hueco DINO estudiante → profesor recuperado. CLIPScore (×100), HPSv2.1 (×100) e ImageReward miden alineación con la prompt y calidad.

**Held-out** (12 prompts × 8 semillas = 96 imágenes; ninguno usado en entrenamiento ni en la selección de la configuración):

| Modelo | DINO | Vendi | DreamSim | CLIPScore | HPSv2.1 | ImageReward | DINO gap closed |
|---|---:|---:|---:|---:|---:|---:|---:|
| MOSS-Image-SFT + LoRA DMD 8 pasos | 48,2 | 2,13 | 19,6 | 31,5 | 32,8 | 1,297 | 0% |
| + ReDiverse (FT) | 61,6 | 2,72 | 29,2 | 31,3 | 31,9 | 1,213 | 146% |
| MOSS-Image-SFT (profesor, 50 pasos) | 57,4 | 2,47 | 27,2 | 32,0 | 31,1 | 1,270 | 100% |

**Development** (6 prompts GenEval × 8 semillas = 48 imágenes; prompts usados también para elegir la configuración, por lo que las cifras son optimistas):

| Modelo | DINO | Vendi | DreamSim | CLIPScore | HPSv2.1 | ImageReward | DINO gap closed |
|---|---:|---:|---:|---:|---:|---:|---:|
| MOSS-Image-SFT + LoRA DMD 8 pasos | 48,4 | 2,58 | 23,2 | 28,5 | 29,0 | 0,498 | 0% |
| + ReDiverse (FT) | 68,5 | 4,43 | 46,5 | 28,1 | 27,6 | 0,255 | 85% |
| MOSS-Image-SFT (profesor, 50 pasos) | 72,0 | 5,08 | 48,9 | 27,8 | 26,1 | 0,119 | 100% |

Nota del autor: en held-out el profesor solo supera al estudiante en 9,2 puntos DINO (23,6 en development), por lo que el porcentaje de gap closed es ruidoso; conviene comparar los valores DINO directamente.

## Requisitos de hardware

- El adaptador pesa 290 MB (72,5 millones de parámetros en fp32); el requisito real lo marca el modelo base MOSS-Image-SFT más el LoRA DMD de 8 pasos.
- VRAM estimada para inferencia: no disponible en la información proporcionada (depende del modelo base y de la precisión; el adaptador añade una sobrecarga mínima).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: pipeline de diffusers con PEFT (`peft`, `transformers`, `torch`); el repositorio incluye `generate_moss_image_dmd.py`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: no disponible; el estudiante destilado genera en 8 pasos frente a los 50 del profesor, lo que reduce el coste de muestreo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Rendimiento (DINO held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-SFT + LoRA DMD 8 pasos (sin ReDiverse) | LoRA DMD sobre MOSS-Image-SFT | 1024×1024, 8 pasos | 48,2 | Apache 2.0 (según tags del modelo base) | Hugging Face |
| **MOSS-Image-DMD-ReDiverse (este)** | LoRA rank 32, 72,5 M | 1024×1024, 8 pasos | 61,6 | Apache 2.0 | Hugging Face |
| MOSS-Image-SFT (profesor) | no disponible | 1024×1024, 50 pasos, CFG 3 | 57,4 | Apache 2.0 (según tags del modelo base) | Hugging Face |

No se dispone de comparativas con otros adaptadores de restauración de diversidad en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está diseñado específicamente para el estudiante DMD de 8 pasos de MOSS-Image-SFT; no se ha validado sobre otros modelos base ni otros LoRA de destilación.
- El adaptador se activa solo en el paso 1 de 8; su efecto depende de la fuerza del LoRA DMD base (0,7 en la configuración publicada).
- En held-out, el gap closed del 146% se calcula sobre una diferencia pequeña (9,2 puntos DINO) y es ruidoso; los autores recomiendan comparar valores absolutos de DINO.
- Las métricas de development (DINO 68,5) son optimistas porque esos prompts se usaron para seleccionar la configuración.
- Hay una ligera pérdida de alineación y calidad frente al estudiante sin adaptador: CLIPScore 31,3 vs 31,5, HPSv2.1 31,9 vs 32,8 e ImageReward 1,213 vs 1,297 en held-out.
- No se documentan sesgos conocidos, riesgos de alucinación (no aplica a generación de imágenes en el sentido de texto), ni limitaciones de idioma; los ejemplos usan prompts en inglés.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias del modelo base MOSS-Image-SFT y del LoRA DMD de lodestones, que se cargan junto al adaptador.
- Requiere instalar y cargar tres artefactos (modelo base, LoRA DMD y adaptador ReDiverse) y versiones concretas de torch, diffusers, transformers y peft; posibles incompatibilidades de versión en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ReDiverse/MOSS-Image-DMD-ReDiverse
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- LoRA DMD de 8 pasos: https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd
- Artículo arXiv: https://arxiv.org/abs/2611.18550
- Página del proyecto: https://rediverse-distillation.github.io/rediverse-distillation/
- Código en GitHub: https://github.com/H-furkan/rediverse
- Organización ReDiverse en Hugging Face: https://huggingface.co/ReDiverse
