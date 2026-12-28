# ReDiverse/Kandinsky-6.0-FastGen-PDD-ReDiverse

## Resumen

ReDiverse-FT para Kandinsky 6.0 FastGen-PDD es un adaptador LoRA de rango 32 publicado por ReDiverse (Universidad de Illinois en Urbana-Champaign, fal y Universidad Johns Hopkins) que restaura diversidad en el generador de vídeo destilado Kandinsky 6.0 FastGen-PDD. El modelo base genera vídeos de 5 segundos a 864×480 píxeles con audio en 8 pasos de muestreo y sin CFG, pero con una diversidad entre semillas notablemente inferior a la de su profesor, Kandinsky 6.0 Pro (50 pasos).

El adaptador actúa en un único punto del proceso: `visual_transformer_blocks.55` (de 60) durante el primer paso de los 8 de muestreo. Se entrena para igualar las activaciones del bloque 55 del profesor en su paso 6, corrigiendo la concentración de varianza detectada en el estudiante. Los otros siete pasos ejecutan el estudiante sin cambios.

Es relevante porque demuestra que la pérdida de diversidad introducida por la destilación por decodificación paralela puede corregirse localmente, con un LoRA de 190,8 M de parámetros y 764 MB, sin reentrenar el modelo completo ni alterar el pipeline de inferencia. En los 48 prompts retenidos de VBench, la métrica DINO sube de 36,2 a 41,9.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer de vídeo espaciotemporal (`visual_transformer_blocks.55` del modelo base Kandinsky 6.0 FastGen-PDD) |
| Parametros totales | 190,8 M (adaptador LoRA en fp32); el modelo base no indica su cifra en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de vídeo, no de texto) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en fp32; no se documentan cuantizaciones del base) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`kandinsky-6.0-fastgen-pdd-rediverse.safetensors`, 764 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con 190,8 M de parámetros en fp32 aplicado al flujo de vídeo de los bloques 0–55 del transformer visual del estudiante. Se entrena para que las activaciones del bloque 55 en el primer paso de muestreo coincidan con las del profesor Kandinsky 6.0 Pro en su paso 6 de 50 (Euler, shift 5, CFG 5). El diagnóstico previo mediante probing de activaciones identificó el bloque 55 (de 60) como el punto donde la varianza del estudiante está más concentrada que la del profesor en cuatro de los seis prompts de desarrollo.

La inferencia combina el adaptador con el modelo base en escala 1 durante el primer paso; los pasos 2 a 8 ejecutan el estudiante original. El estudiante de base es una destilación por decodificación paralela en 8 pasos sin CFG que produce clips de 5 segundos a 864×480 y 24 fps con pista de sonido. No se detalla en la información disponible la composición del dataset de entrenamiento, el número de tokens o muestras ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de vídeo texto-a-vídeo de 5 segundos a 864×480 y 24 fps (121 fotogramas).
- Generación de vídeo con audio (`text-to-audio-video`), aunque la pista sonora no se evaluó en el informe de resultados.
- Aumento de la diversidad entre semillas para un mismo prompt: DINO sube 5,7 ± 1,9 puntos en el conjunto retenido.
- Mantenimiento de la alineación texto-vídeo (CLIPScore 28,25 frente a 28,29 del estudiante) y de la consistencia temporal (0,959 frente a 0,973).
- Inferencia en 8 pasos sin guiado libre de clasificador (CFG), lo que reduce coste computacional frente al profesor de 50 pasos con CFG 5.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento; es un modelo generativo de medios, no un modelo de lenguaje.

## Casos de uso

- Generación de variantes creativas a partir de un mismo prompt: al elevar la diversidad entre semillas (DINO de 36,2 a 41,9), permite obtener distintos clips para una misma descripción sin cambiar el texto, útil en publicidad y prototipado de guiones.
- Producción de vídeo corto para redes sociales: clips de 5 segundos a 864×480 y 24 fps con sonido generados en 8 pasos, adecuados para formatos de feed y pruebas de concepto.
- Exploración de storyboards: generar varias interpretaciones visuales de una escena antes de fijar el diseño de producción, aprovechando que el adaptador solo afecta al primer paso y el coste adicional es mínimo.
- Investigación en destilación de modelos generativos: el adaptador sirve como caso reproducible de corrección local de diversidad mediante probing de activaciones, con código y paper publicados.
- Integración en pipelines de generación por lotes: al no requerir CFG y mantener 8 pasos, el coste por clip es bajo y el adaptador se carga como un safetensors de 764 MB en el framework `fastgen`.
- Evaluación comparativa de modelos de vídeo: permite medir el impacto de un LoRA de un solo paso sobre métricas estándar (DINO, Vendi, V-JEPA, CLIP, TCons) con el protocolo descrito por los autores.

## Benchmarks y rendimiento

