# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.2500.5308

## Resumen

Este repositorio contiene un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a la resolución de tareas de agente en entornos de texto. El modelo ha sido entrenado por el usuario de Hugging Face `patrickamadeus` sobre el benchmark ALFWorld (TextWorld household tasks), un entorno en el que un agente debe completar tareas domésticas mediante comandos de texto. No se trata de un modelo de propósito general nuevo, sino de un checkpoint experimental de un pipeline de investigación sobre aprendizaje por experiencia imaginada.

El checkpoint publicado corresponde al paso 2.500 de un schedule de 5.308 pasos (aproximadamente 0,94 épocas sobre 42.457 filas de entrenamiento), por lo que es una instantánea intermedia y no el modelo final del run. El nombre del repositorio codifica toda la configuración experimental: benchmark (`alfworld`), modelo base (`Llama-3.2-3B`), brazo experimental (`SRq38`), batch efectivo (`bs16-s2`) y etapas de entrenamiento (`ILSR.2500.5308`).

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con 22 descargas, sin model card convencional, sin datos de benchmarks comparativos publicados y sin pipeline declarado. Resulta útil como referencia para quienes investigan fine-tuning de modelos pequeños para agentes en entornos textuales, pero no está pensado para uso en producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo del base no confirmado en la información disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.606 millones de parámetros. El entrenamiento se realizó con LlamaFactory en modo SFT (supervised fine-tuning) con actualización de todos los pesos, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 2. El batch efectivo es de 16 filas por paso, donde un paso equivale a una actualización del optimizador.

La etapa 1 del entrenamiento (`ILSR`) combina dos fuentes de datos mezcladas y barajadas: 21.335 filas expertas liberadas del dataset `osunlp/early-experience` (`alfworld/expert_sft.jsonl`) y 21.122 filas de reflexión generadas por `Qwen3.8-27B-FP8` a partir de las alternativas del propio modelo base y sus resultados reales, filtradas posteriormente con el modelo base (decisiones D-108 y D-122 del proyecto). En total, 42.457 filas, lo que supone aproximadamente 0,94 épocas en el paso 2.500. El checkpoint publicado es una instantánea intermedia: el estado del optimizador se conserva en la máquina de entrenamiento y no se incluye en el repositorio, aunque la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git.

La innovación metodológica destacable no está en la arquitectura (que es la estándar de Llama 3.2) sino en el pipeline de datos: el uso de "experiencia imaginada" generada por un modelo mayor (Qwen3.8-27B-FP8) y filtrada por el propio modelo base para construir filas de reflexión, combinadas con datos expertos. El entrenamiento forma parte del repositorio `github.com/patrickamadeus/imagined-experience`, rama `repro/srreal`, run `srralfq38_s2`.

## Capacidades

- Generación de texto y razonamiento en el marco de tareas de agente sobre entornos textuales (ALFWorld).
- Ejecución de comandos de texto en un entorno tipo TextWorld para completar tareas domésticas (localizar objetos, moverlos, encender aparatos, etc.).
- Razonamiento multi-paso: el formato de entrenamiento (filas expertas más reflexiones) está diseñado para que el modelo planifique secuencias de acciones.
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct: generación de texto, respuesta a instrucciones y código básico, aunque no se documentan explícitamente en esta model card.
- Soporte de tool calling / function calling: no disponible (no se documenta en la información proporcionada).
- Capacidades multilingües: no disponible (no declaradas).
- Modo "thinking" o etiquetas think: no disponible.
- Visión o audio: no disponible (el modelo base es solo texto).

## Casos de uso

- Investigación en agentes textuales: el modelo sirve como referencia reproducible para estudiar cómo el fine-tuning con datos de reflexión generados por un modelo mayor afecta al éxito en ALFWorld. Es adecuado porque el checkpoint y la configuración de entrenamiento están versionados.
- Reproducción de experimentos de "experiencia imaginada": permite reanudar o comparar contra el schedule completo de 5.308 pasos, ya que la carpeta `resume/` contiene hashes y commit.
- Evaluación de modelos pequeños para entornos TextWorld: con 3.606 millones de parámetros y contexto de 4.096 tokens, es viable ejecutarlo en una sola GPU para barridos de hiperparámetros.
- Baseline en estudios de data mixing: la mezcla 50/50 aproximada entre filas expertas y filas de reflexión permite aislar el efecto de cada fuente de datos en el rendimiento final.
- Prototipado de agentes domésticos simulados: útil para validar pipelines de parsing de comandos y gestión de estado antes de escalar a modelos mayores.
- Docencia y demostraciones: el tamaño reducido y la licencia Llama 3.2 permiten desplegarlo en entornos académicos para ilustrar el ciclo completo de SFT sobre un benchmark de agente.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4 | 83,6 de éxito (pesos en la actualización 2.500 de 5.308) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Tampoco se ofrecen comparaciones numéricas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 3.606 millones de parámetros ocupan aproximadamente 7,2 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 10-12 GB de VRAM en bf16.
- En cuantización de 8 bits, la huella de pesos baja a unos 3,6 GB; en 4 bits, a unos 1,8 GB, aunque no se publican variantes GGUF oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en bf16 con contexto completo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y potencialmente en GPUs de 12 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI y llama.cpp son compatibles con la arquitectura Llama 3.2; Ollama también puede cargarlo si se convierte a GGUF. No se documentan configuraciones oficiales de despliegue.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38 (este) | 3.606 M | 4.096 (entrenamiento) | 83,6 (seen, 128 episodios) | llama3.2 | Hugging Face, 22 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3.606 M | 128.000 (nativo) | no disponible en esta ficha | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos ALFWorld de referencia (p. ej. variantes de open-source agentes) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la información proporcionada. La comparación con el modelo base es cualitativa: el fine-tune está especializado en ALFWorld y probablemente degrada capacidades generales de instrucción, pero no se aportan métricas que lo cuantifiquen.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 2.500 de 5.308; no representan el modelo final del run y pueden tener un rendimiento inferior al del schedule completo.
- Especialización estrecha: el fine-tune está orientado a ALFWorld y no se documentan capacidades generales; el uso fuera de entornos TextWorld puede degradar el comportamiento respecto al modelo base.
- Sin model card convencional: no se declaran sesgos, idiomas, ni limitaciones conocidas más allá de la información de entrenamiento.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de agente textual, las alucinaciones de estado del entorno pueden provocar secuencias de acciones inválidas.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia Llama 3.2 antes de cualquier despliegue en producción.
- Contexto limitado a 4.096 tokens en entrenamiento: aunque el base soporta contextos mayores, el fine-tune no fue entrenado para ellos y puede degradarse con secuencias largas.
- Sin datos de sesgo ni de seguridad: no se han publicado evaluaciones de sesgo, toxicidad o robustez adversarial.
- Repositorio de investigación: 22 descargas y 0 likes indican escasa validación comunitaria; no se recomienda como base para producción sin evaluación propia.
- El estado del optimizador no está incluido: reanudar el entrenamiento exacto requiere la máquina original o reconstruir el estado desde la configuración en `resume/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.2500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
