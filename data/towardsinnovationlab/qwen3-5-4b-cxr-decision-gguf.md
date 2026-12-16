# towardsinnovationlab/Qwen3.5-4B-cxr-decision-gguf

## Resumen

Qwen3.5-4B-cxr-decision-gguf es un modelo de decisión multimodal especializado en radiografías de tórax pediátricas, publicado por towardsinnovationlab. Se construye sobre `unsloth/Qwen3.5-4B` mediante un ajuste fino con LoRA (r=16) sobre la base cuantizada a 4 bits y una cabeza de decisión con temperaturas calibradas. El resultado se ha fusionado y exportado a GGUF Q8_0, junto con el componente de visión (`mmproj`) necesario para procesar imágenes.

El modelo no genera texto libre: expone una API de decisión estructurada (endpoint `/v1/systemone` en llama.cpp) que devuelve probabilidades calibradas para tres clases —normal, neumonía bacteriana y neumonía viral— ante una radiografía de tórax pediátrica. La calibración se realizó mediante Temperature Scaling sobre el conjunto de validación.

Su relevancia radica en que empaqueta un pipeline médico de clasificación de imágenes en un único artefacto GGUF ejecutable con llama.cpp en local o en la nube (incluido Google Colab), sin requerir Unsloth ni cargar por separado el modelo base. Los metadatos del Hub indican 4.237.797.892 parámetros totales y un repositorio de 4,9 GB. La licencia declarada es Apache 2.0, aunque el dataset de entrenamiento (Kaggle Chest X-Ray Images) tiene sus propias condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B) con cabeza de decisión y componente de visión (`mmproj`) |
| Parametros totales | 4.237.797.892 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens (valor usado en el ejemplo de `llama-server`; no se especifica el máximo del modelo base) |
| Tipos de cuantizacion | GGUF Q8_0 (modelo y `mmproj`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`model-Q8_0.gguf`, `mmproj-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-4B` y aplica un ajuste fino con LoRA de rango 16 sobre la base cuantizada a 4 bits, añadiendo una cabeza de decisión con temperaturas calibradas. Posteriormente, los pesos LoRA se fusionan con los pesos preentrenados originales y se exportan a GGUF Q8_0, incluyendo la cabeza de decisión, el componente de visión y los parámetros de calibración. La inferencia se realiza con llama.cpp (build b11443 o superior con soporte de modelos de decisión multimodales).

El entrenamiento utiliza el dataset público Chest X-Ray Images (Pneumonia) de Kaggle, con 5.856 imágenes pediátricas de tórax. Se seleccionó una muestra balanceada: 900 imágenes de entrenamiento (300 por clase: normal, neumonía bacteriana y neumonía viral), 150 de validación (50 por clase) y 624 de test (234 normal, 242 bacteriana, 148 viral). Las imágenes se convirtieron a RGB y se redimensionaron a un máximo de 512 píxeles preservando la relación de aspecto. La calibración de probabilidades se hizo con Temperature Scaling sobre el conjunto de validación. No se mencionan datos sobre número de tokens de entrenamiento, RLHF ni DPO.

## Capacidades

- Clasificación de radiografías de tórax pediátricas en tres clases: normal, neumonía bacteriana y neumonía viral.
- Salida de probabilidades calibradas por clase mediante Temperature Scaling.
- Procesamiento de imágenes a través del componente de visión (`mmproj-Q8_0.gguf`), con entrada en formato data URL Base64.
- API de decisión estructurada (`/v1/systemone`) con `state`, `questions` (tipo `choice`, instrucciones y criterios) e `images`.
- Soporte de contexto textual para describir el caso (`STATE`, p. ej. "Pediatric chest X-ray, anterior-posterior view, child aged 1 to 5 years").
- No se documentan capacidades de generación de texto libre, tool calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se documenta modo de razonamiento (etiquetas think) ni otras modalidades (audio, vídeo).

## Casos de uso

- Triaje asistencial en entornos con recursos limitados: el modelo devuelve probabilidades calibradas para normal, bacteriana y viral, lo que permite priorizar casos con alta probabilidad de neumonía bacteriana en un flujo de revisión radiológica.
- Segunda opinión en radiología pediátrica: integrado vía `/v1/systemone` en un sistema PACS o visor, ofrece una distribución de probabilidad que el radiólogo puede contrastar con su lectura.
- Investigación y validación de pipelines médicos: al ser un GGUF ejecutable con llama.cpp, permite reproducir experimentos de clasificación en local o en Google Colab sin infraestructura GPU dedicada.
- Docencia y formación: sirve para ilustrar diferencias radiológicas entre patrones normales, consolidación lobar focal (bacteriana) y patrón intersticial difuso bilateral (viral) mediante las salidas probabilísticas.
- Prototipado de sistemas de alerta temprana: el endpoint estructurado facilita integrar la decisión en reglas de negocio (p. ej. umbral de probabilidad para derivar a revisión urgente).
- Evaluación comparativa de modelos de decisión médica: al estar calibrado con Temperature Scaling, es adecuado como referencia para medir calibración (ECE, Brier) frente a clasificadores CNN tradicionales.
- Despliegue en entornos sin conexión: el paquete GGUF Q8_0 con `mmproj` permite ejecutar inferencia en máquinas locales sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,9 GB en Q8_0 (modelo + `mmproj`); se requiere VRAM suficiente para cargar ambos ficheros, aproximadamente 5-6 GB en GPU, o uso de CPU con llama.cpp.
- GPU recomendadas: no se especifican; por tamaño, cabría en GPUs consumer con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin necesidad de ellas.
- Cabe en GPU consumer: sí, previsiblemente en modelos con 8 GB o más de VRAM en Q8_0; en GPUs con menos VRAM sería necesario recurrir a CPU o a cuantizaciones menores (no incluidas en el repositorio).
- Opciones de despliegue: llama.cpp (build b11443 o superior) mediante `llama-server` con `--mmproj`; compatible con entornos locales y Google Colab. No se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-cxr-decision-gguf | 4.237.797.892 | 2048 (configurado en ejemplo) | Clasificación de radiografías pediátricas (3 clases) | apache-2.0 | GGUF Q8_0 en Hugging Face |
| Qwen3.5-4B-cxr-decision (LoRA) | Base 4B + adaptador LoRA r=16 | no disponible | Igual que el anterior | apache-2.0 | Adaptador LoRA en Hugging Face; requiere cargar el modelo base y Unsloth |
| unsloth/Qwen3.5-4B (base) | 4B | no disponible | Modelo multimodal generalista | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en radiografías de tórax pediátricas; no debe usarse con otras modalidades de imagen ni con poblaciones adultas sin validación previa.
- Entrenado con una muestra pequeña y balanceada (900 imágenes de entrenamiento), lo que puede limitar la generalización a distribuciones distintas de las del dataset de Kaggle.
- Riesgo de alucinación y de sobreconfianza: aunque las probabilidades están calibradas con Temperature Scaling, la calibración se realizó sobre un conjunto de validación de 150 imágenes.
- No es un dispositivo médico ni sustituye el diagnóstico de un profesional sanitario; su uso clínico requeriría validación regulatoria adicional.
- El dataset de entrenamiento (Chest X-Ray Images de Kaggle) tiene sus propias condiciones de uso que deben respetarse independientemente de la licencia Apache 2.0 del modelo.
- No se documentan idiomas soportados ni capacidades multilingües.
- Dependencia de una build reciente de llama.cpp (b11443 o superior) con soporte de modelos de decisión multimodales y del endpoint `/v1/systemone`; no es compatible con servidores de inferencia estándar que solo expongan APIs de chat o completions.
- El contexto usado en el ejemplo es de 2048 tokens; no se especifica el máximo del modelo base ni el comportamiento con entradas más largas.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a imágenes con artefactos, rotaciones o distintas técnicas de adquisición.

## Enlaces

- Repositorio GGUF: https://huggingface.co/towardsinnovationlab/Qwen3.5-4B-cxr-decision-gguf
- Adaptador LoRA: https://huggingface.co/towardsinnovationlab/Qwen3.5-4B-cxr-decision
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Dataset de entrenamiento: https://www.kaggle.com/datasets/paultimothymooney/chest-xray-pneumonia
- llama.cpp: https://github.com/ggml-org/llama.cpp
