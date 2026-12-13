# taurusduan/rh-h3-speed-slider-1.1-lora

## Resumen

`rh-h3-speed-slider-1.1-lora` es un adaptador LoRA publicado por el usuario taurusduan (autoría original de RunningHub, cuenta @T8star-Aix) para el modelo de generación de vídeo minimax-h3. No se trata de un modelo de lenguaje ni de un modelo base autónomo, sino de un ajuste fino ligero de aproximadamente 10 MiB que se carga sobre el modelo original para modificar un aspecto concreto de su comportamiento: el control de la velocidad de movimiento en los vídeos generados.

El adaptador se distribuye en formato safetensors y está etiquetado para su uso en ComfyUI, además de poder cargarse en la plataforma RunningHub. Su función es actuar como un control deslizante (slider) que permite ajustar la intensidad del movimiento de la escena generada sin necesidad de reentrenar el modelo base ni de modificar los prompts de forma agresiva.

La relevancia de esta ficha es limitada en el contexto de modelos de IA generativa de texto o código: se trata de un artefacto muy específico del ecosistema de generación de vídeo, con escasa documentación técnica, sin datos de entrenamiento publicados y sin información sobre licencia, idiomas o benchmarks. La información disponible en la model card es mínima y de carácter comercial-promocional.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre minimax-h3 |
| Parametros totales | no disponible (peso del adaptador: ~10 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se indica que se siga la licencia del proyecto original o upstream) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base minimax-h3 para modificar su comportamiento sin alterar los pesos originales. El tamaño del fichero (`H3_speed_slider_1.1.safetensors`, 10 MiB) es coherente con un adaptador de rango bajo aplicado a un subconjunto de capas, no con un ajuste completo del modelo.

No se dispone de información sobre el dataset de entrenamiento, el número de pasos, la composición de los datos, el uso de RLHF/DPO ni de innovaciones técnicas concretas. La model card únicamente indica que el modelo se ha afinado a partir de minimax-h3 y que el entrenamiento puede realizarse en la plataforma RunningHub, sin detallar hiperparámetros ni metodología. La funcionalidad declarada es la de un slider de velocidad de movimiento, lo que sugiere que el adaptador modula la representación interna asociada a la dinámica temporal de los fotogramas generados.

## Capacidades

- Control de la velocidad de movimiento en la generación de vídeo con minimax-h3, actuando como slider ajustable.
- Integración en flujos de trabajo de ComfyUI como nodo LoRA.
- Carga en la plataforma RunningHub y uso mediante su API.
- No es un modelo de texto: no genera lenguaje, código ni razonamiento.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico.
- No se documentan capacidades multilingües ni modos de razonamiento (thinking mode).
- No se documentan capacidades de visión, audio ni otras modalidades más allá de la generación de vídeo del modelo base.

## Casos de uso

- Ajuste de la dinámica temporal en postproducción de vídeo generado: el adaptador permite reducir o aumentar la velocidad aparente del movimiento de una escena sin regenerar el clip desde cero, lo que agiliza iteraciones en estudios de animación o publicidad.
- Creación de variantes de un mismo plano: partiendo de una misma semilla y prompt, se pueden producir versiones con distinta intensidad de movimiento para elegir la más adecuada en montaje.
- Prototipado rápido en ComfyUI: al ser un LoRA de 10 MiB, se carga y descarga rápidamente en grafos de ComfyUI, lo que facilita experimentar con distintos valores del slider en un mismo pipeline.
- Generación de contenido para redes sociales: permite producir clips con movimiento más pausado o más enérgico según el formato y la plataforma destino, manteniendo coherencia con el modelo base.
- Integración vía API en RunningHub: equipos sin infraestructura GPU propia pueden invocar el modelo y el adaptador a través de la API de la plataforma para automatizar la generación de vídeo.
- Docencia y experimentación con LoRA: sirve como ejemplo práctico de adaptador de bajo rango aplicado a un modelo de vídeo, útil para demostrar cómo un slider modifica un atributo concreto sin reentrenar el modelo base.
- Pruebas de control fino en investigación de generación de vídeo: permite estudiar cómo varía la percepción de velocidad y la estabilidad temporal al modificar un único factor, aunque sin métricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador por separado; depende íntegramente de los requisitos de minimax-h3, que no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el adaptador en sí ocupa unos 10 MiB, pero el modelo base condiciona el requisito real.
- Opciones de despliegue: ComfyUI (nodo LoRA), plataforma RunningHub y su API; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables aquí).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-h3-speed-slider-1.1-lora | LoRA sobre minimax-h3 | ~10 MiB (adaptador) | no disponible | no disponible | Hugging Face, RunningHub, ComfyUI |
| Motion Speed Slider for H3 Minimax (by fos) | LoRA sobre minimax-h3 | no disponible | no disponible | no disponible | Civitai |
| minimax-h3 (modelo base) | Modelo de generación de vídeo | no disponible | no disponible | no disponible | no disponible en la información |

No se dispone de datos de rendimiento ni de parámetros del modelo base que permitan una comparación cuantitativa. La alternativa más directa identificada es el slider de Civitai referenciado en la propia model card, del que no se detallan especificaciones.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- Documentación mínima: la model card no detalla dataset, hiperparámetros ni metodología de entrenamiento, lo que impide reproducir el ajuste.
- Licencia no especificada: se remite a la licencia del proyecto original o upstream; es imprescindible verificar la licencia de minimax-h3 antes de cualquier uso comercial.
- Dependencia total del modelo base: el adaptador no funciona de forma aislada y su comportamiento está condicionado por la versión concreta de minimax-h3 utilizada.
- Riesgo de artefactos: al modificar la dinámica temporal, pueden aparecer inconsistencias o parpadeos en el vídeo generado, aunque no se documentan evaluaciones al respecto.
- Sin métricas de calidad publicadas: no hay evidencia cuantitativa de mejora frente a no usar el adaptador.
- Sesgos: no documentados; al depender del modelo base, hereda los sesgos de este, que no se detallan.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí puede producir contenido visual incoherente con el prompt si el slider se lleva a valores extremos.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/taurusduan/rh-h3-speed-slider-1.1-lora
- Modelo original en RunningHub: https://www.runninghub.cn/model/public/2102025667339702273
- Slider de referencia en Civitai: https://civitai.com/models/2951265/motion-speed-slider-for-h3-minimax-by-fos?modelVersionId=3342524
- Página del autor en RunningHub: https://www.runninghub.cn/user-center/1819214514410942465
- RunningHub International: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentación de la API (EN): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentación de la API (CN): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
