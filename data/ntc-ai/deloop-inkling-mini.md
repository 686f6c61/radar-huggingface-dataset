# ntc-ai/deloop-inkling-mini

## Resumen

`deloop-inkling-mini` es un adaptador de tipo LoRA (peso de 8,26 MB) desarrollado por ntc-ai sobre el modelo base `nokeepai/Inkling-2-Mini-Unbound`. El objetivo del proyecto es reducir el coste computacional de Inkling, un modelo recurrente en profundidad que por defecto ejecuta sus doce capas centrales tres veces (48 evaluaciones de capa en total) para producir una respuesta. El adaptador permite aproximar el comportamiento de tres pasadas con una o dos pasadas, manteniendo en gran medida la precisión.

El trabajo combina dos fases: primero se entrenó un Particle LoRA (PLoRA) de 12,3 MB mediante ParticleGAN que predice las señales de retroalimentación ausentes y ajusta la atención y el feedback en las doce capas repetidas; después se destiló ese adaptador en un LoRA estándar de 8,26 MB cargable con Hugging Face PEFT, sin necesidad de código de partículas ni de predicción de feedback. Los resultados se evaluaron sobre ARC-Challenge (942 preguntas) y ARC-Easy (256 preguntas).

Es relevante porque demuestra, en un caso concreto de arquitectura recurrente en profundidad, que es posible destilar un adaptador de investigación (PLoRA) en un LoRA convencional y así abaratar la inferencia: en ARC-Challenge, con una sola pasada, se pasa del 26,2% del modelo original al 82,0% con PLoRA y al 59,3% con el LoRA destilado. El autor señala que el LoRA estándar es experimental y no alcanzó el umbral de retención del 75% que se había fijado (se quedó en el 59,4% del margen de mejora de PLoRA en una pasada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT sobre Inkling-2-Mini-Unbound (transformer con profundidad recurrente; 24 capas en total, 12 centrales repetibles) |
| Parametros totales | No disponible para el modelo base. Tamaño del repo: 0,1 GB; PLoRA 12,3 MB; LoRA destilado 8,26 MB |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PEFT); descarga del modelo base ~19,6 GB |

## Arquitectura y entrenamiento

Inkling es un modelo de lenguaje con 24 capas de texto. Las seis primeras leen el prompt, las doce centrales pueden repetirse y las seis finales producen la respuesta. La particularidad es que cada repetición arranca del mismo estado inicial, incorporando información de la pasada anterior. Con una, dos y tres pasadas se realizan 24, 36 y 48 evaluaciones de capa respectivamente. El modelo original alcanza su mejor rendimiento con tres pasadas (94,9% en ARC-Challenge).

El adaptador se entrenó en dos etapas. Primero, con ParticleGAN se entrenó un Particle LoRA (PLoRA) que predice dos señales de retroalimentación ausentes y ajusta la atención y el feedback en las doce capas repetidas; se partió del comportamiento del modelo original con tres pasadas. Después, mediante el text fitter de Particle Sliders, se aproximaron sus correcciones de atención con matrices LoRA estándar, obteniendo el LoRA destilado. Este último no dispone de un mecanismo separado para inyectar el feedback predicho, y ninguna de las dos versiones necesita el modelo profesor (teacher) para responder. Ambos PLoRA se ejecutan con fuerza 0,5 en cada pasada; el LoRA estándar se ejecuta con fuerza 1 porque sus pesos ya incorporan la escala del PLoRA. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset más allá de `allenai/ai2_arc`.

## Capacidades

- Respuesta a preguntas de opción múltiple (pipeline `multiple-choice`), evaluada sobre preguntas de ciencias de ARC.
- Aproximación de modelos con profundidad recurrente mediante adaptadores LoRA, permitiendo elegir entre 1, 2 o 3 pasadas.
- Adaptador cargable con Hugging Face PEFT y compatible con safetensors.
- Versión PLoRA con predicción de feedback; versión attention-only que desactiva el feedback aprendido y conserva las 24 actualizaciones de atención enrutadas por partículas.
- Rigidez lingüística: solo inglés.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Evaluación académica de preguntas de ciencias: usar el LoRA destilado para responder bancos de preguntas tipo ARC con una sola pasada, reduciendo de 48 a 24 evaluaciones de capa por consulta.
- Investigación sobre destilación de adaptadores: reproducir la conversión de PLoRA a LoRA con el script de text fitting y comparar cuánto margen de mejora se conserva.
- Análisis de ablações en arquitecturas recurrentes en profundidad: activar o desactivar el feedback aprendido (attention-only) para estudiar el papel de las señales de retroalimentación.
- Validación experimental de pipelines PEFT: usar `verify_lora.py` para comprobar la integridad de las matrices descargadas sin cargar el modelo base completo.
- Docencia y formación sobre LoRA y PEFT: demostrar con un caso reproducible (ARC-Challenge, 942 preguntas) la diferencia entre adaptadores de varios megas y su destilación.
- Prototipado de reducción de coste en inferencia: comparar latencias y precisión entre 1, 2 y 3 pasadas en un mismo entorno CUDA para decidir la configuración de despliegue.
- Evaluación de sensibilidad al número de pasadas: usar la tabla de resultados para elegir el punto de compromiso entre precisión (94,9% con 3 pasadas) y coste (24, 36 o 48 evaluaciones de capa).

## Benchmarks y rendimiento

