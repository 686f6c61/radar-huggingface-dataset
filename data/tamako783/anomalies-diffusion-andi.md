# TamAko783/anomalies-diffusion-andi

## Resumen

ANDi (anomalies-diffusion-andi) es un modelo de difusión experimental para la detección no supervisada de anomalías en imágenes de resonancia magnética cerebral. Lo publica el autor independiente TamAko783 bajo el paraguas de "Experimental Machines" y consiste en una reimplementación independiente de la idea descrita en el artículo arXiv:2312.01904, entrenada únicamente con volúmenes sanos del dataset IXI (secuencia T2, 319 sujetos). El objetivo es aprender la distribución de cerebro sano y señalar como anómalas las regiones que el modelo no reconstruye bien, sin necesidad de ejemplos de lesión durante el entrenamiento.

Técnicamente es una U-Net de difusión pequeña (6,43 M de parámetros) que opera sobre cortes de 128x128 píxeles, con ruido gaussiano estándar y solo 20.000 pasos de entrenamiento. El autor advierte explícitamente que el modelo está infraentrenado y que sus resultados no son comparables con los del artículo original. Los pesos se distribuyen en un único fichero `best_model.safetensors` de 25,8 MB.

La relevancia es metodológica más que clínica: el repositorio documenta con detalle la selección de checkpoint, la comparación emparejada contra una línea base de autoencoder con eliminación de ruido (DAE), una auditoría de calibración con solo datos sanos y el coste computacional en una GPU L4. Es un ejemplo de reproducibilidad honesta, pero no un modelo listo para producción ni para uso clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net de difusión (denoising diffusion), clase `uadcal.detectors.andi.DenoiseUNet`, pesos EMA |
| Parámetros totales | 6,43 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada 128x128 px por corte) |
| Tipos de cuantización | no disponible (pesos en safetensors de 25,8 MB) |
| Idiomas soportados | no aplica (modelo de imagen médica) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | safetensors (`best_model.safetensors`, paso 20000) |

## Arquitectura y entrenamiento

El modelo es una U-Net de difusión de 6,43 M de parámetros que aprende a eliminar ruido gaussiano de cortes de RM cerebral de 128x128 píxeles. En inferencia se puntúa la anomalía agregando, mediante media geométrica, los errores de reconstrucción por vóxel en varios timesteps (de 125 a 26) con un stride de 10. Se entrenó durante 20.000 pasos sobre cortes T2 sanos del dataset IXI (319 sujetos), con pesos EMA. La selección de checkpoint se hizo sobre 10 sujetos de validación de MSLUB maximizando el AP por vóxel por exploración: 0,055 / 0,070 / 0,075 / 0,081 a 5k / 10k / 15k / 20k pasos, con tendencia aún creciente al detenerse, lo que confirma el infraentrenamiento.

El autor documenta diferencias deliberadas respecto al setup publicado en arXiv:2312.01904 (U-Net más pequeña, cortes de 128x128 en lugar de mayor resolución, ruido gaussiano simple, solo 20.000 pasos, agregación en media geométrica), de modo que los números no son comparables con los del artículo original. Existe una continuación de 60.000 pasos en el repo `anomalies-diffusion-andi-60k`. No se menciona uso de RLHF, DPO ni ajuste por preferencias; tampoco se detalla la composición exacta del dataset más allá de los 319 sujetos IXI T2.

## Capacidades

- Detección no supervisada de anomalías en RM cerebral: puntúa cada vóxel según el error de reconstrucción del modelo de difusión.
- Localización de lesiones: genera mapas de anomalía por vóxel y permite umbralizar para obtener máscaras.
- Puntuación a nivel de exploración (scan-level): produce una puntuación agregada para separar exploraciones con lesión de exploraciones sanas (AUROC 0,701 en MSLUB).
- Calibración con solo datos sanos: permite fijar umbrales con garantías de tasa de falsos positivos sobre población sana (FPR realizado 0,047 con alpha 0,05 y 0,128 con alpha 0,10 sobre 86 exploraciones sanas).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de imagen.
- No dispone de modo "thinking", visión general, audio ni generación de texto.

## Casos de uso

- Investigación en detección de anomalías médicas: servir de línea base reproducible para comparar métodos de difusión frente a autoencoders en localización de lesiones de esclerosis múltiple.
- Auditoría de calibración en solo-sanos: usar el modelo y su repo de calibración para estudiar cómo se comportan los umbrales conformales en datos sanos antes de tocar cohortes patológicas.
- Estudio de dataset shift entre escáneres: comparar el rendimiento sobre IXI (entrenamiento) y MSLUB (otro fabricante) para cuantificar la degradación por cambio de dominio.
- Prototipado de pipelines de imagen médica: integrar el mapa de anomalías como una etapa más en un pipeline de preprocesado y evaluación con métricas AP y Dice.
- Docencia y reproducción de artículos: el repositorio incluye el desglose de tiempo y coste en Runpod (unas 15,4 h y 9,70 USD para todos los experimentos), lo que facilita replicar el flujo con presupuesto mínimo.
- Comparación de arquitecturas generativas: usar el DAE incluido como contraste barato (0,23 s por volumen frente a 4,84 s del modelo de difusión) para estudiar el compromiso coste/rendimiento.
- Evaluación de sesgos por subgrupo: el repositorio documenta una auditoría exploratoria por sitio, edad y sexo, útil como plantilla metodológica aunque infrapotenciada.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test retenido de MSLUB (20 exploraciones con lesión, media e intervalo de confianza bootstrap del 95 % por sujeto):

