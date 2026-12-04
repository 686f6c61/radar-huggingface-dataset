# Promptlab37/PocketComfy-storyboard-models

## Resumen

PocketComfy-storyboard-models es un repositorio de pesos cuantizados publicado por Promptlab37 para la aplicación Android PocketComfy, en concreto para la función "Film from storyboard". No se trata de un modelo único, sino de dos LoRA fine-tunes derivados de huihui-ai/Huihui-Qwen3-VL-8B-Instruct-abliterated (una variante sin censura del Qwen3-VL de 8B parámetros), fusionados con el modelo base y cuantizados a Q6_K en formato GGUF.

El primero de los artefactos, SbReader-v1, incorpora un proyector multimodal (mmproj) y se encarga de leer una hoja de storyboard: identifica paneles, tiempos y diálogos. El segundo, SbWriter-v6, genera a partir de esa lectura los prompts por plano para el modelo de vídeo MiniMax H3. Ambos se cargan mediante el node pack MiniMax-H3-Prompt-Rewriter-ComfyUI dentro de ComfyUI.

Su relevancia es acotada y muy específica: cubre un paso concreto de un pipeline de generación de vídeo a partir de storyboards en dispositivos Android, no un uso generalista. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y la model card es mínima, por lo que buena parte de las especificaciones habituales no están documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), derivada de Qwen3-VL; LoRA fusionada sobre el modelo base |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (GGUF); el modelo base admite otras cuantizaciones no publicadas en este repo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (sbreader/SbReader-v1-Q6_K.gguf, sbreader/mmproj-SbReader-v1.gguf, sbwriter/SbWriter-v6-Q6_K.gguf) |

## Arquitectura y entrenamiento

El modelo subyacente es Huihui-Qwen3-VL-8B-Instruct-abliterated, una versión "abliterated" del Qwen3-VL-8B-Instruct: se han eliminado o atenuado las direcciones de rechazo del modelo original mediante técnicas de abliteración, conservando la arquitectura transformer multimodal de Qwen3-VL con codificador visual y proyector hacia el espacio del lenguaje. Sobre esa base se aplicaron dos LoRA independientes, una orientada a lectura de storyboards (con componente visual, de ahí el mmproj) y otra a redacción de prompts para MiniMax H3, que después se fusionaron en los pesos y se cuantizaron a Q6_K.

La model card no documenta el volumen de datos de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el ajuste fino. Tampoco detalla hiperparámetros de las LoRA (rango, alpha, épocas) ni el proceso de fusión y cuantización más allá de indicar Q6_K. La innovación técnica destacable es de integración, no de arquitectura: el empaquetado en GGUF con proyector multimodal separado para su carga en ComfyUI y su consumo desde una app Android.

## Capacidades

- Lectura de hojas de storyboard: identificación de paneles, orden, tiempos y diálogos a partir de una imagen (SbReader-v1, con mmproj).
- Generación de prompts por plano para el modelo de vídeo MiniMax H3 a partir del storyboard leído (SbWriter-v6).
- Comprensión de imagen y texto combinados, heredada de la base Qwen3-VL.
- Generación de texto conversacional (tag "conversational" en el repo).
- Integración con ComfyUI mediante el node pack MiniMax-H3-Prompt-Rewriter-ComfyUI.
- Ejecución en Android a través de la app PocketComfy.
- No hay información sobre tool calling, function calling, razonamiento multi-paso, modo thinking ni soporte de audio en la documentación disponible.

## Casos de uso