Resultados de precisión sobre ARC-Challenge (942 preguntas):

| Pasadas | Original | PLoRA | Distilled | Attention-only PLoRA |
|---|---:|---:|---:|---:|
| 1 | 26,2% | 82,0% | 59,3% | 62,1% |
| 2 | 59,2% | 88,0% | 83,8% | 86,4% |
| 3 | 94,9% | 94,1% | 94,3% | 94,6% |

Resultados de precisión sobre ARC-Easy (256 preguntas):

| Pasadas | Original | PLoRA | Distilled | Attention-only PLoRA |
|---|---:|---:|---:|---:|
| 1 | 30,1% | 86,7% | 62,9% | 68,8% |
| 2 | 68,8% | 93,0% | 90,2% | 89,5% |
| 3 | 96,5% | 97,7% | 98,0% | 98,0% |

Diagnósticos adicionales aportados por el autor:

- En ARC-Challenge, el LoRA estándar conservó el 59,4% del margen de mejora de PLoRA con una pasada (312 de 525 respuestas correctas netas adicionales) y el 85,2% con dos pasadas.
- Con una pasada en ARC-Challenge, el LoRA obtuvo 559/942 frente a 772/942 del PLoRA. Si se mantiene el LoRA fijo y se restaura solo el feedback aprendido del PLoRA, se alcanza 767/942 (diagnóstico que requiere ambos adaptadores).
- PLoRA y Distilled discreparon en 323 preguntas con una pasada; PLoRA acertó 248, Distilled 35 y ambos fallaron 40.
- En el conjunto de validación separado, el LoRA estándar retuvo el 60,1% del margen de mejora sobre la base, por debajo del mínimo del 75% fijado antes de puntuar.

## Requisitos de hardware

- Inferencia 2×GPU 2×48 GB: el entorno oficial de validación usa una RTX A6000 de 48 GB con CUDA y Python 3.12 en Linux.
- Modelo base: la primera ejecución descarga y verifica Inkling original, unos 19,6 GB.
- Memoria estimada: no disponible de forma explícita; por el tamaño del modelo base (~19,6 GB en precisión nativa), se requiere GPU de alta gama con al menos 24 GB en cuantización o 48 GB sin cuantizar.
- GPU recomendadas: RTX A6000 (48 GB) es la documentada; no se confirman otras.
- Despliegue: runners propios `deloop.py` y `verify_lora.py` incluidos en el repositorio; carga vía PEFT/safetensors. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Mejora en 1 pasada (ARC-Challenge) | Tamaño | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| `nokeepai/Inkling-2-Mini-Unbound` (original) | Modelo base recurrente | 26,2% | ~19,6 GB | No disponible | Hugging Face |
| `ntc-ai/deloop-inkling-mini` (esta ficha) | LoRA destilado | 59,3% | 8,26 MB | MIT | Hugging Face |
| `ntc-ai/deloop-inkling-mini` (PLoRA) | Particle LoRA | 82,0% | 12,3 MB | MIT | Hugging Face |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (adaptadores para reducción de profundidad en modelos recurrentes).

## Limitaciones y advertencias

- El LoRA estándar es experimental: retuvo el 59,4% del margen de mejora de PLoRA en una pasada y el 60,1% en el conjunto de validación, por debajo del umbral del 75% fijado por el autor.
- Por encima de dos pasadas, el PLoRA queda por debajo del modelo original en ARC-Challenge (94,1% frente a 94,9%); no conviene usarlo con 3 pasadas si se busca máxima precisión.
- Solo soporta inglés, y su evaluación documentada se limita a preguntas de ciencias de ARC (ARC-Challenge y ARC-Easy). No hay datos sobre otros dominios ni tareas generativas.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan controles específicos.
- La información sobre contexto, cuantización y despliegue en frameworks estándar es limitada.
- Licencia MIT, sin restricciones documentadas de uso comercial, pero el uso experimental, la madurez del repositorio (0 descargas) y la ausencia de benchmarks fuera de ARC aconsejan validación propia antes de producción.
- Los adaptadores PLoRA y LoRA no deben combinarse en la misma ejecución; el propio autor indica usar un adaptador a la vez.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ntc-ai/deloop-inkling-mini)
- [Descarga directa de PLoRA (safetensors)](https://huggingface.co/ntc-ai/deloop-inkling-mini/resolve/main/deloop-inkling-mini.safetensors)
- [Archivos del LoRA estándar](https://huggingface.co/ntc-ai/deloop-inkling-mini/tree/main/standard-lora)
- [Convertir PLoRA a LoRA (LORA.md)](https://huggingface.co/ntc-ai/deloop-inkling-mini/blob/main/LORA.md)
- [Resultados y tiempos (RESULTS.md)](https://huggingface.co/ntc-ai/deloop-inkling-mini/blob/main/RESULTS.md)
- [Repositorio GitHub](https://github.com/HyperGAN/deloop-inkling-particle-slider)
- [Particle Sliders text fitter](https://github.com/HyperGAN/particle-sliders/blob/d1fa0e279c994fff4e25a474d5ebd49af0eff2a6/packages/particle-sliders-vibe/src/particle_sliders_vibe/text_distill.py#L33-L107)
- [Modelo base Inkling-2-Mini-Unbound](https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound)
- [Revisión específica del modelo base v3](https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/14d5c3e1ced6140d2f150feb74e4c60f65be7bf5)