Conjunto retenido: 48 prompts de VBench (índices 3, 9, 15, …, 285) × 4 clips = 192 vídeos por fila. 121 fotogramas a 864×480, 24 fps. DINO y V-JEPA multiplicados por 100; CLIP es CLIPScore (ViT-B/32, ×100); TCons es la similitud coseno media de características CLS de DINOv2 entre fotogramas consecutivos.

| Modelo | DINO | Vendi | V-JEPA | CLIP | TCons |
|---|---:|---:|---:|---:|---:|
| Kandinsky 6.0 FastGen-PDD (8 pasos) | 36,2 | 2,16 | 15,4 | 28,29 | 0,973 |
| + ReDiverse (FT) | 41,9 | 2,32 | 16,5 | 28,25 | 0,959 |

Conjunto de desarrollo: 6 prompts de VBench (índices 10, 30, 60, 120, 160, 180) × 8 clips = 48 vídeos. Los prompts se usaron también para elegir la configuración publicada, por lo que las cifras son optimistas.

| Modelo | DINO | Vendi | V-JEPA | CLIP | TCons | Brecha DINO cerrada |
|---|---:|---:|---:|---:|---:|---:|
| Kandinsky 6.0 FastGen-PDD (8 pasos) | 24,5 | 2,26 | 14,6 | 29,69 | 0,982 | 0 % |
| + ReDiverse (FT) | 31,6 | 2,69 | 15,0 | 29,20 | 0,972 | 61 % |
| Kandinsky 6.0 Pro (profesor, 50 pasos) | 36,2 | 2,72 | 18,3 | 29,52 | 0,982 | — |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El adaptador pesa 764 MB en fp32, pero el requisito dominante es el del modelo base, que no se especifica.
- GPU recomendadas: no disponible. El informe no indica modelos de GPU concretos.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y no se documenta.
- Opciones de despliegue: el adaptador usa la librería `fastgen` y se carga en escala 1 sobre `kandinskylab/Kandinsky-6.0-FastGen-PDD`. No se documentan soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El estudiante ejecuta 8 pasos sin CFG frente a los 50 pasos con CFG 5 del profesor, pero no se publican tiempos absolutos.

## Comparativa con modelos similares

| Modelo | Pasos / CFG | DINO (retenido) | Vendi | CLIP | TCons | Licencia |
|---|---|---:|---:|---:|---:|---|
| Kandinsky 6.0 FastGen-PDD | 8 / sin CFG | 36,2 | 2,16 | 28,29 | 0,973 | no disponible en la informacion |
| + ReDiverse (FT) | 8 / sin CFG | 41,9 | 2,32 | 28,25 | 0,959 | MIT (adaptador) |
| Kandinsky 6.0 Pro (profesor) | 50 / CFG 5 | no evaluado en retenido; 36,2 en desarrollo | 2,72 (desarrollo) | 29,52 (desarrollo) | 0,982 (desarrollo) | no disponible en la informacion |

No se han identificado en la información disponible otros adaptadores o modelos comparables de la misma categoría (restauración de diversidad en generadores de vídeo destilados).

## Limitaciones y advertencias

- La consistencia temporal solo cumple por un margen estrecho: TCons 0,9588 frente a un límite de 0,9584 (valor del estudiante menos 0,015).
- La ganancia en DINO depende de un subconjunto de prompts: sin los 5 de mayor mejora, baja a 3,0 ± 1,6 puntos.
- La mejora en V-JEPA (+1,1 ± 0,7) no alcanza dos errores estándar, por lo que no es estadísticamente concluyente.
- En un recuento manual posterior a los resultados (no parte del test), 19 de 192 clips de ReDiverse omiten algún elemento nombrado en el prompt, frente a 13 de 192 del estudiante.
- No se evaluó la pista de audio generada; no hay garantía de calidad sonora.
- Los cuatro prompts de diseño muestran que el estudiante genera vídeos más similares entre semillas que el profesor; el adaptador solo corrige parcialmente esa brecha (61 % en desarrollo).
- No hay información sobre sesgos, idiomas soportados ni restricciones adicionales de uso comercial más allá de la licencia MIT.
- Las métricas de desarrollo son optimistas porque esos prompts se usaron para seleccionar la configuración publicada.
- El adaptador solo actúa en el primer paso de muestreo y en el bloque 55; otros modos de degradación de diversidad no están cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReDiverse/Kandinsky-6.0-FastGen-PDD-ReDiverse
- Licencia MIT: https://huggingface.co/ReDiverse/Kandinsky-6.0-FastGen-PDD-ReDiverse/blob/main/LICENSE
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-6.0-FastGen-PDD
- Profesor: https://huggingface.co/kandinskylab/Kandinsky-6.0-Pro-5s-Diffusers
- Paper (arXiv 2611.18550): https://arxiv.org/abs/2611.18550
- Código en GitHub: https://github.com/H-furkan/rediverse
- Página del proyecto: https://rediverse-distillation.github.io/rediverse-distillation/
- Organización ReDiverse en Hugging Face: https://huggingface.co/ReDiverse