- Preproducción de vídeo con IA en Android: la app PocketComfy carga SbReader para interpretar una hoja de storyboard fotografiada o importada y SbWriter para producir los prompts de cada plano, cerrando el ciclo desde el móvil sin depender de un equipo de escritorio.
- Automatización de pipelines en ComfyUI: el node pack correspondiente encadena la lectura del storyboard con la generación de prompts y la llamada a MiniMax H3, de modo que un lote de storyboards se convierte en una secuencia de vídeos sin intervención manual.
- Estandarización de prompts entre equipos: SbWriter-v6 fija una plantilla de prompt por plano, lo que reduce la variabilidad cuando varios operadores generan vídeo a partir del mismo storyboard.
- Prototipado rápido de animáticas: con un boceto de paneles y el modelo en Q6_K, se obtiene una primera versión filmada para validar ritmo y encuadres antes de producir en calidad final.
- Docencia y talleres de cine o animación: el par de modelos permite demostrar el flujo storyboard a vídeo en dispositivos de gama media, sin infraestructura de servidor.
- Extracción estructurada de metadatos de guion gráfico: SbReader puede reutilizarse para volcar paneles, tiempos y diálogos a un formato estructurado que alimente otras herramientas de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con cuantización Q6_K y 8,19 mil millones de parámetros, el peso de los tensores ronda los 6,5-7 GB; el repositorio completo ocupa 7,9 GB. Hay que sumar el proyector multimodal de SbReader y la caché de contexto, por lo que conviene reservar entre 8 y 10 GB de memoria en inferencia.
- GPU de escritorio: cabe con holgura en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 4070 Ti (12 GB); en tarjetas de 8 GB puede requerir offload parcial.
- GPU de centro de datos: A100, H100 y L40S son sobredimensionadas para este tamaño; su uso tendría sentido solo por agregación de muchas instancias.
- GPU de consumo: sí cabe en GPUs de consumo de 12 GB o más; en 8 GB es ajustado con Q6_K y probablemente convenga una cuantización menor, no publicada en este repositorio.
- Despliegue: el formato es GGUF, por lo que los motores naturales son llama.cpp y Ollama; en el ecosistema objetivo se carga a través de ComfyUI con el node pack MiniMax-H3-Prompt-Rewriter-ComfyUI. vLLM y TGI no consumen GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles en la documentación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PocketComfy-storyboard-models (SbReader/SbWriter) | 8,19 B | no disponible | Lectura de storyboard y prompts para MiniMax H3 | Apache-2.0 | GGUF en Hugging Face, 0 descargas |
| huihui-ai/Huihui-Qwen3-VL-8B-Instruct-abliterated (base) | 8 B | no disponible | Visión-lenguaje general sin censura | Apache-2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct (original) | 8 B | no disponible | Visión-lenguaje general con alineamiento | Apache-2.0 | Hugging Face |

La comparación con alternativas de la misma categoría (lectura de storyboards y generación de prompts para vídeo) no está disponible: no se han identificado en la información proporcionada otros modelos especializados en esta tarea concreta.

## Limitaciones y advertencias

- La model card es mínima: no documenta datos de entrenamiento, idiomas, contexto ni evaluación, lo que impide garantizar comportamiento fuera del flujo previsto.
- El modelo base es una variante "abliterated", con los mecanismos de rechazo atenuados; puede producir contenido que el Qwen3-VL original declinaría. El autor declara que la responsabilidad sobre las salidas recae en el usuario.
- Riesgo de alucinación en la lectura de storyboards: paneles ambiguos, texto manuscrito o imágenes de baja calidad pueden dar lugar a tiempos y diálogos inventados.
- El nombre y la carpeta de los ficheros deben respetarse exactamente (models/LLM/sbreader/ y models/LLM/sbwriter/); cualquier renombrado rompe la carga desde la app.
- Uso previsto muy estrecho: está diseñado para el pipeline PocketComfy y MiniMax H3; su rendimiento en otras tareas no está validado.
- Licencia Apache-2.0, que permite uso comercial, pero sin garantías del autor y con la obligación habitual de conservar avisos de licencia.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni retroalimentación de la comunidad.
- No hay información sobre sesgos lingüísticos o culturales, ni sobre el comportamiento con idiomas distintos del inglés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Promptlab37/PocketComfy-storyboard-models
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-8B-Instruct-abliterated
- App PocketComfy: https://github.com/Promptlab37/PocketComfy
- Node pack para ComfyUI: https://github.com/pytraveler/MiniMax-H3-Prompt-Rewriter-ComfyUI
