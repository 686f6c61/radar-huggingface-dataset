# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.5000.5080

## Resumen

webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.5000.5080 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio indica que se trata de un checkpoint intermedio de un entrenamiento orientado a la tarea WebShop (agente de compras web), con un brazo experimental denominado MemoSimR3S4, batch size 4 y un schedule total de 5.080 pasos, del cual se publican los pesos en el paso 5.000. No es un modelo nuevo entrenado desde cero, sino una variante especializada del Llama 3.2 de 3B de Meta.

El modelo conserva la arquitectura, el tokenizador y la mayor parte de las capacidades del Llama-3.2-3B-Instruct original, pero sus pesos han sido modificados mediante aprendizaje por refuerzo o imitación sobre trayectorias de un entorno de compras simulado. Por el nombre y la rama del repositorio de GitHub asociado (imagined-experience), parece formar parte de un estudio sobre agentes que aprenden a partir de experiencia imaginada o simulada, aunque la model card no aporta detalles sobre la metodología.

Su relevancia es limitada fuera del contexto de investigación del autor: no tiene descargas ni likes, no incluye resultados de evaluación y la información publicada se reduce a metadatos del entrenamiento. Resulta útil como referencia para reproducir experimentos de agentes sobre WebShop con Llama 3.2 3B, pero no está pensado como modelo de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), heredada del modelo base |
| Parametros totales | 3.212.749.824 (3,21 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero la model card no lo confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (heredados del modelo base, sin confirmacion en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.2 3B Instruct de Meta: un transformer decoder-only con atención por grupos (GQA), activación SwiGLU, normalización RMSNorm y embeddings rotatorios (RoPE). El fine-tune no modifica la topología del modelo, solo los pesos, por lo que el tamaño de 3,21 mil millones de parámetros y la estructura de capas coinciden con el modelo base.

El entrenamiento se realizó sobre la tarea WebShop, según se deduce del nombre del repositorio, con un schedule de 5.080 pasos y batch size 4. El checkpoint publicado corresponde al paso 5.000, es decir, prácticamente al final del entrenamiento. La model card menciona que los pesos se generaron en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience, con identificador de ejecución NR_RUN=srrwsmemoqr3s4 y brazo MemoSimR3S4. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o aprendizaje por imitación. Tampoco se detalla ninguna innovación técnica adicional más allá de la propia metodología del proyecto (experiencia imaginada o simulada), que no está descrita en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en entornos de compra web (WebShop): navegación, búsqueda de productos y selección de artículos según instrucciones en lenguaje natural.
- Soporte de instrucciones multi-turno, aunque el fine-tune puede haber desplazado el comportamiento hacia el dominio de WebShop.
- Capacidad de tool calling y function calling heredada del modelo base, no verificada tras el fine-tune.
- Capacidades multilingües del modelo base, no confirmadas ni evaluadas en esta variante.
- No se documentan modos especiales (thinking, visión, audio) ni capacidades adicionales más allá de las del Llama 3.2 3B Instruct.

## Casos de uso

- Investigación en agentes de compras: el modelo puede emplearse para reproducir experimentos de WebShop y comparar el efecto del brazo MemoSimR3S4 frente al modelo base, ya que se publican los pesos exactos del paso 5.000 y la configuración en resume/.
- Evaluación de aprendizaje por experiencia simulada: sirve como checkpoint de referencia para estudiar si el entrenamiento con experiencia imaginada mejora la tasa de éxito en tareas de compra.
- Baseline en benchmarks de agentes: útil para medir la degradación o mejora respecto a Llama-3.2-3B-Instruct en tareas de navegación y selección de productos.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones en un entorno WebShop que sirvan como datos de entrenamiento para otros agentes.
- Prototipado de asistentes de compra en entornos controlados: con la cautela de que no hay evaluaciones publicadas, puede probarse en demos de búsqueda y comparación de productos.
- Estudio de la licencia y reproducibilidad: como ejemplo de fine-tune que conserva la licencia llama3.2 y publica metadatos de entrenamiento, útil para analizar buenas prácticas de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 8-10 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos, con 6-8 GB totales recomendados.
- VRAM estimada en cuantización de 4 bits: alrededor de 2-2,5 GB de pesos, con 4-6 GB totales recomendados (requiere convertir los pesos a GGUF o AWQ, no incluidos en el repositorio).
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más en FP16 y en modelos con 6 GB o más si se cuantiza.
- Opciones de despliegue: transformers con PyTorch, vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF. No se incluyen archivos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4 | 3,21 B | no disponible | llama3.2 | Hugging Face, 0 descargas | Fine-tune para WebShop, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128k tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base, con evaluaciones publicadas por Meta |
| Qwen2.5-3B-Instruct | 3,09 B | 32k tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128k tokens | MIT | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

La comparación se basa en características generales de los modelos; no hay datos de rendimiento de este fine-tune que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No se han publicado evaluaciones: se desconoce si el fine-tune mejora o degrada las capacidades del Llama-3.2-3B-Instruct original.
- El modelo está especializado en WebShop; su comportamiento fuera de ese dominio puede ser inferior al del modelo base.
- Riesgo de alucinación inherente a los modelos de 3B, especialmente en tareas de razonamiento complejo o con contexto largo.
- Sesgos heredados del modelo base y de los datos de entrenamiento de Meta, no evaluados en esta variante.
- La model card no documenta el dataset de entrenamiento ni la metodología, lo que dificulta la reproducibilidad y la auditoría.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la Llama 3.2 Community License, que incluye restricciones y obligaciones de atribución.
- El repositorio incluye solo los pesos; el estado del optimizador y los datos completos no están disponibles, lo que limita la reanudación exacta del entrenamiento.
- No se incluyen cuantizaciones oficiales (GGUF, AWQ, GPTQ), por lo que el despliegue eficiente requiere conversión manual.
- El checkpoint corresponde al paso 5.000 de 5.080, no al final exacto del schedule; puede haber una pequeña diferencia respecto al modelo completamente entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.5000.5080
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
