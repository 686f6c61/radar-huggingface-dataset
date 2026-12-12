# TamAko783/anomalies-diffusion-dae-baseline

## Resumen

`anomalies-diffusion-dae-baseline` es un checkpoint de investigación publicado por el usuario TamAko783 (bajo el paraguas "Experimental Machines") que implementa un autoencoder desantificador (denoising autoencoder, DAE) con arquitectura U-Net para la localización no supervisada de anomalías en resonancia magnética cerebral. El modelo se entrena únicamente con volúmenes sanos del dataset IXI (319 sujetos, T2) durante 20.000 pasos y sirve como línea base barata frente a la que se compara un detector basado en difusión (`anomalies-diffusion-andi`). No es un modelo de difusión pese a la etiqueta del repositorio.

El interés del checkpoint es metodológico más que de producto: documenta con detalle los resultados de una comparación controlada entre un DAE y un modelo de difusión en la misma tarea, incluyendo auditorías de calibración conforme, análisis de sesgo por grupo y estudios de ablación. Los pesos ocupan 7,7 MB y el modelo se ejecuta en 0,23 s por volumen en una GPU L4, lo que lo convierte en una referencia útil para quien quiera reproducir o contrastar pipelines de detección de anomalías en imagen médica.

La model card es explícita: es un artefacto de investigación, no validado para uso clínico, con solo 20 volúmenes de test con lesión (esclerosis múltiple, MSLUB) y selección de checkpoint ruidosa sobre 10 escaneos. La licencia es CC BY-SA 3.0 por precaución, al derivarse de IXI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder desantificador (denoising autoencoder) con red U-Net (`uadcal.detectors.dae.UNet`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen 3D, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se infiere que se usa en float16/float32, sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo de imagen médica) |
| Licencia | cc-by-sa-3.0 |
| Formato de pesos | safetensors (`best_model.safetensors`, 7,7 MB) |

## Arquitectura y entrenamiento

El modelo es un U-Net 3D que actúa como autoencoder desantificador: se le añade ruido de tipo "coarse noise" a la imagen de entrada y se entrena para reconstruir el volumen limpio. La anomalía se detecta por el error de reconstrucción, de modo que las regiones que el modelo no ha visto durante el entrenamiento (lesiones) generan un error mayor. El checkpoint publicado corresponde al paso 5.000 de un entrenamiento de 20.000 pasos, seleccionado por precisión media por vóxel (AP) sobre 10 sujetos de validación de MSLUB (AP 0,043 en el paso 5.000 frente a 0,030, 0,019 y 0,026 en los pasos 10.000, 15.000 y 20.000 respectivamente).

Los datos de entrenamiento son 319 sujetos sanos del dataset IXI (T2), procedentes de tres sitios (Guys, HH, IOP). No se documenta el número de tokens ni composición adicional porque no aplica a un modelo de imagen. La innovación técnica relevante no está en la arquitectura sino en el protocolo experimental: calibración conforme sobre datos sanos, auditoría de sesgo por sitio, edad y sexo, y comparación emparejada con un detector de difusión. El estudio de ablación `qmr-v1`/`qmr-v2` documenta intentos fallidos de objetivos alineados con calibración y de normalización por vóxel, con resultados cuantificados.

## Capacidades

- Detección y localización de anomalías en volúmenes de RM cerebral mediante error de reconstrucción.
- Segmentación a nivel de vóxel (mapa de anomalía) y agregación a nivel de escaneo (AUROC).
- Funciona en modo no supervisado: solo requiere imágenes sanas para el entrenamiento.
- Inferencia rápida: 0,23 s por volumen en una NVIDIA L4.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking", visión natural, audio ni otras capacidades multimodales fuera del dominio de imagen médica.

## Casos de uso

- Línea base en investigación de detección de anomalías: sirve como referencia barata contra la que medir modelos más caros (difusión, transformers) en la misma tarea y dataset, con métricas ya publicadas (AP 0,079, Dice 0,107, AUROC 0,600).
- Prototipado rápido de pipelines de imagen médica: al ejecutarse en 0,23 s por volumen en una L4, permite iterar sobre preprocesado, umbrales y métricas sin coste de cómputo apreciable.
- Auditoría de calibración conforme: el repositorio incluye el estudio `anomalies-diffusion-calibration`, donde el umbral calibrado sobre sanos mantiene una tasa de falsos positivos del 0,035 con alpha 0,05 y 0,10 sobre 86 escaneos sanos; útil para quien quiera reproducir garantías de FPR en su propio dominio.
- Estudio de sesgo por grupo: el modelo y su protocolo permiten auditar disparidades por sitio, edad y sexo, aunque la model card advierte que el tamaño muestral es insuficiente para confirmar sesgos.
- Docencia y reproducción de experimentos: el coste total del proyecto (~15,4 h de GPU, ~9,70 USD en Runpod) y la trazabilidad de cada etapa lo hacen adecuado para cursos o talleres sobre evaluación rigurosa en IA médica.
- Comparación de objetivos de entrenamiento: los estudios `qmr-v1` y `qmr-v2` documentan que un objetivo alineado con calibración (QMR) colapsa a Dice 0,000, y que BCE sobre logits en float32 recupera Dice ~0,021; material útil para quien diseñe funciones de pérdida en detección de anomalías.
- Evaluación de robustez ante cambio de dominio: el contraste IXI (entrenamiento) frente a MSLUB (test, distinto fabricante de escáner) permite estudiar cómo se degrada un detector cuando cambia el dominio, un problema habitual en despliegues reales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 20 escaneos de test de MSLUB (media e intervalo de confianza bootstrap del 95 % sobre sujetos):

