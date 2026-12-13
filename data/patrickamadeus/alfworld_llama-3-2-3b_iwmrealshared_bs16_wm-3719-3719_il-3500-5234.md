# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.3500.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.3500.5234` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio de un experimento de entrenamiento de investigación, no de un modelo final pensado para producción: los pesos corresponden al paso 3.500 de un programa de 5.234 pasos, dentro de un run identificado como `srralfabreal` y una rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`.

El nombre del modelo sugiere que el entrenamiento se ha realizado sobre el entorno ALFWorld (un benchmark de tareas de manipulación de texto en mundos domésticos simulados), con una estrategia de "imagined experience" (experiencia imaginada) y un arm identificado como IWM. La nomenclatura `WM.3719.3719` e `IL.3500.5234` parece referirse a ventanas de warm-up y a iteraciones de entrenamiento por imitación, respectivamente, aunque la model card no lo detalla.

La relevancia de este modelo es limitada fuera del contexto de investigación del autor: cuenta con cero descargas y cero likes, no incluye pipeline declarado, no documenta idiomas soportados y solo publica los pesos (el estado del optimizador se queda en la máquina de entrenamiento). Es útil como referencia para reproducir experimentos de ajuste fino sobre Llama 3.2 3B en tareas de agentes y razonamiento multi-paso, pero no debe considerarse un modelo listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta hasta 128.000 tokens, pero el fine-tune no lo confirma) |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE de Llama 3, del que se heredan los 3.606.752.256 parámetros. El fine-tune no modifica la arquitectura, solo los pesos. El repositorio ocupa 7,2 GB, coherente con pesos en precisión de 16 bits.

El entrenamiento se realizó durante 5.234 pasos con un tamaño de batch de 16 (`bs16`) y los pesos publicados corresponden al paso 3.500, es decir, un checkpoint intermedio, no el final del schedule. El run se identifica como `srralfabreal`, con arm `IWM` (probablemente "imagined world model" o similar) y rama `repro/srreal`. La model card indica que el repositorio `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, pero no se proporcionan detalles sobre la composición del dataset, el número de tokens vistos ni si hubo RLHF o DPO. El nombre del modelo apunta a ALFWorld como entorno de entrenamiento, lo que sugiere un ajuste orientado a tareas de agente con razonamiento multi-paso, pero esta información no está confirmada en la documentación disponible.

## Capacidades

- Generación de texto y razonamiento heredados de Llama 3.2 3B Instruct, aunque el fine-tune puede haber alterado el equilibrio original de capacidades.
- Entrenamiento orientado (presuntamente) a tareas de agente en ALFWorld: manipulación de objetos, navegación y cumplimiento de instrucciones en entornos simulados.
- Posible soporte de razonamiento multi-paso con "experiencia imaginada", según la nomenclatura del run, sin confirmación documental.
- Soporte de tool calling y function calling: no confirmado para este fine-tune; el modelo base lo soporta parcialmente, pero el ajuste puede haberlo degradado.
- Capacidades multilingües: no disponibles; el modelo base soporta oficialmente ocho idiomas, pero el fine-tune no documenta ninguno.
- Modo thinking o vision: no disponible; el modelo base es solo texto.

## Casos de uso

- Reproducción de experimentos de investigación: sirve como checkpoint intermedio para comparar curvas de aprendizaje en el run `srralfabreal` y validar la estrategia de "imagined experience" frente a otros brazos del experimento.
- Evaluación de agentes en ALFWorld: puede emplearse para medir la tasa de éxito en tareas domésticas simuladas y comparar con el modelo base sin ajustar.
- Estudio de degradación por fine-tune: al ser un checkpoint intermedio, permite analizar cómo evolucionan las capacidades generales de Llama 3.2 3B a medida que avanza el entrenamiento específico.
- Baseline para ajustes posteriores: útil como punto de partida para quien quiera continuar el entrenamiento desde el paso 3.500 con la misma configuración documentada en `resume/`.
- Análisis de estabilidad de entrenamiento: la diferencia entre el paso 3.500 y el final del schedule (5.234) permite estudiar sobreajuste o colapso de capacidades en tareas de agente.
- Docencia y divulgación: ejemplo real de fine-tune de Llama 3.2 3B con nomenclatura de experimento reproducible, útil para explicar pipelines de ajuste en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (aunque no se publican versiones cuantizadas oficiales).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso RTX 4060 Ti (16 GB) en fp16 con contexto limitado; en 8 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2, aunque al no publicarse versiones GGUF habría que convertir los pesos manualmente.
- Latencia y throughput: no disponibles; al no haber benchmarks ni pruebas publicadas, no se pueden estimar cifras fiables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.3500.5234 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3.210.000.000 aprox. | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3.090.000.000 aprox. | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y benchmarks públicos |
| Phi-3.5-mini-instruct | 3.820.000.000 aprox. | 128.000 tokens | MIT | Hugging Face | Alternativa de Microsoft con licencia permisiva |

La comparación directa es difícil porque el modelo de `patrickamadeus` no publica benchmarks ni contexto confirmado; los tres modelos de referencia sí tienen documentación oficial y resultados reproducibles.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 3.500 de 5.234, por lo que no representan el resultado final del entrenamiento y pueden mostrar un rendimiento inferior al del modelo base en tareas generales.
- Sin benchmarks publicados: no hay evidencia objetiva de su rendimiento en ALFWorld ni en tareas generales; cualquier uso en producción carece de validación.
- Sin documentación de idiomas: no se especifica qué idiomas mantiene tras el fine-tune; es probable que el ajuste haya sesgado el modelo hacia el inglés de ALFWorld.
- Riesgo de alucinación: al ser un fine-tune sobre Llama 3.2 3B, hereda los riesgos de alucinación del modelo base, posiblemente agravados por el ajuste específico.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de entrenamiento, que no se describe.
- Restricciones de licencia: la licencia llama3.2 de Meta impone condiciones de uso comercial, atribución y restricciones de redistribución; es necesario revisar los términos completos antes de cualquier uso comercial.
- Estado del optimizador no incluido: no se puede reanudar el entrenamiento exactamente desde este checkpoint sin la configuración y el estado guardados en `resume/` del repositorio del autor.
- Cero descargas y cero likes: no hay evidencia de uso por parte de la comunidad ni de validación externa.
- Fecha de creación futura (2026-12-12): el timestamp del repositorio es posterior a la fecha actual, lo que puede indicar un error de metadatos o una fecha programada; conviene verificarlo antes de confiar en el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.3500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor (según model card): https://github.com/patrickamadeus/imagined-experience
- Rama de reproducción (según model card): `repro/srreal` del repositorio anterior
- ALFWorld (entorno de referencia): https://alfworld.github.io/
