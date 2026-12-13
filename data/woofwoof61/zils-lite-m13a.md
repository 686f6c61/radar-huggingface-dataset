# woofwoof61/zils-lite-m13a

## Resumen

zils-lite-m13a es un modelo de decisión ("decision body") desarrollado por el usuario woofwoof61, construido como fine-tuning del modelo base Qwen/Qwen3.5-0.8B. Forma parte de lo que el autor denomina "Zils subnet 127 d3-lite pool", un contexto de despliegue orientado a tareas de decisión dentro de una infraestructura de subred. Con 852.985.920 parámetros reales (según los pesos en safetensors) y un tamaño de repositorio de 1,7 GB, se sitúa en la gama de modelos pequeños, adecuado para inferencia con requisitos de hardware modestos.

El modelo se distribuye bajo licencia Apache-2.0 y es compatible con la librería transformers, con pesos en formato safetensors. Al derivar de la familia Qwen3.5-0.8B, hereda la arquitectura transformer del modelo base, aunque la model card no detalla las características específicas del entrenamiento ni las modificaciones aplicadas durante el fine-tuning.

La información pública disponible es muy limitada: no se especifican idiomas soportados, pipeline, datos de entrenamiento, benchmarks ni detalles sobre el proceso de ajuste. El modelo registra cero descargas y cero "likes" en el momento de la consulta, lo que sugiere un artefacto reciente o de circulación restringida dentro de su ecosistema de subred. Esta ficha se elabora a partir exclusivamente de los metadatos y la model card proporcionados, indicando "no disponible" en todos aquellos aspectos no documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del base Qwen/Qwen3.5-0.8B, por lo que su arquitectura subyacente corresponde a la familia Qwen3.5 en su variante de 0,8 mil millones de parámetros, es decir, un transformer decoder-only. La model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF, DPO o supervisión específica para la tarea de decisión.

La etiqueta "decision-model" y la pertenencia a un "d3-lite decision body" dentro de la "Zils subnet 127 d3-lite pool" indican que el ajuste está orientado a tareas de toma de decisiones dentro de esa infraestructura concreta, aunque no se documenta la naturaleza exacta de dichas decisiones ni el formato de entrada/salida esperado. No se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.5-0.8B, aunque no se documentan evaluaciones específicas.
- Toma de decisiones: el modelo está etiquetado como "decision-model" y orientado a un pool de decisión ("d3-lite"), lo que sugiere uso en tareas de selección o clasificación dentro de ese contexto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se listan idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Toma de decisiones dentro de la subred Zils: el modelo está diseñado explícitamente como "decision body" para el pool d3-lite de la subnet 127, por lo que su uso previsto es la evaluación o selección de opciones dentro de esa infraestructura.
- Clasificación y enrutamiento de tareas: por su tamaño reducido (0,85B parámetros) y su orientación a decisión, puede emplearse para enrutar peticiones o clasificar entradas en pipelines ligeros con latencia baja.
- Prototipado rápido de agentes de decisión: al ser un modelo pequeño y con licencia Apache-2.0, permite experimentar en local sin grandes requisitos de hardware.
- Filtrado y priorización en sistemas de recomendación: puede usarse como componente de scoring o ranking en flujos donde se requiera una decisión binaria o multiclase.
- Inferencia en entornos con recursos limitados: sus 0,85B parámetros permiten desplegarlo en GPU de consumo o incluso en CPU para tareas de baja concurrencia.
- Evaluación comparativa de fine-tunings sobre Qwen3.5-0.8B: sirve como referencia para estudiar el efecto del ajuste en tareas de decisión frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 1,7 GB para los pesos (852.985.920 parámetros × 2 bytes); en cuantización de 8 bits, en torno a 0,9 GB; en 4 bits, alrededor de 0,5 GB. Estas cifras son estimaciones a partir del recuento de parámetros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090 pueden alojarlo sin problemas. Para despliegue en servidor, A100 o H100 no son necesarias por tamaño, pero pueden usarse para alta concurrencia.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU modernas con 4 GB o más de VRAM.
- Opciones de despliegue: transformers (librería indicada), y por compatibilidad de formato safetensors, herramientas como vLLM, TGI o llama.cpp (previa conversión a GGUF). No se documenta soporte oficial para Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zils-lite-m13a | 852.985.920 | no disponible | Apache-2.0 | Fine-tuning de decisión sobre Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible en esta ficha | no disponible | Modelo base del que deriva |
| Alternativas de ~1B | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks para comparar rendimiento |

No se dispone de información suficiente para establecer una comparativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan idiomas, contexto, datos de entrenamiento ni benchmarks, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo de alucinación: inherente a los modelos generativos de esta escala; sin evaluaciones publicadas no puede acotarse su magnitud.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-0.8B, podría heredar sesgos del modelo base y del dataset de ajuste, que no se especifica.
- Limitaciones de contexto e idioma: desconocidas; no se indica la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones del upstream indicadas en LICENSE y NOTICE del repositorio.
- Madurez: cero descargas y cero "likes" en el momento de la consulta; no hay evidencia de uso en producción ni validación por la comunidad.
- Especificidad del dominio: su orientación a un pool de decisión concreto ("Zils subnet 127 d3-lite") sugiere que su rendimiento fuera de ese contexto puede no ser óptimo.

## Enlaces

- Hugging Face: https://huggingface.co/woofwoof61/zils-lite-m13a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
