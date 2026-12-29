# StatsGary/smolvlm-500m-vizwiz-vqa

## Resumen

`StatsGary/smolvlm-500m-vizwiz-vqa` es un ajuste fino mediante LoRA de HuggingFaceTB/SmolVLM-500M-Instruct, orientado a la tarea de respuesta visual a preguntas (VQA) del conjunto VizWiz: preguntas sobre fotografías tomadas por personas ciegas o con baja visión. El modelo devuelve respuestas cortas (una a tres palabras) y puede declarar "unanswerable" cuando la imagen no aporta información suficiente. Lo publica StatsGary como tutorial de la serie hug-and-tune (cuaderno 20) y lo distribuye con licencia CC BY 4.0.

El interés técnico está en que demuestra que un modelo de visión-lenguaje de 500 millones de parámetros puede superar ampliamente a un modelo del mismo tamaño sin ajuste (0,702 frente a 0,254 de exactitud en el conjunto de validación oficial de VizWiz, 4.319 preguntas) e incluso a SmolVLM-2.2B sin ajuste (0,358), con especial mejora en la detección de preguntas no respondibles (recall de 0,921). El adaptador LoRA se fusiona en un modelo estándar, por lo que se carga como cualquier modelo de transformers con `AutoModelForImageTextToText`.

