# soumickmj/MIRTO-cDDPM

## Resumen

MIRTO-cDDPM es un modelo de difusión condicionada (cDDPM, *conditioned Denoising Diffusion Probabilistic Model*) entrenado para la detección no supervisada de anomalías en resonancias magnéticas cerebrales (MRI) ponderadas en T2. Lo publica el usuario soumickmj como parte del proyecto MIRTO, y no por los autores originales del método. La idea central es reconstructiva: el modelo genera una versión "sana" de un corte cerebral condicionada por un código del propio corte, y el mapa de anomalías se obtiene como la diferencia entre la reconstrucción y la imagen original.

El modelo tiene 55,5 millones de parámetros y se distribuye en un único fichero `model.safetensors` de 222 MB. Está entrenado sobre el dataset IXI (MRI T2 de 1,5 T y 3 T) y opera únicamente sobre las 100 porciones centrales del volumen, con entrada en espacio SRI24 y cráneo ya eliminado. Su relevancia radica en que ofrece un pipeline reproducible (semilla de ruido fija) para investigación en detección de anomalías sin etiquetas, aunque con restricciones claras: es solo para investigación y no es un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión condicionada (cDDPM) para segmentación de anomalías por reconstrucción |
| Parametros totales | 55.512.977 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de imagen médica) |
| Licencia | CC BY-SA 4.0 (pesos); el código de los autores no declara licencia |
| Formato de pesos | safetensors (`model.safetensors`, 222 MB) |

## Arquitectura y entrenamiento

Se trata de un modelo de difusión condicionada al estilo cDDPM: un proceso de denoising que reconstruye una versión sana del corte cerebral a partir de un código latente del propio corte. La anomalía se detecta por diferencia entre la reconstrucción y la entrada original, lo que permite un enfoque no supervisado que no requiere ejemplos etiquetados de patología durante el entrenamiento.

El entrenamiento se realizó sobre el dataset IXI, con imágenes T2 de 1,5 T (Guys) y 3 T (Hammersmith). La entrada debe ser MRI cerebral T2 con cráneo eliminado y en espacio SRI24; el pipeline MIRTO se encarga de preparar escaneos crudos. El modelo solo procesa las 100 porciones centrales del volumen. La inferencia es repetible porque el ruido está sembrado, de modo que un mismo escaneo produce el mismo mapa en el mismo tipo de dispositivo (CPU y GPU pueden diferir). No se dispone de datos sobre número de tokens, composición exacta del dataset ni uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Detección no supervisada de anomalías en MRI cerebral T2 mediante reconstrucción y diferencia.
- Generación de mapas de anomalía por corte a partir de la reconstrucción de una versión sana.
- Procesamiento de volúmenes en espacio SRI24 con cráneo eliminado.
- Inferencia reproducible mediante semilla de ruido fija.
- No soporta tool calling, function calling ni agentes (no es un modelo de lenguaje).
- No soporta capacidades multilingües ni de texto.
- No dispone de modo de razonamiento ni visión general fuera del dominio MRI.

## Casos de uso

- Investigación en detección de anomalías cerebrales: el modelo permite generar mapas de diferencia entre la reconstrucción sana y el escaneo original, útil para estudiar patologías sin necesidad de etiquetas.
- Validación de pipelines de neuroimagen: sirve como componente reproducible en flujos de preprocesado (SRI24, skull-stripping) para comprobar la coherencia de los resultados.
- Benchmarking de métodos de anomalía no supervisada: al ser un cDDPM con pesos públicos, permite comparar frente a otros métodos de reconstrucción en el mismo dataset IXI.
- Docencia y formación en modelos de difusión aplicados a imagen médica: el tamaño reducido (55,5 M de parámetros) facilita su ejecución en entornos académicos.
- Prototipado de herramientas de apoyo a la revisión radiológica en investigación: los mapas de anomalía pueden servir como señal auxiliar en estudios exploratorios, nunca para diagnóstico.
- Reproducción de resultados científicos: la inferencia con ruido sembrado permite replicar experimentos del paper arXiv:2610.02136 en el mismo tipo de dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 55,5 M de parámetros y pesos en safetensors de 222 MB, el modelo es ligero y cabe holgadamente en GPU de consumo.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con unos pocos GB de VRAM debería ser suficiente, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, RTX 30/40), aunque no hay datos oficiales de requisitos.
- Opciones de despliegue: pipeline MIRTO (`mirto weights fetch --method cddpm`, `mirto upstream fetch --method cddpm`, `mirto infer`) o el contenedor publicado en `soumickmj/MIRTO-containers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia cualitativa, el modelo se enmarca en la familia de métodos de detección de anomalías por reconstrucción con modelos de difusión condicionada (cDDPM), y el propio autor cita el repositorio de los autores originales del método (`FinnBehrendt/Conditioned-Diffusion-Models-UAD`) como referencia, pero no se ofrecen métricas comparativas con alternativas concretas.

## Limitaciones y advertencias

- Solo para investigación: no es un dispositivo médico y no debe usarse para diagnóstico ni decisiones de tratamiento.
- Un mapa limpio no implica un cerebro sano; la ausencia de anomalía detectada no tiene valor clínico.
- Entrada restringida: requiere MRI T2 con cráneo eliminado en espacio SRI24; el pipeline MIRTO prepara escaneos crudos, pero el modelo no acepta otras modalidades ni formatos directamente.
- Solo procesa las 100 porciones centrales del volumen, por lo que las regiones periféricas quedan fuera del análisis.
- La reproducibilidad depende del dispositivo: CPU y GPU pueden producir mapas distintos pese al ruido sembrado.
- Licencia de pesos CC BY-SA 4.0 (compartir igual); el código de los autores no declara licencia, lo que introduce incertidumbre para uso comercial.
- Riesgo de sesgo por el dataset de entrenamiento (IXI, T2, 1,5 T y 3 T), que puede no representar otras poblaciones o equipos.
- No se han publicado benchmarks ni métricas de rendimiento en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/soumickmj/MIRTO-cDDPM
- Paper (arXiv): https://arxiv.org/abs/2610.02136
- Código y documentación MIRTO: https://github.com/soumickmj/MIRTO
- Contenedor: https://huggingface.co/soumickmj/MIRTO-containers
- Código de los autores del método: https://github.com/FinnBehrendt/Conditioned-Diffusion-Models-UAD
- Cita: Behrendt et al., *Guided reconstruction with conditioned diffusion models for unsupervised anomaly detection in brain MRIs*, Computers in Biology and Medicine 2025, doi:10.1016/j.compbiomed.2025.109660
