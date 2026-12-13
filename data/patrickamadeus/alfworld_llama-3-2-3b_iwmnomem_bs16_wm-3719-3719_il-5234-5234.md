# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.5234.5234

## Resumen

`patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.5234.5234` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus. Se trata de un checkpoint de investigación orientado al entorno ALFWorld, un conjunto de tareas de agentes embodied en texto (navegación y manipulación de objetos en mundos simulados) que se usa habitualmente para evaluar razonamiento multi-paso y planificación de agentes. El nombre codifica la configuración experimental: brazo "IWM", batch size 16, y contadores de pasos de entrenamiento (WM.3719.3719, IL.5234.5234).

El modelo conserva la arquitectura y el tamaño del base: un transformer decoder-only de 3.606.752.256 parámetros (3,2B nominales de la familia Llama 3.2), con los pesos en formato safetensors. El repositorio ocupa 7,2 GB, lo que corresponde a los pesos en precisión de entrenamiento (probablemente bf16/fp16) sin cuantizaciones adicionales publicadas.

Su relevancia es acotada y de carácter experimental: no es un modelo de propósito general con benchmarks publicados, sino un artefacto reproducible de un pipeline de investigación sobre "imagined experience" (entrenamiento con experiencia imaginada) aplicado a agentes. Resulta útil para quien quiera reproducir o auditar ese experimento, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), sin cambios estructurales respecto al base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Llama 3.2 3B-Instruct soporta 128k tokens, pero el fine-tune no documenta cambios) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible (heredados del base, no documentados) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención causal estándar, normalización RMSNorm y activaciones SwiGLU, sin modificaciones estructurales indicadas en la model card. El checkpoint corresponde al paso 5.234 de un schedule de 5.234 pasos, es decir, el final del entrenamiento, dentro de la ejecución `NR_RUN=srralfabnomem`, brazo `IWM`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`.

El ajuste se realizó sobre el entorno ALFWorld con batch size 16 (según el nombre del modelo) y parece enmarcarse en una metodología de "experiencia imaginada" (IWM), probablemente entrenamiento con trayectorias generadas o simuladas en lugar de solo interacciones reales. El repositorio incluye un directorio `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git, lo que facilita la reproducibilidad. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o SFT supervisado más allá del ajuste sobre el base instruct.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del base Llama 3.2 3B Instruct.
- Planificación de agentes en entornos textuales tipo ALFWorld: descomposición de tareas en acciones de navegación y manipulación.
- Seguimiento de instrucciones conversacionales, al partir de un modelo instruct.
- Posible soporte de tool calling y function calling heredado del base (no verificado para este checkpoint).
- Capacidades multilingües heredadas del base (no documentadas específicamente para este fine-tune).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think para este checkpoint.

## Casos de uso

- Investigación en agentes embodied textuales: usar el checkpoint como referencia para reproducir experimentos de ALFWorld y comparar con el base sin ajustar.
- Evaluación de metodologías de "experiencia imaginada": analizar si el entrenamiento con trayectorias simuladas mejora la tasa de éxito en tareas de planificación frente al modelo instruct original.
- Baseline en pipelines de investigación: servir como punto de partida para ablaciones sobre tamaño de batch, número de pasos o composición del dataset.
- Estudio de reproducibilidad: el directorio `resume/` permite auditar la configuración exacta, útil en trabajos de replicación.
- Generación de trayectorias de agente para destilación: usar el modelo para producir secuencias de acciones en entornos simulados que alimenten otros entrenamientos.
- Docencia y experimentación académica: un modelo de 3,2B es manejable en hardware modesto para prácticas de ajuste fino y evaluación de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 7-8 GB solo para pesos, más overhead de activaciones y KV cache (10-12 GB en la práctica con contexto moderado).
- En cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, unos 2-3 GB, aunque no se publican versiones GGUF oficiales y habría que generarlas.
- GPU recomendadas: A100 40GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia cómoda en precisión completa.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 (16 GB) e incluso en GPUs de 12 GB con cuantización.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama tras convertir los pesos a GGUF; al ser safetensors estándar de Llama, es compatible con el ecosistema habitual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (alfworld Llama-3.2-3B IWM) | 3,6B | No disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face |

Frente al base, este checkpoint añade el ajuste específico para ALFWorld pero carece de benchmarks publicados que permitan cuantificar la mejora. Qwen2.5-3B y Phi-3.5-mini ofrecen licencias más permisivas (Apache 2.0 y MIT) y documentación de rendimiento más completa, lo que los hace preferibles para producción general.

## Limitaciones y advertencias

- No hay benchmarks ni métricas de evaluación publicadas: no se puede afirmar que supere al base en ninguna tarea sin medirlo.
- Es un artefacto de investigación con 0 descargas y 0 likes; no hay evidencia de uso en producción ni validación externa.
- El ajuste está especializado en ALFWorld, por lo que puede degradar el rendimiento general del base instruct en tareas ajenas al entorno de agentes.
- Riesgo de alucinación y de generar acciones inválidas en entornos no vistos, inherente a los modelos de 3B.
- No se documentan sesgos específicos, pero hereda los del base Llama 3.2.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); conviene revisar los términos antes de cualquier despliegue.
- No se publican cuantizaciones ni versiones GGUF; habría que generarlas, con el riesgo de pérdida de calidad asociado.
- El contexto efectivo del fine-tune no está documentado; asumir 128k sin verificación puede llevar a errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.5234.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- ALFWorld (entorno de referencia): https://alfworld.github.io/
