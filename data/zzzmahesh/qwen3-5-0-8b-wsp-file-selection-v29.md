# zzzmahesh/Qwen3.5-0.8B-WSP-File-Selection-v29

## Resumen

Qwen3.5-0.8B-WSP-File-Selection-v29 es un checkpoint de investigación derivado de Qwen/Qwen3.5-0.8B mediante weight-space programming (WSP), una técnica que edita directamente un único tensor de pesos sin entrenamiento por gradiente. El autor, zzzmahesh, modifica exclusivamente `model.language_model.layers.23.mlp.down_proj.weight` para especializar el modelo en selección de ficheros dentro de tareas de reparación de código con opciones restringidas.

El modelo no pretende ser un asistente de programación general: la model card indica explícitamente que no establece capacidad amplia de codificación, uso nativo de herramientas ni ingeniería de software autónoma. Su relevancia es metodológica: demuestra que una edición de un solo tensor en un modelo de 873 millones de parámetros puede mejorar métricas concretas de recuperación de ficheros (48/160 en stock frente a 81/160 en v29) con significación estadística declarada (p = 0,00024414 frente a stock tras ajuste de Holm).

La arquitectura subyacente es la de Qwen3.5-0.8B (transformer multimodal image-text-to-text, 873.438.784 parámetros, licencia Apache 2.0), con tokenizador y arquitectura originales intactos. El repositorio ocupa 1,8 GB y se distribuye en formato safetensors para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (heredada de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el checkpoint se publica en BF16 |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo conserva íntegra la arquitectura de Qwen3.5-0.8B: un transformer multimodal de 873 millones de parámetros con pipeline image-text-to-text. La única diferencia respecto al modelo base es una edición en espacio de pesos (WSP) sobre el tensor `model.language_model.layers.23.mlp.down_proj.weight`, es decir, la matriz de salida del MLP de la capa 23 del modelo de lenguaje. Todos los demás tensores del checkpoint son byte a byte idénticos al shard upstream, según la verificación SHA-256 documentada en la model card.

No hubo entrenamiento por gradiente. El ajuste se resolvió con un sistema lineal regularizado construido a partir de 96 búsquedas sintéticas, selecciones de fichero fallidas observadas y repetición de aciertos cercanos, con un conjunto de desarrollo independiente de 32 ejemplos que seleccionó una edición protegida de un solo sitio. El panel de control independiente cambió 0 de 16 tokens siguientes, lo que el autor presenta como evidencia de que la edición no altera la generación fuera del objetivo. La evaluación se realizó con Transformers 5.22.2 y PyTorch 2.15.0 en CPU.

## Capacidades

- Selección de fichero en formato de decisión restringida de cuatro opciones (A/B/C/D) sobre un menú de candidatos, orientada a tareas de localización de definiciones y rutas de código.
- Recuperación de definiciones de código en Python y Java: el panel de recuperación cubrió ocho definiciones reales por repositorio en diez proyectos Python y diez proyectos Java (160 consultas en total).
- Generación de la primera letra de la respuesta en vocabulario libre (diagnóstico separado del modo con menú enmascarado): 43/160 aciertos en v29 frente a 13/160 en stock y 41/160 en v28.
- Respuesta a una petición de llamada `read_file` en una prueba JSON independiente, sin enmascarado de menú (1/8 aciertos, igual que stock y v28).
- Capacidades heredadas del modelo base (multimodalidad image-text-to-text, conversación), aunque la model card no documenta su rendimiento tras la edición.
- No se declara soporte de tool calling nativo, agentes autónomos ni razonamiento multi-paso.

## Casos de uso

- Enrutado de lecturas en pipelines de reparación de código: dado un fallo de test y un menú de ficheros candidatos, el modelo elige qué fichero leer a continuación. Es el escenario para el que se optimizó, con 81/160 aciertos en el panel de recuperación frente a 48/160 del modelo stock.
- Evaluación de técnicas de edición de pesos: sirve como caso reproducible de weight-space programming para investigadores que comparan ediciones de un solo tensor frente a fine-tuning completo, con métricas y hashes de verificación publicados.
- Control de fases en un sistema híbrido: la model card documenta un flujo en el que v29 se usa solo para lectura y se restaura el modelo stock para escritura de código, gestionado mediante `wsp/phase.py` y `wsp/replacement.safetensors`. Es útil como patrón de diseño para especialización por fase sin reentrenar.
- Estudio de retención de capacidades: el modelo permite medir cómo una edición localizada degrada tareas previas (en el ejercicio sintético de tres opciones de v28, cambiar el lector de v28 a v29 redujo los aciertos de 8/16 a 4/16), lo que resulta relevante para diseñar protocolos de regresión.
- Análisis de sesgo de vocabulario en decisiones restringidas: la comparación entre modo con menú enmascarado (81/160) y primer token libre (43/160) permite estudiar cuánto depende el rendimiento del formato de la interfaz.
- Prototipado en CPU de bajo coste: con 873 millones de parámetros en BF16 y ejecución verificada en CPU con Transformers, es viable para experimentos de investigación sin GPU, siempre que no se espere capacidad general de programación.

## Benchmarks y rendimiento

Resultados publicados en la model card (panel de reparación de código con ocho proyectos, dos bugs inyectados por proyecto, cuatro rotaciones por proyecto):

| Pesos | Dev /32 | Reads /64 | Both fixes given files /8 | End-to-end /32 | Second batch layout /32 | Extension /8 | Retrieval /160 | JSON /8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| stock | 12 | 22 | 1 | 0 | 0 | 0 | 48 | 1 |
| v28 | 18 | 24 | 2 | 0 | 0 | 0 | 64 | 1 |
| v29 | 23 | 30 | 1 | 0 | 0 | 0 | 81 | 1 |

Otros datos declarados:

| Metrica | v29 | stock | v28 |
|---|---:|---:|---:|
| Primer token libre en vocabulario completo (recuperacion) | 43/160 | 13/160 | 41/160 |
| Primer token libre en Java | no disponible | no disponible | 22/80 (v28) |
| Politica hibrida (v29 para lectura, stock para escritura) | 0/32 panel original; 4/8 extension | no aplica | no aplica |

Significación estadística declarada por el autor: p de sign-flip bilateral por proyecto tras ajuste de Holm de 0,00024414 frente a stock y 0,01123 frente a v28 en el panel de recuperación. La model card advierte que las diferencias pequeñas deben interpretarse con cautela y que las puntuaciones pueden variar con la forma del batch o la precisión.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,8 GB de pesos más overhead de activaciones y caché KV; no se publica una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el modelo cabe en GPUs consumer con 4 GB o más de VRAM en BF16, y en menos con cuantización, aunque no se documentan cuantizaciones publicadas.
- Cabe en GPU consumer: sí, por el tamaño de 873 millones de parámetros; la model card no lista modelos concretos de GPU.
- Opciones de despliegue: transformers (verificado con Transformers 5.22.2 y PyTorch 2.15.0 en CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que las ejecuciones de referencia se hicieron en CPU y que las puntuaciones pueden cambiar con la forma del batch o la precisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3.5-0.8B-WSP-File-Selection-v29 | 873.438.784 | no disponible | Retrieval 81/160; Dev 23/32; primer token libre 43/160 | Apache 2.0 | Hugging Face (zzzmahesh) |
| Qwen/Qwen3.5-0.8B (stock) | 873.438.784 | no disponible | Retrieval 48/160; Dev 12/32; primer token libre 13/160 | Apache 2.0 | Hugging Face (Qwen) |
| zzzmahesh/Qwen3.5-0.8B-WSP-Coding-v28 | no disponible | no disponible | Retrieval 64/160; Dev 18/32; primer token libre 41/160 | Apache 2.0 | Hugging Face (zzzmahesh) |

Los tres modelos comparten base arquitectónica y licencia; las diferencias se limitan al tensor editado. No se dispone de comparación con otros modelos de 0,8B fuera de esta familia en la información proporcionada.

## Limitaciones y advertencias

- La model card declara explícitamente que este release no establece capacidad amplia de codificación, uso nativo de herramientas ni ingeniería de software autónoma.
- El panel original de ocho proyectos de reparación de código no calificó para un release de programación; en Pygments el controlador específico de fase requirió los pesos stock para escribir código, y el uso always-on falló en ese proyecto.
- El rendimiento end-to-end en el panel original es 0/32 tanto en stock como en v28 y v29; la mejora se concentra en selección de fichero y lectura, no en la resolución completa de tareas.
- La política híbrida (v29 para lectura, stock para escritura) obtuvo 0/32 en el panel original y 4/8 en la extensión, lo que indica que el beneficio depende del escenario.
- Degradación en tarea previa: en el ejercicio sintético de tres opciones de v28, sustituir el lector por v29 redujo los aciertos de 8/16 a 4/16 con el escritor v28 fijo.
- La allowlist original rechazaba código legítimo antes de la ejecución; una regradación posterior recuperó expresiones válidas en NetworkX y Pygments y una comprobación de rango en Java.
- En Werkzeug, devolver almacenamiento interno de lista pasó la suite upstream pero falló una comprobación de mutación separada.
- Las puntuaciones pueden variar con la forma del batch o la precisión; la verificación se hizo en CPU con versiones concretas de Transformers y PyTorch.
- No se documentan sesgos conocidos, cobertura de idiomas ni riesgos de alucinación más allá de las advertencias anteriores.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la model card remite a LICENSE y no ofrece garantías de idoneidad para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-File-Selection-v29
- Modelo base Qwen/Qwen3.5-0.8B (revisión fijada): https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Comparador previo WSP Coding v28: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Coding-v28/tree/7ee7e7d345e76c1ce6074b3bd449e723e8649457
- Ficheros de reproducción y verificación citados en la model card: carpeta `wsp/` del repositorio (`wsp/phase.py`, `wsp/replacement.safetensors`, `wsp/UPSTREAM.md`)
