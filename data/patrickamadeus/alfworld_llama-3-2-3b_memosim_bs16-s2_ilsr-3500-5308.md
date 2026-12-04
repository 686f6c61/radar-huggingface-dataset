# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.3500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.3500.5308` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus. Se trata de un checkpoint intermedio correspondiente al paso 3.500 de un entrenamiento planificado de 5.308 pasos, dentro de un brazo experimental denominado "MemoSim" del repositorio `imagined-experience`. El modelo está orientado, por el nombre del experimento, a tareas de tipo ALFWorld (entornos de agentes textuales donde un modelo debe ejecutar acciones para cumplir objetivos en un mundo simulado).

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer denso de aproximadamente 3.600 millones de parámetros con una ventana de contexto de 128.000 tokens (según las especificaciones oficiales de la familia Llama 3.2). No se trata de un modelo publicado como producto final, sino de un artefacto de investigación: solo se distribuyen los pesos, mientras que el estado del optimizador permanece en la máquina de entrenamiento. El repositorio incluye una carpeta `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git.

La relevancia de este modelo es limitada fuera del contexto de investigación del autor: no tiene descargas ni "likes", no incluye una model card descriptiva más allá de la procedencia del checkpoint, y no se han publicado evaluaciones. Su interés principal radica en ser un ejemplo reproducible de fine-tuning de Llama 3.2 3B Instruct para agentes en entornos simulados, con trazabilidad completa del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), decoder-only |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B Instruct; no verificada en este checkpoint) |
| Tipos de cuantizacion | No disponible (solo safetensors en FP/BF16; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | No disponible (heredados del modelo base: principalmente ingles y multilingue limitado) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint `meta-llama/Llama-3.2-3B-Instruct`, que emplea la arquitectura Llama 3.2: transformer decoder-only denso con atención agrupada por consultas (GQA), activación SwiGLU y normalización RMSNorm. El modelo base fue entrenado por Meta con datos multilingües y posteriormente alineado mediante RLHF y DPO. Este checkpoint concreto no introduce cambios arquitectónicos; únicamente modifica los pesos mediante ajuste supervisado sobre el dataset del experimento.

El entrenamiento se realizó con el brazo "MemoSim" del repositorio `imagined-experience` (rama `repro/srreal`, run `srralfmemos2`), con un tamaño de batch de 16 y un esquema de 5.308 pasos totales. El checkpoint publicado corresponde al paso 3.500, por lo que no es el resultado final del entrenamiento. La carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el proceso. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas adicionales como RLHF o DPO sobre este checkpoint.

## Capacidades

- Generación de texto y razonamiento en inglés (heredadas del modelo base Llama 3.2 3B Instruct).
- Ejecución de tareas de agente en entornos textuales tipo ALFWorld (manipulación de objetos, navegación, cumplimiento de objetivos multi-paso), presumiblemente reforzada por el fine-tuning.
- Soporte de instrucciones conversacionales multi-turno.
- Capacidad de seguir formatos estructurados y plantillas de acción (dependiente del dataset de entrenamiento, no documentado).
- Soporte de tool calling / function calling: no documentado explícitamente en este checkpoint; el modelo base Llama 3.2 3B Instruct lo soporta de forma nativa.
- Capacidades multilingües: limitadas y no verificadas en este checkpoint.
- No se documentan capacidades de visión, audio ni modo "thinking".

## Casos de uso

- Investigación en agentes textuales: el modelo puede utilizarse como política de acción en entornos simulados tipo ALFWorld para estudiar el efecto del fine-tuning "MemoSim" frente al modelo base, comparando tasas de éxito en tareas de manipulación de objetos.
- Reproducción de experimentos: gracias a la carpeta `resume/` con configuración, hashes y commit, un investigador puede replicar el entrenamiento y evaluar la contribución del paso 3.500 frente al checkpoint final.
- Evaluación de checkpoints intermedios: sirve para analizar cómo evoluciona la capacidad de agente a lo largo del entrenamiento (paso 3.500 de 5.308) y detectar posibles fenómenos de sobreajuste o degradación.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones en entornos simulados que sirvan como datos de entrenamiento para otros agentes.
- Baseline en estudios de alineación: al ser un fine-tuning de un modelo alineado con RLHF, permite comparar el comportamiento del modelo base frente a la versión ajustada en tareas de instrucción y agente.
- Prototipado de asistentes conversacionales con contexto largo: aunque no es su propósito principal, conserva la ventana de 128.000 tokens del modelo base, útil para conversaciones multi-turno extensas en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (estimación práctica de 9-12 GB para contextos moderados).
- VRAM estimada en cuantización de 8 bits: ~4 GB; en 4 bits: ~2,5-3 GB (cuantizaciones no publicadas, pero derivables con herramientas estándar).
- GPU recomendadas: A100, H100, L40S para producción; RTX 4090, RTX 3090, RTX 4080 para inferencia local en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) sin cuantización; en RTX 3060 (12 GB) con cuantización de 8 bits; en GPUs de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, transformers con bitsandbytes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6 B | 128.000 (heredado) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128.000 | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Apache 2.0 | Hugging Face, muy usado |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | MIT | Hugging Face, muy usado |

El modelo se distingue del Llama 3.2 3B Instruct original únicamente por el fine-tuning para agentes; no se dispone de datos de rendimiento comparativo. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la falta de evaluaciones publicadas en este checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 3.500 de 5.308, por lo que no representa el resultado final del entrenamiento y puede presentar un rendimiento inferior al checkpoint completo.
- Sin evaluaciones publicadas: no hay benchmarks, métricas de éxito en ALFWorld ni comparaciones con el modelo base.
- Sin model card descriptiva: la información sobre el dataset, la composición y el propósito exacto del fine-tuning es mínima.
- Riesgo de alucinación: inherente al modelo base, especialmente en tareas de agente donde el modelo puede inventar acciones o estados del entorno.
- Sesgos: heredados de Llama 3.2 3B Instruct, sin mitigaciones adicionales documentadas.
- Limitaciones de idioma: el fine-tuning se realizó presumiblemente en inglés; el rendimiento en castellano no está verificado y probablemente sea limitado.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial (política de uso aceptable de Meta, obligación de atribución "Built with Llama", límite de 700 millones de usuarios mensuales para ciertos usos).
- Sin soporte del autor: 0 descargas, 0 likes y sin documentación de mantenimiento; no es un modelo recomendado para producción sin validación previa.
- Estado del optimizador no incluido: no se puede reanudar el entrenamiento exactamente desde este checkpoint sin la máquina original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.3500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
