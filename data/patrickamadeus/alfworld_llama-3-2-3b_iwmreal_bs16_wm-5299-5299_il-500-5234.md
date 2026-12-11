# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.500.5234

## Resumen

Este repositorio contiene un checkpoint intermedio de un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de los pesos correspondientes al paso 500 de un entrenamiento planificado de 5.234 pasos, dentro de una ejecución identificada como srralfiwm con la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. No es un modelo final ni una release estable, sino un artefacto de investigación experimental.

El nombre del repositorio sugiere un entrenamiento orientado a tareas de agente en entornos ALFWorld (entorno textual de manipulación de objetos domésticos), con las siglas IWM (probablemente "imagined world model" o similar) y WM/IL como componentes del pipeline. Sin embargo, la model card no aporta detalles sobre el dataset, la metodología ni los objetivos concretos, por lo que la mayoría de capacidades específicas del ajuste no están documentadas.

Por su base, hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con aproximadamente 3.600 millones de parámetros y una ventana de contexto de 128.000 tokens. Su relevancia es limitada fuera del contexto de reproducción de experimentos de investigación: no tiene descargas ni likes, no incluye métricas de evaluación y no se ha publicado información sobre benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), basada en meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (el modelo base soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de 128.000 entradas, preentrenado por Meta con aproximadamente 9 billones de tokens y posteriormente alineado mediante SFT y RLHF (DPO). El checkpoint aquí publicado parte de esa versión Instruct y ha sido ajustado adicionalmente durante 500 pasos de un schedule de 5.234 pasos, con tamaño de batch 16 según el nombre del repositorio.

La información disponible no detalla la composición del dataset de ajuste, el número de tokens utilizados, ni si se emplearon técnicas como RLHF, DPO o aprendizaje por refuerzo. El nombre del experimento (IWM, WM, IL) y la referencia a ALFWorld apuntan a un pipeline de investigación sobre agentes y modelos de mundo imaginado, pero no se aportan métricas, curvas de entrenamiento ni descripción de la innovación técnica. El repositorio incluye una carpeta `resume/` con la configuración exacta, hashes del dataset y el commit de git, lo que facilita la reproducibilidad pero no se refleja en la model card.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Llama 3.2 3B Instruct.
- Razonamiento básico y resolución de instrucciones en inglés y otros idiomas soportados por el modelo base.
- Generación de código y matemáticas a nivel de un modelo de 3B, sin garantías de calidad específicas para este checkpoint.
- Soporte de tool calling y function calling heredado del formato Instruct de Llama 3.2 (no verificado en este checkpoint concreto).
- Posible especialización en tareas de agente sobre ALFWorld (manipulación de objetos en entorno textual), según sugiere el nombre del repositorio, aunque no está documentada ni evaluada.
- Capacidades multilingües heredadas del modelo base (no verificadas tras el ajuste).
- No se documenta modo thinking, visión, audio ni otras capacidades especiales.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reanudar o comparar el estado del entrenamiento en el paso 500 dentro del proyecto imagined-experience, usando la carpeta `resume/` para restaurar configuración y hashes.
- Estudio de dinámicas de ajuste fino: sirve para analizar cómo evoluciona un modelo de 3B durante las primeras fases de entrenamiento sobre tareas de agente, comparándolo con checkpoints posteriores.
- Evaluación de agentes en ALFWorld: si el ajuste está orientado a este entorno, puede emplearse para medir la tasa de éxito en tareas domésticas textuales antes de completar el schedule.
- Base para experimentos de destilación o merging: al ser un checkpoint intermedio, puede combinarse con otros pesos o usarse como inicialización en pipelines de investigación.
- Pruebas de robustez y alineación: permite comparar el comportamiento del modelo ajustado frente al Instruct original en tareas de instrucción general.
- Docencia y divulgación: útil para ilustrar el ciclo de vida de un fine-tuning experimental, incluyendo la gestión de checkpoints intermedios y la reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 8-9 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: unos 4 GB; en 4 bits: unos 2,5-3 GB (requiere cuantización manual, no se proporcionan GGUF oficiales).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para fp16 con contextos largos; RTX 3090/4080 viables para contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 con cuantización o fp16 según contexto.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (previa conversión), transformers con accelerate.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 3B, en una RTX 4090 se espera un throughput del orden de decenas de tokens por segundo en fp16, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.500.5234 | 3,6 B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, alineado con SFT y RLHF |
| Qwen2.5-3B-Instruct | 3,1 B | 32k (128k en variantes) | Apache 2.0 | Hugging Face | Alternativa abierta con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128k | MIT | Hugging Face | Buen rendimiento en razonamiento y código |

No se dispone de datos de rendimiento comparativos para el checkpoint objeto de esta ficha.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 500 de 5.234): no representa el resultado final del entrenamiento y su calidad puede ser inferior a la del modelo base.
- Ausencia total de evaluación: no hay benchmarks, métricas de pérdida ni curvas publicadas.
- Model card mínima: no se documentan datos de entrenamiento, composición del dataset ni metodología de alineación.
- Riesgo de alucinación y sesgos heredados del modelo base Llama 3.2 3B Instruct, sin mitigaciones adicionales documentadas.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la Llama 3.2 Community License, incluidos requisitos de atribución y restricciones de uso aceptable.
- Idiomas y contexto no verificados tras el ajuste; el modelo base soporta 128k tokens, pero el ajuste podría degradar el rendimiento en contextos largos.
- Sin garantías de soporte, mantenimiento ni actualizaciones por parte del autor.
- No apto para producción sin una evaluación exhaustiva previa.

## Enlaces

- [Hugging Face: patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.500.5234](https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.500.5234)
- [Modelo base: meta-llama/Llama-3.2-3B-Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- [Repositorio del proyecto: github.com/patrickamadeus/imagined-experience](https://github.com/patrickamadeus/imagined-experience)
- [Licencia Llama 3.2](https://www.llama.com/llama3_2/license/)