| Metrica | DAE | Baseline de intensidad |
|---|---|---|
| AP por vóxel | 0,079 [0,036; 0,132] | 0,022 |
| Dice (umbral ajustado en validación) | 0,107 | 0,048 |
| AUROC por escaneo (dominio + lesión) | 0,600 | 0,655 |
| Recall de componentes de lesión | 8,4 % | 42,7 % |
| Segundos por volumen (L4) | 0,23 | 0,02 |

Comparación con el detector de difusión del mismo autor:

| Modelo | AP | Dice | AUROC | s/volumen |
|---|---|---|---|---|
| DAE (paso 5.000) | 0,079 | 0,107 | 0,600 | 0,23 |
| ANDi difusión, 20k pasos | 0,084 | 0,120 | 0,701 | 4,84 |
| ANDi difusión, 60k pasos | 0,090 | 0,125 | 0,707 | no disponible |

La mejora de ANDi-60k frente al DAE en AP es de +0,011 con IC [-0,036; +0,056], no significativa, a un coste ~21 veces mayor. En el umbral calibrado solo con sanos, el DAE obtiene Dice 0,032 sobre lesiones de EM, lo que la model card atribuye probablemente a cambio de escáner (no testeado).

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; con 7,7 MB de pesos y volúmenes T2 de RM, cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: NVIDIA L4 (usada en los experimentos, 0,23 s por volumen); cualquier GPU consumer moderna (RTX 3060, 4060, 4090) es suficiente para inferencia.
- Cabe en GPU consumer: sí, sin restricciones prácticas.
- Opciones de despliegue: al ser un U-Net en safetensors, se carga con PyTorch directamente; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: 0,23 s por volumen en L4; coste aproximado de 0,00004 USD por escaneo a precio de lista de Runpod.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | AP (MSLUB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DAE baseline (este) | U-Net desantificador | no disponible | no aplica | 0,079 | CC BY-SA 3.0 | Hugging Face |
| ANDi (`anomalies-diffusion-andi`) | Difusión | no disponible | no aplica | 0,084 (20k) / 0,090 (60k) | no disponible en la información | Hugging Face (mismo autor) |
| Baseline de intensidad | Estadístico simple | no aplica | no aplica | 0,022 | no disponible | Referencia interna del estudio |

No se dispone de comparación con detectores de anomalías médicas de terceros (por ejemplo, Autoencoders variacionales o modelos tipo f-AnoGAN) en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico; la model card lo etiqueta explícitamente como "research only".
- Entrenado en un único conjunto de sitios (IXI Guys/HH/IOP); el test procede de otro fabricante de escáner (MSLUB), lo que confunde la separación a nivel de escaneo con cambio de dominio.
- Solo 20 escaneos con lesión en el test y una única población de lesión (esclerosis múltiple); la selección de checkpoint se hizo sobre 10 escaneos, lo que la propia model card califica de ruidosa.
- Recall de componentes de lesión muy bajo (8,4 %), inferior al baseline de intensidad (42,7 %).
- El umbral calibrado solo con sanos deja el detector casi silencioso sobre MSLUB (Dice 0,032), probablemente por cambio de escáner.
- La auditoría de sesgo por grupo está infracapacitada; no se confirma disparidad, pero tampoco se descarta.
- Licencia CC BY-SA 3.0: impone compartir-al-igual las obras derivadas, lo que puede condicionar su uso comercial o su integración en productos propietarios.
- No es un modelo de difusión pese a la etiqueta del repositorio; conviene no confundirlo con `anomalies-diffusion-andi`.
- El repositorio pesa 0,0 GB en el momento de la consulta y tiene 0 descargas y 0 likes, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TamAko783/anomalies-diffusion-dae-baseline
- Modelo de difusión comparado (mismo autor): https://huggingface.co/TamAko783/anomalies-diffusion-andi
- Estudio de calibración: https://huggingface.co/TamAko783/anomalies-diffusion-calibration
- Dataset IXI (entrenamiento): no disponible en la información proporcionada
- Dataset MSLUB (test): no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponible en la información proporcionada
