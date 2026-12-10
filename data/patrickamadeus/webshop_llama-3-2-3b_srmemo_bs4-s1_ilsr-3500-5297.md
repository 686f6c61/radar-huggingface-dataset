# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.3500.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.3500.5297 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un experimento de investigación asociado al repositorio github.com/patrickamadeus/imagined-experience, en la rama repro/srreal, dentro de una ejecución identificada como srrwsmemo_s1 con el brazo experimental SRmemo. El nombre del checkpoint indica un entrenamiento sobre la tarea WebShop (entorno de compra simulada por web) con un tamaño de batch de 4 y semilla 1.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original, con 3.606.752.256 parámetros en formato safetensors, pero los pesos corresponden al paso 3.500 de un programa de 5.297 pasos, por lo que es un checkpoint intermedio y no un modelo final convergido. El repositorio contiene únicamente los pesos, no el estado del optimizador, que permanece en la máquina de entrenamiento; la carpeta resume/ alberga la configuración exacta de entrenamiento, los hashes del dataset y el commit de git.

Por su naturaleza, es un artefacto de reproducibilidad para investigación sobre agentes y memoria en entornos de decisión secuencial, no un modelo de propósito general listo para producción. No cuenta con descargas ni valoraciones, no declara pipeline ni idiomas soportados, y su licencia hereda la Llama 3.2 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero el checkpoint no lo declara) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de 3.606 millones de parámetros con atención por grupos (GQA) y tokenizador BPE de Llama 3. Sobre esa base se ha aplicado un ajuste fino cuyo detalle arquitectónico no se documenta en la model card; no se indica si se modificó la cabeza de salida, si se añadieron módulos de memoria o si se congelaron capas. El nombre del brazo experimental (SRmemo) y la referencia al repositorio imagined-experience sugieren trabajo sobre memoria o experiencia imaginada en agentes, pero la información disponible no permite confirmar la técnica concreta.

El entrenamiento se realizó sobre la tarea WebShop, un entorno de compra en línea simulado, con batch size 4 y semilla 1, dentro de una ejecución de 5.297 pasos de los cuales este checkpoint corresponde al paso 3.500. No se especifican el número de tokens, la composición del dataset, ni si hubo RLHF, DPO o aprendizaje por refuerzo. La carpeta resume/ del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, que son los únicos artefactos de reproducibilidad disponibles.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en el entorno WebShop: navegación por catálogo, selección de productos y finalización de compras simuladas.
- Posible soporte de memoria o experiencia acumulada derivado del brazo experimental SRmemo, aunque no se documenta su funcionamiento.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base lo soporta, pero el ajuste fino puede haber alterado esa capacidad.
- Capacidades multilingües: no disponibles; el modelo base es multilingüe, pero este checkpoint no declara idiomas.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes de decisión secuencial: el checkpoint sirve para reproducir y analizar el comportamiento del agente en WebShop en el paso 3.500, comparándolo con otros pasos de la misma ejecución para estudiar curvas de aprendizaje.
- Reproducibilidad de experimentos: junto con la carpeta resume/, permite reanudar o auditar el entrenamiento en la máquina original, verificando hashes de dataset y commit de git.
- Estudio de técnicas de memoria en agentes: el brazo SRmemo sugiere un mecanismo de memoria que puede analizarse comparando este checkpoint con el modelo base sin ajustar.
- Evaluación de ajuste fino con pocos recursos: al ser un modelo de 3.600 millones de parámetros, puede ejecutarse en una GPU de consumo para inspeccionar cualitativamente las respuestas del agente en tareas de compra simulada.
- Análisis de degradación por checkpoint intermedio: al no ser un modelo convergido, es útil para estudiar cómo evoluciona la calidad de las decisiones a lo largo del entrenamiento.
- Docencia y experimentación académica: sirve como ejemplo práctico de fine-tuning de Llama 3.2 sobre entornos de agente, con configuración y dataset documentados en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 10-12 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se publican versiones cuantizadas.
- GPU recomendadas: A100 o H100 para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16, y en tarjetas con 8 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, aunque al no haber versiones GGUF publicadas habría que generarlas a partir de los safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.3500.5297 | 3.606 M | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 M | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, instruido y multilingüe |
| meta-llama/Llama-3.2-1B-Instruct | 1.240 M | 128.000 tokens | llama3.2 | Hugging Face | Alternativa más ligera para entornos con poca VRAM |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 tokens | Apache 2.0 | Hugging Face | Comparable en tamaño, licencia más permisiva |

La comparación con el modelo base es la más relevante: este checkpoint añade un ajuste fino específico para WebShop pero pierde la garantía de convergencia y la documentación de capacidades del original.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 3.500 de 5.297, por lo que no es un modelo final y su calidad puede ser inferior a la de un entrenamiento completado.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Llama-3.2-3B-Instruct, que no se detallan en la model card.
- Riesgo de alucinación: no evaluado para este checkpoint; en tareas de agente puede producir acciones inválidas o productos inexistentes en el entorno WebShop.
- Limitaciones de contexto e idioma: no declaradas; el ajuste fino puede haber reducido el rendimiento multilingüe del modelo base.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; conviene revisar los términos antes de cualquier despliegue.
- Uso en producción: no recomendado sin evaluación adicional; el repositorio no incluye estado del optimizador, métricas ni pipeline declarado.
- Trazabilidad: la configuración y los hashes están en la carpeta resume/, pero no se publican resultados de evaluación que permitan validar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.3500.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
