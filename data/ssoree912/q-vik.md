# ssoree912/Q-ViK

## Resumen

Q-ViK es un método de compresión de la caché KV (key-value) para modelos de lenguaje y visión de gran tamano (LVLM), desarrollado por Solhee Hwang y Jangho Kim en la Universidad de Kookmin y presentado en NeurIPS 2026. El repositorio aloja únicamente los checkpoints del "student scorer", un componente ligero que aprende a predecir qué entradas visuales de la caché KV van a ser reutilizadas por los tokens de respuesta futuros. La idea central es que, tras el prefill, una única pasada de puntuación condicionada por la pregunta permite desalojar las entradas visuales de baja utilidad y conservar todas las entradas de texto, sin necesidad de decodificación con caché completa ni de trazas generadas.

El problema que resuelve es el coste de memoria y cómputo asociado a la caché KV en modelos multimodales, donde las imágenes aportan cientos o miles de tokens visuales que inflan la caché durante la generación. Q-ViK se apoya en una señal de atención respuesta-a-visual obtenida offline con decodificación de caché completa, que marca las entradas visuales que realmente reutilizan los tokens de respuesta, y entrena un scorer condicionado por la pregunta para predecir esa señal a partir de las representaciones del prefill.

El repositorio incluye dos variantes de scorer entrenadas sobre LLaVA-OneVision (Qwen2-7B) y LLaVA-1.5-7B, con 600 ejemplos cada una de TextVQA, GQA y ScienceQA. Los pesos del modelo base no se incluyen y deben descargarse por separado. El tamano del repositorio es de 1,8 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Scorer de desalojo de caché KV visual condicionado por pregunta; se aplica sobre LVLM transformer (LLaVA-OneVision Qwen2-7B y LLaVA-1.5-7B) |
| Parametros totales | no disponible (solo se publican los pesos del student scorer; el modelo base se descarga aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | pytorch_model.bin (más config.json, train_config.json y train_log.jsonl) |

## Arquitectura y entrenamiento

Q-ViK no es un modelo generativo completo, sino un mecanismo de compresión de caché KV para LVLM. Durante una fase offline, se ejecuta decodificación con caché completa sobre el modelo base para obtener una señal de atención respuesta-a-visual que identifica las entradas visuales de la caché KV que los tokens de respuesta futuros reutilizan. Con esa señal como objetivo, se entrena un scorer ligero condicionado por la pregunta que predice la utilidad de cada entrada visual a partir de las representaciones del prefill.

En inferencia, tras el prefill se realiza una única pasada de puntuación que desaloja las entradas visuales de baja utilidad y conserva íntegramente todas las entradas de texto. El método no requiere lookahead con caché completa ni trazas de generación, lo que lo hace apto para decodificación en producción. Se publican dos checkpoints: `qvik_student_onevision` (base LLaVA-OneVision Qwen2-7B, 20 épocas) y `qvik_student_llava15` (base LLaVA-1.5-7B, 15 épocas), ambos entrenados con 600 ejemplos de TextVQA, GQA y ScienceQA. No se detalla en la model card el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO, ya que el entrenamiento es supervisado sobre la señal de atención.

## Capacidades

- Compresión de caché KV visual en LVLM mediante desalojo de tokens condicionado por la pregunta.
- Conservación íntegra de las entradas de texto de la caché KV, desalojando solo las visuales.
- Puntuación en una sola pasada tras el prefill, sin decodificación con caché completa ni trazas generadas.
- Ratio de retención configurable (por ejemplo, `keep_ratio=0.5` en el ejemplo de evaluación).
- Compatibilidad con dos familias de modelos base: LLaVA-OneVision (Qwen2-7B) y LLaVA-1.5-7B.
- Evaluación integrada con `lmms-eval` mediante el script `qvik/eval/run_lmms_eval.py`.
- No es un modelo de propósito general: no genera texto, código ni razonamiento por sí mismo; su función es acelerar y reducir memoria en la inferencia de los LVLM base.

## Casos de uso

- Despliegue de LLaVA-OneVision en producción con restricciones de VRAM: aplicar Q-ViK con `keep_ratio` moderado reduce la memoria de la caché KV visual durante la generación, permitiendo servir el modelo en GPUs con menos memoria de la que requeriría la caché completa.
- Respuesta a preguntas sobre imágenes (VQA) de alta resolución: al desalojar las entradas visuales de baja utilidad condicionadas por la pregunta, se mantiene la calidad en TextVQA y ScienceQA con menor coste de decodificación.
- Evaluación comparativa de métodos de compresión de caché: el repositorio incluye scripts de evaluación con `lmms-eval` que permiten reproducir experimentos sobre TextVQA, GQA y ScienceQA.
- Investigación en eficiencia de LVLM: sirve como referencia reproducible para estudiar el desalojo de caché KV condicionado por la pregunta frente a métodos no condicionados.
- Integración en pipelines de inferencia con vLLM u otros motores: el scorer se aplica tras el prefill, por lo que puede incorporarse como paso de puntuación en el bucle de decodificación de un motor compatible.
- Ajuste fino del scorer a nuevos dominios visuales: al ser un componente ligero entrenado sobre 1.800 ejemplos, es viable reentrenarlo con datos propios para adaptarlo a dominios específicos (documentos, imágenes médicas, etc.).
- Reducción de latencia en asistentes multimodales multi-turno: al conservar todas las entradas de texto y comprimir las visuales, se mantiene el contexto conversacional con menor huella de caché.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper de NeurIPS 2026 para los detalles y no incluye tablas de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del modelo base (LLaVA-OneVision Qwen2-7B o LLaVA-1.5-7B) y del `keep_ratio` configurado. El objetivo del método es precisamente reducir la memoria de la caché KV visual.
- GPU recomendadas: no disponible en la model card. El ejemplo de uso emplea `device=cuda:0` sin especificar modelo de GPU.
- Cabe en GPU de consumo: no disponible; el modelo base de 7B requiere cuantización para GPUs de consumo, pero no se documentan opciones de cuantización.
- Opciones de despliegue: evaluación mediante el repositorio de código con `lmms-eval` y el script `qvik/eval/run_lmms_eval.py`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con otros métodos de compresión de caché KV ni con otros scorers, y no se dispone de datos de rendimiento para establecer una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio contiene únicamente los pesos del student scorer; el modelo base debe descargarse por separado, lo que anade un paso de configuración y dependencias externas.
- El método está validado solo sobre dos modelos base concretos (LLaVA-OneVision Qwen2-7B y LLaVA-1.5-7B); su transferencia a otras arquitecturas no está documentada.
- El entrenamiento del scorer se realizó con 600 ejemplos por dataset (TextVQA, GQA, ScienceQA); el rendimiento en dominios visuales distintos no está evaluado.
- No se han publicado resultados de benchmarks en la información disponible, por lo que no es posible cuantificar la pérdida de calidad respecto a la caché completa.
- Riesgo de degradación en tareas que dependan de detalles visuales finos si el `keep_ratio` es demasiado agresivo; el ratio debe calibrarse por caso de uso.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas del scorer.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base (LLaVA-OneVision y LLaVA-1.5) antes de desplegar en producción.
- La cita del paper figura como "coming soon"; no hay enlace directo al paper en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ssoree912/Q-ViK
- Código: https://github.com/ssoree912/Q-ViK
- Modelo base LLaVA-OneVision Qwen2-7B: https://huggingface.co/lmms-lab/llava-onevision-qwen2-7b-ov
- Modelo base LLaVA-1.5-7B: https://huggingface.co/liuhaotian/llava-v1.5-7b