Es relevante como referencia reproducible y de bajo coste de cómputo (158 minutos de entrenamiento en una GPU T4) para la investigación en accesibilidad visual, aunque su naturaleza de material didáctico y sus limitaciones (solo inglés, respuestas muy breves) lo descartan para uso en producción como dispositivo de asistencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Idefics3/SmolVLM): codificador de imagen congelado + modelo de lenguaje ajustado con LoRA y fusionado |
| Parametros totales | 500 millones nominales (según el nombre del modelo base); el tamaño exacto no está verificado |
| Parametros activos | No aplica (no es un modelo de mezcla de expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el repo contiene safetensors en fp16 |
| Idiomas soportados | Inglés únicamente (según la sección de limitaciones) |
| Licencia | CC BY 4.0 (modelo base SmolVLM bajo Apache 2.0; datos VizWiz-VQA bajo CC BY 4.0) |
| Formato de pesos | safetensors (tamaño del repo: 1,0 GB) |

## Arquitectura y entrenamiento

Se trata de un ajuste fino del modelo base HuggingFaceTB/SmolVLM-500M-Instruct, que combina un codificador de imagen con un modelo de lenguaje pequeño mediante la arquitectura de la familia Idefics3. El ajuste se realizó con LoRA de rango 32, alpha 64 y dropout 0,05 aplicado a todas las matrices de atención y de feed-forward del modelo de lenguaje, manteniendo congelado el codificador de imagen. Posteriormente, el adaptador se fusionó en el modelo estándar para facilitar la distribución.

El conjunto de entrenamiento consta de 19.738 preguntas de VizWiz (conjunto de entrenamiento), tras eliminar 185 preguntas cuya imagen también aparece en el conjunto de test y reservar 600 para validación. La respuesta objetivo es la respuesta más común de las 10 respuestas normalizadas por pregunta. Se entrenó durante 2 épocas, con tamaño de lote 8 × 2 de acumulación, tasa de aprendizaje 0,0002 con decaimiento coseno, en fp16, eligiendo la mejor época en validación (precisión por época: 0,6925 y 0,6938). El coste total fue de 158 minutos en una GPU T4.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre fotografías de escenas cotidianas, en formato de una a tres palabras.
- Clasificación de preguntas como "unanswerable" cuando la imagen no contiene información suficiente para responder.
- Razonamiento visual limitado a identificación de objetos, lectura de texto grande, color, cantidad y estado de elementos visibles.
- Respuesta en formato conversacional, mediante plantilla de chat de transformers.
- No soporta tool calling ni function calling (no mencionado en la información disponible).
- No soporta modo de razonamiento extendido ni cadenas multi-paso.
- No dispone de capacidades de audio.
- Multilingüe: no; solo inglés.

## Casos de uso

- Prototipado de asistentes de accesibilidad visual: un investigador puede evaluar en una GPU T4, en menos de tres horas de entrenamiento, cómo un modelo de 500M responde a preguntas de usuarios con baja visión sobre fotos tomadas con un móvil, como punto de partida para experimentos de mayor escala.
- Evaluación comparativa de VQA en dispositivos de acceso (edge): el modelo cabe en una GPU de consumo y permite medir latencia y cualidad de respuesta en escenas reales de VizWiz antes de elegir un modelo mayor.
- Investigación sobre calibración de la respuesta "unanswerable": con un recall de 0,921 en preguntas no respondibles, sirve para estudiar umbrales de abstención y su efecto sobre la precisión en aplicaciones de asistencia.
- Clasificación automática de preguntas de scripts de usuario en plataformas de voluntariado (crowdsourcing): el modelo puede preclasificar respuestas cortas para seleccionar las consultas que requieren revisión humana.
- Generación de etiquetas cortas en pipelines de anotación de imágenes para conjuntos de datos tipo VizWiz: respuestas de una a tres palabras reducen el coste de etiquetado inicial.
- Tutorial educativo de ajuste LoRA multimodal: por ser un repositorio reproducible (cuaderno 20 de hug-and-tune), sirve como plantilla para enseñar ajuste con adaptadores en modelos de visión-lenguaje y para mostrar cómo medir intervalos de confianza mediante bootstrap.
- Validación de técnicas de fusión de LoRA en modelos multmodales: permite comparar la calidad después de fusionar el adaptador frente a cargarlo aparte en el mismo presupuesto de parámetros.

## Benchmarks y rendimiento

Resultados en el conjunto de validación oficial de VizWiz (4.319 preguntas, usadas como test). La exactitud en VizWiz se define como acierto total cuando al menos 3 de las 10 respuestas humanas coinciden tras normalización, promediado sobre 10 rondas leave-one-human-out; los intervalos de confianza del 95 % son bootstrap sobre las preguntas.

| Sistema | Exactitud | IC 95 % | Dice "unanswerable" | Precisión unanswerable | Recall unanswerable |
|---|---|---|---|---|---|
| SmolVLM-256M, zero-shot | 0,225 | 0,215 a 0,237 | 0,000 | 1,000 | 0,001 |
| SmolVLM-500M, zero-shot | 0,254 | 0,242 a 0,266 | 0,005 | 0,762 | 0,012 |
| SmolVLM-2.2B, zero-shot | 0,358 | 0,345 a 0,370 | 0,051 | 0,813 | 0,129 |
| Prior de prefijo de pregunta | 0,521 | 0,508 a 0,534 | 0,896 | 0,346 | 0,967 |
| Siempre "unanswerable" | 0,521 | 0,508 a 0,535 | 1,000 | 0,321 | 1,000 |
| SmolVLM-500M ajustado (este modelo) | 0,702 | 0,690 a 0,713 | 0,520 | 0,568 | 0,921 |

Diferencia frente a SmolVLM-2.2B zero-shot: +0,344 (IC 95 % de +0,327 a +0,360). Diferencia frente a SmolVLM-500M zero-shot: +0,448 (IC 95 % de +0,433 a +0,462). Referencia en el Hub: Zagarsuren/florence2-finetuned-vizwiz reporta 0,582 de exactitud (split no indicado y no re-medido por el autor); el intervalo de confianza de este modelo queda por encima de esa cifra.

Desglose por tipo de respuesta:

| Tipo de respuesta | Preguntas | SmolVLM-2.2B, zero-shot | Este modelo |
|---|---|---|---|
| número | 48 | 0,535 | 0,519 |
| otro | 2.691 | 0,410 | 0,573 |
| unanswerable | 1.385 | 0,203 | 0,943 |
| sí/no | 195 | 0,704 | 0,799 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la model card. El modelo base tiene 500 millones de parámetros nominales y los pesos se publican en fp16 (repo de 1,0 GB); cargando el peso en fp16 el consumo ronda el gigabyte de pesos más los tensores de activación, sin cifra oficial.
- GPU de entrenamiento reseñada: una T4 (158 minutos para 2 épocas, lote 8 × 2). Esa misma GPU es suficiente para la inferencia.
- GPU recomendadas: no hay recomendación explícita; por tamaño, cualquier GPU con 4 GB o más de VRAM es candidata, pero no está verificado en la información disponible.
- Cabe en GPU de consumo: muy probablemente sí (perfil de 500M), aunque no se aportan mediciones concretas.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `AutoProcessor` (único método documentado). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud VizWiz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StatsGary/smolvlm-500m-vizwiz-vqa | 500M nominales | No disponible | 0,702 | CC BY 4.0 | Hugging Face (0 descargas, 0 likes en la fecha de consulta) |
| SmolVLM-500M-Instruct (zero-shot) | 500M | No disponible | 0,254 | Apache 2.0 | Hugging Face |
| SmolVLM-2.2B-Instruct (zero-shot) | 2,2B | No disponible | 0,358 | Apache 2.0 | Hugging Face |
| Zagarsuren/florence2-finetuned-vizwiz | No disponible | No disponible | 0,582 (split no indicado) | No disponible | Hugging Face |

La comparación está limitada a los sistemas evaluados en la propia model card. No se han re-medido independientemente el resto de adaptaciones disponibles en el Hub ni se dispone de datos de familia Florence-2 abiertos.

## Limitaciones y advertencias

- Solo respuestas cortas: entrenado para imitar el estilo VizWiz (una a tres palabras); no describe escenas en detalle ni mantiene conversaciones largas.
- Es un material didáctico, no un dispositivo de seguridad: no debe usarse para decisiones sobre medicina, dinero, comida ni cualquier situación en la que un error pueda causar daño.
- Desacuerdo humano del 10 % en el conjunto de test: en esas preguntas menos de 3 humanos coinciden en la respuesta, por lo que ningún sistema puede acertar siempre.
- "Unanswerable" es una decisión de juicio: el modelo a veces lo dice cuando la respuesta es visible y otras veces adivina cuando no lo es (precisión 0,568, recall 0,921).
- Solo inglés.
- Imágenes redimensionadas a un máximo de 1024 píxeles en el lado mayor; texto muy pequeño puede quedar ilegible.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero el modelo base SmolVLM es Apache 2.0 y los datos VizWiz CC BY 4.0; conviene revisar las cláusulas de atribución.
- Orientado a respuestas de una a tres palabras: si se requiere generación abierta o descripción, no es el modelo adecuado.
- Sin resultados de tool calling ni de agentes; no está pensado para integraciones que requieran ejecución de herramientas.
- Riesgo de alucinación: no se ha cuantificado fuera del conjunto VizWiz; el autor no documenta análisis de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/StatsGary/smolvlm-500m-vizwiz-vqa
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct
- Repositorio de tutoriales hug-and-tune: https://github.com/StatsGary/hug-and-tune
- Proyecto VizWiz: https://vizwiz.org
- Referencia comparativa en el Hub: https://huggingface.co/Zagarsuren/florence2-finetuned-vizwiz
- Conjuntos de datos en el Hub: https://huggingface.co/datasets/Multimodal-Fatima/VizWiz_train y https://huggingface.co/datasets/Multimodal-Fatima/VizWiz_validation
- Paper original VizWiz-VQA: D. Gurari et al., *VizWiz Grand Challenge: Answering Visual Questions from Blind People*, CVPR 2018 (no se incluye URL en la información disponible).