| Métrica | ANDi (20k) | DAE | Línea base de intensidad |
|---|---|---|---|
| AP por vóxel | 0,084 [0,057; 0,114] | 0,079 [0,036; 0,132] | 0,022 |
| Dice (umbral ajustado en validación) | 0,120 [0,084; 0,157] | 0,107 | 0,048 |
| AUROC por exploración (dominio + lesión) | 0,701 | 0,600 | 0,655 |
| Recall de componentes de lesión | 22,4 % | 8,4 % | 42,7 % |
| Segundos por volumen (L4) | 4,84 | 0,23 | 0,02 |

Comparación emparejada ANDi menos DAE: AP +0,006 [−0,045; 0,050] y Dice +0,013 [−0,041; 0,064], no distinguibles de cero con 20 sujetos; AUROC +0,100 [0,060; 0,140], con ANDi mejor en 15 de 20 exploraciones. La continuación a 60k pasos alcanza AP 0,090, Dice 0,125 y AUROC 0,707, con una ganancia de +0,0056 AP frente a 20k (IC +0,002 a +0,010) pero a unas 21 veces el coste de inferencia del DAE. Con umbral calibrado solo con sanos, el Dice en MSLUB cae a 0,012 (ANDi-20k) y 0,032 (DAE), atribuido probablemente a cambio de escáner no testeado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 6,43 M de parámetros y cortes de 128x128, la huella es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU de referencia utilizada: NVIDIA L4 (Runpod), con 4,84 s por volumen para ANDi y 0,23 s para el DAE.
- Compatibilidad con GPU consumer: previsiblemente sí en tarjetas tipo RTX 3060 o superiores, aunque no se documenta explícitamente.
- Opciones de despliegue: no se detallan en la información disponible; el código vive en el paquete `uadcal` del autor, no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen de este tipo).
- Latencia y throughput: 4,84 s por volumen en L4 para ANDi-20k; coste aproximado de 0,0008 USD por volumen a precio de lista de L4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento (AP vóxel, MSLUB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANDi (este) | 6,43 M | cortes 128x128 | 0,084 (20k) / 0,090 (60k) | CC BY-SA 3.0 | Hugging Face |
| DAE (línea base del mismo repo) | no disponible | cortes 128x128 | 0,079 | CC BY-SA 3.0 (repo) | mismo repo |
| Línea base de intensidad | no aplica | cortes 128x128 | 0,022 | no aplica | mismo repo |
| ANDi original (arXiv:2312.01904) | no disponible | no disponible | no comparable (setup distinto) | no disponible | paper |

No se dispone de comparación con otros modelos públicos de detección de anomalías en RM bajo la misma partición de evaluación.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: el autor indica explícitamente "Research only. Not validated for clinical use."
- Infraentrenado: la curva de AP seguía subiendo a 20.000 pasos; el autor lo reconoce y ofrece una continuación a 60k.
- Selección de checkpoint ruidosa y con solo 10 sujetos de validación.
- Evaluación con 20 exploraciones de lesión de una única población (esclerosis múltiple) y un único fabricante de escáner distinto al de entrenamiento.
- No demuestra superioridad frente al DAE en localización: las diferencias de AP y Dice no son distinguibles de cero; solo el AUROC por exploración muestra ventaja, y puede estar confundido por el cambio de dominio.
- Con umbral calibrado solo con sanos, el Dice en MSLUB cae a 0,012, lo que sugiere un fuerte impacto del cambio de escáner (no testeado formalmente).
- La auditoría de sesgos por grupo está infrapotenciada: solo un hallazgo nominal no corregido (edad 40-59 frente a menores de 40 en ANDi, alpha 0,10).
- Licencia CC BY-SA 3.0 impuesta por precaución al derivar de IXI: obliga a compartir obras derivadas bajo la misma licencia, lo que condiciona el uso comercial.
- Sin código upstream copiado porque el repositorio original no tenía licencia; la reimplementación no reproduce el setup publicado.
- No hay información sobre sesgos demográficos más allá de la auditoría exploratoria mencionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TamAko783/anomalies-diffusion-andi
- Continuación a 60k pasos: repo `anomalies-diffusion-andi-60k` del mismo autor (referenciado en la model card)
- Auditoría de calibración: repo `anomalies-diffusion-calibration` del mismo autor (referenciado en la model card)
- Artículo de referencia: https://arxiv.org/abs/2312.01904
- Dataset IXI: no disponible enlace directo en la información proporcionada
- Dataset MSLUB: no disponible enlace directo en la información proporcionada
