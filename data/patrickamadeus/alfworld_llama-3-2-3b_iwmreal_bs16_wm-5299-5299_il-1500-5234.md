# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.1500.5234

## Resumen

Este repositorio contiene un checkpoint de ajuste fino del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus bajo el identificador `alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.1500.5234`. Se trata de un experimento de investigación centrado en el entorno ALFWorld (un benchmark de tareas de agente en mundos de texto con acciones sobre objetos), como sugiere el prefijo del nombre. El modelo conserva la arquitectura original de Llama 3.2 3B Instruct y solo se han modificado los pesos mediante fine-tuning supervisado o por refuerzo.

El checkpoint corresponde al paso 1.500 de un entrenamiento con un total de 5.234 pasos programados, según indica la model card. No se trata de un modelo final ni de una versión pulida para producción, sino de un estado intermedio de un experimento reproducible (rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`). El nombre incluye parámetros del run como `bs16` (batch size 16), `WM.5299.5299` e `IL.1500.5234`, que probablemente codifican pasos de warm-up y de intervalos de aprendizaje.

La relevancia de este modelo es limitada fuera del contexto de investigación al que pertenece: no hay pipeline declarado, no hay idiomas especificados, no tiene descargas ni likes y no se han publicado benchmarks. Es útil para quien quiera reproducir el experimento, analizar el efecto del fine-tuning sobre Llama 3.2 3B en tareas tipo ALFWorld o continuar el entrenamiento desde el paso 1.500 con la configuración exacta del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), según modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con 3.606.752.256 parametros, atención con RoPE, normalización RMSNorm y activación SwiGLU. Este checkpoint no introduce cambios estructurales; el autor solo publica los pesos ajustados, no el estado del optimizador ni el código de entrenamiento (que se mantiene en la máquina de entrenamiento). El directorio `resume/` del repositorio contiene la configuración exacta del entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducibilidad.

El entrenamiento se realizó sobre el run `srralfiwm`, brazo `IWM`, rama `repro/srreal` del repositorio `imagined-experience`. El nombre del checkpoint indica batch size 16 y un esquema de pasos con marcas en 5.299 y 1.500, probablemente correspondientes a warm-up y a intervalos de evaluación o de actualización de pesos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas como RLHF, DPO o decodificación especulativa. El prefijo `alfworld` sugiere que los datos de ajuste provienen del entorno ALFWorld, orientado a tareas de agente con acciones textuales.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo base Llama 3.2 3B Instruct.
- Razonamiento multi-paso y planificación de acciones en entornos de agente, presumiblemente reforzado por el ajuste fino sobre ALFWorld.
- Soporte de tool calling y function calling heredado del modelo base Instruct (no verificado específicamente en este checkpoint).
- Capacidades multilingües heredadas del modelo base (no verificadas ni documentadas para este fine-tuning).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- No hay evidencia publicada de mejora medible en ninguna tarea concreta.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint en el paso 1.500 y continuar el entrenamiento con la configuración de `resume/` para validar los resultados del run `srralfiwm`.
- Estudio del efecto del fine-tuning en tareas de agente: comparar las trayectorias generadas por este checkpoint frente al Llama 3.2 3B Instruct original en episodios de ALFWorld.
- Análisis de estabilidad del entrenamiento: inspeccionar los pesos intermedios para detectar deriva, colapso o sobreajuste antes del paso final del schedule.
- Base para ablaciones: usar este checkpoint como punto de partida para variar hiperparámetros (batch size, warm-up, datos) y medir el impacto en la tarea objetivo.
- Evaluación de robustez en entornos textuales: probar el modelo en tareas de manipulación de objetos descritas en lenguaje natural, aunque sin garantías de rendimiento fuera del dominio de entrenamiento.
- Docencia y divulgación: ilustrar cómo se publica un checkpoint intermedio de un fine-tuning con metadatos de reproducibilidad (configuración, hashes, commit).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (del orden de 9-11 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB para pesos; en 4 bits, aproximadamente 2,5 GB (requiere cuantización manual, no hay versiones GGUF publicadas).
- GPU recomendadas: A100 40GB, H100, L40S para entrenamiento o inferencia en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en fp16 o cuantizada.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 y similares, especialmente en cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), Transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWMreal...) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128k | llama3.2 | Hugging Face | Alternativa más ligera para entornos con poca VRAM |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en tareas de agente |

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 1.500 de 5.234, por lo que no representa el estado final del entrenamiento ni una versión validada.
- Sin benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni en tareas de agente; no debe asumirse mejora sobre el modelo base.
- Sin documentación de datos: se desconoce la composición exacta del dataset de ajuste, lo que impide evaluar sesgos introducidos.
- Riesgo de alucinación: heredado del modelo base y potencialmente alterado por el fine-tuning, sin medición disponible.
- Idiomas no declarados: no se confirma el soporte multilingüe de este checkpoint concreto.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- Sin cuantizaciones oficiales: no hay GGUF ni versiones cuantizadas publicadas; cualquier conversión corre a cargo del usuario.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- El estado del optimizador no se publica, por lo que la reanudación exacta del entrenamiento requiere la configuración de `resume/` y el mismo entorno de la máquina original.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.1500.5234
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
